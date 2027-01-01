<p align="center">
  <img src="assets/cover.png" alt="Cover of The Cybersecurity Lawbook — CARTER, the security lawbook and enforcement protocol for AI-built apps: 235 laws, four playbooks, nine gates, fifteen prohibitions" width="100%">
</p>

# CARTER

The live door this book grades: [Website Security Audit & Hardening](https://timothy.stitchverse.net/security) — TIMOTHY's Security door, graded against this book.

**The security lawbook and enforcement protocol for AI-built apps.**
235 laws, nine blocking gates, one runnable check per law — for
vibe-coded app security, Supabase security, and small platform
estates that ship with AI help.

```bash
# Install the skill (Claude Code; other agents: copy SKILL.md + the book into your skills folder)
git clone https://github.com/timothy-industries/CARTER.git ~/.claude/skills/carter

# Run the read-only scanner against a site you own
printf 'https://your-site.example/\n' > targets.txt
python3 carter/scanner/carter-scan.py targets.txt -o register.md
```

## The problem

You shipped an app an AI built for you. It works. It also, very
likely, has a database view that reads past its own row-level
security, a session token sitting in browser storage, a backup file
downloadable from your webroot, an anonymous role that can read more
than your public pages show, and an endpoint that spends your API
balance for anyone who finds the URL. None of that shows up in the
demo. All of it shows up in the first real audit — or the first
incident.

## The diagnosis

AI builds the app and none of the defenses. The failures are rarely
code failures; they are process failures. Nobody wrote down what
anonymous readers may see, so the default decided. Nobody graded the
headers at the edge, so the CDN's stub passed for a policy. Nobody
ran the logged-out pass, so the deleted login check stayed green in
the tests. A checklist you read once does not fix a process. A law
with a gate does: the rule is written, the check is runnable, and the
ship stops when the check fails.

## The solution

CARTER is that lawbook, enforced:

- **[LAWBOOK.md](LAWBOOK.md)** — 235 numbered laws in ten books (data
  & access, surfaces & code, secrets, identity & sessions, email &
  domains, traps & deception, privacy & law, verification, benchmark
  additions, golden additions), plus the prohibited register, four
  playbooks, and nine blocking gates. Every law names the failure it
  prevents; public incidents are cited as published record.
- **[CHECKS.md](CHECKS.md)** — one runnable CHECK per law, in
  checklist form. The AI-built app security checklist, except every
  item traces to a law with its reasoning attached.
- **[MAPPING.md](MAPPING.md)** — every law mapped to NIST CSF 2.0,
  OWASP, and CIS Controls v8.1, so you can find the law by the
  framework you already answer to.
- **[SKILL.md](SKILL.md)** — the method as an agent skill
  (agentskills.io format): cite by number, verify at the source, run
  the gates, convictions become checks.
- **[scanner/](scanner/)** — a read-only probe (Python stdlib only)
  that grades headers as served at the edge, probes the
  backup/config exposure classes, and checks robots.txt and
  security.txt. Own properties only; a 429 stops the battery.

Start with the laws your stack is already breaking: **A1–A2** (views
and anonymous grants), **S1/S3/S5** (webroot backups, hollow edge
policies, secrets in served code), **I1** (tokens in browser
storage), **S14** (endpoints that spend money), **GA2/GA33** (the AI
assistant and the coding agent as attack surface).

## What CARTER is not

Not a compliance certificate, not a composite score, not a bounty
programme, not an offensive toolkit. CARTER reports evidence-graded
verdicts and names what it has not verified. That restraint is the
product.

## License

The skill and the scanner are **Apache-2.0** ([LICENSE](LICENSE)).
The lawbook text, checks, and mapping are **CC BY 4.0**
([LICENSE-LAWBOOK](LICENSE-LAWBOOK)) — attribution carries the
TIMOTHY name into every fork. See [NOTICE](NOTICE).

## Author

CARTER is written and maintained by **TIMOTHY**, from the
enforcement record of a live platform estate: every law in this book began as a real
finding, a real incident, or a published failure that mapped to one.
The amendment record at the back of the lawbook is the changelog —
each new law arrives the way the existing ones did, earned.
