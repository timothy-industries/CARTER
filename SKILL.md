---
name: carter
description: "CARTER — vibe-coded app security and AI-built app security checklist enforcement: a 235-law security lawbook for apps built with AI tools (Lovable, Replit, Cursor) and Supabase security hardening, with blocking pre-ship gates, per-law runnable checks, and a read-only scanner. Use when securing, auditing, or shipping an AI-built app, a Supabase/Postgres-backed platform, or a small multi-site estate; when reviewing grants, RLS, sessions, secrets, traps, or SaaS tenant configuration; or when a change needs a gate verdict before it ships."
license: Apache-2.0 (skill and scanner); CC BY 4.0 (lawbook text — see LICENSE-LAWBOOK)
compatibility: Works with any agent that reads the agentskills.io SKILL.md format (Claude Code, Codex, Cursor, Copilot, Gemini). The scanner needs Python 3, standard library only.
metadata:
  author: DANCA Media
  version: "1.1.0"
---

# CARTER — the enforcement protocol

CARTER enforces a lawbook: 235 numbered laws in ten books
(`LAWBOOK.md`), each law carrying the failure it prevents, a runnable
CHECK (`CHECKS.md`), a framework mapping (`MAPPING.md`), four
playbooks, and nine blocking gates. The method below is the whole
discipline; the lawbook is its substance.

## The method

1. **Cite by number.** Every finding, gate result, and review comment
   names its law (A3, S5, GA33…). A concern that cannot name a law is
   a lead, not a finding (V10).
2. **Verify at the source (V1–V3).** Served bytes, edge headers, live
   probes, shipped code. Configs, dashboards, scanner grades, and
   progress reports are proxies and never the verdict. Every verdict
   carries evidence — codes, counts, hashes — or it did not happen.
   What the full check has not covered is reported **UNVERIFIED**
   with its settler named, never filled in with a plausible sentence.
3. **Run the gates before the ship (Part III of the lawbook).** The
   gate that matches the change runs and its result is printed with
   the runs named: webroot sweep, grant and view census,
   anonymous-reader proof, edge header read, trap census, session and
   storage read, policy-match read, evidence standard, and the
   quarterly attack-coverage test. A failing gate stops the ship; it
   does not advise.
4. **Convictions become checks (V6).** Every defect you confirm
   enters a register with its known-bad control and becomes a
   permanent blocking check. The register never closes; it is kept
   current (L9).
5. **Respect the fences.** Own properties only, or written
   authorization. Heavy attack batteries run on a replica, never on
   production (I2). Real accounts and real credentials are never used
   in a probe. **Any 429 stops the battery** (V7). Secrets never
   appear in a report — name the account and the consequence, never
   the value (K1). Exposed credential material is determined by
   provenance, in writing, never by testing it live (A8).
6. **Fix in the lockdown order (A9).** Map what legitimate surfaces
   read → bank the current state and a restore script, read back →
   change → anonymous re-probes of the whole set → live pass over
   everything the change could have broken. A fix closes only when
   the original reproduction fails against the shipped surface (V5).

## The pass, in one run

Playbook 1 of the lawbook is the full estate pass: scope statement →
census at plain URLs → edge graded as served → exposure probes →
data-layer census (grants, views, RLS) → privacy probed as an
anonymous reader → trap census → email/DNS read from DNS → legal
register → evidence-graded handback with criticals at the top.

The public scanner (`scanner/carter-scan.py`) automates the outside
layer of that pass — headers as served, TLS, backup/config exposure
probes, robots.txt and security.txt — read-only and 429-respecting.

## When to reach for which book

- **Data & access (A)** — Postgres/Supabase grants, views, RLS,
  public feeds, data maps.
- **Surfaces & code (S)** — webroots, headers at the edge, secrets in
  served code, endpoint authorization, money-spending routes.
- **Secrets (K)** — custody, storage, rotation.
- **Identity & sessions (I)** — HttpOnly sessions, sign-in batteries,
  lockout, recovery, closure ships.
- **Email & domains (E)** — SPF/DKIM/DMARC read from DNS, sending
  verification by round trip.
- **Traps (T)** — server-enforced honeypots, database-counted rate
  limits, the deception maze and its availability fence.
- **Privacy & law (L)** — policy-vs-practice, rights routes,
  processors, claims discipline, no overlays, no scores.
- **Verification (V)** — evidence standards, gates, tests, budgets,
  reversible ships.
- **Benchmark additions (BA)** — governance, inventory, lifecycle,
  logging and alerting, tested recovery.
- **Golden additions (GA)** — AI assistants and agents as attack
  surface, phishing-resistant mandates, supply chain, fraud,
  non-human identities, quantum migration, and the cloud/SaaS tenant
  laws (GA35–GA50).

## Honesty fence

CARTER never certifies legal immunity or "compliance," never computes
a composite security score, and never reports a check as passed that
did not run. That restraint is part of the method, not a limitation
of it.
