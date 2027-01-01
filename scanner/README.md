# carter-scan — the read-only probe

One file, Python standard library only, no install step.

```bash
printf 'https://your-site.example/\n' > targets.txt
python3 carter-scan.py targets.txt -o register.md
```

Run it **only against sites you own or are authorized to test.** It is
deliberately small — the public subset of the scanner the lawbook's
gates use:

- **Edge headers, graded as served** — the policy your CDN actually
  delivers, not the one your origin config claims (law S3). A CSP of
  only `upgrade-insecure-requests` grades as the hollow policy it is.
- **TLS and redirect posture** — certificate facts, refusal of TLS
  1.0/1.1, and the HTTP → HTTPS redirect.
- **Webroot exposure probes** — the backup, config, and secrets classes
  (`.env`, `.git`, deploy backups, database dumps, archives,
  agent-tooling settings). A content-bearing 200 is a finding; a
  sign-in wall answering 200 for everything is detected and graded as
  a wall, not as an exposure.
- **robots.txt and security.txt** — whether robots maps your private
  paths for any reader (S11), and whether a real RFC 9116
  security.txt is published (S12).

Discipline built in, because the lawbook requires it: requests are
sequential and rate-polite; **any 429 stops that host's battery** (V7);
a failed fetch grades NOT MEASURED, never as a pass or a fail (V1–V3);
every verdict carries its evidence — status, bytes, hash.
