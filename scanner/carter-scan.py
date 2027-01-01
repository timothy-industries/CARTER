#!/usr/bin/env python3
"""
carter-scan — the public, read-only subset of the CARTER estate scanner.

USE ONLY AGAINST PROPERTIES YOU OWN OR ARE AUTHORIZED TO TEST.
Sequential, rate-polite probing of public URLs. No authentication, no
state changes, no load. Any 429 from a target stops that host's battery.

What it checks, per host:
  - Security headers graded as served at the edge (CSP whole vs hollow,
    HSTS, X-Content-Type-Options, Referrer-Policy, X-Frame-Options,
    COOP / CORP / Permissions-Policy, stack disclosure)
  - TLS: certificate facts, TLS 1.0/1.1 refusal, HTTP -> HTTPS redirect
  - Webroot exposure probes across the backup / config / secrets classes
    (a content-bearing 200 on any of these is a finding)
  - robots.txt (does it map sensitive paths?) and security.txt
    (a real RFC 9116 file, not a sign-in wall answering 200)

Usage:
    python3 carter-scan.py targets.txt [-o register.md] [--delay 0.35]

targets.txt: one page URL per line (# comments allowed). Targets are
supplied by you at runtime; nothing about any specific site is baked in.
Output is a Markdown register with per-check PASS / FAIL / REVIEW
verdicts and the evidence behind each. Python standard library only.
"""

import argparse
import hashlib
import re
import socket
import ssl
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from collections import Counter

UA = "carter-scan/1.0 (read-only security check; +https://danca.world)"

# ---------------------------------------------------------------- probes

# Backup / config / store / key exposure classes. A content-bearing 200
# on any of these is a finding; 403/404, or a sign-in wall answering for
# everything, is not. The list names classes, not any one site's files:
# environment files, VCS internals, deploy backups under the common
# suffixes (.bak, .old, .orig, .pre-*), database dumps, archives, and
# agent-tooling local settings (coding agents persist approved commands,
# secrets included, in .claude/settings.local.json; it must never be
# web-reachable).
PROBE_PATHS = [
    "/.env", "/.env.bak", "/.env.local", "/.env.production",
    "/.git/HEAD", "/.git/config", "/.svn/entries",
    "/.htaccess", "/.htaccess.bak",
    "/backup.zip", "/backup.tar.gz", "/backup.sql", "/db.sql",
    "/dump.sql", "/database.sql", "/site.zip",
    "/backup/", "/backups/",
    "/index.php.bak", "/index.html.bak", "/index.html.old",
    "/config.php.bak", "/wp-config.php", "/wp-config.php.bak",
    "/.aws/credentials", "/.DS_Store",
    "/.claude/settings.local.json",
    "/.well-known/security.txt",
]

# Path names that, if they appear as Disallow lines in robots.txt, map
# the application's private structure for any reader.
ROBOTS_SENSITIVE = ("admin", "internal", "backup", "config", ".env",
                    "private", "vault", "panel", "store", "key")


class StopHost(Exception):
    pass


class Fetcher:
    def __init__(self, delay):
        self.delay = delay
        self.last = 0.0
        self.no_redirect = urllib.request.build_opener(NoRedirect())
        self.redirect = urllib.request.build_opener()

    def _wait(self):
        dt = time.time() - self.last
        if dt < self.delay:
            time.sleep(self.delay - dt)
        self.last = time.time()

    def fetch(self, url, follow=True, attempts=3):
        """Return (status, headers dict, body bytes). status 0 on error.
        Retries transient failures (status 0) with backoff — a failed
        fetch is evidence of nothing, and callers must never grade an
        absence they did not actually measure."""
        last_err = b""
        for attempt in range(attempts):
            if attempt:
                time.sleep(1.0 * attempt)
            self._wait()
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            opener = self.redirect if follow else self.no_redirect
            try:
                with opener.open(req, timeout=20) as resp:
                    body = resp.read()
                    status = resp.status
                    headers = dict(resp.headers.items())
            except urllib.error.HTTPError as e:
                status = e.code
                headers = dict(e.headers.items()) if e.headers else {}
                try:
                    body = e.read()
                except Exception:
                    body = b""
            except Exception as e:  # connection, TLS, timeout, short read
                last_err = ("ERROR: %s" % e).encode()
                continue
            if status == 429:
                raise StopHost(url)
            return status, headers, body
        return 0, {}, last_err


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def md5(b):
    return hashlib.md5(b).hexdigest()[:8]


class Register:
    def __init__(self):
        self.rows = []  # (host, check, verdict, evidence)

    def add(self, host, check, verdict, evidence):
        self.rows.append((host, check, verdict, evidence))

    def render(self, title):
        out = ["# %s" % title, ""]
        hosts = []
        for h, _, _, _ in self.rows:
            if h not in hosts:
                hosts.append(h)
        counts = {"PASS": 0, "FAIL": 0, "REVIEW": 0}
        for _, _, v, _ in self.rows:
            counts[v] = counts.get(v, 0) + 1
        out.append("Totals: **%d PASS · %d FAIL · %d REVIEW** of %d checks."
                   % (counts["PASS"], counts["FAIL"], counts["REVIEW"],
                      len(self.rows)))
        out.append("")
        for host in hosts:
            out.append("## %s" % host)
            out.append("")
            out.append("| Check | Verdict | Evidence |")
            out.append("|---|---|---|")
            for h, c, v, e in self.rows:
                if h == host:
                    e = e.replace("|", "\\|").replace("\n", " ")
                    out.append("| %s | %s | %s |" % (c, v, e))
            out.append("")
        return "\n".join(out) + "\n"


# ---------------------------------------------------------------- checks

def header_checks(reg, host, status, headers):
    if status == 0:
        # A failed fetch measures nothing. Grade the family NOT
        # MEASURED, never convict or clear from an empty header set.
        reg.add(host, "Header layer", "REVIEW",
                "root fetch failed after retries — headers NOT MEASURED "
                "this run; absence is not graded")
        return
    h = {k.lower(): v for k, v in headers.items()}

    csp = h.get("content-security-policy", "")
    if not csp:
        reg.add(host, "CSP present", "FAIL", "no Content-Security-Policy header")
    elif csp.strip().lower() == "upgrade-insecure-requests":
        reg.add(host, "CSP present", "FAIL",
                "edge serves ONLY `upgrade-insecure-requests` — hollow "
                "policy (the origin policy does not reach visitors)")
    else:
        reg.add(host, "CSP present", "PASS",
                "policy served at edge (len %d, md5 %s)"
                % (len(csp), md5(csp.encode())))

    hsts = h.get("strict-transport-security", "")
    if "max-age=" in hsts and "includeSubDomains" in hsts:
        reg.add(host, "HSTS", "PASS", hsts.strip())
    elif hsts:
        reg.add(host, "HSTS", "REVIEW", "present but incomplete: %s" % hsts.strip())
    else:
        reg.add(host, "HSTS", "FAIL", "no Strict-Transport-Security header")

    xcto = h.get("x-content-type-options", "")
    reg.add(host, "X-Content-Type-Options",
            "PASS" if xcto.lower() == "nosniff" else "FAIL", xcto or "absent")

    rp = h.get("referrer-policy", "")
    reg.add(host, "Referrer-Policy", "PASS" if rp else "FAIL", rp or "absent")

    xfo = h.get("x-frame-options", "")
    reg.add(host, "X-Frame-Options", "PASS" if xfo else "REVIEW",
            xfo or "absent (frame-ancestors in CSP may carry this)")

    for name, key in (("COOP", "cross-origin-opener-policy"),
                      ("CORP", "cross-origin-resource-policy"),
                      ("Permissions-Policy", "permissions-policy")):
        val = h.get(key, "")
        reg.add(host, name, "PASS" if val else "REVIEW",
                (val[:120] if val else "absent — confirm this is a "
                 "recorded decision for this host"))

    server_bits = [h.get("server", ""), h.get("x-powered-by", "")]
    disclosed = ", ".join(x for x in server_bits if x)
    reg.add(host, "Stack disclosure", "REVIEW" if disclosed else "PASS",
            disclosed or "no server/version headers")


def tls_checks(reg, host):
    hostname = urllib.parse.urlparse(host).hostname
    # First: can a direct socket speak modern TLS at all from here?
    # Some sandboxes route egress through a middlebox that defeats
    # direct-socket TLS while proxied HTTPS works fine; in that case
    # both direct probes are UNMEASURED, not failed and not passed.
    ctx = ssl.create_default_context()
    modern_ok = False
    try:
        with socket.create_connection((hostname, 443), timeout=10) as sock:
            with ctx.wrap_socket(sock, server_hostname=hostname) as s:
                cert = s.getpeercert()
                reg.add(host, "Certificate", "PASS",
                        "subject %s · expires %s · TLS %s"
                        % (dict(x[0] for x in cert["subject"]).get("commonName", "?"),
                           cert.get("notAfter", "?"), s.version()))
                modern_ok = True
    except Exception as e:
        reg.add(host, "Certificate", "REVIEW",
                "direct-socket verified handshake failed (%s) while "
                "proxied HTTPS fetches succeed — direct TLS probes are "
                "not measurable from this vantage; transport evidence "
                "is the fetch record" % e)
    if not modern_ok:
        reg.add(host, "TLS 1.0/1.1 refused", "REVIEW",
                "not measurable from this vantage (see Certificate row)")
        return
    # old-TLS refusal probe: a handshake capped at TLS1.1 must fail
    ctx2 = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
    ctx2.minimum_version = ssl.TLSVersion.TLSv1
    ctx2.maximum_version = ssl.TLSVersion.TLSv1_1
    ctx2.check_hostname = False
    ctx2.verify_mode = ssl.CERT_NONE
    try:
        with socket.create_connection((hostname, 443), timeout=10) as sock:
            with ctx2.wrap_socket(sock, server_hostname=hostname):
                pass
        reg.add(host, "TLS 1.0/1.1 refused", "FAIL", "old-TLS handshake SUCCEEDED")
    except Exception:
        reg.add(host, "TLS 1.0/1.1 refused", "PASS", "old-TLS handshake refused")


def http_redirect_check(f, reg, host):
    p = urllib.parse.urlparse(host)
    http_url = "http://%s/" % p.netloc
    status, headers, _ = f.fetch(http_url, follow=False)
    loc = {k.lower(): v for k, v in headers.items()}.get("location", "")
    if status in (301, 302, 307, 308) and loc.startswith("https://"):
        reg.add(host, "HTTP→HTTPS redirect", "PASS", "%d → %s" % (status, loc))
    else:
        reg.add(host, "HTTP→HTTPS redirect", "FAIL",
                "status %d, location %r" % (status, loc))


def exposure_probes(f, reg, host, wall_md5):
    # Collected first: an identical body across several unrelated
    # sensitive paths is the sign-in wall's signature (or a blanket
    # edge response) — those rows grade as wall passes, never as
    # exposures, even when the root fetch itself failed and no
    # wall_md5 is known.
    rows = []
    for path in PROBE_PATHS:
        status, headers, body = f.fetch(host + path, follow=False)
        rows.append((path, status, headers, body))
    counts = Counter(md5(b) for _, s, _, b in rows if s == 200)
    wall_like = {m for m, c in counts.items() if c >= 3}
    for path, status, headers, body in rows:
        if path == "/.well-known/security.txt":
            # A 200 alone proves nothing on a walled host — the wall
            # answers 200 to every path. PASS requires a body that
            # parses as an RFC 9116 file and is not the wall body.
            text = body.decode(errors="replace")
            looks_real = (status == 200 and len(body) > 0
                          and ("Contact:" in text or "Expires:" in text)
                          and not (wall_md5 and md5(body) == wall_md5)
                          and md5(body) not in wall_like)
            reg.add(host, "security.txt published",
                    "PASS" if looks_real else "REVIEW",
                    "status %d%s" % (status,
                                      "" if looks_real else
                                      " — body is not a security.txt"
                                      if status == 200 else ""))
            continue
        if status == 200 and wall_md5 and md5(body) == wall_md5:
            verdict, ev = "PASS", "200 but body is the sign-in wall (md5 %s)" % wall_md5
        elif status == 200 and md5(body) in wall_like:
            verdict, ev = "PASS", ("200 but body identical across %d unrelated "
                                   "paths (md5 %s) — the wall/blanket-response "
                                   "signature" % (counts[md5(body)], md5(body)))
        elif status == 200 and len(body) > 0:
            verdict, ev = "FAIL", "200 with %d bytes served (md5 %s)" % (len(body), md5(body))
        elif status in (301, 302, 303, 307, 308):
            loc = {k.lower(): v for k, v in headers.items()}.get("location", "")
            verdict, ev = "REVIEW", "%d → %s" % (status, loc)
        elif status in (401, 403, 404, 405):
            verdict, ev = "PASS", "status %d" % status
        elif status == 0:
            verdict, ev = "REVIEW", body.decode(errors="replace")[:100]
        else:
            verdict, ev = "REVIEW", "status %d, %d bytes" % (status, len(body))
        reg.add(host, "probe %s" % path, verdict, ev)


def robots_check(f, reg, host):
    status, _, body = f.fetch(host + "/robots.txt")
    if status == 200:
        text = body.decode(errors="replace")
        leaks = [ln.strip() for ln in text.splitlines()
                 if ln.strip().lower().startswith("disallow:")
                 and any(s in ln.lower() for s in ROBOTS_SENSITIVE)]
        reg.add(host, "robots.txt", "REVIEW" if leaks else "PASS",
                "%d bytes; sensitive-path Disallow lines: %s"
                % (len(body), leaks if leaks else "none"))
    else:
        reg.add(host, "robots.txt", "REVIEW", "status %d" % status)


# ---------------------------------------------------------------- main

def main():
    ap = argparse.ArgumentParser(
        description="Read-only security probe for sites you own.")
    ap.add_argument("targets", help="file of page URLs, one per line")
    ap.add_argument("-o", "--output", help="write the register to this file")
    ap.add_argument("--delay", type=float, default=0.35,
                    help="minimum seconds between requests (default 0.35)")
    args = ap.parse_args()

    with open(args.targets) as fh:
        pages = [ln.strip() for ln in fh
                 if ln.strip() and not ln.strip().startswith("#")]

    by_host = {}
    for url in pages:
        p = urllib.parse.urlparse(url)
        by_host.setdefault("%s://%s" % (p.scheme, p.netloc), []).append(url)

    f = Fetcher(args.delay)
    reg = Register()
    stamp = time.strftime("%Y-%m-%d %H:%M %Z", time.localtime())

    for host, urls in by_host.items():
        try:
            root_status, root_headers, root_body = f.fetch(host + "/")
            wall_md5 = md5(root_body) if root_status == 200 else None
            header_checks(reg, host, root_status, root_headers)
            tls_checks(reg, host)
            http_redirect_check(f, reg, host)
            for url in urls:
                status, headers, body = f.fetch(url)
                reg.add(host, "page %s" % url.replace(host, ""),
                        "PASS" if status == 200 else "REVIEW",
                        "status %d, %d bytes, md5 %s"
                        % (status, len(body), md5(body)))
            exposure_probes(f, reg, host, wall_md5)
            robots_check(f, reg, host)
        except StopHost as e:
            reg.add(host, "RATE LIMIT", "REVIEW",
                    "429 received at %s — battery stopped; a rate limit "
                    "is a result, never routed around" % e)

    out = reg.render("CARTER scan — %s" % stamp)
    if args.output:
        with open(args.output, "w") as fh:
            fh.write(out)
    print(out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
