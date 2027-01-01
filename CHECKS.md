# CARTER — The Checks

One runnable CHECK per law in [LAWBOOK.md](LAWBOOK.md), in checklist
form. Each check is standalone: run it, record the evidence, grade it
PASS, FAIL, or UNVERIFIED with its settler named (V1–V3). A check that
did not run is never reported as passed.

## Book A — Data & Access

- [ ] **A1** — List every view in exposed schemas over RLS tables; confirm each carries `security_invoker = true` or is not exposed.
- [ ] **A2** — Dump all grants to the anonymous role; confirm every one is on the written public-by-design list.
- [ ] **A3** — Fetch every public feed, API response, and export as an anonymous reader; confirm no field appears that the page does not show.
- [ ] **A4** — Diff each public record's machine-readable field set against its rendered page's field set; confirm they match.
- [ ] **A5** — For every anonymously readable object, write down what it would disclose with one row in it; confirm the answer is acceptable.
- [ ] **A6** — Create a test table; confirm it is unreachable by client roles until explicitly granted, with RLS on.
- [ ] **A7** — For every table with client UPDATE, list column-level grants; confirm trusted columns (status, role, flags, limits) are server-writable only.
- [ ] **A8** — For any credential-shaped material found exposed, confirm a written provenance determination exists and access was revoked before it was written.
- [ ] **A9** — For the last grant change, confirm the record shows, in order: dependency map, banked state + restore script read back, change, anonymous re-probes, live surface pass.
- [ ] **A10** — Walk the data map against the live systems; confirm every surface, store, and processor that touches personal information is on it.

## Book S — Surfaces & Code

- [ ] **S1** — Probe the webroot for the whole backup class (`.bak`, `.pre-*`, `.old`, `.orig`, swap, archives, secrets files); confirm none answers with content.
- [ ] **S2** — Census the webroot for staging/preview trees; confirm each is retired or proven referenced and owned.
- [ ] **S3** — Fetch headers at the plain public URL through the CDN; confirm the full CSP is served at the edge, not only in origin config. (`scanner/carter-scan.py` runs this.)
- [ ] **S4** — For the last shared-config change, confirm the candidate was chained from the served state and every sibling page was validated before the swap.
- [ ] **S5** — Sweep all served JS and HTML for key material; confirm only publishable keys appear and no source map is served.
- [ ] **S6** — List every endpoint with the front-door token check off; confirm each has a recorded internal-authorization code read, signed by its owner.
- [ ] **S7** — At the production renderer, submit stored content with quotes and angle brackets; confirm it renders escaped, and status text uses `textContent`.
- [ ] **S8** — Send one marked multi-line payload through each single-line composition point (log, subject, ledger); confirm it is flattened, then remove it and re-prove the baseline.
- [ ] **S9** — Grep the authentication estate for MD5/SHA-1; confirm password storage is Argon2id and MAC comparison is constant-time.
- [ ] **S10** — For any URL-fetching or upload feature, walk the full prevention set item by item; confirm each item is proven, not assumed.
- [ ] **S11** — Read the served robots.txt; confirm it names no sealed, admin, portal, or backup path.
- [ ] **S12** — Fetch `/.well-known/security.txt` at the plain URL on every host; confirm a current RFC 9116 file with the contact of record.
- [ ] **S13** — Force a 404, a 500, an empty result, and a slow load on each public surface; confirm each state is the site's own design and leaks no internals.
- [ ] **S14** — Call every money-spending route anonymously; confirm refusal, a server-counted per-caller quota, and fail-closed behaviour when the quota store is down.

## Book K — Secrets

- [ ] **K1** — Search served code, public files, URLs, and recent reports for secret values or fragments; confirm none appear.
- [ ] **K2** — Inventory where each reusable credential lives; confirm each is in the vault/connected account, none in files, memory, or generated code.
- [ ] **K3** — For every past exposure, confirm revocation happened first and rotation is a named, owned, closed-or-open register item.
- [ ] **K4** — Grep access rules for receipt/confirmation identifiers used as credentials; confirm none grant any reach.

## Book I — Identity & Sessions

- [ ] **I1** — Sign in on every portal surface; inspect browser storage; confirm no auth token in localStorage/sessionStorage, session in HttpOnly cookies only.
- [ ] **I2** — Run the sign-in battery (chain, cookie forgery, replay, step-up bypass, signed-endpoint black-box) against the replica with test accounts; confirm the record is EXECUTED, not described.
- [ ] **I3** — Fire parallel bad logins at the replica; confirm every attempt is counted — none slips the lock.
- [ ] **I4** — Capture a step-up token and replay it, including from a second context; confirm it is consumed before comparison and never replays.
- [ ] **I5** — For each reset/recovery endpoint, confirm the token expiry is stated and the endpoint's own rate accounting exists and trips.
- [ ] **I6** — Set a new password with a known breached password and with a short one; confirm both are refused.
- [ ] **I7** — For every dormant auth route (OAuth, social), confirm it stays inactive until its redirect-URI and callback battery has executed.
- [ ] **I8** — For the last access-changing ship, confirm the closure checklist is in the ledger: sessions killed vs left alive per class, refusal proven on shipped bytes, kept classes re-proven.
- [ ] **I9** — After any AI-assisted change to a protected surface, open it logged out; confirm the unauthenticated pass ran and is recorded.
- [ ] **I10** — Walk verification, sign-in, and recovery end to end with a marked test account, link to landing to completion; confirm the last leg works and teardown reads zero.

## Book E — Email & Domains

- [ ] **E1** — Read SPF, DKIM, and DMARC from public DNS for every sending domain and subdomain; confirm DMARC enforces (`p=quarantine` or stronger) on each.
- [ ] **E2** — For each sending service, confirm console verification **and** one real message read in a real inbox with dkim/spf/dmarc pass.
- [ ] **E3** — Read the marketing template before a send; confirm accurate headers, the ruled postal address, and a working opt-out.
- [ ] **E4** — Census every system-sent email type; confirm true sender identity, no extra personal data, and every footer route exists.

## Book T — Traps & Deception

- [ ] **T1** — Submit every intake form with its honeypot filled; confirm the server or database policy refuses it.
- [ ] **T2** — Exceed the intake rate from one address; confirm the database-counted cap suppresses it and service paths stay unthrottled.
- [ ] **T3** — Census the maze per host: decoy surface, hidden links, tarpit on trap contact only, self-cross-linking tree, catch log readable as a register line.
- [ ] **T4** — Crawl the real sitemap cleanly; confirm zero traps touched, decoys absent from sitemap and search index.
- [ ] **T5** — Inspect every decoy; confirm decoys are paths and forms only — no fake credentials, keys, or secret-looking files anywhere.
- [ ] **T6** — Per host and per form, grade trap presence and trap enforcement separately; confirm every unexercised rejection is marked UNVERIFIED with its settler.

## Book L — Privacy & the Law

- [ ] **L1** — Sample policy and terms sentences against measured practice; confirm none contradicts the system, and corrections shipped only ratified.
- [ ] **L2** — Execute access, correction, export, and deletion end to end for every class of person in the data map, including non-account applicants.
- [ ] **L3** — For every consented share, confirm the consent names the field set and the machine feed carries exactly that set.
- [ ] **L4** — Create an account as a test user; confirm the age check runs before the account exists, and the under-13 rule is stated in policy and terms.
- [ ] **L5** — Diff the processor list in each policy against the data map; confirm every processor — including AI processors behind chat — is named with retention and a deletion route.
- [ ] **L6** — Census device storage at source (cookies, local/session storage, purpose of each); confirm the disclosure matches it exactly.
- [ ] **L7** — Sample public claims about security, privacy, status, and capability; confirm each traces to the owner's word or a measured record, in true-stage language.
- [ ] **L8** — Confirm no compliance/accessibility overlay is installed, no "compliant" claim is published, and no vendor composite score appears anywhere.
- [ ] **L9** — Read the legal-exposure register; confirm every item is stamped TECHNICAL / FOUNDER-COPY / COUNSEL-ONLY with owner and date, and "no counsel of record" stands while true.
- [ ] **L10** — Run the automated accessibility gate per page at phone and desktop widths; confirm rule-by-node counts are recorded and diffed, with no score published.
- [ ] **L11** — Census every page's loaded scripts; confirm no third-party analytics, pixel, session-replay, or fingerprinting script loads.

## Book V — Verification & Evidence

- [ ] **V1** — For the last verdict, confirm it rests on served bytes, edge headers, live probes, or shipped code — not a config, dashboard, or report.
- [ ] **V2** — For the last full check, confirm coverage was at the defect's full scale and every uncovered item is reported UNVERIFIED with its settler.
- [ ] **V3** — Read the last run record; confirm every verdict carries codes, counts, hashes, or verbatim error text, and the record is dated.
- [ ] **V4** — Read the last handback; confirm criticals sit at the top and no mid-pass finding was silently patched.
- [ ] **V5** — Pick a closed fix; re-run its original reproduction against the shipped surface and confirm it fails, with the sibling sweep recorded.
- [ ] **V6** — Pick a convicted defect; confirm it exists as a permanent blocking check in the gates with its known-bad control.
- [ ] **V7** — Confirm the last 429 or provider refusal stopped its battery and was reported verbatim, never routed around.
- [ ] **V8** — Perform a restore from backup and verify the restored system works; confirm the dated record exists.
- [ ] **V9** — For each new check or control, confirm its failure direction is stated, and it fails closed.
- [ ] **V10** — Sample figures that entered a register from field content; confirm each was verified at a primary source or labelled as a lead.
- [ ] **V11** — For the last ship, confirm the gate's legs are named in the report with results — pipeline run or recorded manual run.
- [ ] **V12** — Pick a logic change; confirm its tests were written with it, are banked with the project, and re-ran on the latest touch.
- [ ] **V13** — After the last deploy, fetch the changed surface and its config siblings at plain URLs and exercise them; confirm the smoke record exists.
- [ ] **V14** — Run a surface's banked regression suite; confirm it still contains one check per convicted defect on that surface.
- [ ] **V15** — For the last build, confirm a performance budget was declared before the build and the served build was measured against it under throttling.
- [ ] **V16** — Pick a system; confirm a fresh builder could run, deploy, and roll it back from its banked README/record alone.
- [ ] **V17** — For the last ship, confirm the candidate was staged, diffed against served bytes, and the prior state's restoration path was confirmed before the swap.
- [ ] **V18** — For the last confirmed finding of medium weight or above, confirm the run searched the whole estate for lexical, structural, and logical siblings before reporting, and attempted any chain of held primitives explicitly.
- [ ] **V19** — For the last change to a protected surface, confirm a bounded read-only security review of the diff against the surface's known-findings baseline is named in the ship report.

## Book BA — Benchmark Additions

- [ ] **BA1** — Confirm the programme names its owner, risk appetite, and oversight rhythm in writing, and every register item carries an owner and a date.
- [ ] **BA2** — Diff the asset inventory against live systems and suppliers; confirm controls are only claimed for inventoried assets.
- [ ] **BA3** — For each data class, confirm a written retention period exists and one scheduled disposal has actually executed.
- [ ] **BA4** — Review new auth surfaces; confirm passkey-first design where supported and no typed-code factor described as phishing-resistant.
- [ ] **BA5** — Run the account lifecycle review: joiners granted minimally, movers re-scoped, leavers revoked, dormant accounts reviewed.
- [ ] **BA6** — Re-prove the configuration baseline by census (headers, defaults, unused features, storage/CORS minimums) on every surface.
- [ ] **BA7** — For each dependency and distribution channel, confirm a named patch owner and a vetting record with source read and license review.
- [ ] **BA8** — Trigger a failed login and a denied access decision; confirm both are logged without secrets and an alert path fires.
- [ ] **BA9** — Confirm the tabletop and restore drill ran on cadence and the breach-notification clock analysis exists per jurisdiction.
- [ ] **BA10** — Force an exceptional condition in a test surface; confirm it denies rather than admits.

## Book GA — Golden Additions

- [ ] **GA1** — For each upload/media/messaging surface, confirm hash-matching, a staffed review queue, preservation, CyberTipline reporting, and the 48-hour NCII removal process exist before scale.
- [ ] **GA2** — Inspect the assistant's data role; confirm least-privilege, no credential/admin reach, ingested content treated as data, and the injection/disclosure battery gates prompt/tool changes.
- [ ] **GA3** — Attempt a recovery with only the request as evidence; confirm it requires an on-file channel, cooling-off with notice, and full session revocation on completion.
- [ ] **GA4** — Census every domain's full DNS record set against live services; confirm no dangling records and registrar/DNS accounts carry phishing-resistant MFA and locks.
- [ ] **GA5** — Submit a state-changing request without a token and by GET; confirm both fail, and census served cookies for `HttpOnly; Secure; SameSite`.
- [ ] **GA6** — Census hand-written endpoints for string-built queries/commands; confirm parameterised access only, with one marked payload per class proven and removed.
- [ ] **GA7** — List accounts with admin/personal-data reach; confirm each has a passkey as primary factor and no weaker fallback remains enrolled.
- [ ] **GA8** — Sign in to each of the five control planes; confirm hardware-bound keys only, a separately stored break-glass key, and logged time-bound elevations.
- [ ] **GA9** — Read the findings queue; confirm KEV clocks (3 days internet-facing, 14 other), EPSS-then-CVSS ranking, and no finding past 60 days without a signed risk acceptance.
- [ ] **GA10** — Confirm every dependency is pinned to an immutable identifier, installs run from the lockfile, the SBOM/lockfile set is banked with the release, and third-party scripts carry SRI.
- [ ] **GA11** — Walk the payment surface: risk scoring, 3DS step-up, velocity limits, card-testing protection, payout holds, original-instrument refunds, and dual-approval payee changes with callback.
- [ ] **GA12** — Diff the non-human identity register against reality; confirm every integration/key/token has an owner, scope, expiry ≤ 12 months, and unused grants are revoked.
- [ ] **GA13** — Race a guarded mutation (double-submit, replay, step-skip); confirm atomic check-and-write with idempotency, server-side step validation, and a paginated, rate-limited public feed.
- [ ] **GA14** — For each host, confirm the named mitigation layer, cache-served public pages, rate limits on heavy endpoints, and a restore-proven copy outside both providers' failure domains.
- [ ] **GA15** — Fetch a security log record older than 90 days; confirm 13-month retention in a store production credentials cannot delete, and read the blind-spot register and monthly alert review.
- [ ] **GA16** — Attempt admin access from a device not on the inventory; confirm refusal, and attestation of encryption/patch state at the quarterly review.
- [ ] **GA17** — Send a test report through the disclosure inbox; confirm the policy's clocks (3-day acknowledgement, 7-day assessment, 90-day resolution target) and safe harbor are published via security.txt.
- [ ] **GA18** — Inventory every third-party script per page with owner and justification; confirm none loads on payment, login, recovery, or consent pages, and script changes there are detected.
- [ ] **GA19** — Upload a work; confirm provenance metadata survives, the original is stored immutably with an ingest hash, AI media is labelled, and the impersonation takedown playbook exists.
- [ ] **GA20** — For motion data, confirm highest-tier classification, purpose-bound consent, a retention/destruction schedule, separate identifier vaulting, and a recorded re-identification attempt before any "anonymous" release.
- [ ] **GA21** — Use support tooling; confirm personal data is masked by default, full records open per ticket with a reason, bulk export is disabled, and no single person can vet, approve, and pay out.
- [ ] **GA22** — Read the postmortem index; confirm every incident and near-miss has one within 7 days, blameless, with owned dated actions converted to laws, checks, or register entries.
- [ ] **GA23** — Complete login, recovery, and payment with paste blocked nowhere, a password manager, and a screen reader; confirm no cognitive test is the sole gate.
- [ ] **GA24** — Read the cryptographic inventory; confirm every use names algorithm, key size, protocol, provider, and confidentiality lifetime, with vendor PQ postures recorded.
- [ ] **GA25** — Verify at the served edge, quarterly, that TLS is 1.3 with hybrid PQ key agreement on every estate, and that 10-year+ data classes ride it or carry a dated exception.
- [ ] **GA26** — Census symmetric crypto; confirm AES-256 in new work, no AES-128, and SSH on OpenSSH 9.0+ with default hybrid PQ key exchange enabled.
- [ ] **GA27** — Read the insurance evidence folder against the application; confirm every answer is evidence-backed and insurer minimums are register findings where unmet.
- [ ] **GA28** — For each paid provider, confirm a spend cap or balance alert set in the account, or a health-watch cadence with the balance as an owned register line.
- [ ] **GA29** — Change a prompt in staging; confirm the banked eval set re-scored before ship and the results are recorded with date and set version.
- [ ] **GA30** — Simulate provider failure and exhaustion; confirm the surface answers with one truthful unavailable state in its own voice and no provider internals reach the visitor.
- [ ] **GA31** — Send an over-long conversation; confirm the stated context rule degrades it (summarise/narrow/decline), the failure is logged with its size, and constraints are never silently dropped.
- [ ] **GA32** — Break a test surface; confirm the error lands in a log the surface cannot erase and abnormal volume rides the alert path.
- [ ] **GA33** — Inventory every agent-held credential; confirm none is production-scoped or deletion-capable, destructive operations require per-operation human confirmation, and backups sit outside every agent credential's reach.
- [ ] **GA34** — Take the next AI-suggested package; verify at the registry that it exists, is the intended package, and predates the suggestion — before installing.
- [ ] **GA35** — Run the tenant baseline tool (e.g. ScubaGoggles) on cadence; confirm every deviation sits in the register with reason and expiry.
- [ ] **GA36** — Attempt to consent an unconfigured third-party app as a normal user; confirm default-deny blocks it, and Marketplace installs are allowlist-only.
- [ ] **GA37** — Share a file externally; confirm allowlist-only enforcement, warnings outside it, recipients-only access checks, and private-by-default on new items.
- [ ] **GA38** — Confirm Takeout is disabled tenant-wide, POP/IMAP are off, external calendar sharing is free/busy only, and external chat file sharing is off.
- [ ] **GA39** — List every domain-wide delegation client and its scopes; confirm each is registered, narrow, and changes carry second-founder approval where supported.
- [ ] **GA40** — Tabletop a vendor breach notice; confirm same-day revoke/rotate of every token that vendor touches and a log hunt across connected platforms.
- [ ] **GA41** — Diff the platform's accessed-applications list against the NHI register; confirm unused grants revoked, departed-vendor grants removed, and accounts disabled at 45 days dormant.
- [ ] **GA42** — Scan CRM cases, tickets, chats, and notes fields for key-shaped patterns; confirm no secret is stored in any SaaS record.
- [ ] **GA43** — Perform a sample restore of SaaS data (mail/Drive and database + Storage separately) from the outside-tenant backup; confirm the quarterly record exists.
- [ ] **GA44** — Run each platform's scheduled open-format export and confirm it lands outside the provider, while the account is healthy.
- [ ] **GA45** — Count super admins (2–8); confirm separate cloud-only admin accounts, self-recovery disabled, the written alternate recovery path rehearsed, and one recovery mailbox outside the tenant.
- [ ] **GA46** — Confirm tenant session settings: 12-hour forced re-authentication, "trust this device" disabled, second-factor enrolment window of one day to one week.
- [ ] **GA47** — Confirm every system-defined tenant alert rule is enabled and routed to both founders, and the weekly alert-centre review is recorded.
- [ ] **GA48** — Read the log-source inventory; confirm each platform's logs export outside the tenant before its native window closes, at 12-month house retention.
- [ ] **GA49** — Read the processor clock register; confirm each processor's terms location/version, verbatim breach-notice term, subprocessor subscription, and objection window, routed to a monitored inbox.
- [ ] **GA50** — Run each platform console's own security tooling; confirm zero unwaived errors on the database platform, no public bucket holding client data, and founders-only organisation membership.
- [ ] **GA51** — Query each zone's CAA records; confirm issue and issuewild name only the authorities in the certificate-transparency record for that zone, and iodef routes to a monitored inbox.
- [ ] **GA52** — For each system, confirm a threat-model file and an organisation-context file exist, were read first by the last review, and any code contradiction was reported for correction the same run.
- [ ] **GA53** — Trace a stored value into every later context (render, query, export, log, index); confirm identifier positions are allowlist-checked and template, expression, and header composition never take submitter data as program text.
- [ ] **GA54** — Attempt typed deserialization of untrusted bytes and extraction of an archive containing absolute, `..`, symlink, and device entries; confirm both are refused and expanded size is capped before writing.
- [ ] **GA55** — Probe existence, state, counts, error, timing, and preview paths as a reader without access; confirm nothing distinguishes a hidden record and every representation returns the same minimized field set.
- [ ] **GA56** — Edit an approved request after approval, replay its approval, and accept an invite after its issuer loses authority; confirm all three fail and acceptance takes its fields only from the stored artifact.
- [ ] **GA57** — For a reviewed surface, walk every sibling path to the same effect (aliases, previews, versions, ports, fallbacks, retries, error paths); confirm identical authentication, authorization, validation, limits, and filters on each.
- [ ] **GA58** — Follow a credentialed outbound request through a redirect to a different host and a hostname that resolves differently at connect time; confirm the credential is dropped or recomputed and the connected address is the checked address.
- [ ] **GA59** — Register and look up identifiers differing only in case or Unicode composition; confirm they resolve as one identifier, and confirm composite keys include resource type and owning principal in an unambiguous encoding.
- [ ] **GA60** — Submit a guarded effect with no proof, a replayed proof, a stale proof, and a failing verifier; confirm the server verifies result, action, and hostname and every case is denied.
- [ ] **GA61** — Run small growth fixtures against each parser, matcher, and query on untrusted input; confirm proven bounds on depth, count, expanded size, evaluation time, and fan-out, including in locked dependencies.
- [ ] **GA62** — Inspect released files, transforms, exports, and their public names; confirm metadata is allowlist-only, internal paths and tenant prefixes are stripped, and only GA19 provenance credentials survive.
- [ ] **GA63** — End a granting state (disable, delete, downgrade, consent withdrawal) and probe every copy — sessions, tokens, factors, caches, replicas, pushed configuration; confirm all refuse and a reused refresh credential revokes the family.
- [ ] **GA64** — Narrow, withdraw consent for, or delete a record; confirm every copy (index, cache, embedding, thumbnail, export, analytics, backup, queued artifact) is invalidated or re-filtered and cannot recreate the data.
- [ ] **GA65** — Enumerate every host, alias, preview, branch, version, staging name, and static path reaching a surface; confirm each carries the canonical policy or is closed, and no preview binds production data.
- [ ] **GA66** — Read each pipeline as authorization code; confirm untrusted code never runs with protected secrets, inputs enter only as validated single lines, credentials are job-scoped and expiring, and attestations are verified against the exact artifact's digest.
- [ ] **GA67** — Inspect crash, support, and diagnostic handling; confirm dumps are filtered or disabled, bundles are redacted, built from an explicit include list, stored privately outside any webroot, and retention-bounded.
- [ ] **GA68** — Run untrusted code only in the OS sandbox; confirm no external network, allowlisted empty environment, read-only target, confined scratch, resource limits, offline toolchain settings, and full process-group kill and scratch deletion on every exit path.
- [ ] **GA69** — For the last delegated review, confirm the finder did not verify its own candidate, reviewers ran proven read-only, the launch was approved with count, cost, and directories stated, and replies were saved unchanged.
- [ ] **GA70** — Inspect agent memory; confirm every entry records writer, source, principal, and scope, retrieval filters by principal and scope in the query itself, and lower-trust memory never acts as instruction, policy, or another principal's fact.
- [ ] **GA71** — Inspect every tool, connector, skill, and workspace instruction source; confirm each is inert until a recorded trust decision, approval is bound to its content hash, and no peer metadata widens capability beyond the allowlist.
- [ ] **GA72** — Inventory every loaded model artifact; confirm each is digest-pinned across download, cache, and rollback, loads in a non-executing format, and runs with remote/custom code off or isolated.
- [ ] **GA73** — For each assembled-context surface, list every destination (provider, traces, evals, fine-tuning, tool arguments); confirm each is named in the processor record, receives only authorized fields, and honours bounded retention and deletion.
- [ ] **GA74** — Send cross-window messages, credentialed CORS requests, and WebSocket upgrades from non-allowlisted and near-match origins; confirm each is refused and only exact allowlisted origins pass.
- [ ] **GA75** — Submit user-supplied, stored, and server-generated redirect targets including protocol-relative, backslash, and executable/data schemes; confirm each is validated with the client's parser against the scheme/destination allowlist or refused.
- [ ] **GA76** — Upload markup-capable and mislabelled files; confirm served content type comes from the decoded-content allowlist with a no-sniff header, and HTML/SVG are served as attachments or from an untrusted-content origin only.
- [ ] **GA77** — Take a signed link and change its principal, operation, object, version, audience, or expiry, and replay it after the underlying access is revoked; confirm every altered or outlived reference fails.
- [ ] **GA78** — Call the same code directly and via alternate hosts with spoofed forwarded headers in case, underscore, and duplicate forms; confirm forwarded values are trusted only on the verified intermediary path and stripped elsewhere.
- [ ] **GA79** — Connect with an unknown or changed host key, including through a jump host; confirm the connection is refused, and confirm every authorized key maps to a named account with the narrowest supported restrictions.
- [ ] **GA80** — Restore a snapshot containing a since-revoked credential, a deleted record, and a now-prohibited configuration; confirm each is re-authorized against current policy and lifecycle and none returns to service.
- [ ] **GA81** — With read access to a single object, attempt directory, prefix, version, and catalogue listing; confirm listing is separately authorized and returns only names and metadata the caller may see.
- [ ] **GA82** — Send a webhook with a missing, wrong, or replayed signature, a signature over re-serialized bytes, and a duplicate delivery; confirm each is refused or deduplicated before parsing, dispatch, or any side effect.
- [ ] **GA83** — Force a dependency failure and a repeatedly failing record; confirm total retries across all layers stay within one budget with backoff and circuit-opening, and the poison record is quarantined without blocking queued work.
- [ ] **GA84** — Run the advisory sweep over locked, vendored, bundled, base-image, and plugin components; confirm every advisory at medium or above carries a written reachability decision and undecided advisories remain open register lines.
- [ ] **GA85** — Request a cached response while varying host, scheme, cookies, role, authorization, and negotiation headers, and request a credentialed response as another reader; confirm the key covers every varying input and no credentialed response is ever reused.
- [ ] **GA86** — Present tokens with a self-selected algorithm or key selector, wrong issuer/audience, expired or not-yet-valid times, and a re-parsed body after verification; confirm complete verification precedes any field read and every failure returns the identical result.
- [ ] **GA87** — Attempt to link an identity without a current session, without proving ownership of the new identity, with callback state from another account/session, and with an identifier already on another account; confirm each attempt fails.
- [ ] **GA88** — From a sibling host under the same registrable domain, submit a state-changing request carrying the session cookie; confirm it fails without a session-bound token or an exact Origin match.
- [ ] **GA89** — Read the latest security report; confirm key-establishment posture is graded as its own class (negotiated group, offered-vs-preferred, TLS 1.3 precondition, certificate signature posture) in readiness language only, with no "quantum-proof/safe/secure" wording, score, or compliance claim.
- [ ] **GA90** — Read every harvest-now-decrypt-later finding; confirm each names the data class, its secrecy horizon against NIST IR 8547 (2030/2035), and the collection-day start, grades inference at REVIEW and inventoried class at FAIL, and no bare classical-only line appears.
- [ ] **GA91** — Read a readiness report citing the federal record; confirm NIST IR 8547, CNSA 2.0, and EO 14412 / OMB M-26-15 are framed as the market's shared clock only, with no statement that a federal milestone binds a buyer it does not in law apply to.
- [ ] **GA92** — Read the latest report's certificate line; confirm signature and key algorithms are named and stated as classical-today with no adverse verdict while production post-quantum issuance does not exist.
- [ ] **GA93** — Compare a bulk served-check failure census by transport signature against the origin's measured health; confirm the finding names the edge, and no result through the flap is reported settled outside an open window.
- [ ] **GA94** — Read the door watch log for every write, deploy, and recovery route; confirm each carries a probe on its stated cadence and queued work names the closed door it waits behind.
- [ ] **GA95** — Take the last alert wave; confirm a second, independent vantage corroborated it before escalation, or the finding names the instrument and its client path.
- [ ] **GA96** — Census every scanner pattern that runs over untrusted bodies; confirm each run is bounded by its object's grammar and the pathological-body control completes within its stated budget.
- [ ] **GA97** — Diff the old zone's full record set against the new zone's after any nameserver move; confirm every absence is restored or ruled deliberate, and the standing subdomain read is current.
- [ ] **GA98** — For the last adopted tool, read its installer's reach at the code or manifest before its first run; confirm installation stays inside the tool's fence and any escape is in the adoption record.
- [ ] **GA99** — Read the last alert flood or flap period; confirm alerts aggregated per incident, email fired only for a sustained outage, and flaps were logged silently.
- [ ] **GA100** — Pick a scanner result in the record; confirm it rests on check detail verified at source, with the headline score recorded, if at all, as the vendor's claim.
- [ ] **GA101** — Pick the last security-relevant console write; confirm it was verified in the served record itself — zone, policy, or header as answered — not in the form that wrote it.
- [ ] **GA102** — After a deploy touching a cached asset, fetch both the versioned URL and the bare path; confirm the bodies match the shipped files, or the purge and its post-purge read are recorded.
- [ ] **GA103** — Take the last terminated process; confirm its classification rests on the mechanism's own record (cgroup counters, supervisor log, stated limit) beside the exit code, or stands UNVERIFIED with the unread record named.
- [ ] **GA104** — For every protected route, confirm the authorization decision is made in the route handler and data layer with field-level write allowlists, and the API inventory was enumerated from traffic, not memory.
- [ ] **GA105** — Exercise every portal surface signed out and hint-present-but-unconfirmed; confirm no owner chrome or owner data appears in the responses or the rendered page in either state.
- [ ] **GA106** — Pick the last changed payment instruction; confirm the payment record carries an out-of-band confirmation on a pre-registered channel and the cooling-off dates before the payment moved.
- [ ] **GA107** — Read the mailbox rule inventory on the daily loop; confirm every forwarding, filter, or delegation rule has a named owner, and any new rule fired an alert the day it appeared.
- [ ] **GA108** — Inventory every corpus and tool surface within an agent's reach; confirm provenance is recorded, tool surfaces are allowlisted, and no retrieved text is treated as instruction.
- [ ] **GA109** — Read the dangling-name inventory; confirm it reads zero or names its exceptions, with certificate-transparency and typosquat monitoring current.
- [ ] **GA110** — For every detection and alert rule, confirm it is versioned, regression-tested against banked positive and negative cases, and carries its last known-positive firing or its UNVERIFIED mark.
- [ ] **GA111** — For the last incident, confirm volatile evidence was captured with chain-of-custody notes before remediation touched the surface.
- [ ] **GA112** — Run the named hostile-user battery on every account, upload, and payment surface; confirm each item is recorded pass, fail, or UNVERIFIED with its settler, and no item was silently skipped.
- [ ] **GA113** — Census every AI surface against harmful content, spam, key misuse, and abnormal usage; confirm moderation in front, rate caps around, spend ceilinged with no silent auto-top-up, and keys scoped, server-side only, and revoked on retirement.
- [ ] **GA114** — Inspect the decoy layer; confirm trap paths carry an engaging lure, no real credential, endpoint, or data stands in trap code or copy, the lure is unlinked and absent from sitemap and robots, and issued prizes are unique canary tokens whose presentation alerts immediately.
- [ ] **GA115** — Census every session cookie and session rule; confirm HttpOnly, Secure, and SameSite flags, stated idle and absolute lifetimes, rotation on authentication and privilege change, server-side revocation, enforced concurrent-session caps, and step-up before money and identity acts.
- [ ] **GA116** — Upload a test file with planted EXIF and GPS metadata; confirm the served copy is stripped, auth answers do not distinguish existing from nonexistent accounts, and profile fields are minimized with findability warned plainly.
- [ ] **GA117** — Read the pre-launch hostile census for the last surface to open sign-ups; confirm every checklist item settles PASS, FAIL with an owner, or UNVERIFIED with its settler, and sign-ups opened on a ruling over that record, not a date.
- [ ] **GA118** — Inspect every agent and computer-use environment; confirm no provider credential, session token, or signing key is inside it, credentials are injected host-side per action, and send, spend, publish, and state-changing acts carry per-action approval, a stated budget, and a read audit trace.
- [ ] **GA119** — Run the bad-network battery (mid-request switch, throttling, captive portal, slow API, signal loss after commit) on every account, upload, payment, and lead surface; confirm no duplicate record, double charge, or false success, and every submit carries a deadline, a retry, and a surviving idempotency key.
- [ ] **GA120** — Pick an undocumented endpoint or parameter; confirm its safety rests on verification, authorization, and rate limits alone, and no surface's safety argument relies on the path being unknown, unlisted, or unlinked.
- [ ] **GA121** — Inspect agent runs and merged external data; confirm no raw secret reaches an agent where injection exists, autonomy runs only in a pre-approved sandbox with a hard stop, and every merged source carries a manifest and stands UNVERIFIED until a named settler checks it.
- [ ] **GA122** — Plant a secret-pattern artifact in a deploy candidate; confirm the gate blocks the deploy outright, the failure message states the rule, the why, and the cure, and the blocked count is reported for the train.
- [ ] **GA123** — Read the standing-consent register; confirm every grant names scope, surface, and expiry or review date, none covers money, sends, deletes, or credentials, and each revocation is recorded where its consent was recorded.
- [ ] **GA124** — Read the last agent session records; confirm each declares its three legs before running with the tool grants proving each answer, and no session holding all three ran consequential acts autonomously.
- [ ] **GA125** — Run the cross-user matrix through the public API with the publishable key as two users, a visitor, and an anonymous user; confirm cross-user reads, writes, deletes, privileged columns, functions, and buckets are all refused, with dated output per table and identity.
- [ ] **GA126** — Diff the tool trust register against the live tool list; confirm every surface carries a hash-pinned description, reviewer, and review date, and a planted description change in a test server fires the alert and suspension.
- [ ] **GA127** — Read every agent, MCP, and connector configuration before its session runs; confirm none points at a production project holding personal data outside a registered exception, and the self-test probe's out-of-wall write and out-of-allowlist connection are both refused and recorded.
- [ ] **GA128** — Run a planted instruction against a tainted session; confirm it cannot change a recipient or a destination, both values remain the planned ones, and the source-and-sink declaration shows zero undeclared action channels.
- [ ] **GA129** — Read the last migration's pre-flight record; confirm zero public tables with RLS off, role-tested policies, no service-role key in client code or history, every advisor warning answered in writing, and every data path in the inventory naming its authorization check and identity.
- [ ] **GA130** — Read the legacy-credential migration register; confirm zero entries without a replacement, and every closed entry carries recorded provider-rejection evidence and its re-pointing date.
- [ ] **GA131** — For the last task combining untrusted content, sensitive data, and a state-changing action, confirm the record shows a fresh-session split with a typed handoff, or the named reason approval was chosen instead, and that no dropped leg was regained in the same session.
- [ ] **GA132** — Read the last injection-defence evaluation; confirm it states the attacker model, whether attacks were adaptive, the attempt budget, and the success rate under that budget, or grades UNVERIFIED.
- [ ] **GA133** — Capture a confirmation rendering for a send-class act; confirm recipient, full body or declared truncation with count, and every attachment and parameter are visible, and run a broker refusal test with a mutated target to confirm refusal before any credential attaches.
- [ ] **GA134** — Read the egress register against proxy or harness logs; confirm every domain reached is registered with purpose and owner, and unregistered-domain traffic reads FAIL.
- [ ] **GA135** — Submit a test abuse claim from an address the tester does not control; confirm it is held out of the action queue and logged as unvalidated, and diff the filing register against platform confirmations for zero unlogged filings.
- [ ] **GA136** — Read the phishable-factor register against provider settings for a sampled set of accounts; confirm factors match, no typed-code fallback survives on passkey-enrolled accounts outside an accepted-exposure entry, and every no-passkey entry carries compensating limits and a review date.
- [ ] **GA137** — Fetch served headers at plain URLs per host; confirm the directive table is banked, no `unsafe-inline`/`unsafe-eval` stands in `script-src` on authenticated surfaces without a named finding, no report-only policy is past its decision date, and the served Permissions-Policy denies powerful APIs by default per page class.
- [ ] **GA138** — Dump the policies, definer functions, and grants for each project; confirm every policy names identity, membership, or a ruled public flag, every definer function is private-schema or inventoried with an empty search path, a direct query as an unprivileged role returns only the public columns of any mixed table, and a test table created without row-level security is born with it enabled by the trigger.
- [ ] **GA139** — Census connected tool surfaces against the register; confirm every idle surface is disconnected or carries a written reason and reach class, and every decision-only surface carries its accepted-risk declaration with public copy showing no stronger claim.
- [ ] **GA140** — Exercise the passkey doors with fixtures — replayed challenge, unauthenticated listing, missing step-up, and mismatched-account step-up — and confirm each is refused, challenges are single-use and action-bound, and passkey management requires a fresh same-account assertion server-side.
- [ ] **GA141** — Open the identity provider's consent or account-picker screen as a user meets it; confirm it names the operator's own domain, not a vendor or project address, and that state and nonce refuse replay.
- [ ] **GA142** — Read the deferred-testing register; confirm external penetration testing carries its true state and a retest date, a claim census shows zero pentest claims while deferred, and the last restore exercise record shows a backup restored into a clean target and verified record by record.
- [ ] **GA143** — Run a two-session fixture on every surface serving a skeleton, placeholder, or cached waiting response; confirm both sessions — and an anonymous read where allowed — receive byte-comparable public geometry with no count, name, or shape difference traceable to the other session's record.
- [ ] **GA144** — Read the served-root census; confirm every root is registered with an owner, and every backup, dump, log, archive, secret-named, source, or test item in a root is dispositioned — cured, excepted with expiry, or standing as an owned finding — with mode anomalies listed beside it.
- [ ] **GA145** — Run the CSP hash census in both directions per policy and page set; confirm every served inline block's hash stands in its correct directive, every standing token names a live block or a dated transition, and no duplicate, malformed, wrong-directive, or over-ceiling condition stands.
- [ ] **GA146** — For the current widget release served into customer pages, confirm its bytes are content-addressed and immutable, the issued snippet pins them with subresource integrity, served bytes match the seated manifest, and the global, per-site, and per-version kill switches are exercised.
- [ ] **GA147** — Present a consequential request by voice or video likeness alone in a drill; confirm it is not acted on until confirmed out of band through a pre-registered channel the requester does not control, and that urgency or secrecy stops the act.
