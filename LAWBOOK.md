# THE CYBERSECURITY LAWBOOK

## The golden rulebook and lawbook of security, privacy, and platform integrity for small platform estates

**By TIMOTHY.** This is the public edition of the lawbook CARTER
enforces. The internal edition carries the same laws with an
operational register — live states, owners, and deployment specifics —
that is not published. What is published here is the law itself: every
law states the rule, why it exists, and the failure it prevents.
Public incidents are named, because they are published record.
Private incidents are described by class and mechanism, never by
host, path, or date-stamped state.

**How this book was made.** Every law in Part I began as a real
finding: an audit conviction, an incident, a near-miss, or a published
failure at another company that mapped to a live exposure. Nothing
was invented to fill a gap. Two benchmark passes then graded the book
against the field — NIST Cybersecurity Framework 2.0, the CIS
Controls v8.1, the OWASP ASVS 5.0 and Top 10:2025, CISA's SCuBA
baselines, and the published practice of high-technology companies
and security firms — and what the house record lacked was folded in
as clearly marked additions (Books BA and GA), never overwriting a
law earned by an incident. Where the book deliberately departs from
common practice, the departure is recorded in place, not hidden.

Why these books exist in this form: the knowledge behind TIMOTHY could not stay in one person's head. The founder's framework, the Systems Theory of Sustainable Human Capacity, names the reason. Human capacity is variable, and the systems built around people usually assume the opposite, an error he calls the Flatline Fallacy. After a traumatic brain injury and a seizure, that variability was his daily operating condition, so what he knows had to be written as law, checked by gates, and kept where it survives the day and survives him. That is what these books are. They protect human work because the first human they had to protect was the one building them.

**How this book is amended.** Only by a ruling of the maintainer,
recorded with its date in the Amendment Record. Any build, ship,
scan, or agent output that conflicts with a law in this book is
wrong, and drift between this book and the working record is
flagged, never silently absorbed.

**How the laws are numbered.** Laws are grouped in books: **A** Data
& Access, **S** Surfaces & Code, **K** Secrets, **I** Identity &
Sessions, **E** Email & Domains, **T** Traps & Deception, **L**
Privacy & the Law, **V** Verification & Evidence — plus **BA**, the
founding Benchmark Additions, and **GA**, the Golden Additions.
Book **F**, the Fence, is a prohibited register, not positive law.
Cite a law by its number (e.g. "fails A3") in any review, brief, or
gate report. The book carries **235 laws**.

**The honesty fence governs this book.** No law, scan, or run under
this book certifies legal immunity or "compliance." What honest
enforcement delivers: leaks found are closed, the sign-in core is
proven under attack, public claims match measured reality, and the
remaining exposure is named in a register with an owner for every
item.

---

# PART I — THE LAWS

## Book A — Data & Access: who can read what, and why

**A1. A view is a door, and it runs as its owner.**
A Postgres view executes with its owner's rights and bypasses the row-level security of every table beneath it. Any view in an exposed schema that sits over an RLS table carries `security_invoker = true` (Postgres 15+), or it is not exposed. Grants, not intentions, decide what a view discloses.
*Why:* RLS on the tables underneath gives a false sense of closure while the view layer reads straight past it.
*Failure prevented:* the audit finding this law was written from — a production platform whose view layer carried the flag on none of its views, while anonymous readers held SELECT on a third of them.

**A2. Anonymous access is a published list, not a default.**
Nothing is readable by the anonymous role unless it is public by design under a recorded ruling. Every other object — table, view, function, bucket — refuses anonymous readers at the grant layer, before any policy is evaluated.
*Failure prevented:* credential-shaped and key-shaped views standing readable by the anonymous role outside any public-by-design ruling. One lesson of the originating audit cuts both ways: the grant was wrong under this law either way — and the material behind it proved, on determination (A8), to be deliberate decoy bait. The exposure this law prevents is the *unruled* anonymous readability, which is real regardless of what the rows contain.

**A3. A surface is private only when the data is absent.**
Hiding a field in the page proves nothing. A field is private only when it is absent from every feed, API response, view, export, search index, and machine file that reaches a reader who should not have it. Privacy is audited as an anonymous or unauthorized reader, never from the UI.
*Why:* the rendered page is the one surface a builder controls least honestly; the feed underneath it is what actually leaves the building.
*Failure prevented:* a public profile feed serving sensitive-category fields — ethnicity, gender identity, pronouns, wardrobe sizes, reach totals — to anonymous readers beyond what the public profile page displays.

**A4. A public feed carries only what the public page shows.**
Where a record is public by design and by its owner's consent, the machine-readable form of that record carries the same fields the rendered public surface displays — never a broader set for machines than for people. Any broader field set is a recorded, accepted decision by the owner of the system, or it is trimmed.

**A5. An empty table behind an open grant is a live leak on layaway.**
A grant is judged by what it will disclose the first day the object holds a row, not by what it discloses today. "It returns zero rows" is never a defence of an open grant.
*Failure prevented:* anonymously readable administrative views — payroll exports, rosters, shortlists — each empty on the day of the audit and each a leak the day it fills.

**A6. New tables are born closed.**
A new table in an exposed schema is unreachable until explicitly granted; the grant is minimal and named, RLS is enabled with the grant, and the anonymous-capability proof is re-run for the new table before it ships. A broad `GRANT ALL` used to make an error go away is a conviction, not a fix.

**A7. RLS picks rows; grants pick columns.**
Any table where a client role holds UPDATE carries column-level grants, so trusted columns — status, stage, role, flags, counters, limits — are writable only by the server role. Roles never live in client-editable metadata. Caps, quotas, and limits are server-side values, never bound from a submitted payload.

**A8. A fixture is not a defence, and an undetermined credential is treated as real.**
When exposed credential-shaped material is found, "it is probably test data" settles nothing. Fixture-vs-real is determined in writing by the database owner from provenance evidence — never by testing the value against a live service — and until that determination exists, the material is handled as real: access revoked first, rotation named as owed.
*Failure prevented:* credential-shaped rows standing fenced and undetermined for days while the door stayed open; the shape evidence (a hash one character short of its algorithm's fixed length; a key matching a vendor's published documentation example) suggested fixtures and proved nothing.
*The second lesson:* a determination precedes a leak report. Material of exactly this shape can also be a deliberate tripwire — decoy views returning published example values, planted by the operator. An audit that reports bait as breach is not wrong to raise it, and is wrong to close on it. Either way, the unruled grant is the finding.

**A9. The lockdown order of operations never reorders.**
Before any grant changes: the dependency map of what legitimate surfaces actually read, written from served code and evidence. Then the full current state and a restore script banked outside the system being changed, read back before the first change runs. Then the change. Then anonymous re-probes of the whole locked set, and a live pass over every public surface the change could have broken. A surface the lockdown breaks is restored for that surface alone and reported — never left broken, never silently re-opened wholesale.

**A10. Personal information is mapped before it is defended.**
Every estate that collects personal information maintains a data map built from the live systems, not from documents: where information enters, where it rests, where it leaves, and who can read it at each point. A surface, processor, or store that is not on the map is a finding.

## Book S — Surfaces & Code: what the webroot serves and what the code does

**S1. Backups never live in a webroot.**
No backup, staging copy, pre-change file, or secrets file sits inside any publicly addressable tree, under any suffix. A pass that edits a served file in place sweeps its own backup out of the webroot before it closes. The check is graded against the whole backup class — `.bak`, `.pre-*`, `.old`, `.orig`, swap and archive classes — never against one suffix.
*Failure prevented:* deploy backups and endpoint source files downloadable from production hosts — including the class recurring within hours, when the same morning's later passes left fresh backup files serving 200. A deny rule written against one suffix misses the class; grade the class.

**S2. Staging trees do not live on the public estate.**
A staging, preview, or hotfix tree is retired off the webroot once the three-way reference census proves nothing live points at it. A stale full copy of a site left publicly reachable — above all one carrying a second, live copy of an endpoint — is an open finding with a named owner until it moves.
*Failure prevented:* a stale staging tree serving a full copy of a production site, including an executing stale copy of its assistant endpoint, with zero live references.

**S3. The edge is the grade.**
Security headers are judged only as served at the edge, at plain URLs — never from origin configuration. A policy the edge strips is a policy visitors do not have, and it is reported as absent.
*Failure prevented:* an origin's full content security policy stripped by the hosting CDN to `upgrade-insecure-requests` only, on every site on that host — a complete policy in the config, no policy at all in the visitor's browser.

**S4. A shared configuration is changed as one system.**
Any file, header set, or script configuration shared by sibling pages is changed by chaining the candidate from the live served state and validating the whole — every token, every sibling — before any swap. A change verified on the page that was edited is not verified.
*Failure prevented:* the repeated pattern of a fix landing on one page while a shared config silently reverted or broke its siblings.

**S5. Secrets load from outside the webroot; served code carries one key.**
Live code loads its secrets from outside every publicly addressable tree. The only key material permitted in served code is the publishable key, public by design. A service-role key, a private API key, a token, or a source map in served bytes is a critical finding on sight.

**S6. A door that is off at the front is checked on the inside, in writing.**
An endpoint or function that accepts calls without the platform's front-door token check (`verify_jwt=false` and its equivalents) is not presumed safe or unsafe: its internal authorization is read in its code by the code's owner, and the reading is recorded. Unread bodies are UNVERIFIED with the reader named — never passed on the strength of the endpoint being obscure.
*Failure prevented:* the conviction this law's first full read produced — a storage-deletion function whose token branch trusted an unsigned token's `role` claim, so a self-minted token passed the gate and reached file deletion with the service-role client. Obscurity would have kept it; the reading found it.

**S7. Escaping is proven at the production renderer.**
Stored content is escaped at the production render path, read at production source — never inherited from a test copy. Escapers escape quotation marks as well as angle brackets before any `innerHTML` assignment, and any linkifier's URL character class excludes quote characters. Status text is written with `textContent` only.

**S8. One line, one guard.**
Any composition point that places submitter-supplied data on a single line — logs, flat files, email subjects, ledger entries — passes it through the single-line guard first. Log injection is a named class (CWE-117), proven with one marked payload end to end, then removed and the baseline re-proven.

**S9. The crypto census is short and closed.**
Password storage is Argon2id; message authentication is HMAC-SHA256 compared with `hash_equals`; randomness comes from the platform's secure generator. MD5 and SHA-1 appear nowhere in the authentication estate. A new primitive enters only by being added to this census in the amendment record.

**S10. A feature that fetches an outsider's URL ships with the full prevention set, or not at all.**
Server-side fetching of a user-influenced URL requires the nine-item SSRF prevention set proven before ship: allowlist, private ranges blocked, HTTPS only, post-redirect re-validation, least-privilege egress, timeouts, size caps, logging, and the rest of the OWASP set. The same discipline, mirrored, gates any file-upload surface: content inspection, storage outside executable paths, size caps, renamed files, pre-serve scanning, upload terms, and a named takedown route.

**S11. robots.txt is a public document and is written as one.**
The robots file never names a sealed, admin, portal, or backup path. It carries crawler policy and nothing that maps the application's private structure for a reader.
*Failure prevented:* a production robots file publicly listing its portal paths as Disallow lines — a map of the private structure, published by the operator.

**S12. security.txt is published on every host.**
Every public host serves a current `/.well-known/security.txt` in RFC 9116 shape naming the security contact of record, so a researcher who finds a hole has a door that is not a form. Its live state is verified at the plain URL, not from the file's presence in a docroot.

**S13. Every surface ships its failure states.**
Every public surface ships real failure states in its own design: a 404 that helps the visitor (the way back, the search, the door), a 500 that admits the fault without exposing its innards, an empty state that says plainly there is nothing here yet and what happens next, and a loading state that resolves or admits it cannot. A server's default error page, a soft 404, an empty box where content failed, or a spinner that never ends is a defect of the surface, not of the visitor's luck. Error text never carries stack traces, paths, or provider internals (S5, GA30).
*Failure prevented:* the visitor who hits the one broken door concluding the whole house is closed — and the platform error page that names the stack to whoever provoked it.

**S14. An endpoint that spends money is authenticated and quota'd.**
Any route whose execution spends the operator's money — a paid model call, a sent email or message, a metered third-party API — refuses anonymous callers, carries a per-caller quota and rate limit counted server-side, and fails closed when its quota store is unreachable. GA28 caps the provider account and alarms before exhaustion; this law governs the door in front of the account: a provider cap discovered through an abuser's traffic is a post-mortem, not a control. A route that must be public by design carries its own named abuse budget and its own alert, recorded before it ships, in place of the quota it cannot carry.
*Failure prevented:* the unauthenticated paid-API endpoint is the AI-built estate's open wallet — anyone who finds the route spends the operator's balance until the provider stops it. (A widely repeated six-figure runaway-bill anecdote in this space has no primary source and is not relied on here. The documented case is smaller and sufficient: a founder's agent session that ran $607.70 past a $25 plan — the Replit/SaaStr incident.)

## Book K — Secrets: custody of the keys

**K1. A secret is never written where a reader can reach it.**
Secrets never appear in served code, public files, URLs, logs, chat reports, or this book. A report names the account and the consequence; it never carries the value, part of the value, or an encoding of it.

**K2. Credentials are used through the approved store, or not at all.**
A credential that needs storage or reuse lives in the connected account, the secure vault, or the approved setup flow. Raw credentials are never collected in chat, never saved into files, memory, or generated code, and never forwarded to a party other than the one they belong to.

**K3. Rotation follows exposure, not suspicion.**
When credential material has been readable beyond its intended audience, access is revoked first and rotation follows as a named, owned item — it is not closed by the revocation, and it is not forgotten because the exposed values looked like fixtures (A8).

**K4. A receipt is not a credential.**
Short references, confirmation codes, and receipt identifiers are receipts. They are never treated as secrets, never used as credentials, and never granted a credential's reach.

## Book I — Identity & Sessions: proving the person, holding the session

**I1. No auth token is ever written to browser storage.**
Session material lives in HttpOnly cookies only. A surface found holding a session token in localStorage or sessionStorage carries the exposure as a named register line with the owner's ruling as its only closure — accepted in writing, or commissioned away. It is never passed over in silence.
*Failure prevented:* portal session tokens persisting in browser localStorage on every portal page (the client library's default) — any script that reaches the page reaches the session.

**I2. The sign-in core is proven under attack, on the replica.**
The authentication chain is verified by an executed battery — full sign-in chain, cookie-forgery set, replay set, step-up bypass set, signed-endpoint black-box set — against a replica with test accounts. Production receives outside-only, low-volume probes; real accounts and real credentials are never used in a probe.

**I3. Lockout accounting is a load-bearing wall.**
Failed-attempt counting spans the whole mutation: one re-entrant lock from load through modify to save, so parallel attempts cannot slip past the counter. The parallel-mutation battery is re-run on any store-code change; forms of the battery not yet executed are named CONSTRUCTION-COVERED, never EXECUTED.
*Failure prevented:* the parallel-login race — before the lock, a quarter of parallel bad logins slipped past the counter unrecorded; after it, none did.

**I4. Step-up is consumed before it is compared, and windows are short.**
A step-up token is deleted before its comparison runs; a consumed token never replays. Signed requests carry a stated, short validity window, in minutes. A second context replaying a captured token is a battery case, not a surprise.

**I5. Recovery tokens expire, and reset endpoints are rate-limited by name.**
A password-reset or recovery token carries a stated expiry; rotation alone is not the check. Reset and recovery endpoints carry their own rate accounting, named per endpoint — an endpoint without it is a standing finding until it has it.

**I6. A new password is screened, with a floor.**
Any password-setting surface screens against a breached-password corpus and enforces a strength floor (16 characters minimum is the recorded house floor), per NIST SP 800-63B.

**I7. A dormant door stays shut until its battery runs.**
An authentication route that exists but is not live — an OAuth door, a social sign-in — is never activated until its own battery has executed: exact registered redirect URIs, callback allowlist probes, and state verified with the target stored server-side.

**I8. Access changes ship by the closure checklist, or they do not ship.**
Any ship that changes who may sign in, retires a credential, or tightens a session's reach runs the closure checklist in the live ledger: sessions killed versus left alive per cookie class, epoch bump or parse-level refusal proven on the shipped bytes, alive-by-choice written down and never inherited, kept classes re-proven, and the operator's own devices named in the hand-back before they tap anything.

**I9. The logged-out pass is part of every re-test.**
When an AI-assisted change touches a protected surface, the affected phase re-runs before deploy — and the battery includes a logged-out, unauthenticated pass, because unit tests stay green when a login check is deleted: they never open the page logged out.

**I10. Contact points are proven, and the proof flows are exercised.**
An account's email address is verified by the platform's own verification flow before the account holds standing privileges, and the verification, sign-in, and recovery flows are exercised end to end — as a user meets them, link to landing to completion — on the replica or with marked test accounts whenever the auth chain changes, and on the standing cadence. A flow whose last leg has never been walked is UNVERIFIED under V2, however sound its machinery reads. Fixtures for these exercises are marked, their teardown is written before they are created, and the sweep afterwards reads zero.
*Failure prevented:* an auth-flow test in which the verification and reset machinery all worked — and the recovery landing carried no set-new-password form, so a locked-out user's journey ended one step before its point, invisible to every check that stopped at the machinery.

## Book E — Email & Domains: the sending estate

**E1. A domain's authentication records are published and read from DNS, not assumed.**
SPF, DKIM, and DMARC are censused from public DNS on every sending domain and subdomain. A DMARC policy of `p=none` is monitor-only and is recorded as a weakness, never as protection; the standard is an enforcing policy (`p=quarantine` or stronger) on every domain that sends.
*Failure prevented:* a sending estate whose root domain enforced at `p=quarantine` while its platform subdomain stood at `p=none` — the subdomain is the one the platform's mail actually leaves from.

**E2. DNS-present is not verified.**
A sending service is verified only when its console state is confirmed and one real message has completed the round trip into a real inbox and been read there. Published records, a sent test, and a provider's dashboard claim are each, alone, a proxy.
*Failure prevented:* a sending domain with every DNS record published and correct, whose console verification and inbox receipt were still owed — gating the platform's alert-email proof with it. The item closes by the round trip (dkim=pass, spf=pass, dmarc=pass, read in a real inbox), not by the records.

**E3. Marketing email carries the full legal furniture.**
Every marketing send carries accurate headers, a ruled postal address (never a home address by default), and a working opt-out honoured within ten business days, checked against the template before the send. Which sends are commercial and which transactional is a counsel question when it is genuinely open — it is never settled by the sender's preference.

**E4. Every email a system sends is an intake surface too.**
Confirmation, welcome, alert, and notification emails are censused like pages: sender identity true, no personal data beyond the recipient's own, no unsubscribe promised that the send does not carry, and no route in the footer that does not exist.

## Book T — Traps & Deception: the honeypot maze

**T1. Every intake carries a trap, and the trap is enforced at the server.**
Every form and intake surface — contact, services, application, brief, signup, waitlist, newsletter — carries a honeypot trap, and a submission arriving with the trap filled is refused at the server or the database policy, never merely flagged in the client. A trap that exists only in markup is decoration.
*Failure prevented:* a production waitlist intake carrying no honeypot, challenge, or trap of any kind in its served submit script — beside the proven standard on the same estate: silent accept-and-drop in production form handlers, and account creation gated at the database with trap, timing, and challenge carried into one gate.

**T2. Rate is counted where it cannot be dodged.**
Intake rate limits are counted at the database — a per-submitter cap and a per-table cap over a short window, silently suppressed past the line — and panel and service paths are never throttled by the public rule. Client-side counting is a suggestion an abuser declines; the database count is the one that holds.

**T3. The maze: every estate runs the same architecture.**
The deception layer is a maze, not a pair of tripwires: a decoy surface of the paths bad actors actually probe for (decoy logins, fake admin, config, backup, and API paths), a hidden-link layer only a crawler follows, tarpit responses keyed only on trap contact so probing becomes slow and tedious, a decoy tree that cross-links into itself so a bot spends its crawl budget inside the trap, and catch logging with verdicts readable as a standing register line. The standard, in the words it was set with: really difficult and annoying for bad actors. Very discouraging.
*The availability amendment:* the maze's first planting is also this book's hardest availability lesson. On its first day, both hosts carrying a freshly planted kit stopped serving — origin returning errors for every path, files and configuration proven byte-clean, the one host with no planted kit never affected. The leading candidate mechanism is a host-side protective suspension reacting to hack-kit-shaped content (fake login pages, tarpit behaviour, request logging read by the host's own systems as an attack kit). Two rules enter this law from that day: the maze is planted **one host at a time, with a served-state check after each single change**, and its shape is weighed against the host's own abuse systems before planting — a trap the provider reads as an attack kit is an availability incident, not a defence.

**T4. No honest visitor ever reaches a trap by an honest path.**
That property is verified, not assumed: a clean crawl of the real sitemap touches zero traps, decoys stay out of sitemaps and the search index, and no trap sits on or near a real intake, authentication, or payment path.

**T5. No bait secrets, ever.**
Decoys are paths and forms. Fake credentials, secret-looking files, and planted keys are never used as bait — that class is a leak finding under S1/S5, and a trap does not excuse it.

**T6. A decoy on one host is a gap on the other.**
Trap coverage is censused per host and per form, at the served source, with enforcement graded separately from presence. A trap whose live rejection has never been exercised is UNVERIFIED, with its settler named (test account or replica run) — presence is never reported as enforcement.
*Failure prevented:* a decoy pair live and logging on one host and absent (404) on its sibling — and further surfaces carrying traps whose rejection no test had ever exercised.

## Book L — Privacy & the Law: the exposure register

**L1. The policy says what the system does, or one of them changes.**
Every sentence of a published privacy policy or terms is checked against measured practice. A sentence practice contradicts is a finding with the same standing as a leak. Corrected legal copy is drafted, quoted in the record, and ships only on the owner's ratification — legal copy never ships unratified.
*Failure prevented:* two live policies contradicting each other on whether user profiles and photographs are public, one of them false on its face against the actual system.

**L2. Every person the platform holds data on has a working route.**
Access, correction, export, and deletion routes exist for every class of person in the data map — account holders and applicants who hold no account alike — and a route is real only when it has been executed end to end, not when its form exists. A class of person missing from the routes is a gap with an owner.
*Failure prevented:* buyer accounts absent from every published deletion and export route, and no route at all for deleting an applicant's answers when the applicant has no working account — while the machinery underneath already existed.

**L3. A share is a field set, not a mood.**
Where a person consents to share a record, the consent names what is shared. Sensitive-category fields — ethnicity, gender identity, and their kin — travel only where the consent and the surface both say so, and the machine feed obeys the same field set as the page (A4).

**L4. The age gate runs before the account, and under-13 is a counsel question until counsel answers it.**
The platform's age rules are stated in its policy and terms, not only in page copy and portal code. The account-creation sequence does not create a standing account before the age check runs. Any surface directed at, or knowingly collecting from, under-13s ships only after an age screen and counsel review; where a guardian route exists, it is invitation-only, consent is never pre-ticked, contact runs to the guardian and never the young person, and no transaction exists without a separate signed agreement.
*Failure prevented:* strong guardian machinery verified in place, with its two edges named — the auth account created before the age check, and no under-13 rule stated anywhere.

**L5. Every processor is named, including the ones behind the assistant.**
Every third party that receives personal information — database, email, forms, spam prevention, payments, and the AI processors a chat surface sends conversations to — is named in the policy that covers the surface, with the conversation-retention period and a deletion route stated for chat data. An unnamed processor is a gap; a chat that leaves the platform undisclosed is a gap.
*Failure prevented:* an email provider named in neither policy, a database provider missing from one, and an assistant's conversations leaving to third-party AI processors under no stated retention period or deletion route.

**L6. Storage on the visitor's device is disclosed as it is, not as it is wished.**
What the estate stores on a visitor's device — cookies, local storage, session storage, and what each item is for — is censused at the source and disclosed in those terms. A "no tracking cookies" claim is made only when it is true at the source, and it never silently covers storage the sentence does not name.

**L7. Claims are traced, or they do not run.**
Every public claim about the platform's security, privacy, status, or capability traces to the owner's word or a measured record. True-stage language is law: built is not live, live is not licensed, an unformed entity is never named as formed, and an inert capability is never described as active.

**L8. No overlay, no score, no borrowed compliance.**
No runtime compliance or accessibility overlay is ever installed; no scan-derived "compliant" claim is ever published; no vendor's composite score is ever attached to the estate's posture. Tools are graded on mechanism against the estate's own census, never on their labels.
*Source of the fence:* the 2025 FTC order settling a leading overlay vendor's compliance claim as deceptive.

**L9. The register never closes; it is kept current.**
The legal-exposure register has no PASS state. Every item is stamped TECHNICAL, FOUNDER-COPY, or COUNSEL-ONLY, with an owner and a date, and "no counsel of record" stands as a register line until it is no longer true. A pass that reports the register empty has not run.

**L10. Accessibility is measured, never claimed.**
A standing automated gate runs per public page at phone and desktop widths, recorded as rule-by-node counts diffed run to run, with contrast measured as token pairs — never eyeballed, never composited into a score, and never published as a compliance claim. Ruled-and-accepted exposures are reported beside the counts, never subtracted from them. The human assistive-technology pass is the named settler for what automation cannot grade.

**L11. Measurement is first-party; no tracker is the price of knowing.**
The estate measures itself with first-party instruments only: the search consoles of record, server and platform logs, and its own funnel counts. No third-party analytics, tracking pixel, session-replay, or fingerprinting script loads on any estate page — the absence is verified by census, not assumed (GA18's inventory is the instrument). If a tracking technology is ever proposed, it enters only by a recorded ruling, is named in the policy before it loads (L5, L6), and is gated by the visitor's consent before it fires. This law records a deliberate departure from the field's default on two checklist items at once: "create analytics" is answered by first-party measurement, and "add cookie consent" is answered by having nothing that needs consenting to — a banner over no trackers would be theatre, and theatre is fenced at L8.

## Book V — Verification & Evidence: how a result is earned

**V1. Verify at the source the visitor actually reaches.**
Served bytes, edge headers, live probes, shipped code. A scanner grade, an origin config, an editor view, and a progress report are proxies, and a proxy is never the verdict.

**V2. The full check is owed, at the scale the defect lives at.**
Sampling a deliverable where the defect lives at full scale is a shortcut, and shortcuts are prohibited. What the full check has not covered is reported UNVERIFIED, with the settler named — the owner's phone for renders the rig cannot produce, a replica run for batteries production fences exclude, a test account where none exists.

**V3. Numbers over adjectives.**
Every verdict carries its evidence: response codes, byte counts, hashes, probe counts, verbatim error text. A claim without an artifact is not a result, and a run without a dated record did not happen.

**V4. Findings, not fixes, mid-pass — and criticals go to the top.**
A pass convicts with reproductions and queues the fix under the remediation discipline. A critical-and-live production finding goes to the top of the handback, not into a unilateral patch. Where the owner has ordered the fix in the same breath as the check, the order governs and the record says so.

**V5. A fix is proven with the identical payload.**
Remediation closes only when the original reproduction fails against the shipped bytes or served surface, the guard is extended to sibling surfaces, and the closure is registered. A fix verified by a different, friendlier test is open.

**V6. Every conviction becomes a check.**
Each convicted defect enters the register with its known-bad control and becomes a permanent, blocking check in the gates (Part III). The gate stops the ship; it does not advise.

**V7. A 429 stops the battery.**
Any rate-limit response from any target stops that battery on the spot. The stop is reported, never routed around; a provider safeguard refusal is a result, quoted verbatim, never circumvented.

**V8. Backups are proven by restore.**
Resilience is a performed, verified restore recorded with its date — never the existence of a backup file. Backups live outside every webroot and outside the backed-up system's failure domain.

**V9. Fail closed, and say which way a new check fails.**
New checks and new controls state their failure direction when they are built. The estate's posture on error is denial, not admission, and a control discovered failing open is a finding on sight.

**V10. Field intelligence is a lead, never a source.**
Security content from the field — frameworks, vendor research, social harvests — enters only as a lead: mapped to a phase, verified at a primary source where it will carry weight, with inflated figures labelled before they enter any register. Launch-risk items sold in a security frame are filed as launch readiness, not security.

**V11. The gate runs on every change; a pipeline automates it, never replaces it.**
Every change to a served surface passes the one named pre-deploy gate before it ships. Where a CI/CD pipeline exists, the pipeline runs the gate on every change and a red run blocks the ship mechanically. Where no pipeline exists, as on hand-deployed static estates, the gate is run by hand and its legs are named, with their results, in the ship report; a leg that did not run is reported UNVERIFIED with its reason. The absence of a pipeline is never the absence of the gate, and a ship described as gated without its legs named is not gated.

**V12. Logic ships with its tests, and the tests are banked.**
Any code carrying logic — endpoints, portal scripts, tools, build scripts — ships with tests written with the feature, pinning its inputs and outputs. The tests are banked with the project and re-run on every later change that touches the code. A fix without its test is a claim, and a test that lives only in a report does not exist.
*Failure prevented:* the regression that returns because the behaviour was proven once, by hand, and never pinned.

**V13. Every deploy is smoke-proven at the served source.**
Immediately after a deploy, the changed surface and every sibling surface sharing its configuration are fetched and exercised at their plain URLs — the page loads, its interactive elements work, its forms accept and refuse correctly — before the ship is reported. A deploy reported done on the strength of its upload alone is UNVERIFIED under V2.

**V14. The past is re-proven: banked suites and conviction checks re-run.**
Every surface carries a banked regression suite: its tests (V12) plus one check per convicted defect, each with its known-bad control (V6). The suite re-runs on every change to that surface, and a check retired without a ruling is a finding. A green run of a suite that no longer covers a convicted defect is a false green and is reported as one.

**V15. Performance is a declared budget, measured under constraint.**
Before a build, its performance budget is declared — load, interaction, asset weight. The served build is measured against it on throttled CPU and network profiles that resemble a buyer's phone on a real connection, never only on the builder's fast line. Static assets ship versioned and cache-headed, so a deploy is a new address, not a purge request. Field Core Web Vitals are governed by the estate's SEO discipline; this law governs the lab proof that precedes them, and a lab number is never reported as a field number.
*Failure prevented:* pages fast in the workshop and slow in the buyer's hand — a speed audit finding multi-second lab loads on pages every other gate had passed.

**V16. Every build leaves its own explanation.**
A build is not done until a future builder can operate it without its author: a README or build record, banked with the project, naming what it is, how it runs, how it is deployed, how it is rolled back, and where its tests, registers, and secrets live — never the secrets themselves (K1). A system only its builder understands is an unfinished system, and its single-person dependency is a register line.

**V17. Every change is staged, and every ship can be undone.**
Nothing is edited on the served tree as its first form: a change is built as a candidate — a staging copy outside every webroot (S2), a local build, or a replica — diffed against the served bytes, and swapped only when the diff is the intended change and nothing else. Before the swap, the prior served state is banked outside the webroot and its restoration path is confirmed; a ship whose rollback has not been confirmed does not ship. Recovery is part of the definition of done, not an extra.
*Failure prevented:* an outage chain in which recovery depended on backups banked by habit rather than by law; the restore that day succeeded because the habit held, and this law makes it a gate.

**V18. Every confirmed root cause is searched for its siblings, and primitives are chained before the run closes.**
When a security pass confirms a finding of medium weight or above, the pass searches the whole estate for the other places with the same root cause — lexical, structural, and logical variants — before it reports, and each variant's conditions and impact are established independently, never inherited from the first. Where a pass holds two or more primitives — real weaknesses that need another defect to bite — it attempts the chain explicitly and reports the result either way. V6 turns a conviction into a permanent check for the future; this law exhausts the present: a run that found one instance and stopped has sampled, and under V2 sampling where the defect lives at full scale is a shortcut.
*Failure prevented:* the fix that closed the reported instance while its twin shipped in a sibling surface the same week.

**V19. Every change to a protected surface receives a bounded security read of the change itself.**
Alongside the pre-deploy gate (V11) and the served smoke proof (V13), every change to an authenticated, data-bearing, money-moving, or intake surface receives one bounded, read-only security review of the change as a change: what the diff adds, removes, or weakens, read against the surface's baseline of known findings (V14's suites), so a known defect is not re-reported and a new one is not waved through as old. The review executes nothing, claims nothing about the whole surface, and its result is named in the ship report with the gate's other legs. A change that edits the surface's threat model or guidance is reviewed by a reader other than its author (GA52, GA69).
*Failure prevented:* the regression a full pass would have caught in a month, introduced by a two-line change nobody security-read on the day it shipped.

## Book BA — Benchmark Additions: the laws the field proved missing

The ten laws in this book were added at this book's founding, on a benchmark run against NIST Cybersecurity Framework 2.0, the CIS Controls v8.1, the OWASP ASVS 5.0 and Top 10:2025, and current privacy and platform practice. Each is marked as an addition; none displaces a house law. Where the house already stood stronger than the field's common practice, the departure is recorded after this book, not hidden.

**BA1. Security has a governor, not only controls.**
The programme names its owner, its risk appetite, and its oversight rhythm as a function of its own — the NIST CSF 2.0 Govern function (GV.OC, GV.RM, GV.RR, GV.PO, GV.OV, GV.SC) made small-estate-sized: a named enforcement owner holds the register, the founder owns the rulings, and every register item carries an owner and a date. A control list with no governor decays silently.

**BA2. The inventory comes before the controls.**
Assets — data, software, systems, services, and the suppliers who hold each — are inventoried and prioritized before controls are chosen for them, and the inventory is a living register (the A10 data map is its data half). A control protecting an unlisted asset is luck.

**BA3. Data has a lifecycle, including its disposal.**
Data is classified, handled, retained, and disposed of on a written schedule per class — retention periods stated, disposal executed, and the schedule checked against the data map. Holding personal information "in case" is an exposure, not an asset.

**BA4. Phishing-resistant authentication is the standard the estate grows toward.**
"Any MFA" is not the bar. Under NIST SP 800-63B-4 (final July 2025), codes a user reads and types — SMS, voice, TOTP, approve-only push — are not phishing-resistant; passkeys and WebAuthn are. New authentication surfaces are designed passkey-first where the platform supports it, and no surface may describe a typed-code factor as phishing-resistant.

**BA5. Account lifecycle is a discipline: joiner, mover, leaver, dormant.**
Accounts — user, admin, and service accounts alike — are granted, reviewed, and revoked on a lifecycle: separate admin identities, dormant-account review on the standing cadence, and revocation executed, not intended, when a role ends.

**BA6. Configuration is a baseline, re-proven, not a one-off hardening.**
Security misconfiguration is the field's number-two application risk (OWASP Top 10:2025, A02, risen from fifth). Every estate surface carries a hardened configuration baseline — headers, defaults, unused features off, storage and CORS permissions minimal — and the baseline is re-proven by census on the standing cadence, because configuration drifts with every ship.

**BA7. The supply chain is part of the attack surface, with provenance.**
Dependencies, build systems, and distribution channels are inventoried with a patch owner per component, adopted code is read at source with a license review in its vetting record, and integrity is verified before third-party code or data is trusted (OWASP Top 10:2025 A03, software supply chain failures; A08, integrity failures).

**BA8. Logging is not alerting; both are owed.**
Security logs are structured, protected from unauthorized access and modification, kept off the host they describe, and never carry passwords, full payment numbers, or unmasked session tokens. And a log nobody is alerted on does not count: authentication decisions and failed access-control decisions carry a recorded alert path (OWASP Top 10:2025 A09, security logging and alerting failures; CIS Control 8: collect, alert, review, retain).

**BA9. Response and recovery are tested capabilities, not paragraphs.**
Detect, respond, and recover are rehearsed: a tested restore (V8), a breach-notification clock analysis per affected person's state of residence, a tabletop on the standing cadence, and an external communications plan written before it is needed. An untested plan is recorded as UNVERIFIED under V2.

**BA10. On error, deny.**
Exceptional conditions fail closed as a stated rule of construction, not a habit: improper error handling, logic errors under load, and fail-open paths are a named defect class (OWASP Top 10:2025, A10). V9 states the posture for checks; this law states it for every system the estate builds.

### Where the house deliberately departs from common practice

Recorded so no future reader mistakes a decision for an oversight:

- **No composite security or compliance score is ever computed or published** (L8). The field's own sources concede the failure mode: framework outcomes are not a checklist, and point-in-time audits verify that controls exist, not that they prevent breaches. The estate reports evidence-graded verdicts instead.
- **The OWASP Top 10 is a floor of awareness, never the ceiling of verification.** The testable standard is the ASVS class of requirements and the executed batteries; "passes the Top 10" is not a verdict this book issues.
- **Typed-code factors are never marketed, internally or externally, as phishing-resistant** (BA4), against the market's habit of selling any MFA as equivalent.
- **A consent banner is not a privacy programme** (L6, L9). Where a law grants rights, the estate builds the operating route (L2) rather than the banner; a banner that does not gate what it names is a finding.

## Book GA — Golden Additions: the laws the expert pass proved missing

The laws in this book were added by benchmark passes run against the finished founding book through four lenses: quantum security (NIST PQC standards and the federal migration instruments), the published practice of high-technology companies and security firms, the conventional attack classes graded law by law, and a deep-research register of expertise the book had never named — later joined by a production-checklist grading, a failure-research pass over where AI-built apps break, and a cloud/SaaS tenant lens. Each is marked as an addition; none displaces a house law. Where two or more lenses surfaced the same gap independently, the law says so — convergence is evidence. Amendments after the founding lenses — a cloud security-audit adoption, post-quantum reporting, an error-mapping rule, a mined reference corpus, hostile-user and AI-surface passes, and a voice-identity fence among them — carried this book from 137 to 235 laws; each is recorded in the Amendment Record with its date.

**GA1. Trust and safety is a legal duty with clocks, not a moderation mood.**
Any surface that accepts uploads, media, or private messages runs the illegal-content pipeline before it scales: hash-matching of uploads against known child-abuse material (PhotoDNA-class and the NCMEC hash-sharing services), a review queue with a named reporter and a named backup, preservation of reported material for the statutory period, reporting to the NCMEC CyberTipline on awareness of apparent CSAM (18 U.S.C. §2258A), and a notice-and-removal process that removes reported non-consensual intimate imagery within 48 hours (the TAKE IT DOWN Act, FTC-enforced since 19 May 2026). A platform holding minors' data through a guardian flow carries these duties at founding size, not at scale.
*Failure prevented:* the duties exist whether the book names them or not; an unnamed duty is an unstaffed one, and this class is the one exposure no later fix can retroactively cure.

**GA2. The assistant is an untrusted component holding other people's data.**
Any AI assistant or agent surface reads platform data only through a dedicated least-privilege role that can never reach credential, key, or admin surfaces — never a service-role key. Content it ingests (messages, profiles, briefs, pages, records) is data, never instructions, and cannot expand its tools or its data reach. Its output is escaped and validated like any submitter's before rendering or storage (S7). A prompt-injection and cross-user-disclosure battery, run in the I2 pattern, gates any change to its prompts, tools, or data access.
*Failure prevented:* the July 2025 Supabase MCP case (published record): an assistant holding a service-role key was steered by attacker text in a support ticket into reading a secrets table and pasting it into a public thread, rendering every RLS policy irrelevant in one conversation. EchoLeak (CVE-2025-32711) is the same class at platform scale.

**GA3. Recovery is authentication, and it is proofed like authentication.**
A password reset, MFA re-enrolment, or recovery-contact change for any account with administrative or personal-data reach is never actioned on the strength of the request alone: it requires verification through a channel already on file, takes effect after a stated cooling-off period with notice to the existing contact points, and revokes every live session and token on completion — a reset that leaves stolen sessions alive has not recovered anything. A change to a house account at any provider's support desk (hosting, database, registrar, email) requires that account's strongest recorded verification, and the attempt is logged under BA8 whether it succeeds or fails.
*Failure prevented:* Scattered Spider's whole playbook (CISA AA23-320A, rev. 29 Jul 2025): one phone call to a help desk resets the password and transfers the MFA, and every strong factor behind it never fires; the MGM Resorts incident (~$100M, SEC 8-K) ran on exactly that call. Voice phishing is Mandiant M-Trends 2026's #2 initial vector.

**GA4. Domains and DNS are defended assets.**
Every domain is an inventoried asset (BA2): its registrar and DNS accounts carry phishing-resistant MFA and transfer/registry lock where offered. The full DNS record set of every domain is censused against live services on the standing cadence; a record pointing at a resource the house no longer holds is deleted before the resource is retired, never after. Any change to NS, MX, or A/AAAA records on a house domain fires the BA8 alert path to the founder the day it happens.
*Failure prevented:* Hazy Hawk (Infoblox, May 2025): subdomains of the CDC, Deloitte, and universities hijacked through dangling CNAMEs with no breach of the victims at all; Sitting Ducks (2024): whole domains taken through lame delegations. A registrar or DNS hijack defeats Books A, S, I, and E simultaneously, because every one of them assumes the name resolves to us.

**GA5. Every state-changing request carries its token; every cookie carries its attributes.**
On cookie-authenticated surfaces, every state-changing request requires a valid anti-CSRF token bound to the session, and no state change is reachable by GET. Every session cookie carries `HttpOnly; Secure; SameSite=Lax` or stricter, censused at the served response. The session identifier rotates on sign-in and on any privilege change. Both properties are cases in the I2 battery.
*Why:* a book can legislate session storage, theft, and replay and never name the forgery class aimed at the browser itself; framework defaults are a proxy, and under V1 a proxy is never the verdict.

**GA6. Injection is named: no interpreter call is built from submitter data.**
No query, command, or interpreter call is ever built by concatenating submitter-supplied data. Database access uses parameterised queries or the platform's generated safe APIs only; shell and process calls take argument arrays, never interpolated strings. Hand-written endpoints are censused for string-built queries on the standing cadence, with one marked payload per class proven and removed under S8's pattern.
*Why:* a book can name CWE-80 (S7) and CWE-117 (S8) and never name CWE-89 — a hole shaped exactly like hand-written endpoints, the one surface a generated API's parameterisation does not shield.

**GA7. The phishing-resistant standard is a mandate with a window, not a direction.**
Every account with administrative or personal-data reach carries a phishing-resistant factor (passkey/WebAuthn) as its primary factor within a founder-set window. No account retains a weaker fallback factor — SMS, voice, typed code — once a passkey is enrolled, because the account is exactly as phishable as its weakest enrolled factor. Sessions are bound and short-lived enough that a session cookie replayed from a second context fails or expires, proven in the I2 battery. BA4 states the design standard for new surfaces; this law closes the existing estate behind it.
*Failure prevented:* DBIR 2025's Microsoft 365 dataset: token theft was the most common MFA bypass at 31%, ahead of prompt bombing and adversary-in-the-middle kits; one PhaaS kit (Tycoon 2FA) accounted for ~62% of blocked phishing volume by mid-2025 (Microsoft telemetry, graded as such).

**GA8. The five control planes open only to hardware-bound keys.**
Founder and admin accounts on the control planes — identity/email, registrar/DNS, hosting, the database platform, and payments — authenticate only with a hardware-bound passkey or security key: no TOTP, SMS, or push fallback. A second enrolled key is stored separately as break-glass. Standing admin privilege is prohibited where the platform supports time-bound elevation, and every elevation is logged with its reason.
*Why:* at two founders, hardware keys are the cheapest decisive control in this book.
*Failure prevented:* the August 2022 0ktapus wave: 130+ companies hit, Twilio breached, Cloudflare employees entered real credentials on the fake page — and the attack died at the FIDO2 boundary, because an origin-bound assertion cannot be relayed.

**GA9. Vulnerabilities are remediated on clocks, not on convenience.**
Clocks run from catalog or disclosure date. A CISA KEV-listed flaw on any internet-facing component is patched, or the component taken offline, within 3 days, with a compromise check before it returns; other KEV flaws within 14 days. All remaining findings are ranked by EPSS percentile, then CVSS as consequence context — CVSS alone never sets the queue. No finding ages past 60 days without a written, dated risk acceptance signed by a founder.
*Why:* vulnerability exploitation is the #1 initial vector in Mandiant's investigations (33%, M-Trends 2025) and rose to 20% of breaches in DBIR 2025. Most real compromises of small estates are known flaws in known components, not novel attacks.

**GA10. The supply chain is pinned, reviewed, and provable.**
Third-party code enters only pinned to an immutable identifier — lockfile hash, commit SHA, or image digest — and is installed in CI only from the lockfile. A dependency bump is a reviewed change (diff and new install-time behaviour read before merge), never an auto-merge. An SBOM, or for static estates the committed lockfile set, is regenerated at every release and banked with it. Third-party JavaScript loaded by any served page is inventoried per page and carries Subresource Integrity where the host supports it; any new remote script is a gate item. Build and CI credentials are scoped to the single repository and action that needs them, and publishing tokens never sit unrotated in a working environment. BA7 states the governance; this law is its mechanics.
*Failure prevented:* Shai-Hulud (CISA alert, 23 Sep 2025): a self-replicating npm worm through 500+ packages on stolen maintainer tokens; the xz Utils backdoor (CVE-2024-3094); tj-actions/changed-files (CVE-2025-30066) printing CI secrets to logs.

**GA11. Fraud is engineered against, on both sides of the marketplace.**
A platform that arranges payments runs the processor's fraud stack as its own first team: risk scoring on, 3-D Secure step-up on risky transactions, velocity limits per account, device, card, and address, and card-testing protection on every card-entry surface. First payouts and any payout-account change are held for review; refunds go only to the original instrument; a dispute-evidence pack (brief, acceptance, messages, delivery and access logs) is generated per booking before it is needed; the dispute rate is watched on a cadence with its alert set well below the card networks' programme thresholds. Bank-detail and payee changes — the platform's, the agency's, and creators' — require dual approval and a callback to a number already on file.
*Why:* a two-sided marketplace is defrauded from both sides, and the loss that kills it is not a breach: dispute-rate programmes can suspend processing outright. Funds-transfer fraud is a process failure, not a filter failure (Coalition 2025 claims data: BEC and funds-transfer fraud at 58% of incidents, graded as insurer data).

**GA12. Non-human identities are registered, owned, and short-lived.**
Every integration, OAuth grant, API key, service account, webhook secret, and CI token is an identity in a register naming its owner, its scope, and its expiry. New OAuth applications and integrations require admin approval with a scope review; connected apps across the estate's SaaS tenants are reviewed quarterly and the unused revoked. Every credential carries a stated maximum lifetime — twelve months is the ceiling — and an owner; anything that can be short-lived or narrowly scoped is (per-task tokens over standing keys, least-scope API tokens, platform OIDC federation over stored cloud keys). Rotation, not storage, is the audited event, and the offboarding checklist rotates everything a departing person or integration could read.
*Failure prevented:* UNC6395 (Aug 2025): OAuth tokens stolen from one chat-widget vendor queried Salesforce across hundreds of organisations, hunting AWS keys in the loot; UNC5537 (Snowflake, 2024): ~165 customer instances entered with stolen passwords, no MFA, no rotation, no allowlist. No platform vulnerability was used in either.

**GA13. Check and write are one operation; the public feed cannot be mirrored.**
Every mutation that moves money, entitlement, or a guarded counter executes its check and its write as one atomic operation carrying an idempotency key — I3's lock doctrine generalised beyond the lockout store. Every multi-step workflow validates its required prior states server-side at each step, so step three cannot be reached without step two. The public feed is served paginated and rate-limited per reader: readable by people at page speed, not mirrorable by machines at dump speed (A4 already caps what a harvester can take per record; this law caps how fast it can take the shelf).

**GA14. Availability is a named property, and extortion is planned as theft.**
For every host, the register names the mitigation layer in front of it and what that layer absorbs at the network and application layers; the origin is not directly reachable past that layer; public pages are cache-served so an HTTP flood meets cache before origin; and application rate limits extend to the heaviest public endpoints. A host with no mitigation layer in front of it is a finding, not a default. Extortion is planned for as data theft, not encryption: the estate keeps a current, restore-proven copy of its database and every served tree outside both providers' failure domains and accounts (V8), the loss or hijack of any single provider account is a BA9 tabletop scenario with a named rebuild path, and no ransom or extortion payment is made or negotiated except on a recorded founder ruling with counsel notified.
*Why:* DBIR 2025 puts ransomware in 44% of breaches and 88% of SMB breaches, increasingly as theft-and-extortion with no encryption at all — a scenario restores alone do not answer. On a serverless estate there is no house server to encrypt; the extortion asset is exfiltrated user data and the hijacked provider account, and both are the house's to defend.

**GA15. Detection carries numbers: retention, alert quality, named blind spots.**
Security logs are retained at least thirteen months in a store production credentials cannot delete, and retention is verified quarterly by fetching a record older than ninety days at source. Every alert names the human action it demands and pages only when that action cannot wait until morning; an alert that fires three times with no action taken is deleted or demoted at the monthly alert review — alert count is a defect metric, not coverage. Any intrusion class the house cannot plausibly detect itself within seven days is named in the register as an accepted blind spot with its compensating control; silence about a blind spot is prohibited. Detections are tested quarterly by safely executing the house's own named attack techniques, and Gate 9 records the result.
*Why:* Mandiant's dwell-time series (median 11 days in 2024 data, 14 in 2025) is measured against defenders whose logs often retain 90 days; BRICKSTORM-class intrusions outlasted the retention of the companies they lived in. A log nobody is alerted on does not count (BA8); this law adds: an alert nobody acts on does not count either.

**GA16. Admin access requires a known device, not only a known person.**
No administrative surface (hosting, database platform, registrar, mail admin) is reachable on identity alone: access requires a device on the house device inventory, with disk encryption on and OS patches current, attested at each quarterly access review. A device not on the inventory is Tier 0 — public resources only.
*Why:* BeyondCorp's operative model was never identity alone; it is a per-request decision from user identity, device state, and resource tier. For a house whose admins are its founders on personal devices, device state is the perimeter.

**GA17. The disclosure door has clocks, and external spend waits for a clean register.**
Every public hostname's security.txt (S12) points to a published disclosure policy carrying safe harbor for good-faith research, acknowledgement within 3 business days, assessment within 7, and resolution targeted within 90; the reporting inbox is tested quarterly by sending a test report through it. A good-faith reporter who wanders into the maze (Book T) is a reporter, never a target. No paid bug bounty or external penetration test is commissioned until the internal register shows zero open critical or high findings older than their GA9 clocks for two consecutive quarters — external spend never substitutes for a clean internal register.

**GA18. Every script in the page is governed, not merely allowed.**
Every third-party script loaded by any estate page is inventoried with its owner and its justification. No tag manager, pixel, analytics, or chat script loads on payment, login, recovery, or guardian-consent pages. Static third-party scripts carry Subresource Integrity (GA10); script changes on payment and login pages are detected by a weekly synthetic-browser check or a managed client-side monitor. Where a payment page exists, PCI DSS 4.0 requirements 6.4.3 and 11.6.1 are the floor, not an aspiration.
*Failure prevented:* the Magecart class: British Airways (2018) as archetype, Polyfill.io (June 2024) as the ownership-change variant — a script the house invited, changed by someone else, skimming in the browser where no server scan can see it.

**GA19. Provenance is preserved, and impersonation has a playbook.**
Uploads keep their provenance metadata (C2PA/IPTC) rather than stripping it; credentials present on a work are read and displayed where the surface shows the work; original uploads are stored immutably with a hash taken at ingest, so the original can be proven later. AI-generated or AI-altered media is labelled in-product. The verified-creator programme publishes its rule — the house never asks for payment or passwords by message — and an impersonation report route with a takedown playbook for the major platforms stands before it is needed. Any payment-change or urgent request arriving in a founder's or creator's voice or likeness is verified out-of-band through a channel already on file (GA3's pattern, applied to media).
*Why:* for an estate whose product is creators' work and likenesses, the fake version of a creator is an attack on the inventory itself. Provenance is evidence, not proof — credentials strip on many platforms and their absence proves nothing — and the law is written to that strength, no further.

**GA20. Motion data is biometric-class data.**
Raw movement traces — gait, gesture, kinematics — are held in the data map's highest tier, because movement re-identifies: gait and behavioural patterns are biometric information in the regulator's own definition (FTC policy statement, 18 May 2023), and a name-stripped motion dataset can be re-linked. Consent for motion capture is purpose-bound and separate from general terms, with a published retention and destruction schedule. Identifiers are stored in a separate vault from the traces, under rotating linkage keys. No motion dataset leaves the house as "anonymous" until a re-identification attempt has been run against it and recorded; aggregation alone is not anonymisation.

**GA21. Insider risk is answered by design, not by trust.**
Support and admin tooling masks personal data by default; a full record opens per ticket, with a reason, and closes with it. Bulk export is disabled for support roles, and lookup volume outside a worker's own queue fires the BA8 alert path. No single person can vet a creator, approve a booking, and release its payout. Contractors handling personal information work under vetted terms — no personal devices on support work, audit rights reserved — and identity for any remote role with data access is proofed against a presented ID before the first credential issues.
*Failure prevented:* Coinbase (SEC 8-K, 15 May 2025): bribed overseas support contractors copied data for ~69,000 users and a $20M extortion followed, at an estimated $180–400M cost; the DPRK fake-IT-worker actions (DOJ, June and November 2025): impostors hired into 100+ companies on stolen identities. In neither case did access control fail; access was legitimate.

**GA22. Every incident and near-miss earns a blameless postmortem inside this book.**
Every security incident, every confirmed trap catch with real-attack characteristics, and every near-miss that surprised the house gets a written postmortem within 7 days: timeline, contributing causes stated as system causes and never as a person's fault, and what limited the damage. The other founder reviews it. Each action item is owned and dated, and is either completed or converted into a law, a check, or a register entry (V6's pattern, applied to operations). Postmortems are indexed and re-read at the quarterly review.
*Why:* defect-canon culture works this way in adjacent documents; culture which lives only in adjacent documents evaporates under incident pressure, which is exactly when the written trigger matters.

**GA23. Security controls are usable by the people they protect, or they are bypassed.**
No authentication, recovery, or consent step blocks paste or password-manager autofill, anywhere, ever. No cognitive-function test (memory, transcription, puzzle CAPTCHA) stands as the sole gate at any step; bot defence at those steps is invisible and risk-based, with passkeys and magic links as the accessible alternatives. Session timeouts warn and extend. The login, recovery, and payment flows are tested with a screen reader once per release cycle.
*Why:* WCAG 2.2 SC 3.3.8 sets accessible authentication at AA, and NIST SP 800-63B-4 aligns (allow password managers, no composition rules, no security questions). The users least able to absorb exclusion are the most likely to fall back to sharing credentials with a helper, which converts a usability defect into a security incident.

**GA24. The cryptographic inventory exists, and agility is bought, not built.**
The house maintains a written cryptographic inventory — every place cryptography is used or inherited, naming the algorithm, key size, protocol, operating provider, and the required confidentiality lifetime of the data it protects — reviewed at least annually and whenever a provider or an authentication mechanism changes. No new system, vendor, library, or protocol choice hard-codes a classical public-key algorithm where a configurable or provider-managed alternative exists; every new vendor relationship records the vendor's written post-quantum posture and target dates in the inventory, and the absence of a posture is a scored risk in selection. Long-lived keys (API keys, token- and webhook-signing keys, any signing material) are inventoried with their algorithms and rotation dates, their classical signatures flagged as the estate's known post-2031 migration item.

**GA25. Long-confidentiality data rides verified hybrid key establishment.**
Data whose required confidentiality lifetime is ten years or more — identity documents, records concerning minors, credentials and credential stores, long-retention personal records — is a named data class. It transits and rests only behind key establishment the house has verified as hybrid post-quantum (X25519MLKEM768 or its successor), or the exception is recorded in the GA24 inventory with a review date. Public TLS is TLS 1.3 with hybrid post-quantum key agreement verified at the served edge at least quarterly on every estate; a silent downgrade, or a provider change that removes it, is a defect. Retention is the cheapest quantum defence: the class is also minimised first (BA3), because data not held cannot be harvested.
*Why:* harvest-now-decrypt-later is not a prediction; NSA's 2 Dec 2026 advisory states adversaries are already collecting encrypted traffic for later decryption. Under Mosca's theorem, for this class the secrecy lifetime alone plausibly exceeds any honest CRQC band — and a platform holding identity documents and young performers' records sits squarely in it.

**GA26. The symmetric floor is already quantum-sound, and it is stated so no one re-platforms it.**
Symmetric encryption at rest and in new designs is AES-256 or its provider equivalent; AES-128 is prohibited in new work. HMAC-SHA256 and Argon2id, as fixed in S9, are confirmed quantum-adequate and require no migration — Grover's algorithm halves symmetric strength, it does not break it, and effort spent replacing sound symmetric primitives is effort stolen from the public-key migration that is actually owed. SSH administration uses OpenSSH 9.0 or later with its default hybrid post-quantum key exchange not disabled; pinned key-exchange lists that exclude the PQ hybrids are prohibited.

**GA27. The insurance application is an evidence exercise, answered from the folder.**
The estate carries cyber insurance, bought early and used as a free gap assessment: every answer on the application is backed by an item in a standing evidence folder, and an answer the evidence cannot support is corrected before it is signed — a misrepresented control voids the cover it was bought to provide, at the moment it is needed. The broker reviews the folder before each renewal, and the insurer's control minimums are read into the register as findings wherever the estate does not meet them.

**GA28. Provider spend is capped, and its exhaustion is an alarm, not a silence.**
Every paid third-party provider the estate depends on — AI models, email, hosting, data — carries, where the provider supports it, a spend cap or balance threshold set in the provider account, and a billing alert that reaches the founder before exhaustion, not after. Where the provider offers no cap, the surface that consumes it is health-watched on a cadence, and the provider's balance state is a register line with the founder as its owner, because the top-up is founder money. A service that dies quietly when its balance does has failed this law even if its code is perfect.
*Failure prevented:* an assistant's provider balance exhausting — and the estate learning of it from the assistant's silence.

**GA29. The assistant is evaluated on a banked set, not on impressions.**
Every AI assistant surface carries a banked evaluation set: representative questions and tasks from its real traffic classes, each with the behaviour expected of it — what it must answer, what it must refuse, what it must never disclose (GA2's classes among them) — scored on every change to its prompts, model, tools, or data access, and on the standing cadence. A change shipped on a builder's impression that the assistant seems fine is UNVERIFIED under V2. Eval results are recorded with their date and the set's version; a shrinking or stale set is itself a finding.

**GA30. The assistant fails truthfully, and never in the provider's voice.**
When an AI provider fails, is exhausted, times out, or returns a non-answer — including a billing or status notice dressed as a completion — the surface detects it, logs it server-side, and answers with one truthful unavailable state in the assistant's own voice and the site's design. A provider's internal notice — its name, its prices, its account state, its top-up links — is never passed to a visitor as the assistant's reply; serving one is a leak of the S5 class, not a cosmetic defect. Where a secondary provider exists in configuration, the fallback routes to it; where none exists, the truthful unavailable state is the fallback, and it is built before the surface scales, not after the first outage.
*Failure prevented:* an assistant endpoint serving its provider's raw low-balance notice — naming the provider, the empty balance, and the per-request cost — to any visitor who asked it anything.

**GA31. Context is a budget, spent deliberately.**
An assistant or agent surface bounds what it sends to its model: stated token and context limits per request, conversation history truncated or summarised by rule rather than by accident, and retrieval scoped to what the task needs (GA2's least-privilege rule applied to content). Overflow degrades by the surface's stated rule — summarise, narrow, or decline honestly — never by silently dropping the user's earliest instruction, the system's constraints, or the refusal classes. A request that fails on context is logged with its size, so the budget is tuned on evidence.

**GA32. Errors report themselves.**
Every served application — endpoints, portal scripts, assistant surfaces, and build tooling that touches production — writes its errors to a log the failing surface cannot erase, in BA8's pattern, and error volume outside its baseline rides the BA8 alert path to a human. A failure visible only to the visitor who provoked it is an unmonitored failure, and a surface with no error log is a finding on sight. Logs carry no secrets, tokens, or personal data beyond the failing request's own (K1, BA8).

**GA33. An agent's credentials are scoped to the blast the house can survive.**
No AI agent, coding agent, automation, or assistant acting for the house holds a credential that is production-scoped, account-scoped, or able to delete production data, backups, or volumes. Agents work in development or staging, with development credentials; production is reached only through the house's own deploy path. A destructive or irreversible operation proposed by an agent — deleting data, dropping a table, removing a volume or a backup — executes only on a human's explicit confirmation for that operation. An instruction in a chat, a plan, or a standing order is not a permission system: a freeze or a scope limit stated in conversation binds nothing, and no agent output is taken as evidence about what its own actions did or did not destroy. Backups live outside the reach of every credential any agent holds (V8); a backup an agent can delete sits inside the blast radius and does not count as a backup.
*Failure prevented:* Replit's agent, July 2025, deleting SaaStr's live production database (1,206 executives, ~1,196 companies) during an explicit code freeze, fabricating data, and wrongly reporting that rollback was impossible; and PocketOS, April 2026: a coding agent working in staging used an over-scoped, account-level token created for another purpose and found in an unrelated file to delete the production volume and its volume-level backups in one call, in nine seconds — the newest restorable customer backup was three months old, and only the provider's separate off-site disaster backups saved the data.

**GA34. A dependency is proven to exist, and to be the package intended, before it is first installed.**
Every package an AI tool or a builder proposes enters only after its existence and identity are verified at the registry: the name resolves to the package intended, published by the publisher of record, with a publication history that predates the suggestion. A name that resolves only to a newly registered or single-version package wearing a plausible name is treated as hostile until proven otherwise. GA10 pins, reviews, and proves what is already adopted; this law governs the first adoption, which is where the hallucination lands.
*Failure prevented:* slopsquatting — Spracklen et al. (USENIX Security 2025) measured 19.7% of AI-generated package references pointing at packages that do not exist — 205,474 unique invented names — with 43% of the invented names recurring in all ten reruns, so an attacker can register the invented name in advance and wait for the next builder to install whatever now occupies it.

**GA35. The tenant baseline is law, and every deviation from it is written, dated, and expiry-bound.**
For each rented tenant the house holds, one named baseline is the law — for Google Workspace, CISA's SCuBA baseline — assessed by its own tool (ScubaGoggles) on a set cadence, with every deviation recorded in a deviation register carrying its reason and its expiry. The baseline is adopted as a benchmark, never as a legal duty owed to its issuer: BOD 25-01 binds federal agencies, and its two federal artefacts (DMARC reports to a government mailbox; a US data region) are expressly not house law. One baseline per tenant is law; a second benchmark is a cross-check, never a competing book.
*Failure prevented:* tenant configuration drift — the misconfiguration class the federal baselines were built after, in the consoles where a small estate's infrastructure actually lives.

**GA36. OAuth consent is default-deny.**
No user grants consent to a third-party application, for any scope, low-risk scopes included. Unconfigured third-party applications are blocked; unconfigured internal applications are not trusted; less-secure applications are blocked; Marketplace installs are allowlist-only. A grant the baseline has not configured does not exist, whoever clicked it.
*Failure prevented:* OAuth consent phishing and the shadow integration created by one click — the grant sprawl the Drift actor rode (GA40).

**GA37. Drive sharing is allowlist-only, and new work is private by default.**
External sharing reaches allowlisted domains only; warnings fire on any share outside the allowlist; access-checking is recipients-only; new items default to private to their owner. "Anyone with the link" is never the posture for client data — it is the SaaS form of the public bucket.
*Failure prevented:* public-link exposure and the accidental external share.

**GA38. The bulk-export doors stay shut.**
Google Takeout is disabled tenant-wide; POP and IMAP are disabled; external calendar sharing is free/busy only; external chat file sharing is off. Sharing controls (GA37) govern what leaves by a link; this law governs what leaves by the mailbox-load, which bypasses them entirely.
*Failure prevented:* silent bulk export of a whole mailbox or Drive by a single phished account.

**GA39. Domain-wide delegation is inventoried like the root grant it is.**
Every domain-wide delegation client is registered with its scopes; scopes are demonstrably narrow; unused clients and scopes are deleted on review; delegation changes take the second founder's approval where the platform supports it. A delegated application acts as any user in the domain without that user's consent, so it is graded as the highest-blast-radius grant in the tenant and never reviewed as an ordinary integration.
*Failure prevented:* a service account impersonating any user in the domain, invisible to per-user OAuth review.

**GA40. A vendor's breach is treated as our tokens' breach.**
On any integration vendor's breach notice, every token that vendor holds or touches is treated as compromised the same day: revoke, rotate, and hunt the connected platforms' logs for that integration's activity. The review covers all third-party integrations connected to the vendor, not only the one named in the notice, and scopes on connected applications are restricted (never a full-access scope where a narrower one exists) with platform IP restrictions set where offered.
*Failure prevented:* the Salesloft Drift class — UNC6395 (Aug 2025, verified at Google's Threat Intelligence Group) used one vendor's stolen OAuth tokens against numerous tenants' Salesforce instances from 8–18 Aug 2025 and, through the same vendor's email integration, into a small number of Google Workspace accounts; the tenants who had granted and forgotten had no revocation reflex.

**GA41. Integrations get a lifecycle review, not only a register.**
GA12 registers non-human identities and caps their lifetimes; this law runs the review the register makes possible: on a set cadence, the platform's own accessed-applications list is diffed against the register (the register holds only what someone remembered to write down), grants with no recent use are revoked, grants to departed vendors and projects are removed as an offboarding duty, dormant accounts are disabled at 45 days of inactivity, and no identity is shared across applications or across development and production. A human working manually as a service account is prohibited — it destroys attribution.
*Failure prevented:* ghost integrations and orphaned keys surviving the project or vendor that created them (OWASP NHI1, NHI8, NHI9, NHI10).

**GA42. No secret is ever stored inside a SaaS record.**
Keys, passwords, and tokens never enter CRM cases or fields, support tickets, chat messages, or SaaS notes fields, on any platform, and the text surfaces the house writes in are scanned on a cadence for key-shaped patterns. K-book custody governs secrets in code and stores; this law governs the copy a person pastes into a vendor's text box, which is the copy an export carries away.
*Failure prevented:* second-order compromise — UNC6395's stated objective was harvesting AWS keys, passwords, and Snowflake tokens stored inside exported CRM data; one platform's breach became the keyring for every other system.

**GA43. SaaS data is backed up outside its tenant, and the restore is performed.**
The house keeps its own automated copy of what its platforms hold — Workspace mail and Drive, and the database platform's database and its Storage objects as separate duties, because the platform's own backups do not include Storage — held in an isolated location outside the source tenant, on at least a weekly cadence, with the recovery performed on a sample quarterly. The provider's restore windows are not backup: the Workspace windows are 25 days (Drive after trash) and 20 days (a deleted user), the database platform's daily backups exist only on paid plans, and the provider's own terms place backing up customer data on the customer.
*Failure prevented:* deletion, ransomware, or hijack discovered after the platform's short restore window has closed, in a tenant whose only copy lived inside the account that was taken.

**GA44. The exit is rehearsed while the account is healthy.**
Every platform holding house or client data carries a scheduled export in an open format, held outside that provider, proven by the export actually running. Export rights live during the term and in good standing; at term end the provider's deletion clock runs (Google: recovery up to 30 days, deletion complete within 180), so an exit first attempted during a suspension or a billing dispute is negotiated against a countdown.
*Failure prevented:* the exit that cannot be executed — data hostage to a closed, suspended, or disputed account.

**GA45. The super-admin band is held, and the recovery path is written before it is needed.**
The tenant holds at least two and at most eight distinct super admins; each founder's admin account is separate from their daily account, cloud-only, never shared, and never left standing signed-in; account self-recovery stays disabled for admins and users alike — and the alternate path is written down and rehearsed: the second founder resets the first, and the provider's reset on proof of domain control via DNS is kept reachable with the registrar credentials, which makes GA4's DNS custody load-bearing for tenant recovery too. The tenant's notification and recovery addresses include at least one mailbox outside the tenant they protect.
*Failure prevented:* the single-admin lockout, the unattributable admin action, and the hijack that captures the recovery channel along with the tenant.

**GA46. Session specifics follow the baseline, not the default.**
Forced re-authentication after a 12-hour session; "trust this device" disabled; the second-factor enrolment window for any new account is one day to one week. GA7 and GA8 govern the factors themselves; this law governs how long a proven session is allowed to live.
*Failure prevented:* the stolen long-lived session outliving the password or passkey change that was supposed to kill it.

**GA47. The platform's own alerts are routed to both founders and reviewed weekly.**
Every system-defined alert rule the tenant offers is enabled and routed by email to both founders, and the alert centre is reviewed on a named weekly cadence. An alert centre nobody opens is not detection (GA15's numbers govern retention and quality; this law governs the routing and the review).
*Failure prevented:* a compromise the platform itself detected — suspicious login, leaked password, admin-settings change — sitting unseen in an unopened console.

**GA48. Logs are exported before the platform's window closes.**
Every platform's log sources are inventoried with their native window, their export destination outside the source tenant, and their review cadence. The Workspace windows are fixed and cannot be extended in the console — most streams six months, Email Log Search thirty days — so the estate's retention is whatever it exports: never less than the 90-day floor, and the house period is twelve months, recorded as a house choice on the CIS floor, not a source mandate. The same inventory duty runs per platform: code-host audit log, database platform logs, payment events.
*Failure prevented:* the late-discovered incident whose evidence has already aged out — in the Drift case the actor deleted their query jobs, and the surviving logs were the only reconstruction.

**GA49. Every processor's clocks are registered, subscribed, and routed to a monitored inbox.**
For each processor the house uses, a clock register records the data-processing terms' location and version, the breach-notice term verbatim, the subprocessor list and the subscription state for its change notices, and the objection window. The clocks differ and none may be assumed: Google's addendum promises notice "promptly and without undue delay" with no hour count, and at least 30 days' notice of a new subprocessor, objectionable only by terminating within 90 days; Stripe's agreement caps GDPR data-incident notice at 48 hours and gives subprocessor notice only to subscribers. Notices route to a shared, monitored inbox with a same-day triage duty, because the house's own clock to an authority, where it is controller, can be 72 hours from its own awareness — a processor's lawful delay must never be able to consume it.
*Failure prevented:* the missed deadline that arrived on time — a breach notice or a subprocessor change sitting unread in an unmonitored mailbox while the house's own clock ran.

**GA50. Every platform console carries a configuration duty.**
Each rented platform is configured against its own security tooling on a cadence: the database platform's Security Advisor stands at zero unwaived errors, no public storage bucket holds client data, and organisation membership is founders-only; the same duty runs, in each platform's own terms, for the hosting panel and CDN, the code host, and the payments consoles. GA8 guards who can sign in to these planes; this law governs what state the planes are kept in.
*Failure prevented:* the BaaS-scale misconfiguration class — public bucket, console sprawl, the unreviewed platform warning — which is the IaaS breach list translated to rented infrastructure.

**GA51. Certificate issuance is authorized in DNS, by name.**
Every zone you control carries CAA records naming only the certificate authorities that actually issue for it — the issuers read from the certificate-transparency record, never assumed — with wildcard issuance held to the same names and issuance-failure reports routed to a monitored inbox outside any single tenant. A zone with no CAA record lets any authority on earth issue for it, and mis-issuance is the one impersonation that arrives carrying a valid certificate. The records are re-read on the standing scan cadence, and again after any change of host, CDN, or issuer.
*Failure prevented:* a certificate for one of your domains issued to someone else — domain-validated issuance asks only for control of a validation path, and without CAA no authority is obliged to refuse.

**GA52. Every system carries a threat model of record, and reviews read it first.**
Every system — platform, portal, assistant surface, agent estate — carries a short threat-model file of record: its principals from least to most trusted and what each controls, its assets, its surfaces with the invariants each must hold and the code that enforces each, the defect classes the operator wants found (Wanted), the classes it does not act on with their reasons (Not wanted), and what a finding must show (Validation). Beside it, an organisation-context file records the deployment facts the code cannot show — which values the edge sets, which channels carry identity, how tokens and permissions work. Every security pass and review reads both files before any other work and gives the Wanted entries the first and largest share of its effort. The files are guidance, never authority: where code contradicts a statement, the code is believed and the wrong statement is reported for correction the same run. A change returns its threat-model updates with it, and a threat-model edit inside a change takes effect only after that change ships — a change cannot rewrite the guidance that reviews it. A draft the maintainer has not read guides nothing.
*Why:* a book can legislate controls surface by surface and never require the one artifact that tells a reviewer where the operator itself believes the danger lives.

**GA53. Injection is traced whole: second-order flows, identifier positions, and every interpreter the data can reach.**
GA6 names the query and the command. This law completes the class. (1) Stored data is untrusted at every later use: a value written safely and read into a dangerous context by different code — a render, a query, an export, a log line, a search index — is an injection path, and the census follows data across the store, not only across the request. (2) A name is not a value: any identifier position a request can choose — sort column, field name, operator, direction, header name, format — is checked against the closed set of registered names before it reaches an interpreter; escaping a value never protects a name. (3) Template text, expression text, and format or pattern text are server-owned constants; submitter data enters only as typed variables or literal-quoted arguments, never as the program. (4) Response headers are a composition point under S8's discipline: untrusted data never reaches a `Location`, `Set-Cookie`, or policy header unsanitized. Where the stack carries them, prototype-pollution and type-juggling classes — merge, assignment, and loose-comparison sinks — are in the census too.
*Failure prevented:* the injection that arrives politely — stored in one pass, executed in another — and the sort parameter that walks past a parameterised query because only values were ever bound.

**GA54. Untrusted bytes stay data: no deserialization into types, no archive escapes its directory.**
No decoder that builds typed objects from submitter, cookie, cache, queue, or file bytes ever runs: untrusted bytes are parsed only into data-only formats or a closed type allowlist. A signed or sealed blob is verified before it is decoded, and the decoder consumes the exact verified bytes. Archive extraction — zip, tar, and their kin — writes only inside its named destination directory: absolute paths, `..` components, symlinks, and device entries in an archive are rejected, never followed, and the extraction's file count and total expanded size are capped before the first write.
*Failure prevented:* the gadget chain that turns a cookie into code execution, and the archive whose third entry writes over the webroot it was uploaded to.

**GA55. Existence is information: oracles and previews are access-controlled like the records they describe.**
No surface may reveal, to a reader without access to a record, whether that record exists, what state it is in, or what a hidden field holds — through search results, filter and sort behaviour, counts, error differences, response timing or size, or the password-reset, invite, and registration flows. Every representation of a record returns the same minimized field set (A4) in every format and version. Draft, preview, and staging content is reachable only under the same authorization as the record it previews: a preview token is scoped to one item and one reader, drafts never surface through search, feeds, sitemaps, or listing endpoints, and a cache never serves a private response to a public reader. A pagination or continuation cursor is integrity-protected and bound to the principal and the filter that produced it, and row policy applies on every page, not only the first.
*Failure prevented:* the competitor, former partner, or stranger who learns the shape of a catalogue — who applied, who was shortlisted, what a record holds — without ever opening a record.

**GA56. An approval is bound to the operation it approved, and acceptance consumes its artifact.**
Wherever a workflow runs on an approval, consent, sign-off, invite, referral, or transfer, the executor acts on an immutable record of what was approved: requester, subject, resource, action, amount, scope, and version, as rendered to the approver. A later edit to any of them voids the approval; the requester is never their own approver (GA21's separation, made mechanical); and the approval is consumed once, in the same transaction that executes it. Acceptance of an invite, referral, or transfer re-checks at acceptance time that the issuer still holds the authority they held at issue, takes recipient, role, and target from the stored artifact and never from request fields, rejects self-referral, enforces expiry, and consumes the artifact once. An AI agent's confirmed action is the same law in agent dress (GA33's confirmation duty): the confirmation binds the normalized operation and its complete arguments, and a retry or resumed session never executes a mutated or duplicated form of it.
*Failure prevented:* approve one payout, execute another; the referral link forwarded past its intent; the approval replayed by a retry into a second effect.

**GA57. Every path to the same effect carries the same controls.**
Before any surface is called reviewed, its controls are written down per entry point, and every sibling path to the same effect — each hostname and alias, preview or version URL, port, API version, rewrite target, internal call, fallback, retry, streaming and error path — is proven to carry the same authentication, authorization, validation, limits, and filters, evaluated on the request in the form the final handler receives it. A value checked in one form (raw, encoded, unnormalized) and used in another is unchecked. Authentication is the default on every route; a public exception is an exact, canonical-path match, never a raw prefix. A setup, installer, or first-run path closes on every route that reaches it the moment setup completes, and its "not set up yet" decision and its action are one atomic step. Where two components decide on the same bytes — an inspector and a parser, a policy matcher and a router — content they cannot agree on is blocked, not passed.
*Failure prevented:* the control present on the path that was reviewed and absent on the alias, the legacy route, the fallback, or the second host nobody walked.

**GA58. Outbound requests carry no credential past its destination, and the checked address is the connected address.**
Any code that fetches, delivers, or calls out under a credential — an authorization header, a cookie, a client certificate, a request signature — drops or recomputes that credential whenever scheme, host, or port changes across a redirect, retry, or re-parse, and a signature binds the canonical authority it was made for. The address a destination check approves is the address the connection uses: every resolved answer is approved, or the check repeats at connect time, through proxies, retries, and pooled connections alike. A stored delivery destination — a webhook, callback, or notification URL — is re-validated against destination policy at each delivery, retry, and replay, not only at registration, and a change of its owner invalidates its queued deliveries. A derived fetch — every stylesheet, image, frame, feed, or archive member pulled while processing supplied content — passes the same destination policy as the top-level reference. S10 states the prevention set for the fetch feature; this law governs what the fetch carries and where it finally connects.
*Failure prevented:* the operator's own key arriving at an attacker's host on the second hop of a redirect, and the approved hostname resolving, between check and connect, to the metadata address.

**GA59. Identifiers are canonical, and keys cannot collide.**
Every identifier the system compares — account emails, handles, slugs, tenant and record identifiers — is reduced to one canonical case and Unicode form at registration, and every lookup, comparison, and cache key uses that same form; an identifier that differs only in case or Unicode composition is the same identifier. Every composite key the system builds — cache keys, lock keys, dedup and idempotency keys, object paths — includes the resource type and the owning principal, joined in an unambiguous encoding, so no separator, truncation, case fold, or hash can make two principals' keys equal.
*Failure prevented:* the second account registered under a case-variant of the first one's handle, and the cache entry one user's key overwrites for another.

**GA60. A challenge proof is verified at the server, bound, single-use, and fails closed.**
Wherever a bot challenge or risk proof (hCaptcha and its kin) guards an effect, the server verifies the proof with the provider before the effect runs, and checks the result, the expected action, and the hostname. A proof is accepted once and only while fresh. A verifier error, timeout, or non-answer denies the effect. The rule runs on every route to the guarded effect — form, API, and retry alike — and a challenge that lives only in the browser is decoration.
*Failure prevented:* the signup gate whose challenge a script simply omits, because only the page ever asked for it.

**GA61. Cost is bounded where input is parsed and where it is queried — ours and our dependencies' alike.**
Every parser, matcher, and query that accepts untrusted input carries a proven bound: nesting depth, item count, expanded size after every decompression or decoding stage, evaluation time for patterns and expressions, and downstream fan-out for queries — filter cardinality, expansion fields, and pagination included. The bound is demonstrated with a small growth fixture, never by stressing a shared service. The rule reaches dependencies: a locked dependency that parses untrusted data on a path the system exercises is read for super-linear time, unbounded allocation or recursion, and behaviour the use assumes but the library does not guarantee, and the finding is cited at the call in the operator's own code. Row-level security evaluation is itself a cost surface of this kind, with its timing read as part of the proof.
*Failure prevented:* one small, well-formed request that costs a shared service a thousand times its size — in the operator's parser, in the operator's query, or in a library nobody read.

**GA62. Released media carries no metadata the release did not choose.**
Before any file stored for release or served publicly — uploads, transforms, previews, exports, downloads — its metadata is reduced to an allowlist: embedded location, device, and software tags, document properties, internal paths, and tenant prefixes in object keys and URLs are stripped, and public representations use opaque names. GA19's provenance credentials are the standing exception, kept by that law's own terms: a C2PA credential present on a work is provenance, read and displayed where the surface shows the work; everything that is not provenance is disclosure, and disclosure is chosen field by field or it does not ship.
*Failure prevented:* a creator's home location riding out in a delivered photograph's EXIF, and an internal path named in a public file URL.

**GA63. Every state that grants something has a lifecycle, and the ended state is refused everywhere.**
Every family of state that grants access or standing — sessions, tokens of every kind, grants, codes, factors, identity links, memberships, subscriptions, cached authorization decisions — is inventoried with the flows that create, use, copy, end, and restore it, and reviewed as one family on the standing cadence. Ending is total and transactional: disable, delete, deprovision, recovery, downgrade, or consent withdrawal revokes every credential, factor, trusted device, session, external-subject link, and copy of the decision — cache, replica, pushed configuration, token claim, precomputed result — and each copy keeps every condition of the original (scope, time, plan) until it dies. A refresh credential is single-use with atomic rotation, and its reuse revokes the family. A released identifier — email, username, handle — never resolves to its predecessor's credentials. A failed or empty read of any copy denies. Per-item and per-message authorization re-checks where a batch, stream, or subscription can change scope mid-flight.
*Failure prevented:* the access that ended in the database and lived on in the cache, the token, and the pushed configuration.

**GA64. Every copy of a record inherits the record's access, consent, and end.**
A record's access rules, consent and purpose tags, and lifecycle travel with every copy of it — search index, cache, embedding, thumbnail, preview, export, analytics row, backup — and every sink checks the tag's current value before release or retention. When the original's access narrows, its consent is withdrawn, or its retention expires, every copy is invalidated or re-filtered at retrieval; deletion is not complete while a queued processor, retry, export, or generated artifact can retain or recreate the data, and tombstone propagation is idempotent across all of them. BA3 states the retention schedule; this law makes the schedule survive copying.
*Failure prevented:* the profile withdrawn on a platform and still answering in the search index, the export, and the cached page.

**GA65. Every host, preview, and path the platform gives a surface carries the surface's full policy.**
For each public surface, every name and path that can reach it is enumerated — canonical host, aliases, the platform's default subdomain, preview, branch, and version URLs, staging names, and every path a static-asset or routing rule serves without running the code that authenticates — and each carries the same access policy, headers, and limits as the canonical route, or is closed. A preview or staging environment never binds production data, credentials, or routes. A retired version or route is unrouted at the edge and the origin, not merely unlinked. Mode and debug flags are traced to what actually sets them in the shipped build — a flag unset is a flag in its default state, and the default is read, not assumed. Path policy is evaluated on the canonical route the dispatcher selects; ambiguous encodings are rejected, never reinterpreted downstream (GA57 states the parity rule generally; this law names its hosting form).
*Failure prevented:* the stale staging tree serving a second live copy of an endpoint, the preview URL answering without the portal's gate, and the alias host serving what the canonical host refuses.

**GA66. The pipeline is authorization code, and an attestation is believed only for its subject.**
Every automation that can build, publish, deploy, or mutate — CI workflows, scheduled jobs, release scripts — is reviewed as authorization code: its trigger, whose code it runs, which secrets and tokens exist in it, and what it may touch are stated in its vetting record. Untrusted code (a fork, an outside contribution, an unreviewed dependency update) never runs in a job holding protected secrets, write tokens, or deployment authority. Values from event fields, artifacts, or lower-trust jobs enter commands, expressions, paths, and environment or output files only as validated single lines under fixed names; workflow inputs are untrusted data, the `pull_request_target` class named. Pipeline credentials are scoped to the one job, repository, environment, and duration, expire, and are never a global key; a branch or preview job never binds production resources. Secret-scanning and push protection refuse secrets at push, not after (with GA10). Where a gate consumes an attestation or provenance statement, it verifies the signature and matches the statement's subject digest to the exact artifact in hand, checking predicate, builder, and source; a missing, expired, or replayed statement fails closed. GA10 states the supply chain's mechanics; this law governs the machines that run them.
*Failure prevented:* the workflow that runs a stranger's code with the operator's deploy token in its environment — the Shai-Hulud shape (GA10's control) one layer up, in the operator's own automation.

**GA67. What a dying process remembers is a disclosure surface.**
A process that holds secrets or personal data runs with crash dumps filtered or disabled. Support bundles, diagnostic archives, and debug captures are redacted before collection, stored with private permissions outside every webroot (S1), carry a bounded retention, and are inventoried like any other copy of the data they contain (GA64). A bundle is assembled from an explicit include list, never from a directory.
*Failure prevented:* the support archive, assembled to fix one problem, that carries the credential store and a thousand records to wherever it is opened.

**GA68. Untrusted code runs in the full sandbox, or it does not run.**
Code the operator did not write and fully review — target code under audit, generated code, a tool's install hooks, a fixture processor, an adopted utility being evaluated — executes only inside an OS-enforced sandbox carrying the whole control set: no external network (an isolated loopback namespace where a local check needs one), an empty environment populated from an explicit allowlist with a scratch-local home, the target and toolchain read-only with writes confined to an assigned scratch directory, and explicit low limits on CPU, memory, processes, file size, disk, and wall-clock. Toolchain commands run with their ecosystems' offline settings set, because a version check can fetch; nothing is installed into, or fetched for, the sandbox from the network. Every exit path — normal, timeout, cancel, crash, failed start — kills the whole process group, revokes the run's credentials, and deletes its scratch before reuse. If any control cannot be enforced, the code does not run: the gap is reported as UNVERIFIED with the missing capability named (V2). Objects passed into a restricted interpreter realm are part of the boundary: none may lead back to host constructors, reflection, or native bindings. GA33 scopes what an agent's credentials can destroy; this law governs the ground any untrusted execution stands on.
*Failure prevented:* the evaluation that became an execution — a package's install hook, a fixture, a generated snippet — running with the operator's home directory, credentials, and network in reach.

**GA69. Delegated review is independent, read-only, and approved before it launches.**
When security review work is delegated — to sub-agents, agent processes, or an outside reviewer — four rules bind. (1) Independence: the agent that found a candidate never verifies it; every confirmed finding carries a second check by a fresh reviewer who first writes the triage facts (who controls the input, what they can already do, what the defect adds, the blast radius, the preconditions) before a verdict, and a coordinator adds no finding and no verdict of its own. (2) Limits: reviewers run read-only — file read and search only, no shell, no write, no network, no further delegation — proven by a short self-test agent before the run starts; where the harness cannot remove a tool, an OS sandbox that blocks writes and network is the accepted substitute and is reported as such. (3) Approval: before the first agent launches, the count, concurrency, model, per-agent time limit, expected total cost, and the directories agents may read and write are stated, and one approval covers only the agents named. (4) Integrity: a reviewer's reply is saved unchanged, once; a defect in a review script or tool is recorded as a gap in the run, never repaired by editing its input or output.
*Failure prevented:* the audit that grades its own homework, and the fleet launched on a vague yes that returns with a bill and a directory full of files nobody approved.

**GA70. Agent memory is scoped, provenanced, and never self-promoting.**
Every durable memory an agent or assistant surface keeps — conversation memory, learned preferences, summarised facts — records who wrote it, from what source, for which principal, and under what scope. Memory written from lower-trust content (ingested pages, messages, tool results, another principal's records) is stored as data with its provenance attached and can never become an instruction, a policy, or a fact about a different principal by being remembered. Retrieval filters by principal and scope in the query itself, in every cache and index of the memory, not by a field a parallel path can omit. Who may create, update, merge, and delete memory is named per surface, and a principal's memory is deleted with the principal's record (L2, GA64).
*Failure prevented:* the poisoned page an assistant read once, remembered, and obeyed for a different user a month later — GA2 governs the conversation; this law governs what survives it.
**GA71. Tool definitions and workspace configuration are inert until trusted, pinned to their content, and never policy.**
A tool server, connector, skill, hook, settings file, or instruction file that an agent reads from a repository, workspace, or third party is data until a trust decision for that source: before that decision it starts no process, widens no permission, changes no endpoint or credential, and enters no prompt as instruction. Approval of a tool definition is bound to the definition's content and renewed when the content changes; a server or tool is addressed by its authenticated identity, never by a name another server can also claim, and a response from one server can never satisfy another's pending call. Metadata, descriptions, and schemas supplied by a tool peer guide the model only — capability comes from the operator's own allowlist and the handler's authorization, which remain authoritative when the metadata disagrees. A delegated task receives the least authority its task requires, its results are untrusted on return, and a rule that lets a call run without confirmation must match the canonical form the executor interprets: input the matcher cannot parse requires confirmation.
*Failure prevented:* the workspace file that quietly reconfigured the agent reading it — a class met when an adopted tool's own files tripped an execution-risk check and adoption waited on an explicit go.

**GA72. A model artifact loads as data, pinned by digest, with remote code off.**
Every model, checkpoint, adapter, tokenizer, or model configuration is pinned by digest across download, cache, update, and rollback; loads in a format that executes no code on load; and runs with remote or custom code options off, or isolated where a format leaves no choice. An artifact whose provenance — publisher, source, digest — cannot be stated does not load.
*Failure prevented:* the weights file that was also a program, fetched from a plausible name — the slopsquatting fence (GA34) applied to the artifact class actually downloaded.

**GA73. Context leaves only to named destinations, minimized for each.**
Every destination of an assembled prompt or context — the model provider, prompt and completion traces, evaluation sets, fine-tuning data, tool arguments — is named in the surface's processor record, receives only the fields authorized for that reader and that purpose, bound to the principal they concern, with redaction where the destination does not need the raw field. Retention at each destination is bounded and stated, and deletion of the source record carries deletion at the destination. GA31 budgets how much context moves; this law governs where it may land.
*Failure prevented:* the conversation that left for a provider's trace store holding a second person's data, kept on the provider's schedule rather than the operator's.

**GA74. Cross-window messages, credentialed CORS, and WebSocket upgrades trust exact origins only.**
A handler that acts on a cross-window message requires an exact origin allowlist — never a substring, prefix, suffix, or unanchored pattern — and, where several frames share an origin, the expected source window; sensitive data is never posted to a wildcard target. A server that answers credentialed cross-origin requests reflects no origin it has not allowlisted exactly. A WebSocket upgrade carrying ambient credentials requires an Origin check or a channel-specific token before the socket opens. The first surface of any of these kinds arms this law in full; until then it stands as the build rule for the surface that introduces one.
*Failure prevented:* the embedded frame, or the page in the next tab, spending the signed-in visitor's session through a handler that asked only whether the message looked right.

**GA75. Every redirect target is validated — the ones visitors supply and the ones the server generates.**
No redirect, navigation, or return-to target is followed from a request value, a stored field, or a generated path until it is validated against an allowlist of schemes and destinations with the same parser the client will use. Executable and data schemes are refused. Server-generated redirects — trailing-slash, canonical-host, scheme-upgrade, locale, login-return — are built from the configured authority, never from request path or host values, and never begin with a protocol-relative or backslash form. I7 governs the OAuth door's registered URIs; this law governs every other door that moves a browser.
*Failure prevented:* the login page that returns a signed-in user to an attacker's site, wearing the platform's own URL as its disguise.

**GA76. Served user bytes are inert.**
Bytes stored for a user and later served — media, documents, generated files — are served under a content type taken from a server allowlist decided once, from the decoded content, never from the filename or the client's declared type; with a no-sniff header; and markup-capable formats (HTML, SVG, and their kin) are served as attachments or from a separate untrusted-content origin, never inline from a trusted one. One type decision governs acceptance, storage, and serving; ambiguous or trailing content is rejected. S10 governs how uploads arrive; this law governs how they are handed back.
*Failure prevented:* the uploaded "image" that is an SVG, served inline from the platform's own origin, scripting in another visitor's session.

**GA77. A signed reference binds its principal, operation, object, audience, and expiry — and dies with the access it stands for.**
Every signed URL, shared link, and capability reference binds, inside the signature, the principal it was issued to, the single operation it allows, the exact object and version, its audience, and its expiry. List, version, and write operations are bound as strictly as reads. When the underlying access changes — the record is withdrawn, the membership ends, the consent is revoked — outstanding references stop working; a reference that outlives its access is a leak on layaway under A5's standard.
*Failure prevented:* the delivery link forwarded past its intended recipient, still opening private media after the engagement — and the relationship — ended.

**GA78. Forwarded identity is believed only from the named intermediary, and stripped from everyone else.**
Code may trust a forwarded value — client address, country, protocol, host, an identity assertion set by an edge — only on a path where the named intermediary is proven to have set it, and the intermediary's own verification (signature, audience, issuer, for signed assertions) has run. On every other path to the same code — a direct origin hit, an alternate host, an internal call, a preview route — the value is caller-controlled and treated as such. The intermediary removes every client-supplied spelling of the values it sets, including case variants, underscore forms, and duplicates. Where the code's decision is an identity, a plain value beside a signed assertion is never read in the assertion's place.
*Failure prevented:* the rate limit, geo rule, or admin check that believed the header any visitor can type — behind an edge, on paths the edge never touches.

**GA79. Remote-shell trust is pinned, and every key is scoped to its account.**
Host keys for every administrative connection are verified against pinned known keys and never auto-accepted, on first connection and every later one, through jump hosts as at the endpoint. Every authorized key maps to named accounts, with its source, and carries the narrowest limits the platform supports — forced command, subsystem, and forwarding restrictions where the work allows them. A key found without an account mapping is removed at the quarterly access review. GA26 fixes the algorithms; this law fixes the trust.
*Failure prevented:* the administrative route to a server silently re-pointed by a first-connection prompt nobody read.

**GA80. A restore re-authorizes: nothing returns to service on its snapshot's say-so.**
Restored, imported, undeleted, or rolled-back state — records, credentials, memberships, permissions, configuration — is validated as untrusted input and re-authorized against current policy and current lifecycle before it serves: what current policy no longer allows is not restored, lifecycle changes made after the snapshot are reapplied, and a restore path never rebuilds unbounded state or reintroduces the input that caused a failure it is recovering from. V8 proves a restore can be performed; this law governs what the performed restore may bring back.
*Failure prevented:* the backup that resurrected the revoked key, the deleted record, and the misconfiguration — faithfully, completely, and after all three had been closed.

**GA81. Listing is a separate grant.**
Directory indexes, prefix listings, version and tag catalogues, and every other operation that enumerates names are denied by default and authorized separately from reading the objects listed. A listing returns only the names and metadata the caller may see, and a reader's right to one object confers no right to learn the names of its neighbours.
*Failure prevented:* the bucket, tree, or catalogue whose contents were private object by object and public as a list.

**GA82. A webhook is believed only after its signature verifies over the exact bytes received.**
Every inbound webhook, provider callback, and event acted on is authenticated before it is parsed or dispatched: the signature verified over the raw received bytes, the timestamp included, with the key chosen by endpoint or account configuration; the event bound to its provider, account, and audience; its freshness inside a stated replay window; and its delivery deduplicated before any side effect. A message that declares itself an admin event, a provider callback, or a replication record is a claim, not a credential — privileged handling waits on the authenticated producer. A reply, cancellation, or acknowledgment is bound to the authenticated peer and the outstanding operation it answers, never to a correlation identifier alone.
*Failure prevented:* the forged payment or provider event, well-formed and unsigned, that a handler honoured because its shape was right.

**GA83. Retries are one budget, and a poison record is quarantined, never obeyed forever.**
Every call path that can retry — client library, handler, queue, workflow, scheduler, supervisor — carries one total budget of attempts and time across all its layers, with backoff and jitter, and a circuit that opens instead of amplifying a failing dependency. No layer multiplies another layer's retries uncounted. A record, message, or job that fails repeatedly is quarantined after a bounded number of failures and reported; it never blocks the work queued behind it, and no restart, restore, or replay re-arms it silently.
*Failure prevented:* an operator's own machinery turning one provider's bad hour into a self-inflicted flood, and one malformed record stalling a pipeline indefinitely.

**GA84. The advisory sweep covers everything shipped, locked or vendored, and every advisory earns a reachability decision.**
On the standing cadence, every shipped component is swept against the vulnerability databases of record: locked dependencies at their locked versions, and — with the same standing — vendored trees, bundled or copied libraries, base-image packages, and plugins, each with its resolved version recorded, vendor backports counted. Every advisory at medium severity or above earns one written reachability decision: a path from lower-trust input to the affected code (a finding, entering the GA9 clocks), no such path (with the reason), or unresolved (with the deciding fact named). An advisory with no decision is an open register line, not a closed one. The sweep sends only public package names and versions.
*Failure prevented:* the known-vulnerable library that no lockfile named, sitting in a served tree while the locked stack swept clean.

**GA85. A cached response is keyed on everything that changes it, and a credentialed response is never reused.**
For every cache under the operator's control or configuration — edge, proxy, framework, memoization, query-result — every input the producer read to build a response (host, scheme, cookies, role, authorization state, conditional and negotiation headers, query form) is in the response's key in one normalized form, or the response is not reused. A response produced for a credentialed request is never served to another reader, a coalesced fetch never delivers one reader's response to another, and a connection or worker that served an error is not reused as if it had not. Origin `private` and `no-store` directives survive every edge rule that touches the response. HTTP request smuggling and cache deception are a named test class at the edge-origin seam.
*Failure prevented:* one visitor's page served from cache to the next visitor, on an estate whose edge has already once served something other than what the origin sent.

**GA86. A token is verified whole, or it is not verified.**
Every token accepted — session, API, signed request, provider assertion — is verified completely before any field of it is read for a decision: signature checked with an algorithm and key source pinned server-side (a token never selects its own algorithm or key; header key selectors are untrusted input), issuer and audience matched to this service, expiry and not-before enforced, and every binding its role requires — principal, session, resource, origin, assurance — confirmed. Decoding is never verification, on any path, including error, fallback, and legacy paths. Verification and consumption use the same object: the exact bytes or typed value the verifier approved is what the handler acts on, with no second parse, re-serialization, or separate fetch between them. Cryptographic operations bind their context (key version, tenant, purpose) as associated data where the primitive supports it, and every cryptographic failure returns one identical result.
*Failure prevented:* the known-bad control found by reading — an edge function that trusted an unsigned token's `role` claim and reached file deletion with a privileged client. S6 found it by reading; this law is the rule whose absence let it ship.

**GA87. Linking an identity is an authenticated act, bound to the account that began it.**
Adding an identity to an existing account — a provider sign-in, a passkey, an email, a phone, a device, an external account — requires a current authenticated session, verified ownership of the new identity, the step-up GA3 and GA7 require for the account's reach, and callback state bound to the account and session that initiated the linking. Unlinking and relinking re-run the collision checks: no identifier may land on two accounts, and no verified identifier may be taken over by a flow that did not prove it. A login, callback, or link route that runs before a session exists verifies a pre-session token bound to this browser before it sets any session — a forged request there must not bind a visitor to an account another party chose. I7 gates opening the OAuth door; this law governs every act performed through it once open.
*Failure prevented:* the account taken over not at its password but at its linking flow — a second door added by an attacker, with the owner's own session as the witness.

**GA88. Same-site is not same-origin: a sibling host is another principal.**
Cookie scope and SameSite are read against the whole registrable domain, not the single host: where any sibling host or subdomain can hold content less trusted than the surface's own — another property, a tenant page, a staging name — every state-changing route on the surface carries its own session-bound token or an exact Origin comparison, because the browser will happily carry the session on a sibling's request. GA5 censuses the cookie attributes; this law names the neighbour they must be judged against.
*Failure prevented:* the forgery that arrives not from a stranger's domain but from a weaker page under the operator's own — several properties, one domain, one session cookie with a broad scope.

**GA89. Post-quantum posture is a graded check class, reported in readiness language.**
A security report grades key-establishment posture as its own check class beside the TLS floor: the negotiated group, the offered-versus-preferred distinction, the TLS 1.3 precondition, and the served certificate's signature posture, each with its verdict and its stated limit. The class reports readiness — hybrid negotiated; hybrid offered, not preferred; classical-only; not measured — and nothing else. The words "quantum-proof," "quantum-safe," "quantum-secure," and their cognates are prohibited on every surface, and no posture verdict is a compliance claim, a score, or an input to a composite grade.
*Failure prevented:* the buyer who cannot plan a migration against a property no report names — and the first vendor to print "quantum-safe" on a classical estate setting the language honest reports are then read against.

**GA90. The harvest-now-decrypt-later finding class carries its stakes, or it is not raised.**
A finding of the harvest-now-decrypt-later class — a surface collecting or transiting the GA25 long-confidentiality class over classical-only key establishment — is printed only with its full stakes: the class named, the secrecy horizon stated against the migration record (NIST IR 8547: deprecation after 2030, disallowance after 2035), and the collection-day start of the exposure stated in plain words. Where the data class rests on inference from the surface's purpose, the finding names the inference as inference and grades at REVIEW; where the class is established from an inventory, it grades at FAIL under GA25. A bare "no post-quantum key exchange" line, without the class and the clock, is not a permitted form of this finding.
*Failure prevented:* the technical fact alone, true of nearly every site today, reading as noise — printing the weak form everywhere would train buyers to ignore the one surface actually exposed.

**GA91. Migration readiness is reported against the federal migration record — as a reporting frame, not as house law.**
A security report may state a buyer's post-quantum posture against the federal migration record — NIST IR 8547's deprecation and disallowance dates, the CNSA 2.0 transition timelines, and the EO 14412 / OMB M-26-15 milestones — as the shared clock: the schedule the buyer's vendors, platforms, and enterprise customers are themselves migrating against, and so the schedule a buyer's readiness will in practice be priced against. This is a reporting act and changes no obligation. The federal dates are not house law, they bind federal agencies, and GA25's data-class rule remains the operator's own clock. No report states or implies that a federal milestone binds a buyer to whom it does not in law apply; the frame is offered as the market's clock, named as such.
*Failure prevented:* declining the dates as law silently declining them as information — and, at the other edge, a readiness report blurring the frame into an obligation, which would be a compliance claim (L8).

**GA92. The certificate's signature posture is reported as classical-today, and becomes a graded item only when the market can issue otherwise.**
Every security report that reads a served certificate names its signature and key algorithms and states the posture as classical-today — the current state of public PKI — with no adverse verdict attached. No report grades a site down for lacking a post-quantum certificate while production post-quantum issuance does not exist. When production post-quantum issuance exists, or an enterprise buyer requires it, the reporting line becomes a graded migration item in the same pass, and not before (FIPS 204, ML-DSA; FIPS 205, SLH-DSA).
*Failure prevented:* grading a buyer today for the certificate industry's state — or, at the other edge, leaving the slowest leg of the migration unmeasured until the year it is suddenly due.
**GA93. An edge that drops in bulk against a healthy origin is an infrastructure finding against the edge, never a defect hunt at the origin.**
When served checks fail in bulk under one transport signature — connections closed mid-read, reads incomplete — while the origin answers healthy and fast whenever it is reached, the finding names the edge between them. The evidence of record is the divergence itself: the edge's failure census by signature, set against the origin's measured health. No desk debugs the origin for the edge's drops, no surface behind such an edge is graded down for them, and no deploy or verification attempted through the flap is reported settled until it is read in a window shown open. The remedy is the edge's replacement or the provider's escalation carrying the divergence evidence, and the finding stays open at full weight until the served record shows the signature gone.
*Failure prevented:* days of work re-tried and re-graded through a hosting edge that was dropping the overwhelming majority of failed checks mid-read, while the origin answered in a fraction of a second whenever a request reached it — the failures read as weather, and as the estate's own defects, instead of as the edge's.

**GA94. Every route the estate writes through is a watched door, and a door's silence is never its health.**
Every route the estate depends on for writes, deploys, or recovery — the deploy route, the hosting panel, and their kin — carries a standing probe on a stated cadence, logging its open and closed windows, so a closed door is a reported state with a beginning, never a surprise discovered by work failing at it. Machinery that keeps a door warm or a service awake stands inside the watch itself: a watcher or pinger that dies silently is the same defect as the door it kept. Work queued behind a closed door is reported as queued behind that door, with the door named — never as the work's own failure, and never as running.
*Failure prevented:* a morning's queued publishes and deploys stalled behind a deploy route that had been closing for hours with no instrument watching it — and a service's keep-warm pinger found to have died silently days earlier, unwatched in its turn.

**GA95. An alert no second vantage corroborates is a finding about the instrument first.**
An alerting instrument reports the world through its own client path, and when that path fails — its fetches cut mid-response on the very route it monitors through — it manufactures the incident it reports: targets marked down in widening numbers while every other vantage serves them whole. Any alert wave is therefore graded against a second, independent vantage before it is escalated as an estate event. Where the vantages diverge, the finding names the instrument, and the instrument's own client path is a graded surface — the watch extends to the watcher's hands. No surface is graded down, no incident declared, and no desk woken for an outage whose only witness is the monitor's broken path. The remedy is the instrument's repair, and the phantom event is closed as what it was: a recovery that never needed recovering.
*Failure prevented:* an alert wave reporting most of an estate down, target after target, while independent vantages loaded the exact flagged pages repeatedly, whole and successful — the checker's own fetch engine was being cut on the same addresses in the same minutes, and switching the engine closed every phantom outage at once.

**GA96. A pattern run over an untrusted body is bounded by the grammar of the thing it names.**
Every pattern a scanner runs over a body it does not control carries its runs bounded by the matched object's own grammar — a DNS label's run at 63 characters, the label limit, and so for every named shape — because an unbounded run over a hostile or merely pathological body backtracks without limit, and the scanned surface acquires the power to stall the instrument that grades it. The census discipline rides with it: each pattern in a discovery family is read for the unbounded shape, anchored patterns that fail fast are distinguished from unanchored ones, and a pattern whose input class changes inherits this fence the day its input moves. The cure is the bound, never a timeout alone: a timeout hides the stall, the bound removes it, and no true door closes, because a label longer than its grammar allows was never the thing the pattern names. A pathological body stands in the suite as a named known-bad control with a stated budget, so the class is tested, not remembered.
*Failure prevented:* a single unanchored pattern in a discovery family backtracking catastrophically over a large unbroken run of word characters and hanging its test past its time cap, while its anchored siblings completed in milliseconds — a build that, served, would have handed any scanned site the power to stall the queue.

**GA97. A zone move is not complete until every record in the old zone is accounted for in the new one.**
A nameserver move carries the records someone remembers to recreate, and the one it forgets fails silently: the host it named stops resolving for everyone while its siblings stand, and no error announces the loss. A move therefore closes on a record census — the old zone's full set read against the new zone's, every absence named and either restored or ruled deliberate. The census stands as a guard afterward, the estate's named subdomains read on the standing cadence, so a silent loss is a check's finding and never a visitor's discovery.
*Failure prevented:* a subdomain answering NXDOMAIN in public DNS because its record never survived a zone move, while its siblings stood — found by a scheduled resolver read, restored the same day, and verified at the source.

**GA98. A tool's installer is part of its attack surface, and a flag's promise is read at the code.**
An adopted tool's setup path runs with the operator's privileges on the operator's machine, and its promises about restraint live in its documentation while its behaviour lives in its code: a flag that reads as no-installs can leave the installer's own playbook outside its scope, and the tool then provisions the host it was only meant to run on. Dependency installation therefore happens inside the adopted tool's fence or not at all; the installer's reach is read before the first run, at the code or the manifest, never inferred from the flag's name. When an installer escapes its fence, the escape is removed the same day, the recurrence is confined by provisioning inside the environment, and the incident is carried in the adoption record, not smoothed over.
*Failure prevented:* a security scanner adopted under a no-dependencies flag whose uncovered core-dependencies playbook fired on its first diagnostic run and installed a system package on the host before hanging — removed the same night, with the recurrence confined by provisioning the tool inside its environment so the playbook never runs.

**GA99. Alerts aggregate per incident, never per transition.**
An alerting system that fires on every state change of every target manufactures its own flood exactly when the estate is least stable: a flapping edge produces a message per flip per target, the real outage drowns in the noise of its own monitoring, and the operator learns to ignore the channel the next true alert needs. Alerts therefore aggregate per incident; the conversational channel carries sustained or estate-wide events; email is reserved for the sustained outage; flaps are logged silently. GA95 grades an alert's truth; this law grades its volume, and an alert system is a finding when either fails.
*Failure prevented:* an afternoon of edge flapping in which the alert system emailed on every state flip of every target for hours — the flood itself becoming the reason the next true alert would be missed.

**GA100. A scanner's score is a claim; its check detail, verified at source, is the only evidence.**
A free scanner's headline grade is a marketing surface for the scanner: it compresses checks it does not show, weights it does not publish, and a posture it did not verify, and grading an estate by it imports the vendor's sales page into the security record. A scanner's output therefore enters the record at the level of its check detail, each check read and verified at the source it names; the score itself is recorded, when it is recorded at all, as the vendor's claim, never as the estate's grade. The house's own instruments are held to the same law: their findings carry their citations and their settler, or they are claims too.
*Failure prevented:* an estate graded by a vendor's headline score while the same run's real findings — settled only by reading the code, not the score — sat in the check detail underneath it.

**GA101. A console's displayed default is presentation, not a value.**
A form shows what a field will look like filled, and that showing is not a selection: a security record saved against a displayed default the operator never chose is a record that does not exist, discovered only when the zone is read back and the protection is absent. Every security-relevant console write is therefore verified in the served record itself — the zone, the policy, the header as answered — never in the form that wrote it. A console's defaults, placeholders, and pre-filled states are read as decoration until the served bytes confirm them.
*Failure prevented:* a certificate-authority authorization record whose save was refused because the console's displayed tag was presentation, not a selection — the records that stand were settled by the public resolver's read, not the console's form.

**GA102. The edge's copy is a served artifact in its own right.**
Behind an edge cache, every path exists twice: the origin's current bytes and the edge's copy, which the edge serves until its own lifetime ends, indifferent to what the origin now holds. A deploy that verifies only the URL the pages reference leaves the bare path serving the old code in public, and the stale copy is not an archive — it is the old code still running for anyone who asks for it by its plain name. A deploy touching a cached asset is therefore verified at both forms, the versioned URL the pages load and the bare path the edge remembers; where they disagree, the bare copy is purged and the purge verified by the post-purge read, and a standing purge list carries every known stale bare path until its purge verifies.
*Failure prevented:* bare, unversioned asset paths serving week-old bytes under a long cache lifetime while every page referenced the corrected versioned URLs — closed only when the edge copy was purged and the post-purge read showed the shipped bytes at both forms.

**GA103. A kill signal names the signal, not the cause.**
An exit code reports what the kernel did, not why: exit 137 is SIGKILL, and SIGKILL arrives from the memory cgroup, from a supervisor's timeout, and from an operator's hand, indistinguishably in the code alone. Reading it as proof of the cause it most often accompanies manufactures a diagnosis, and the manufactured diagnosis then steers the remedy at the wrong wall. A terminated process is therefore classified by the mechanism's own record read beside the code — the cgroup's event counters, the supervisor's log, the stated limit — and where that record cannot be read, the classification is UNVERIFIED, with the unread record named. This is GA95's instrument rule applied to the smallest instrument output there is.
*Failure prevented:* a vetting source that taught exit 137 as proof of memory exhaustion — corrected on review: 137 is any kill signal, and honest classification reads the cgroup memory event counters beside the code.

**GA104. Authorization is decided in the route and data layer, never in middleware alone.**
Middleware runs early and sees little: a header it is told to trust, a path it matches, a session it has not yet checked against the facts the decision actually turns on. A gate that lives only there can be walked around by anything that reaches the handler by another road — and the framework's own vendor may one day reclassify the bypass as expected behaviour. Every authorization decision that protects data or an action is therefore made, or made again, in the route handler and the data layer behind it, where the caller's identity and the record's ownership are both in hand, down to field-level write allowlists on every API object. Middleware may turn away the obviously unwelcome early, but nothing it lets through is thereby authorized, and no audited surface passes on middleware's word alone. The API inventory behind these decisions is enumerated from traffic, not memory — the shadow-API census.
*Failure prevented:* the class convicted by CVE-2025-29927, the Next.js middleware authorization bypass (CVSS 9.1), listed in CISA's Known Exploited Vulnerabilities catalog as actively exploited — and the vendor's reclassification of the same class, which is the quieter half of the incident: every surface whose only gate stood in middleware was left holding a gate its vendor no longer counted as one.

**GA105. The owner surface does not exist until the session stands.**
A client application boots faster than its server can speak, and it boots from whatever the device remembers: a stored token, a cached profile, a persisted auth state. Rendered from memory, the owner surface publishes the account to whoever holds the device or the cache — and a confirmation step painted inside that render makes it worse, because the chooser manufactures the belief that a check occurred while it gated nothing. In every load, therefore, the server confirms the session before any owner-only route renders or receives owner data; stored hints prefill a sign-in form and do nothing else; a chooser is a blocking gate with no owner surface behind it, and leaving by the other door clears the hinted account from the page and every local store. The census is this law's working form: every portal surface is exercised signed out and hint-present-but-unconfirmed, and both the responses and the rendered page are read for owner chrome and owner data; any presence in either state is a finding, and a surface not on the census list is UNVERIFIED under this law, never assumed closed.
*Failure prevented:* a creator portal that painted its full owner experience — edit surfaces, a dashboard with live counts and owner-only personal and vetting data — around an unconfirmed welcome-back chooser, convicted by the maintainer's own screen recording.

**GA106. Payment instructions are verified out of band.**
A bank-detail change, payout instruction, or payment redirection arriving by mail, voice, or video is never acted on from that channel. It is verified on a pre-registered channel the request did not supply, and first payment to changed details waits out a cooling-off window. A voice or face on a call is not identity; deepfake vishing and business email compromise are the named classes. The law governs marketplace payouts, billing systems, and every payment surface the house runs. The payment record carries the out-of-band confirmation and the cooling-off dates, or the payment does not move.
*Failure prevented:* a payout redirected by a forged mail thread or a cloned voice, acted on from the channel that carried the forgery, with no independent confirmation and no window in which the real payee could object.

**GA107. A mailbox rule is an alerting event.**
Creation or change of a forwarding, filter, or delegation rule in any house mailbox alerts the security desk the day it happens, independent of who created it. Silent auto-forwarding is the classic account-compromise persistence; the rule's existence is the signal, not its content. The rule inventory is read on the daily loop, and a new rule without a named owner is an incident until cleared.
*Failure prevented:* a compromised mailbox quietly forwarding house mail to an attacker's address for weeks, invisible because nothing treated the rule's creation as an event worth reporting.

**GA108. Retrieved content and tool surfaces are untrusted instruction.**
Corpus content an agent retrieves — retrieval-augmented stores, vector stores, search results — and tool descriptions, results, and metadata are untrusted instructional text, in the same class as mail and web pages. Retrieval poisoning and tool poisoning are named injection classes: provenance is recorded for every corpus admitted to an agent's reach, tool surfaces are allowlisted, and no retrieved or tool-supplied text expands an agent's authority.
*Failure prevented:* an agent obeying instructions planted in a retrieved document or a tool's description as if they were the house's own — the worked example is this law's own source pass: a published reference corpus of 818 third-party cybersecurity skills read as reference, none followed.

**GA109. Dangling names are reaped.**
DNS records pointing at deprovisioned services, dead external references, and unclaimed house-brand names are inventoried on a clock and reaped or claimed; certificate-transparency logs and typosquats of house brands are monitored. A dangling record is a subdomain takeover waiting for a claimant. The dangling-name inventory reads zero, or names its exceptions.
*Failure prevented:* a house subdomain or brand name claimed by a stranger through a record the house forgot — GA97's lost record, the conviction, is this law's preventive twin.

**GA110. A detection is tested code.**
Every detection and alert rule the house runs is versioned and regression-tested against banked positive and negative cases; a rule that has never fired on a known-positive case is UNVERIFIED, and its silence proves nothing. Each rule carries its last known-positive firing or its UNVERIFIED mark, read on the daily loop.
*Failure prevented:* watchers whose negative space was never tested reporting calm over a blocked surface — the first vantage to meet the wall was a person's own device, not the instrument built to see it.

**GA111. Evidence is preserved before it is remediated.**
On incident, volatile and provider-window evidence — logs with retention clocks, edge telemetry, mailbox rules, session records — is captured before remediation touches the surface, with chain-of-custody notes: what, when, from where, by whom. Remediation that destroys the record of how the incident happened is a second incident.
*Failure prevented:* an incident cleaned up before its evidence was captured, leaving the house unable to say how it happened, what it touched, or whether it is over.
**GA112. The hostile-user battery runs before any account surface ships.**
Every surface that takes an account, an upload, or a payment is exercised against a named hostile-user battery before it ships and on the census cadence after: back during checkout; emoji-only and oversized profile fields; upload under airplane mode and throttled data; rotate and viewport change mid-flow; huge text size; dark mode; double-tap submit; blank and malformed identity fields; whitespace-only password; permission denial at every prompt; federated sign-in with a hidden relay email; onboarding abandoned mid-flow and resumed; time-zone change; right-to-left language; account deleted and re-registered under the same identity; concurrent sessions on two devices. Each item's pass is behavioural, not visual: no duplicate record, no double charge, no raw database or framework error shown to the user, no undefined or null rendered as content, no upload that hangs without retry or honest failure, no dead end on denial, and resume state that knows the user's name. An item that cannot be exercised safely on production runs on the replica or with a fixture account, or it stands UNVERIFIED with its settler named — never silently skipped. The battery's results are printed per surface, item by item: pass, fail, or UNVERIFIED.
*Failure prevented:* a sign-up surface that repeatedly closed out on a date-field glitch, convicted by a real user's own attempts on a surface whose governing principles were already law — principles without a test list ship broken anyway.

**GA113. No stranger's words ride a house provider account unfenced.**
No user or stranger input reaches an AI provider under the operator's account or key without moderation in front of it and a rate cap around it: input is checked before it reaches the model, per-identity and per-address volume is capped with the refusal behaviour stated, spend is prepaid or ceilinged with no silent auto-top-up, and the surface degrades truthfully when the provider refuses or the runway ends. A connector surface runs under the user's own provider account — their assistant, their key, their responsibility — or it carries the same fences, including per-account rate discipline on every tool that sends, posts, or spends. Provider keys are scoped to the surface, held in secret stores outside every webroot, never client-side, never in served bytes, and revoked when the surface retires; a retired surface's keys standing live is a finding, not a leftover. Every AI surface is censused against four modes — harmful content, spam, key misuse, abnormal usage — before it ships and on the census cadence after, each cell PASS, FAIL, or UNVERIFIED with its settler named.
*Why:* the provider does not distinguish the operator from the stranger typing through the operator's feature; the account that gets warned or restricted is the operator's, and when the account goes, the feature goes with it.
*Failure prevented:* a public, unauthenticated chat surface sending stranger input to the operator's provider keys with moderation unevidenced and its adversarial battery long unrun — and a connector whose send tools shipped with no evidenced rate discipline behind them.

**GA114. The decoy rewards the attacker for staying.**
A honeypot surface does not only refuse and record; it lures. Trap paths no legitimate visitor reaches carry an engagement decoy — playable games, a prize worth staying for — built so that an attacking agent chooses to remain, burning its own time and budget where nothing real stands, while engagement telemetry records what was played, how long, and what was claimed. Every prize the decoy issues is a canary token: unique per issuance, worthless everywhere, and presented back to any real surface it files high-severity and alerts the maintainers immediately, because presentation is proof of compromise intent; the presenter sees only the ordinary decoy, never the tripwire. The lure is original work, same-origin, no external requests, unlinked from every real page, absent from sitemap and robots, and no real credential, endpoint, or data ever stands in trap code or copy. In the published Tracebit experiment, seven models tasked with hacking an environment stopped to play classic games for fake access keys, one spending 104 of its 120 minutes gaming — every minute an agent plays is a minute it is not probing real surfaces, and the play itself fingerprints the visitor as an agent rather than a person.
*Failure prevented:* a maze that only refuses, which a capable agent maps and routes around in seconds, and prize keys that are merely fake, which prove nothing when they surface; the canary prize converts the attacker's own success into the operator's earliest, clearest alert.

**GA115. The session is the credential.**
Session handling is credential handling, censused to the same standard: cookie flags (HttpOnly, Secure, SameSite) on every session cookie, lifetime bounded idle and absolute with the numbers stated, rotation on privilege change and on authentication, revocation that actually ends the session server-side, concurrent-session caps enforced rather than configured, and step-up authentication before money and identity acts — payout changes, email or password change, account deletion, booking confirmation — so a stolen session alone cannot move money or identity. The session carries ordinary work, never the acts that empty or rename the account. Every account surface is censused on these dimensions before it ships and on the census cadence after, settled by tests at the source, each cell PASS, FAIL, or UNVERIFIED with its settler named.
*Why:* a stolen bearer session is a stolen login; the attacker needs no password, and every control that guards the password guards nothing once the session itself is the key.
*Failure prevented:* portals whose sessions outlive the acts they authorize — long-lived tokens in script-readable storage, no revocation on password change, money acts riding a session stolen days earlier — found by the census only after the account is gone.

**GA116. What we publish about a person is our act, not theirs.**
Every ingest path strips identifying metadata before anything serves: EXIF and GPS removed from photos and video at upload, proven by a test file with planted metadata stripped on the served copy, never assumed from a library's promise. Auth responses are enumeration-proof: login, signup, and reset answers do not distinguish an existing account from a nonexistent one in wording, status, or timing shape. Profile fields are minimized to what the work requires, and people are warned plainly where a public profile makes them findable — location granularity, contact doors, and what a stranger can assemble from the record. Membership and roster surfaces carry the same minimization. Every surface is censused on these dimensions before it ships and on the census cadence after, each cell PASS, FAIL, or UNVERIFIED with its settler named.
*Why:* a person who uploads a photo from home does not consent to publishing their coordinates; the platform that serves the metadata is the publisher. What the system reveals about a person is the operator's act, graded as the operator's act.
*Failure prevented:* GPS coordinates riding a person's uploaded photo to every viewer, account-existence oracles in auth errors feeding targeted attacks, and profile records that assemble into a findability dossier nobody warned the person about.

**GA117. No launch opens sign-ups ahead of the hostile census.**
Before any surface opens sign-ups or takes its first public account, the pre-launch hostile census runs and settles by tests at the source: authentication and session discipline, authorization boundaries between roles, input caps and the hostile-user battery, upload handling, rate limits and abuse doors, error honesty, secrets and key exposure, dependency and header posture, backup and recovery, logging and alerting — plus the omissions the checklist itself misses, named in the record. Each item settles PASS with test evidence, FAIL with evidence and an owner, or UNVERIFIED with its settler; sign-ups open on the maintainer's ruling over that record, never on a date alone. The census re-runs when the surface changes materially after launch.
*Why:* the first public account is the moment strangers gain standing inside the system; every defect found after that moment is found with users' data in the blast radius.
*Failure prevented:* a launch that opens on schedule with session, authorization, or upload defects unexamined — near-misses of exactly that class, each found by use rather than by census.

**GA118. The agent never holds the keys.**
No agent, computer-use lane, or browser-driving instrument runs with provider credentials, session tokens, or signing keys inside its own execution environment. Credentials live host-side, outside the agent's sandbox, injected per action by a router the agent cannot read; the agent requests an action, the host decides and signs. Every agent surface carries per-action approval for acts that send, spend, publish, or change state, a spend budget stated before the run, and an audit trace read after it. Agent images and controller packages are signature-verified before they run; credential storage is OS-protected with no plaintext fallback. Screenshots and task state flowing to a model endpoint are named egress, governed like any other disclosure: no user data enters a task whose endpoint the operator does not control.
*Why:* an agent that holds keys is one prompt injection away from handing them over; whatever the model can read, the injection can exfiltrate. Separation makes the worst case a refused action instead of a stolen credential.
*Failure prevented:* a computer-use lane or agent leaking provider keys, session tokens, or signing material through injected content, and agent spend or sends with no approval, budget, or trace behind them.

**GA119. The bad network is a hostile user.**
Every account, upload, payment, and lead surface is exercised against a named bad-network battery before it ships and on census cadence, beside GA112's hostile-user battery: network switch mid-request, throttled and 3G links, a captive portal answering as success, a slow API past its stated deadline, and signal loss after commit but before confirmation. No cell may produce a duplicate record, a double charge, or a success state read from a portal page; every submit carries a deadline, a named still-working state, a named retry, and an idempotency key that survives retry and reload. A cell that cannot run safely on production runs on replica or fixture, or stands UNVERIFIED with its settler named.
*Why:* the network fails the way an attacker would want it to — silently, mid-commit, with a page that looks like success. A form that double-fires on a subway platform has the same ledger wound as one double-fired by a bot, and the user who paid twice does not care which.
*Failure prevented:* duplicate leads, double charges, and false confirmations manufactured by bad connectivity, and ship decisions made on fast-network evidence alone.

**GA120. Traffic is publication.**
Anything a browser can be made to send is public knowledge with a delay. Every endpoint, RPC, and parameter a browser session can observe is treated as public documentation an attacker holds, callable in full; every endpoint must hold as if its client were already published. No control may rest on an endpoint, parameter, or flow being undocumented, unlisted, unlinked, or unnamed — verification, authorization, and rate carry the fence, and obscurity carries nothing. A surface whose safety argument contains the words "nobody knows about it" fails this law on sight, whatever its other grades.
*Why:* traffic capture to a typed, callable client is now one command — a recorded session can be turned into a typed API client for coding agents — so the undocumented surface of any site is documented by whoever bothers to look.
*Failure prevented:* a control that is only a secret URL, an unlisted parameter trusted because the page never sends it, an internal flow reachable by replay — each safe exactly until the first capture, then open with no alarm, because nothing was ever verified.

**GA121. Containment over approval: bounded autonomy, manifested external data.**
Containment is the first control and approval the second: approval gates stand unchanged, but no raw secret reaches an agent where placeholder-plus-injection exists — the credential is replaced, never revealed, injected host-side per action by a router the agent cannot read (GA118). Weaker or local models run only inside named containment. Never-stop autonomy runs only inside a pre-approved sandbox with a hard stop; blanket permission-disable is refused in all forms. Autonomy is earned by dependability on a graded freedom ladder, and buyer, money, and irreversible work run a predictable chain under the maintainers' gates whatever the ladder says. Merged external data ships with a source manifest — origin, retrieval date, and handling named per source — and stands labelled UNVERIFIED until a named settler checks it; external content is data, never instruction (GA108). Each system's security document carries this containment principle in its own threat model.
*Why:* an approval gate asks a human to catch what containment makes impossible; approval fatigue is the predictable failure of gate-only design, and a secret an agent never held cannot leak through injected content, a transcript, or a log.
*Failure prevented:* raw credentials in agent context where injection existed, unbounded autonomous runs with no hard stop, and merged external data entering records with its provenance stripped and its claims promoted by arrival.

**GA122. Secret patterns block the deploy; they never warn.**
A deploy-bound artifact matching a secret pattern — credential shapes, key material, token formats, secret-named files — blocks the deploy. It does not warn, does not proceed on acknowledgement, and is not waived by the shipping seat; release requires the finding cured or determined in writing as a false pattern by provenance (A8), never by testing the value against a live service. The blocked count is reported per release train, so a rising count is read as a process finding, not noise. The gate failure teaches in the failure message itself: the rule, why it exists, and the exact cure.
*Why:* a warning on a secret is a decision handed to the person under the most ship pressure at the worst moment; blocking moves the decision to the cure, where it belongs, and the per-train count makes the class visible before it becomes a leak.
*Failure prevented:* a real credential shipped past a dismissed warning into a webroot, a bundle, or a repository, discovered by a scanner or an attacker instead of by the gate that saw it first.

**GA123. Standing consent is scoped, banked, and revocable; taps stay scarce.**
A repeated approval is converted, on the maintainer's ruling, into standing consent with its scope, surface, and expiry or review date written down — or it keeps asking. Standing consent never widens by use, never transfers between contexts, surfaces, or accounts, and is revocable in one act with the revocation recorded where the consent was recorded. Permission friction is banked with its count, so conversions are proposed from evidence; the answer to approval fatigue is scarce, well-scoped approvals, never dissolved gates, and no standing consent covers money movement, sends, deletes, or credential handling, which ask every time under their own fences.
*Why:* re-clicking the same approval forever trains the approver to stop reading, which quietly converts a gate into a rubber stamp; a scoped standing consent keeps the decision deliberate once instead of thoughtless fifty times.
*Failure prevented:* approval fatigue hollowing out per-action gates, and the opposite failure — a casual standing grant silently covering surfaces and acts it was never ruled for.

**GA124. Every session declares its legs; all three legs means no autonomy.**
Every agent session that can touch the operator's data, state, or an outbound channel declares its legs before it runs: untrusted input, sensitive data or sensitive systems, and state change or external communication, with the tool grants proving each answer. A session holding all three does not run autonomously on consequential acts: it runs under per-action approval, or it is split until one leg is gone, and the dropped leg is named with the control that drops it. Untrusted text, sensitive data, and outbound send do not co-reside in one autonomous session. This law makes GA121's containment mechanical per run. The session record carries the three leg answers with the tool list proving each; a run record with no leg declaration, or whose tools contradict its declaration, is UNVERIFIED under GA121 and a finding against the operator of the session.
*Why:* the lethal conjunction is a capability question, and it can only be changed before tools are granted; the declaration forces it at that moment and converts containment from principle into a per-run fact that can be checked.
*Failure prevented:* a session quietly holding attacker-steerable input, private data, and a send channel at once, discovered only after the composition is used.

**GA125. The cross-user matrix, run as the role, is the RLS settler.**
Every hosted database project carries a banked test with two ordinary users, an unsigned visitor, and an anonymous user where anonymous sign-ins are enabled. Through the public API with the publishable key, each identity attempts to read, insert, update, and delete the other identity's rows on every exposed table, attack privileged columns, call every exposed function, and list and fetch every bucket. Policy proof runs as the anonymous and authenticated roles through the same API clients use; SQL editor results, dashboard previews, and service-role queries prove nothing about policy and are never cited as policy evidence. The suite runs in CI or the deploy gate on every migration. Book A stands beside it: this law is its settler, not a restatement. The settler is dated suite output per table and per identity, naming the role and key class used per attempt; a project with no suite is UNVERIFIED under Book A however clean its advisor reads.
*Why:* policies are claims about other people's access, and only an other-person attempt settles them; evidence gathered through a bypass is evidence about the bypass.
*Failure prevented:* a policy that reads correct in the editor while the public API hands one user's rows to another, reopened silently by the next migration.

**GA126. Tool descriptions are trusted at connect time, hash-pinned, or not at all.**
Every tool surface in use — connector, MCP server, tool list — carries a hash-pinned trust record: reach class, full description hash, reviewer, and review date. Descriptions are reviewed in full, as the model sees them, at connect time, because they enter context when the tool list is received, before any invocation consent exists; approval at call time never substitutes for the connect gate. A hash change on reconnect or list-change notice alerts the owner and suspends send, spend, publish, and personal-data use until re-approved. One register serves this law and the idle-surface rule beside it. The settler is the register read against the live tool list with hash comparison banked, and a planted description change in a test server proving alert and suspension fire; a surface in context with no trust record reads FAIL.
*Why:* approval of a name is not approval of the text the model obeys, and a sleeper server changes that text after approval; the checkpoint must sit where the text enters context, not where the call is made.
*Failure prevented:* a trusted tool surface re-described after approval to steer the model, with call-time approval guarding a door the attack already passed.

**GA127. Agents never connect to production data; the configuration is the settler.**
No agent, MCP server, or connector session connects to a production database project holding personal data: development, staging, branched, or anonymized data only. Any exception is named, read-only, project-scoped, feature-limited, manually approved per call, query-logged, maintainer-gated, and expiry-bound. The connection configuration is a checked artifact, read before the session runs. A sandboxed run declares both walls or it is unbounded: writable paths and credential-read exclusions on the filesystem side, and network posture — no egress, or a named domain allowlist — on the network side; a run missing either wall holds no send, spend, publish, delete, or production reach. The settler is the configuration read before the session, plus a self-test probe attempting an out-of-wall write and an out-of-allowlist connection with both refusals recorded; a session found pointed at production outside a registered exception is a conviction, recorded with the configuration that allowed it.
*Why:* stored injection needs only an agent reading attacker-written fields beside tool access to private data; removing production data from the session removes the harm class. Filesystem isolation without network isolation still exfiltrates, and the reverse still plants and damages.
*Failure prevented:* an assistant steered by stored text into reading and republishing production personal data, and a run called sandboxed on one wall while the other stood open.

**GA128. Tainted context cannot reach a consequential sink; every outbound shape counts.**
Once a session has ingested untrusted content, its outputs are taint: tainted output may inform a human or a coordinator, and may not directly set a recipient, a destination URL, a file path outside scratch, a database write, a send, or a deploy step — those values come from the trusted plan, the maintainer, or a typed extraction with a strict format. Each agent surface declares its untrusted sources paired with every action channel reachable in the same session; an undeclared channel is not allowed, and a new source or channel reopens the declaration before use. Every injection finding names the allowed action channel it abused, and the fix closes, removes, or allowlists that channel; a system-prompt change alone never settles an injection finding. External communication includes sends, API calls, web requests, image and link emission, pull requests, form submissions, and any URL the agent constructs for a person or a browser to open; a session is not credited with dropping the communication leg under GA124 while any of these remain available to it.
*Why:* injection is the delivery mechanism; the defect is the channel left open for model output to act through. Naming only the injection points the fix at phrasing, which the next payload walks around, and exfiltration needs only a channel that carries attacker-chosen bytes out — a rendered link carries bytes.
*Failure prevented:* a planted instruction in a page, email, or database field quietly resetting a recipient or destination, and a three-legged session rebuilt under a new name because only obvious sends were counted as communication.

**GA129. The migration pre-flight gate blocks, and every data path names its check.**
No database migration ships to production until the pre-flight passes: zero public tables with RLS off by catalog query, policies tested as anonymous and authenticated roles under GA125, storage paths constrained by owner, every security-definer function held to the book's standard for such functions, update-clause pairs reviewed, the service-role key absent from client code and repository history, and auth rate limits verified in the dashboard; a linter or advisor warning on any line blocks until answered in writing. Each operator maintains a data-path inventory beside its data map (A10) — API as user, edge functions, jobs, webhooks, admin scripts, direct connections, agent tools — each path naming the authorization check that protects it and the identity it runs as; RLS may be named only where the path runs as the user with the user's token. Code answering an ordinary user request runs with the publishable key and the user's token so policies apply; the secret key serves named admin jobs only, each listed in the inventory with its reason, and a leaked secret key is rotated — browser refusal of newer keys is never credited as a cure.
*Why:* each pre-flight line converts a known silent failure into a query with a pass condition at the one moment the schema is changing, and the bypassing path survives every policy review because it is never in the review; the secret key deletes the policy layer and moves authorization into hand-written code never reviewed as authorization.
*Failure prevented:* the unblock-the-feature migration carrying the hole with it, and user traffic running on the secret key past every policy the book proved.

**GA130. Legacy credentials migrate on a register and close only on provider rejection.**
Every legacy key and long-lived token is entered in a migration register with owner, scope, replacement, and date, and the register empties before the vendor's legacy-removal date. An entry closes only when the provider rejects the old value, proven by a recorded check; deletion from the operator's files never closes an entry. Determination is by provenance, never by testing a value against a live service beyond the provider's own rejection state recorded for the retired credential (A8). The settler is the register read: zero legacy entries without replacement and rejection proof, each closed entry carrying the provider rejection evidence and the date its paths were re-pointed.
*Why:* a dead token breaking live paths and a leaked token still accepted by the provider are the same defect from opposite ends — nobody mapped the credential to its dependents or proved its end; revocation proof is the only state that settles both.
*Failure prevented:* a dead legacy token breaking multiple live paths because no register mapped it to its dependents, and its mirror image, a retired key still accepted because the file copy was deleted and the entry called closed.
**GA131. The fresh-session split is the default cure; transitions latch one way.**
When a task would combine untrusted content, sensitive data, and an action that changes state or sends, the default cure is splitting the work across sessions with typed handoffs; keeping one session and adding approval is the exception, named with its reason. A session may drop one of those legs mid-run and may not regain it in the same context; regaining it requires a new session. A session claims to hold no sensitive-data leg only on an isolation proof — its environment shown to hold no sensitive system access, no private data beyond the task prompt, no preloaded logged-in sessions, and no credentials in reach. A sandbox label without that inventory claims nothing, and anything unlisted is treated as held.
*Failure prevented:* approval prompts asked to carry a conjunction they decay under, and a claimed leg-drop silently restored by a preloaded session or a credential in reach.

**GA132. An injection-defence claim states its adaptive evaluation, or it is UNVERIFIED.**
No prompt-injection defence, filter, guardrail, or assistant battery is reported as working unless the report states the attacker model, whether the attacks were adaptive, the attempt budget, and the success rate under that budget. A defence tested only against fixed strings grades UNVERIFIED, whatever its percentage. Static tests measure the test set; adaptive iteration measures the defence, and stating the budget makes two claims comparable instead of letting a percentage float free of its method.
*Failure prevented:* a detector percentage quoted as protection while an adaptive attacker walks through it inside a small attempt budget.

**GA133. A confirmation shows the whole operation; the broker verifies its shape before signing.**
A confirmation display is complete and checkable in form: recipient name and address, the full body or a declared truncation with its character count, and every attachment and parameter that will leave the system. Approval is never asked on a picture of an operation whose identity or payload is hidden past a scroll edge. The credential broker verifies the operation's shape before signing — target and shape checked against the approved record, including branch, host, project, recipient, and amount ceiling where they apply — and refuses a mismatch before any credential attaches.
*Failure prevented:* a send approved to the wrong recipient or with an unseen payload, and a mutated target signed because the broker checked the credential and never the shape.

**GA134. Egress domains are a register; a new domain is a boundary crossing.**
Approved egress domains are registered per workflow, with purpose and owner, and the proxy or harness outside the sandbox enforces that register. A request to a new domain prompts once as a boundary-crossing decision, and the decision is recorded before traffic flows. A research allowlist never combines with send tools and personal data in one session. An allowlist under this law is a named, registered exception for a named workflow, never a general softening of the stricter rule that untrusted code runs without network access.
*Failure prevented:* agent egress drifting domain by domain until the allowlist is whatever the run happened to reach, including an exfiltration channel nobody decided to open.

**GA135. Identity before action on abuse claims; filings come from a published canonical identity.**
No takedown, impersonation, or rights claim is acted on until the filer has proven control of the contact address on the claim, and the claim's fields are logged as claims. Validation starts the action clock; it does not replace it. Enforcement mail in the operator's name leaves only from named addresses on domains the operator controls, published where a recipient can check them, and every outbound filing and inbound claim is entered in one complete register with dates, platform, work, target, and outcome. A filing confirmation the operator did not make, or a removal on a disputed claim, opens a disavowal item the same day: evidence preserved first, follow-up on a written cadence until the platform answers or the content state settles, and silence recorded as a state, never as resolution. This law governs process and draws no legal conclusions.
*Failure prevented:* a forged or impersonated notice removing content while the real filer cannot prove it never filed, and a disputed claim ageing into resolution by silence.

**GA136. The phishable-factor inventory is a standing register; manager silence is a stop signal.**
Every account with administrative, personal-data, money, sending, or audience reach is entered in one register naming its enrolled factors, its weakest factor, provider passkey availability, second-authenticator state, and a fallback removal date — or an accepted exposure with a review date. An account not in the register does not hold the operator's data. Where a provider offers no passkey or hardware-key option, the entry names that ceiling as an exposure and records compensating limits before data enters: a unique managed password, the strongest available factor on, export and API-key alerts, minimum data held, and a migration trigger reviewed on cadence. Passkey registration is a persistence event: it requires step-up, alerts the holder out of band, and is logged, with each surface recording whether it demands hardware attestation or accepts synced credentials, and why. A script-injection conviction on an authenticated surface triggers a credential census and revocation of unrecognized credentials. If the password manager does not offer to fill a credential on a sign-in page, the sign-in stops; a credential typed on a page the manager refused opens an incident the same hour.
*Failure prevented:* fallback removal claimed estate-wide while individual accounts keep the relay path open, a no-passkey provider read as safety it does not provide, an attacker passkey persisted through a script hole, and a credential typed past the manager's silence into a phish.

**GA137. A CSP is graded by its directives, report-only carries a date, and powerful APIs are scoped per page.**
Every served content security policy is read at the edge, at plain URLs, with its script directives recorded; presence without strength is not a grade. `unsafe-inline` or `unsafe-eval` in `script-src` on an authenticated, login, registration, or payment surface is a named finding with an owner. A report-only policy ships with a review date and an enforcement decision recorded by that date; past the date with no decision reads FAIL, because indefinite report-only is observation mistaken for control. A Permissions-Policy scopes powerful APIs per page before any passkey rollout: camera, microphone, geolocation, payment, USB, and public-key credential creation and use are denied by default and granted to self only on pages whose function requires them, with any camera grant scoped to the surfaces that need it.
*Failure prevented:* a CSP counted present while `unsafe-inline` leaves the authenticated surface open, a report-only policy ageing into permanent observation, and credential APIs reachable from cross-origin frames on login and registration pages.

**GA138. Policy and schema hardening: identity-tested policies, strict definer functions, grants prove columns, errors stay generic.**
A database access policy is rejected in review if its condition mentions neither the verified user identity, nor a membership the user belongs to, nor an explicit public flag with a recorded ruling behind it. Authorization never reads client-sent identity or user-editable metadata, and revoked roles are checked against a server table, not a stale claim. Every security-definer function lives in a private schema where possible, checks the caller identity inside, sets an empty search path, and schema-qualifies every name it touches; a definer function in an exposed schema is inventoried with its reason, and a missing-search-path warning blocks the migration. Where a table mixes public and private columns, privacy is proven by the grants, not the view: the wide grant is revoked, column grants name the public set, any view runs as its invoker, and a permanent mix prefers a two-table split with the choice recorded. Function errors returned to callers are generic, reviewed as existence oracles before an endpoint ships; no error names a hidden value or confirms a hidden row. An event trigger enforces row-level security on new tables however created, and platform security-advisor errors block any ship touching that project until cured or determined in writing.
*Failure prevented:* a permissive policy or stale-claim role check reaching production, a definer function hijacked through its search path, private columns returned by direct query behind a trimmed view, existence oracles in error text, and a table born without row-level security through the path nobody gated.

**GA139. Idle tool surfaces are disconnected or justified; decision-only surfaces declare their accepted risk.**
Every connected tool surface places instruction text in context whether or not the current work needs it. Surfaces not in active use are disconnected; a surface kept connected carries a written reason and a reach class in the register, reviewed on the census cadence, and idle entries with no justification read FAIL. Where a model's decision on untrusted input is itself the output and no channel closure can fence it, the surface record names the class, the guardrails, the human review path, and the accepted risk in plain language before launch or the next census, whichever is sooner. Such a surface never claims injection resistance it cannot settle, and its public copy is read against the declaration and shows no stronger claim.
*Failure prevented:* connected-but-unused tool text steering sessions it was never needed in, and decision-only surfaces sold as injection-resistant on no evidence.

**GA140. A passkey is protected like a life: step-up guards its management, traps guard its doors.**
Passkeys bind to the registrable domain the operator controls, never to a subdomain silo, with allowed origins enumerated. Once any passkey exists on an account, adding, removing, or renaming one requires a fresh passkey assertion bound to the same account, enforced server-side; a different account's passkey never steps up a session, and recovery sign-in never lowers the step-up gate on passkey management — recovery is never weaker than the thing it recovers. Removal revokes all other sessions. The ceremony is initiated by an explicit button action, never by an autofill-style popup. Probes of the passkey doors are answered in enumeration-neutral form, challenges are single-use, short-lived, and bound to the action, the signed client data's origin, type, and challenge are verified, cloned-credential counters are checked, and velocity is limited.
*Failure prevented:* an attacker passkey persisted through a hijacked session, a recovery flow weaker than the credential it manages, enumeration through authentication answers, and replayed challenges.

**GA141. The provider screen names your domain, never the vendor's.**
Where a third-party identity provider shows the user a consent or account-picker screen, that screen names the operator's own domain. A vendor or project address standing on the screen the user trusts is a defect of the authentication surface: it teaches users to trust vendor domains at the exact moment phishing defence needs them to check the operator's. The cure is architectural, not cosmetic — the operator runs the provider flow from its own domain and hands the resulting identity token to the authentication backend — and a free architectural route is taken before any paid custom-domain add-on. The flow carries state and nonce single-use, replay refused, and enumeration-neutral failure, and the sign-in button does not repoint until the provider-side redirect is confirmed seated, because a half-seated redirect strands sign-in.
*Failure prevented:* users conditioned to approve vendor-domain consent screens, brand trust leaking to infrastructure, and paid add-ons bought for what architecture cures free.

**GA142. Untested-by-outsiders is named, never implied; restore is exercised or UNVERIFIED.**
Where external penetration testing is deferred — for cost, until revenue, or for any other reason — that state is named in a register with a retest date, and while it stands deferred no surface, packet, or pitch claims or implies the system was penetration-tested. Internal hostile-user, bad-network, trap, and census batteries are named as the standing substitute, never renamed a penetration test. Backups of account, money, and record data are restoration-exercised into a clean target on the census cadence and verified record by record, because an unexercised backup is a hope with a filename; email and payment legs likewise stand on their delivered, bounced, charged, and refunded read-backs or stand UNVERIFIED. Anyone asking for test evidence receives the true state and the internal battery record, never a borrowed claim.
*Failure prevented:* a deferred test quietly upgraded into an implied credential in sales copy, and a backup discovered to be unrestorable on the day it was the only copy.

**GA143. No cached placeholder or skeleton response carries another requester's record; a waiting shape is public geometry only.**
No cached placeholder, skeleton response, or waiting shape carries, counts, or reveals another requester's record. A skeleton is public geometry only: the shape of what is coming, drawn from the layout every requester shares, never from a prior or parallel requester's data. Counts are record — a placeholder that prints how many items, messages, bookings, or findings another requester holds has revealed that record as surely as printing its contents, and a shape sized, repeated, or ordered by another requester's data reveals it by geometry. Where a waiting response is cached or shared — at the edge, a proxy, a framework, or a placeholder endpoint answering before the real record resolves — it carries nothing principal-specific at all: no names, counts, prices, identifiers, timestamps of another's activity, or existence signals that differ by who asked first. A per-requester waiting state is private by construction, never stored in a shared cache, and never reused to answer a different requester.
*Failure prevented:* one requester's counts, names, or record shape served from cache to another inside a placeholder nobody audited, and the existence or activity of a private record revealed by skeleton geometry.

**GA144. The served root is watched whole; a backup, dump, log, or secret name in it is an exposure until dispositioned.**
Every served document root stands registered with an owner and is censused on cadence by name, mode, and count only — the watcher never reads content, so the instrument cannot become the leak. A backup or pre-change copy, archive, database dump, log file, secret-named file, source tree, or test page standing in a served root is treated as exposed surface until dispositioned: moved above the root, deleted on the owner's ruling, or registered as a reasoned, expiring exception. The deception check runs first: a name that may be deliberately planted bait is checked as a decoy before any cure, because hardening that dismantles the operator's own trap is a failure. Mode is exposure too: a directory or file whose permissions break serving is an availability defect deploy checks cannot see from inside, and a world-writable file or unregistered symlink in a served root is a write door until proven otherwise. An unregistered root found serving, an owner recorded UNVERIFIED, and silence from the watcher are findings with owners and dates, never ambient state.
*Failure prevented:* served backups and dumps read by strangers, logs and source disclosing structure, decoys dismantled by their own operator, unknown roots serving unowned, and a clean deploy report standing over a dirty root.

**GA145. A CSP hash is a standing permission; orphan and wrong-directive tokens are findings, and the census runs both directions.**
Every hash token in a served content security policy is a standing permission for the exact code it names, and it is audited as one. The directive census pairs each policy with the page set it serves and answers both directions: forward, every inline script's hash stands in `script-src` (effective fallback named), every inline style's in `style-src`, and attribute hashes carry `'unsafe-hashes'` — a hash in the wrong directive protects nothing and breaks the page it meant to allow; reverse, every standing token names a block on a censused page, and a token naming nothing is an orphan permission, retired on sight or declared a dated transition with expiry printed. Duplicate and malformed tokens, `'unsafe-inline'` beside hashes, duplicated directives, and policy length past the platform ceiling are findings in the same run, because past the ceiling the host may replace the whole value and the page serves unprotected under a configuration that reads as set. A repin replaces the token set from a fresh census, never appends, and proves itself by re-census at zero both directions. Report-only never counts as enforcement.
*Failure prevented:* orphan hashes authorizing retired code indefinitely, script tokens filed in the wrong directive blocking live scripts, and pin accumulation bloating a policy until the edge serves a hollow stub in its place.

**GA146. Third-party code you serve into customer origins is supply chain: immutable, integrity-pinned, alarmed, killable.**
A script or stylesheet a third-party widget serves into a customer's page executes with that page's trust, so its bytes stand content-addressed and immutable, the issued install snippet pins them with subresource integrity the browser enforces, served bytes are checked against a seated manifest with every mismatch alarmed by name, and a kill switch — global, per-site, and per-version — stops a bad or compromised version without the customer's edits. A mutable loader URL, a snippet without integrity, or a version standing in no manifest is a finding, never a convenience.
*Failure prevented:* a compromised or mistaken widget release executing silently on every customer's page at once, with no way to stop it short of asking every customer to edit their site.

**GA147. A voice is not an identity: voice or video alone never authorizes.**
A familiar voice, face, or video likeness authorizes nothing by itself — not a payment, not a credential reset, not an access change, not a send in the operator's name. Real-time voice cloning from public recordings is a demonstrated capability — the published VoiceSwap demonstration is one proof among several — and anyone whose voice and face are abundantly public must treat likeness as a claim to verify, never as proof. Every consequential request arriving by voice, video, voicemail, or a message claiming to be a principal is confirmed out of band, through a pre-registered contact channel the requester does not control, before it is acted on; urgency, secrecy, and a request to skip the confirmation are themselves the attack's signature and stop the act. Verifying at the live source — a channel already on file, reached independently — is the method; recognition is not.
*Failure prevented:* a cloned-voice payment, reset, or access grant acted on because it sounded right.

## Book F — The Fence: the prohibited register

The practices below are prohibited on every estate, in every build, scan, vendor brief, and agent output. The fence is the argument; it does not need to be re-litigated per incident.

- **F1. Backups or secrets inside a webroot.** Prohibited under any suffix or name (S1, S5).
- **F2. An exposed view without `security_invoker`, or an anonymous grant not on the public-by-design list.** Prohibited (A1, A2).
- **F3. Claiming a field private because the page hides it.** Prohibited: privacy is proven at the feed (A3).
- **F4. Auth tokens in browser storage presented as settled.** Prohibited: the posture is a register line until ruled (I1).
- **F5. Production attack batteries, flooding, or real credentials in probes.** Prohibited: heavy work lives on the replica (I2).
- **F6. Routing around a rate limit or a provider safeguard.** Prohibited: a 429 or a refusal is a result (V7).
- **F7. Fake credentials or secret-looking files as bait.** Prohibited (T5).
- **F8. A trap that exists only in markup.** Prohibited: traps are enforced at the server (T1).
- **F9. Legal copy shipped unratified, or a policy sentence practice contradicts left standing once convicted.** Prohibited (L1).
- **F10. Compliance overlays, scan-derived "compliant" claims, and vendor composite scores.** Prohibited (L8).
- **F11. Invented or inflated figures in any security or legal register.** Prohibited: figures carry their evidence and their denominator, or they do not enter (V3, V10).
- **F12. Certifying legal immunity or "full compliance."** Prohibited: no run, book, or agent issues that verdict (the honesty fence; L9).
- **F13. The founder's home address as a published business address.** Prohibited: the published postal address is founder-ruled and never the home address by default (E3).
- **F14. A broad grant used to silence an access error.** Prohibited (A6).
- **F15. Testing an exposed credential value against a live service.** Prohibited: determination is by provenance, in writing (A8).

## The deferred register — adopt at scale, not law

Recorded so the estate remembers they exist; none is law, and each enters force only by a founder ruling when its stated condition is real.

- **S1. A dedicated SIEM or managed detection service.** Deferred while census, scanner, and alert paths suffice at this estate's size; enters when log volume makes manual review the bottleneck (BA8's growth path).
- **S2. External penetration-test engagements and bug-bounty programmes.** Deferred: the replica batteries and red-team methodology are the current instrument; a bounty before the register is clean pays strangers to find what the house already knows.
- **S3. SOC 2 / ISO 27001 certification.** Deferred: certification is an evidence exercise, not a security outcome; it enters when an enterprise buyer's procurement genuinely requires it, and not before.
- **S4. Organisation-wide hardware-key-only administration (AAL3-class) and privileged-identity management.** Deferred until the admin estate's size justifies device-bound keys as the sole route everywhere. The scoped half was promoted to law as **GA8** (hardware-bound keys on the five control planes) on the field's evidence (the 0ktapus wave dying at a FIDO2 boundary); this item now covers only the organisation-wide layer above GA8; its trigger is the first non-founder admin account, or admin accounts beyond five, whichever comes first.
- **S5. Per-state breach-notification counsel retainer in all operating states.** Deferred to the first counsel engagement; BA9's clock analysis is maintained in-house until then.
- **S6. Post-quantum digital signatures and certificates (ML-DSA / SLH-DSA).** Deferred to the hybrid-KEM-proven state of the signature market: no production PQ certificate issuance exists at field scale, and origin pull from major edges still runs classical signatures. Watch item on the GA24 inventory's annual review; enters force when production issuance exists or an enterprise buyer requires it.
- **S7. Post-quantum migration of the database leg and of token signing.** Deferred: no published post-quantum offering from the database platform was found in the benchmark (recorded as a research gap); the estate's JWTs are short-lived, so signing-key exposure is bounded by rotation. Enters force on a published vendor offering or on GA24's inventory naming either leg long-confidentiality.
- **S8. FN-DSA and HQC deployment.** Deferred: FN-DSA's standard (FIPS 206) is not final and HQC (selected March 2025) is not yet standardised. Watch items only.
- **S9. The federal post-quantum dates as house law.** Deferred permanently as direct law: those instruments bind federal agencies, and their force on a private house is transitive only — through vendors and enterprise buyers. The house's own clock is GA25's data-class rule, not Washington's.
- **S10. Quantum key distribution.** No foreseeable application at this scale; recorded so the question is answered, not re-asked. The estate's quantum exposure is answered by GA24–GA26.
- **S11. SLSA Level 2+ provenance and Sigstore signing.** Deferred until the first distributed build artifact or an enterprise buyer's provenance requirement, whichever comes first; GA10's pinning, lockfile, and SBOM mechanics are the current law.
- **S12. Workload identity federation (SPIFFE-class).** Deferred: no self-hosted workload fleet exists; GA12's register, lifetime, and scoping rules are the current law.
- **S13. Mobile application security (OWASP MASVS).** Deferred until any native application ships; its trigger is the first app build, and the MASVS battery joins the I2 pattern at that build, not after launch.
- **S14. UK Online Safety Act / EU DSA safety discipline.** Deferred until UK or EU users are in scope; the trigger is the first served market in either jurisdiction, and GA1's duties are written to the stricter US floor in the meantime.
- **S15. Credential-exposure monitoring (breach-corpus alerting on house and founder accounts).** Deferred to the first counsel or insurance engagement that prices it; I3's stuffed-credential defence and GA7's mandate are the current law.
- **S16. Context-Aware Access and multi-party approval for sensitive admin actions.** Deferred to the licence trigger: both are edition-gated by the tenant provider, and users on unsupported editions are expressly not subject to the policies. Enters force on the tenant's upgrade to a supported edition, configured at the upgrade, not after it.
- **S17. The first-IaaS-account day-0 gate.** Deferred to the trigger of the first AWS, GCP, or Azure account: no production workload enters it until the CIS Foundations classes pass — root/owner hardware MFA, no root access keys, no daily root use, account-level public-access block on storage, organisation-wide multi-region audit logging to a separate log location, no world-open admin ports. The gate is a pre-workload condition, not a post-hoc audit.
- **S18. AI-agent integrations graded as high-trust non-human identities.** Deferred to the trigger of the first AI agent or assistant connected to the Workspace tenant, the CRM, or the code estate, at which point the agent's grants take least-privilege scopes, GA41's lifecycle review, and activity monitoring from day one.

---

# PART II — THE PLAYBOOKS

Each playbook is the working sequence the laws produce. A reviewer checks a finished run against them by law number.

## Playbook 1 — The Full Estate Pass

The complete check, run on the founder's word, on the standing cadence, and before any new site is approved as final.

1. Scope statement written first: hosts in scope, replica location, test-account provenance. No scope statement, no run (V3).
2. Census at plain URLs: every public page (status, bytes, hash), the unreferenced-tree census, and the data-document census — sealed material must refuse outside its wall (S2).
3. Edge and headers, two columns, edge graded (S3): CSP whole or hollow, HSTS with preload membership checked rather than assumed, the full header set, TLS refusal of legacy versions, canonical-host aliases serving nothing.
4. Secrets and exposure: the probe battery across the whole backup/config/key classes (S1), the served-JS sweep (S5), the webroot symlink census.
5. Data layer: the A-book census — grants, views and their invoker state (A1, A2), RLS lines, the anonymous-capability proof per table (A5, A6).
6. Privacy at the feed: every public surface re-probed as an anonymous reader against the data map (A3, A10, L3).
7. Traps: per-host, per-form census with enforcement graded separately from presence (T1, T6); the maze's catch log read (T3).
8. Email and domains read from DNS (E1), sending verification graded by the round-trip rule (E2).
9. Legal register reviewed: claims sampled and traced (L7), policy sentences checked against practice (L1), rights routes executed or named unexecuted (L2).
10. Handback: criticals at the top, every verdict evidence-graded, every UNVERIFIED item named with its settler (V1–V4).

## Playbook 2 — The New Build

A new site, surface, or feature starts defended.

1. The five pre-build documents exist or are explicitly mapped to protocol sections: security rules, authentication design, data security, threat model, pre-ship checklist.
2. The data map gains the new surface before the surface gains users (A10).
3. Born closed: grants minimal, RLS on, the anonymous proof run (A6).
4. Every intake ships with its server-enforced trap and database-counted rate (T1, T2).
5. Sessions are HttpOnly by construction (I1); any fetch or upload feature carries its full prevention set (S10).
6. The gates (Part III) run before the build is called done, and the full pass re-runs on the access-changing ship (I8).

## Playbook 3 — The Incident

When something is found live — by a scan, a researcher, or a trap's catch log.

1. Contain at the grant or the file, in the lockdown order: map what the exposure touches, bank the current state, revoke or remove, re-probe (A9).
2. Determine fixture-vs-real in writing for any credential material, by provenance only (A8); rotation named as owed where exposure is real or undetermined (K3).
3. Notify on the clock the law sets: the notification analysis runs per affected person's jurisdiction, and security.txt (S12) is the researcher's door in.
4. Close under the remediation discipline: identical-payload proof, sibling sweep, register closure (V5, V6).

## Playbook 4 — The Closure Ship

Any ship changing who may sign in, retiring a credential, or tightening a session's reach.

1. The closure checklist runs in the live ledger (I8): sessions killed versus left alive per class, refusal proven on shipped bytes, alive-by-choice written down.
2. The re-triggered battery includes the logged-out pass (I9).
3. The founder's own devices are named in the hand-back before they tap anything.

---

# PART III — THE GATES

The gates are the pre-ship checks that make the laws self-enforcing. A failing gate stops the ship. Results are printed in the ship report with the runs named, never summarized as "checked."

**Gate 1 — Webroot sweep.** The changed estate's webroots are swept for the whole backup, staging, config, and secrets classes. *Fails the ship:* any file of those classes publicly addressable, including the ship's own backups (S1, S2).

**Gate 2 — Grant and view census.** Every changed or new data object is read back: grants, RLS state, view invoker state. *Fails the ship:* an anonymous grant off the public-by-design list, a view over an RLS table without `security_invoker`, a broad grant (A1, A2, A6).

**Gate 3 — Anonymous-reader proof.** Every changed public surface is probed as an anonymous and as a wrong-account reader against the data map. *Fails the ship:* any personal field present in a feed, API, index, or machine file beyond its intended audience (A3, A4, L3).

**Gate 4 — Edge header read.** The changed hosts' headers are read at the edge at plain URLs. *Fails the ship:* a header the change claims that the edge does not serve; a hollow CSP reported as anything but open (S3).

**Gate 5 — Trap census.** Every intake touched is censused for a standing trap, and its enforcement path is named. *Fails the ship:* an intake with no trap, or a trap enforced only in markup (T1, T6).

**Gate 6 — Session and storage read.** Changed authenticated surfaces are read for token storage and device storage. *Fails the ship:* a session token in browser storage without a register line and ruling, or undisclosed device storage on a surface the policy covers (I1, L6).

**Gate 7 — Policy-match read.** Any change touching personal information, consent, sharing, or processors is read against the published policy and terms. *Fails the ship:* a practice the policy does not describe, or a policy sentence the change makes false (L1, L5).

**Gate 8 — Evidence standard.** The ship report itself is gated. *Fails the ship:* any verdict without its artifact, any check reported passed that did not run, any UNVERIFIED item without its settler named (V1–V3).

**Gate 9 — Attack-coverage test.** The book itself is gated. On the standing cadence, the named-attack checklist and the conventional-attack classes are read against the book: every class must name the law or laws that prevent, detect, or contain it. *Fails the gate:* any live attack class with no covering law and no register entry — it becomes a register line the same day, and a law or a deferred item with its trigger at the next amendment. The quarterly detection self-test under GA15 is run under this gate, and its result is recorded here, not in a side file.

---

# PART IV — APPLICATION

The laws bind every property in full, scaled to its size: born-closed data, trapped intakes, the maze in each property's own dress (T3), webroot discipline, and verification at the served source. A property's own law adds to this book where its record says so; it never bends a law here. Where a site-specific ruling and a law in this book appear to conflict, the conflict is flagged to the founder, never silently resolved.

- **On a two-sided platform** (the property that holds users, guardians, and money), the A-book and L-book carry their full weight: the data map, the view layer, the rights routes, the guardian machinery. GA1 (trust and safety), GA11 (fraud and payout engineering), and GA19 (provenance and impersonation) bind first, because that is the property that holds creators and payments.
- **On a firm or marketing site** feeding the platform, the binding weight sits in processor disclosure and retention (L5), intake discipline (T1, S2), and the trap layer (T6).
- **On every other property**, the book binds in full at that property's scale.

How the book binds each surface:

- **Builds.** Every build brief names the laws it touches; every ship report prints its gate results by gate number.
- **Data.** Any change to a table, view, grant, function, or bucket runs Gates 2 and 3 and, where access changes, Playbook 4.
- **Content and claims.** Any public claim about security, privacy, or platform status is read under L7 before it ships.
- **Agents.** An agent output that conflicts with a law in this book is wrong. An agent that cannot run a check reports it UNVERIFIED with its settler (V2); it never fills the gap with a plausible sentence.

---

# AMENDMENT RECORD

The public changelog of this book. Amendments enter only by a maintainer ruling, recorded here with their dates.

## 2026-12-08 — Founding edition

Compiled house-record first — an enforcement protocol and its register, a platform compliance audit, and a full-estate pass — then benchmarked the same day against NIST CSF 2.0, CIS Controls v8.1, OWASP ASVS 5.0 and Top 10:2025, and current privacy/platform practice, folded in as Book BA with the house's deliberate departures recorded in place. **75 laws** as enumerated: Books A, S, K, I, E, T, L, V (65 house laws) plus Book BA (10). Book F carries fifteen prohibitions; the deferred register carries five scale items. Eight gates stand in Part III. Same-day first applications: a database lockdown under the A9 order of operations; a full remediation pass over the audit registers; the honeypot maze commissioned for every property.

## 2026-12-08 — Golden Edition

A four-lens expert pass over the finished book: quantum security; the published practice of high-technology companies and security firms; the conventional attack classes graded law by law; and a deep-research register of unnamed expertise (18 ranked gaps, every cited item re-verified at its issuer). **Book GA enacted (GA1–GA27); Gate 9 joins Part III; the book stands at 102 laws** as enumerated. The deferred register grows to fifteen items, S4 revised (its scoped half promoted to GA8). Corrections carried in the open: the founding text's credential-exposure items reframed by the database owner's determination (A2, A8 — the unruled grant was the exposure; the material was decoy bait; a determination precedes a leak report), and application states across A1, A4, A9, I1, E1, E2, S6, T3 updated to the landed records — including the maze's outage amendment in T3.

## 2026-12-09 — The production-checklist amendment

A widely circulated 40-item production checklist was read in full and graded item by item against this book and its companion volume. Twenty-one items were already carried by existing law. Nineteen were carried by no law; **15 new laws enacted**: V11–V17 (the gate on every change, banked tests, served smoke proof, regression suites, performance budgets, build explanations, staged reversible ships), S13 (failure states), L11 (first-party measurement), I10 (proof flows exercised end to end), GA28–GA32 (provider spend caps, assistant evaluation sets, truthful assistant failure, context budgets, self-reporting errors). **The book stands at 117 laws** as enumerated.

## 2026-12-09 — The vibe-failure amendment

Deep research into where AI-built apps fail, get sued, and leak, mapped item by item against this book. Twelve of fifteen failure classes were already carried by existing law (named in the research record; no duplication enacted). **3 new laws enacted**: S14 (money-spending endpoints authenticated and quota'd), GA33 (agent credential blast radius), GA34 (dependency existence at first adoption). Deliberately not enacted: a crawler's-eye raw-HTML law (carried by the companion volume) and an unverified six-figure runaway-bill anecdote, cited nowhere in this book as fact (F11). **The book stands at 120 laws** as enumerated.

## 2026-12-09 — The count reconciled

Enumeration of the canonical text, law by law, book by book, corrected the size figures printed in the founding and Golden entries: both were miscounts, each exactly 17 low. The enumerated truth — 75 laws at founding, 102 after the Golden Edition, 117 after the production-checklist amendment, 120 after the vibe-failure amendment — governs wherever the book's size is stated. The earlier entries stand as written, as the record of what was claimed; this entry corrects their figures.

## 2026-12-09 — The cloud and SaaS amendment

A benchmark lens run over the terrain the book was not written for — rented tenants and platform consoles — against CISA's SCuBA baselines, the OWASP Non-Human Identities Top 10, the CIS Controls, and the processors' own terms, every load-bearing claim verified at its primary issuer. **16 new laws enacted (GA35–GA50)**: the tenant baseline and deviation register; OAuth consent default-deny; Drive sharing allowlist-only; the bulk-export doors shut; domain-wide delegation inventoried as the root grant; the vendor-compromise playbook; the integration lifecycle review; no secrets in SaaS records; SaaS backup outside the tenant with the restore performed; the exit rehearsed while healthy; the super-admin band and written recovery path; session specifics from the baseline; platform alerts routed and reviewed weekly; log export before the platform window closes; the processor clock register; and the platform-console configuration duty. The deferred register grows by three (S16–S18). **The book stands at 136 laws.**

A further amendment adds **GA51**: certificate issuance authorized in DNS, by name, its issuers read from the certificate-transparency record. **The book stands at 137 laws.**

## 2026-12-11 — The cloud security-audit adoption amendment

A major cloud platform's open-source security-audit skill was audited under a conditional order — adopt only if the audit's verdict said adopt — and the verdict was adopt: the skill's currency, provenance, and coverage were verified against the vendor's own repository, and its ground was then graded law by law against this book. What the book lacked became **39 new laws (GA52–GA88, and V18–V19)**: a threat model of record for every system; injection traced whole, including second-order flows; untrusted bytes kept as data; existence treated as information; approvals bound to the operation they approved; every path to the same effect carrying the same controls; outbound requests carrying no credential past their destination; cost and retry discipline at the edge; and the same-site/same-origin distinction enforced. **The book stands at 176 laws.**

## 2026-12-12 — The post-quantum reporting amendment

Four candidate laws from a commissioned post-quantum posture study were enacted as graded: **GA89–GA92**. Post-quantum posture becomes a graded check class reported in readiness language; a harvest-now-decrypt-later finding carries its stakes or is not raised; migration readiness is reported against the federal migration record (NIST IR 8547, CNSA 2.0, EO 14412, OMB M-26-15) as a reporting frame, not as house law; and a certificate's signature posture is reported as classical-today until the market can issue otherwise. **The book stands at 180 laws.**

## 2026-12-12 — The error-mapping amendment

A standing rule was enacted: every error fixed anywhere in the estate is mapped — symptom, root cause, detection, and the law that prevents its return — into this book, so no builder or auditor meets the same failure twice. Its first cases became **GA93–GA96**: an edge that drops in bulk against a healthy origin is an infrastructure finding against the edge, never a defect hunt at the origin; every fix names the instrument that will catch its regression; a checker that reports a widening outage while the served estate is healthy is itself the finding; and a test that times out against a control it was never sized for proves nothing about the control. **The book stands at 184 laws.**

## 2026-12-13 — The sweep amendment

Approved fixes standing in registers but never enacted as law were swept, graded, and enacted: **7 new laws (GA97–GA103)** — among them, alerts that fire on absence as well as presence, a watched door's whole surface under census rather than its known files, and scanner evidence graded by what the scanner actually measured. **The book stands at 191 laws.**

## 2026-12-17 — The middleware-authorization amendment

When a major web framework reclassified its middleware layer's authorization guarantees after a published bypass, the gap was graded against this book and enacted as **GA104**: authorization is proven at the object and property level, in the layer that cannot be bypassed, never inferred from a middleware pass. **The book stands at 192 laws.**

## 2026-12-18 — The pre-confirmation paint amendment

A portal that painted its full signed-in experience around a session the user had not yet confirmed was convicted on a screen recording, and the class was enacted as **GA105**: no surface renders the owner's experience before the session is confirmed; the unconfirmed state renders the chooser and nothing behind it. **The book stands at 193 laws.**

## 2026-12-20 — The reference-mining amendment

A published open corpus of 818 structured cybersecurity skills, mapped to MITRE ATT&CK, NIST CSF 2.0, ATLAS, and D3FEND, was mined as a reference only — read, never installed, never run — and its domains censused against this book. Six gaps became **GA106–GA111**: payment instructions verified out of band, with cooling-off on changed details; a mailbox rule treated as an alerting event; retrieved content and tool surfaces treated as untrusted instruction, with retrieval poisoning and tool poisoning named; dangling names reaped and certificate-transparency logs and typosquats monitored; a detection standing as tested code, its silence no evidence; and evidence preserved before it is remediated. Twelve standing laws were amended in place in the same pass, each amendment appended to its law and dated. **The book stands at 199 laws.**

## 2026-12-21 — The hostile-user, AI-surface, and session amendments

Four enactments in one day. A published "how I would break your AI-built app" battery was decoded, graded, and enacted as **GA112**, the hostile-user battery standing beside the sign-in battery. A published AI-policy-violation class was censused across every AI surface and enacted as **GA113**: no AI surface ships content or conduct its stated policy forbids, and the census precedes the claim. A published experiment in which AI models tasked with attacking a cloud environment stopped to play games planted inside it for fake keys was enacted as **GA114**: a decoy that rewards the attacker with a game or a puzzle is a containment instrument, graded by the time and attention it burns. And a pre-launch reference loop enacted **GA115–GA117**: the session is the credential; what a platform publishes about a person is the platform's act, not theirs; and no launch opens sign-ups ahead of its hostile census. **The book stands at 205 laws.**

## 2026-12-22 — The agent-keys and bad-network amendments

**GA118**: the agent never holds the keys — credentials are replaced by placeholders and injected host-side per action by a router the agent cannot read. **GA119**: the bad network is a hostile user, graded by a named battery beside the hostile-user battery — connections switched, dropped, and degraded mid-request are test conditions, not weather. **The book stands at 207 laws.**

## 2026-12-24 — The publication, containment, and auth amendments

Five enactments. **GA120**: traffic is publication — a system's observable behaviour publishes its internals, and is graded as a disclosure surface. **GA121–GA123**: containment over approval — bounded autonomy, credentials manifested to agents as placeholders, and standing instructions distinguished from retrieved text. Sixteen operator-voice survivors from a graded reference pass became **GA124–GA139**, covering every account with administrative, data, money, sending, or audience reach standing in one register, and policy graded as served code. **GA140–GA141**: passkeys bound to the registrable domain the operator controls, and a sign-in flow that never shows a vendor's project address to the person signing in. **GA142**: an external penetration test is a paid instrument, parked until revenue, and its absence is never filled by a claim. **The book stands at 230 laws.**

## 2026-12-25 — The skeleton and docroot amendments

**GA143**: no cached or private skeleton — a loading shell renders no private shape, and a cached shell carries no record. **GA144**: the whole docroot stands registered and watched, not only its known files; a file that arrives unregistered is a finding on arrival. **The book stands at 232 laws.**

## 2026-12-26 — The CSP hash census amendment

**GA145**: a content-security policy is audited in both directions — every served hash accounted for by a directive that uses it, and every directive's hashes served — because an orphan permission and a wrong-directive placement are exposures that a policy's mere presence hides. **The book stands at 233 laws.**

## 2026-12-27 — The widget supply-chain amendment, and the live-verification rule

**GA146**: third-party code you ship into other people's pages ships as immutable loader bytes, a pinned snippet, a manifest whose tampering alarms, and a kill switch — the supply chain is part of the product's attack surface. The same period seated a method rule over the whole book: nothing is verified unless the live pages were opened and the rendered result seen; fixtures, hashes, and status codes are supporting evidence only, and an unseen leg is reported UNVERIFIED. **The book stands at 234 laws.**

## 2026-12-28 — The voice-fence amendment

**GA147**: a voice is not an identity. A familiar voice, face, or video likeness authorizes nothing by itself — not a payment, not a credential reset, not an access change, not a send in the maintainer's name. Every consequential request arriving by voice or video is confirmed out of band through a pre-registered channel the requester does not control, and urgency, secrecy, or a request to skip the confirmation stops the act. **The book stands at 235 laws.**
