# CARTER — Framework Mapping

Each law in [LAWBOOK.md](LAWBOOK.md) mapped to the closest anchors in
NIST Cybersecurity Framework 2.0, the OWASP body of work (Top 10:2025,
ASVS 5.0, and the OWASP specialty Top 10s), and the CIS Controls v8.1.
The mapping is a discovery layer, not a compliance claim: a law can
map to a framework item without the framework item carrying the law's
full weight, and several laws deliberately exceed or depart from the
frameworks (see the departures note in the lawbook). A dash means no
honest single anchor exists.

## Book A — Data & Access

| Law | NIST CSF 2.0 | OWASP | CIS v8.1 |
|---|---|---|---|
| A1 | PR.AA-03 | ASVS V8 (authorization); Top 10 A01 Broken Access Control | 3.3, 6.1 |
| A2 | PR.AA-01, PR.AA-03 | Top 10 A01; ASVS V8 | 3.3, 5.4, 6.1 |
| A3 | PR.DS-01 | Top 10 A01; ASVS V8 | 3.3 |
| A4 | PR.DS-01 | Top 10 A01 | 3.1, 3.3 |
| A5 | PR.AA-03 | Top 10 A01, A02 Security Misconfiguration | 3.3, 4.1 |
| A6 | PR.AA-03, PR.DS-01 | Top 10 A02 | 3.3, 4.1 |
| A7 | PR.AA-03 | Top 10 A01; ASVS V8 | 3.3, 6.2 |
| A8 | PR.AA-05 | ASVS V6 (stored cryptography) | 3.5, 16.11 |
| A9 | GV.OV-02, PR.AT-02 | — | 4.1, 14.9 |
| A10 | ID.AM-08, PR.DS-01 | ASVS V14 (data protection) | 3.1, 3.2 |

## Book S — Surfaces & Code

| Law | NIST CSF 2.0 | OWASP | CIS v8.1 |
|---|---|---|---|
| S1 | PR.DS-01 | Top 10 A02 | 3.3, 4.1 |
| S2 | ID.AM-02 | Top 10 A02 | 2.1, 4.1 |
| S3 | PR.AA-04 | Top 10 A02; ASVS V13 (configuration) | 4.1, 13.3 |
| S4 | PR.IP-01 | — | 4.1, 16.1 |
| S5 | PR.DS-01 | Top 10 A02, A09 (secrets in code) | 3.5, 16.9 |
| S6 | PR.AA-03 | Top 10 A01; ASVS V13 | 6.1, 16.9 |
| S7 | PR.DS-02 | Top 10 A03 (XSS class); ASVS V5 (output encoding) | 16.10 |
| S8 | PR.DS-02 | Top 10 A03 (log injection, CWE-117); ASVS V5 | 16.10 |
| S9 | PR.DS-01 | ASVS V6, V7 (cryptography, authentication) | 3.5, 16.11 |
| S10 | PR.AA-03 | SSRF Prevention Cheat Sheet; Top 10 A03 | 3.3, 13.4 |
| S11 | PR.AA-04 | Top 10 A02 | 4.1 |
| S12 | GV.SC-08, PR.IR-04 | RFC 9116 (cited by ASVS V1) | 17.1 |
| S13 | PR.DS-02 | Top 10 A10 Mishandling of Exceptional Conditions | 16.10 |
| S14 | PR.AA-03 | OWASP Automated Threats (OAT); API Security Top 10 API4 | 3.3, 13.4 |

## Book K — Secrets

| Law | NIST CSF 2.0 | OWASP | CIS v8.1 |
|---|---|---|---|
| K1 | PR.DS-01 | Top 10 A02, A09 | 3.5 |
| K2 | PR.AA-01 | ASVS V6 | 5.1, 6.1 |
| K3 | PR.AA-05, PR.IR-04 | ASVS V6 | 5.4, 6.7 |
| K4 | PR.AA-01 | — | 5.1 |

## Book I — Identity & Sessions

| Law | NIST CSF 2.0 | OWASP | CIS v8.1 |
|---|---|---|---|
| I1 | PR.AA-01 | ASVS V3 (session management) | 3.5, 6.1 |
| I2 | PR.AA-01, ID.RA-01 | ASVS V2 (authentication) | 5.4, 6.1, 14.2 |
| I3 | PR.AA-01 | ASVS V2; Top 10 A07 Authentication Failures | 5.4, 6.2 |
| I4 | PR.AA-01 | ASVS V3 | 6.1 |
| I5 | PR.AA-05 | ASVS V2, V3 | 5.4 |
| I6 | PR.AA-01 | ASVS V2 (NIST SP 800-63B alignment) | 5.2 |
| I7 | PR.AA-01 | ASVS V2, V13 | 5.4, 6.1 |
| I8 | GV.OV-02 | ASVS V3 | 5.4, 14.9 |
| I9 | PR.AA-03 | Top 10 A01; ASVS V8 | 14.2, 16.9 |
| I10 | PR.AA-01 | ASVS V2 | 5.4, 14.2 |

## Book E — Email & Domains

| Law | NIST CSF 2.0 | OWASP | CIS v8.1 |
|---|---|---|---|
| E1 | PR.AA-04, PR.DS-02 | — (CISA SCuBA / BOD 25-01 baselines) | 9.1, 9.5 |
| E2 | PR.AA-04 | — | 9.1 |
| E3 | GV.PO-02 | — (CAN-SPAM / FTC guidance) | 9.5 |
| E4 | PR.DS-01 | — | 9.5, 14.1 |

## Book T — Traps & Deception

| Law | NIST CSF 2.0 | OWASP | CIS v8.1 |
|---|---|---|---|
| T1 | PR.AA-03 | OWASP Automated Threats (OAT-019 fake account creation) | 13.4, 16.9 |
| T2 | PR.AA-04 | API Security Top 10 API4 (rate limiting) | 3.3, 13.4 |
| T3 | DE.AE-06, PR.AA-04 | — | 13.1, 13.6 |
| T4 | DE.AE-06 | — | 13.6 |
| T5 | PR.DS-01 | Top 10 A02 | 3.5 |
| T6 | DE.CM-03 | — | 13.1, 13.6 |

## Book L — Privacy & the Law

| Law | NIST CSF 2.0 | OWASP | CIS v8.1 |
|---|---|---|---|
| L1 | GV.PO-01, GV.PO-02 | ASVS V14 | 3.1, 14.1 |
| L2 | GV.PO-02 | ASVS V14 | 3.1, 3.6 |
| L3 | PR.DS-01 | ASVS V14 | 3.2, 3.3 |
| L4 | GV.PO-02 | — (COPPA) | 3.1 |
| L5 | GV.SC-02, GV.SC-04 | ASVS V14 | 3.2, 15.2 |
| L6 | PR.DS-01 | ASVS V3, V14 | 3.1 |
| L7 | GV.PO-01 | — | 14.1 |
| L8 | GV.RM-02 | — (FTC §5 precedent) | 14.1 |
| L9 | GV.OV-01, GV.PO-02 | — | 3.1, 14.9 |
| L10 | GV.PO-02 | — (WCAG 2.2) | 14.1 |
| L11 | PR.DS-01 | ASVS V14 | 3.1, 4.8 |

## Book V — Verification & Evidence

| Law | NIST CSF 2.0 | OWASP | CIS v8.1 |
|---|---|---|---|
| V1 | ID.RA-01, DE.CM-03 | ASVS V1 (verification) | 14.2, 18.1 |
| V2 | ID.RA-01 | ASVS V1 | 14.2 |
| V3 | GV.OV-02 | ASVS V7 (logging evidence) | 8.1, 14.9 |
| V4 | PR.IR-04 | — | 17.4 |
| V5 | PR.IP-03 | ASVS V1 | 14.2, 18.3 |
| V6 | PR.IP-01 | — | 14.2, 18.1 |
| V7 | PR.AA-04 | — | 13.4 |
| V8 | RC.RP-01, PR.DS-01 | — | 11.1–11.5 |
| V9 | PR.DS-02 | Top 10 A10 | 4.1, 16.10 |
| V10 | ID.RA-02, ID.RA-08 | — | 7.1 |
| V11 | PR.IP-01 | ASVS V1 | 16.1, 18.1 |
| V12 | PR.IP-01 | ASVS V1 | 16.1 |
| V13 | PR.IP-03 | — | 16.1, 18.1 |
| V14 | PR.IP-01 | ASVS V1 | 14.2 |
| V15 | PR.IP-01 | — | 2.2, 16.1 |
| V16 | ID.AM-08 | — | 2.1, 14.9 |
| V17 | PR.IP-03, RC.RP-05 | — | 11.1, 16.1 |
| V18 | ID.RA-01, PR.IP-01 | ASVS V1 | 14.2, 18.1 |
| V19 | PR.IP-01 | ASVS V1 | 16.1, 18.1 |

## Book BA — Benchmark Additions

| Law | NIST CSF 2.0 | OWASP | CIS v8.1 |
|---|---|---|---|
| BA1 | GV.OC, GV.RM, GV.RR, GV.PO, GV.OV, GV.SC | — | 14.1, 14.9 |
| BA2 | ID.AM-01–08 | ASVS V1 | 1.1, 2.1, 3.1, 15.1 |
| BA3 | PR.DS-01, PR.DS-10 | ASVS V14 | 3.1, 3.6, 3.7 |
| BA4 | PR.AA-01 | ASVS V2 (NIST SP 800-63B-4) | 5.2, 6.1 |
| BA5 | PR.AA-01, PR.AA-05 | ASVS V2 | 5.1–5.4, 6.1, 6.7 |
| BA6 | PR.AA-04 | Top 10 A02 | 4.1, 4.2 |
| BA7 | GV.SC-04, PR.DS-06 | Top 10 A03, A08 | 2.1, 7.3, 10.4, 15.2 |
| BA8 | DE.CM-01, DE.AE-02 | Top 10 A09; ASVS V7 | 8.1–8.11, 13.1 |
| BA9 | DE / RS / RC functions | — | 11.1, 13.1, 17.1–17.9 |
| BA10 | PR.DS-02 | Top 10 A10 | 16.10 |

## Book GA — Golden Additions

| Law | NIST CSF 2.0 | OWASP | CIS v8.1 |
|---|---|---|---|
| GA1 | GV.PO-02 | — (18 U.S.C. §2258A; TAKE IT DOWN Act) | 14.1 |
| GA2 | PR.AA-03, PR.DS-01 | LLM Top 10 LLM01/02/06; Agentic Top 10 | 3.3, 16.9 |
| GA3 | PR.AA-05 | ASVS V2 | 5.4, 6.7 |
| GA4 | ID.AM-03, PR.AA-04 | — | 3.1, 9.1, 13.3 |
| GA5 | PR.AA-01 | Top 10 A01 (CSRF class); ASVS V3, V4 | 3.5, 6.1 |
| GA6 | PR.DS-02 | Top 10 A05 Injection (CWE-89); ASVS V5 | 16.10 |
| GA7 | PR.AA-01 | ASVS V2 (NIST SP 800-63B-4) | 5.2, 6.1 |
| GA8 | PR.AA-01 | ASVS V2 | 5.2, 6.1, 6.8 |
| GA9 | ID.RA-01, PR.IP-02 | — (CISA KEV; FIRST EPSS) | 7.1–7.7 |
| GA10 | GV.SC-04, PR.DS-06 | Top 10 A03, A08 | 2.1, 7.3, 10.4, 16.4 |
| GA11 | PR.AA-03 | OWASP Automated Threats OAT-001/019 | 3.3, 14.1 |
| GA12 | PR.AA-01, GV.SC-04 | OWASP NHI Top 10 | 5.1, 6.1, 15.2 |
| GA13 | PR.DS-02 | Top 10 for Business Logic Abuse BLA1–BLA3 | 3.3, 16.10 |
| GA14 | PR.IR-03, RC.RP-01 | — (CISA #StopRansomware) | 11.1, 13.3, 13.10 |
| GA15 | DE.CM-01, DE.AE-02 | Top 10 A09; ASVS V7 | 8.1, 8.10, 8.11, 13.1 |
| GA16 | PR.AA-02 | — (NIST SP 800-207 zero trust) | 4.1, 6.8 |
| GA17 | GV.SC-08, PR.IR-04 | — (RFC 9116; CISA BOD 20-01) | 7.1, 17.1 |
| GA18 | PR.DS-06 | Top 10 A03; PCI DSS 4.0 req. 6.4.3, 11.6.1 | 4.8, 10.4 |
| GA19 | PR.DS-07 | — (C2PA 2.2; EU AI Act Art. 50) | 3.1 |
| GA20 | PR.DS-01 | ASVS V14 | 3.1, 3.2 |
| GA21 | PR.AA-03, GV.OV-03 | Top 10 A01 | 3.3, 5.3, 14.8 |
| GA22 | PR.IR-04, PR.IP-01 | — | 17.4, 17.9 |
| GA23 | GV.PO-02 | ASVS V2 (WCAG 2.2 SC 3.3.8) | 14.1 |
| GA24 | PR.DS-01 | ASVS V6 | 3.5 |
| GA25 | PR.DS-02 | — (NIST IR 8547; RFC 10024) | 3.5 |
| GA26 | PR.DS-01 | ASVS V6 (NSA CNSA 2.0) | 3.5 |
| GA27 | GV.OV-01 | — | 14.1, 17.1 |
| GA28 | PR.IR-03 | API Security Top 10 API4 | 13.4 |
| GA29 | PR.AA-03 | LLM Top 10 LLM01/02 | 16.9 |
| GA30 | PR.DS-02 | Top 10 A10 | 16.10 |
| GA31 | PR.DS-01 | LLM Top 10 LLM01 | 16.9 |
| GA32 | DE.CM-01 | Top 10 A09; ASVS V7 | 8.1, 13.1 |
| GA33 | PR.AA-01, PR.AA-03 | Agentic Top 10; NHI Top 10 | 5.1, 6.1, 11.1 |
| GA34 | GV.SC-04 | Top 10 A03 | 2.1, 7.3 |
| GA35 | GV.PO-01, PR.AA-04 | — (CISA SCuBA / BOD 25-01) | 4.1, 14.1 |
| GA36 | PR.AA-03 | NHI Top 10 NHI2 | 6.1, 6.2 |
| GA37 | PR.DS-01 | — (CISA SCuBA GWS.DRIVEDOCS) | 3.2, 3.3 |
| GA38 | PR.DS-01 | — (CISA SCuBA GWS) | 3.2 |
| GA39 | PR.AA-01 | NHI Top 10 NHI1 | 5.1, 6.1 |
| GA40 | PR.IR-04, GV.SC-07 | NHI Top 10 | 15.6, 17.4 |
| GA41 | PR.AA-05 | NHI Top 10 NHI1/8/9/10 | 5.3, 5.4, 6.7 |
| GA42 | PR.DS-01 | NHI Top 10; Top 10 A09 | 3.5 |
| GA43 | RC.RP-01, PR.DS-01 | — | 11.2, 11.4, 11.5 |
| GA44 | GV.SC-07, RC.RP-05 | — | 3.6, 15.7 |
| GA45 | PR.AA-01, PR.AA-05 | — (CISA SCuBA GWS.COMMONCONTROLS) | 5.1, 6.8 |
| GA46 | PR.AA-01 | ASVS V3 (CISA SCuBA) | 6.1 |
| GA47 | DE.CM-01, DE.AE-02 | — (CISA SCuBA) | 8.11 |
| GA48 | DE.CM-01 | — | 8.1, 8.10 |
| GA49 | GV.SC-02, GV.SC-04 | — (GDPR Arts. 28, 33) | 15.1, 15.2, 15.4, 15.6 |
| GA50 | PR.AA-04 | Top 10 A02 | 4.1 |
| GA51 | PR.AA-04 | — | — |
| GA52 | GV.RM-01, ID.RA-01 | ASVS V1 (architecture, threat modelling) | 14.1, 16.1 |
| GA53 | PR.DS-02 | Top 10 A05 Injection; ASVS V5 | 16.10 |
| GA54 | PR.DS-02 | Top 10 A08 Integrity Failures; ASVS V5, V14 | 16.10 |
| GA55 | PR.AA-03, PR.DS-01 | Top 10 A01; ASVS V8 | 3.3, 6.1 |
| GA56 | PR.AA-03 | Top 10 for Business Logic Abuse; ASVS V8 | 3.3, 16.10 |
| GA57 | PR.AA-03, PR.AA-04 | Top 10 A01, A02; ASVS V8, V13 | 4.1, 6.1 |
| GA58 | PR.DS-02 | SSRF Prevention Cheat Sheet; ASVS V5 | 13.4 |
| GA59 | PR.AA-01, PR.DS-01 | ASVS V2, V3 | 5.1, 6.1 |
| GA60 | PR.AA-03 | OWASP Automated Threats (OAT); ASVS V2 | 13.4, 16.9 |
| GA61 | PR.IR-03 | API Security Top 10 API4 (resource consumption); ASVS V13 | 13.4, 16.10 |
| GA62 | PR.DS-01 | ASVS V14 | 3.1, 3.3 |
| GA63 | PR.AA-01, PR.AA-05 | ASVS V3 | 5.4, 6.1, 6.7 |
| GA64 | PR.DS-01, PR.DS-10 | ASVS V14 | 3.1, 3.6, 3.7 |
| GA65 | PR.AA-04 | Top 10 A02; ASVS V13 | 4.1 |
| GA66 | GV.SC-04, PR.DS-06 | Top 10 A03, A08 | 2.1, 16.4 |
| GA67 | PR.DS-01 | ASVS V7, V14 | 3.5, 8.1 |
| GA68 | PR.DS-02 | ASVS V1 | 16.9, 18.1 |
| GA69 | GV.OV-02 | ASVS V1 | 14.2, 18.1 |
| GA70 | PR.DS-01, PR.AA-03 | LLM Top 10 LLM01/02/06 | 3.3, 16.9 |
| GA71 | PR.AA-03, GV.SC-04 | Agentic Top 10; LLM Top 10 LLM03 | 2.1, 16.9 |
| GA72 | PR.DS-06, GV.SC-04 | Top 10 A03, A08; LLM Top 10 LLM03 | 2.1, 10.4 |
| GA73 | PR.DS-01, GV.SC-02 | ASVS V14; LLM Top 10 LLM02 | 3.1, 3.2, 15.2 |
| GA74 | PR.AA-03 | Top 10 A01; ASVS V4, V13 | 3.3, 13.4 |
| GA75 | PR.AA-03 | Top 10 A01, A02; ASVS V13 | 3.3, 4.1 |
| GA76 | PR.DS-02 | Top 10 A03; ASVS V12 (file upload), V5 | 3.3, 10.4, 16.10 |
| GA77 | PR.AA-03, PR.DS-01 | Top 10 A01; ASVS V4, V8 | 3.3, 6.1 |
| GA78 | PR.AA-03, PR.AA-04 | Top 10 A01, A02; ASVS V13 | 4.1, 13.3 |
| GA79 | PR.AA-01, PR.AA-02 | ASVS V2, V13 | 5.1, 6.1, 6.8 |
| GA80 | RC.RP-01, PR.IP-03 | — | 11.1–11.5 |
| GA81 | PR.AA-03 | Top 10 A01; ASVS V8 | 3.3, 6.1 |
| GA82 | PR.AA-03, PR.DS-02 | API Security Top 10 API8; ASVS V13 | 3.3, 13.4 |
| GA83 | PR.IR-03, PR.DS-02 | Top 10 A10; API Security Top 10 API4 | 13.4, 16.10 |
| GA84 | ID.RA-01, PR.IP-02 | Top 10 A03 | 7.1–7.7, 10.4 |
| GA85 | PR.DS-01, PR.AA-03 | Top 10 A01, A02; ASVS V13 | 3.3, 4.1 |
| GA86 | PR.AA-01 | Top 10 A07; ASVS V2, V3, V6 | 5.4, 6.1 |
| GA87 | PR.AA-01, PR.AA-05 | Top 10 A07; ASVS V2, V3 | 5.4, 6.1, 6.7 |
| GA88 | PR.AA-01 | Top 10 A01 (CSRF class); ASVS V3, V4 | 3.5, 6.1 |
| GA89 | PR.DS-01 | — (NIST IR 8547; FIPS 203; RFC 10024) | 3.5 |
| GA90 | ID.RA-01, PR.DS-01 | — (NIST IR 8547) | 3.5, 7.1 |
| GA91 | GV.OV-01, PR.DS-01 | — (NIST IR 8547; NSA CNSA 2.0; EO 14412; OMB M-26-15) | 3.5 |
| GA92 | PR.DS-01 | — (FIPS 204; FIPS 205) | 3.5 |
| GA93 | DE.CM-03, DE.AE-02 | — | 13.1, 13.6 |
| GA94 | DE.CM-03 | — | 13.1 |
| GA95 | DE.AE-02, DE.CM-03 | Top 10 A09; ASVS V7 | 8.11, 13.1 |
| GA96 | PR.DS-02 | Top 10 A03 (ReDoS, CWE-1333); ASVS V5 | 16.10 |
| GA97 | ID.AM-03, PR.AA-04 | — | 3.1, 9.1 |
| GA98 | GV.SC-04, PR.DS-06 | Top 10 A03 (supply chain) | 2.1, 7.3 |
| GA99 | DE.AE-02 | Top 10 A09 | 8.11, 13.1 |
| GA100 | ID.RA-01 | ASVS V1 (verification) | 7.1, 14.2 |
| GA101 | PR.AA-04 | Top 10 A02 Security Misconfiguration | 4.1 |
| GA102 | PR.DS-06, PR.IP-03 | Top 10 A08 (integrity failures) | 16.1 |
| GA103 | DE.AE-02, DE.AE-03 | Top 10 A09; ASVS V7 | 8.1, 13.1 |
| GA104 | PR.AA-03 | Top 10 A01 Broken Access Control; ASVS V4, V8 | 6.1, 6.2 |
| GA105 | PR.AA-01, PR.AA-03 | Top 10 A01; ASVS V3, V8 | 6.1 |
| GA106 | PR.AA-05, GV.SC-07 | — (business email compromise / vishing class) | 9.5, 14.1 |
| GA107 | DE.AE-02 | Top 10 A09 | 8.11, 9.5 |
| GA108 | PR.AA-03 | LLM Top 10 LLM01; Agentic Top 10 | 16.9 |
| GA109 | ID.AM-03, PR.AA-04 | — | 3.1, 13.3 |
| GA110 | DE.CM-01, DE.AE-02 | Top 10 A09; ASVS V7 | 8.11, 13.1 |
| GA111 | PR.IR-04, DE.AE-03 | ASVS V7 (logging evidence) | 8.1, 17.4 |
| GA112 | PR.AA-01, ID.RA-01 | ASVS V2, V3; Top 10 A04 Insecure Design | 5.4, 6.1, 16.9 |
| GA113 | PR.AA-03, PR.IR-03 | LLM Top 10 LLM01/06; API Security Top 10 API4 | 3.3, 13.4, 16.9 |
| GA114 | DE.AE-06, PR.AA-04 | — | 13.1, 13.6 |
| GA115 | PR.AA-01 | ASVS V3 (session management) | 3.5, 6.1 |
| GA116 | PR.DS-01, GV.PO-02 | ASVS V14 (data protection), V8 | 3.1, 3.2, 3.3 |
| GA117 | GV.OV-02, ID.RA-01 | ASVS V1 (verification) | 14.2, 16.1, 18.1 |
| GA118 | PR.AA-01, PR.AA-03 | Agentic Top 10; NHI Top 10 | 5.1, 6.1, 16.9 |
| GA119 | PR.DS-02, PR.IP-01 | Top 10 A04 Insecure Design; ASVS V5 | 3.3, 16.10 |
| GA120 | PR.AA-03 | Top 10 A01 Broken Access Control; API Security Top 10 API8 | 3.3, 6.1 |
| GA121 | PR.AA-03, GV.OV-03 | LLM Top 10 LLM01/02; Agentic Top 10 | 5.1, 6.1, 16.9 |
| GA122 | PR.DS-01, PR.IP-01 | Top 10 A02, A09 (secrets in code) | 3.5, 16.1 |
| GA123 | PR.AA-05, GV.OV-02 | ASVS V4 (access control) | 5.4, 6.7, 14.9 |
| GA124 | PR.AA-03, GV.OV-03 | LLM Top 10 LLM01/06; Agentic Top 10 | 6.1, 16.9 |
| GA125 | PR.AA-03 | Top 10 A01; ASVS V8 (authorization) | 3.3, 6.1, 14.2 |
| GA126 | GV.SC-04, PR.AA-03 | Agentic Top 10; NHI Top 10 | 2.1, 15.2, 16.9 |
| GA127 | PR.AA-03, PR.DS-01 | LLM Top 10 LLM02/06; Agentic Top 10 | 3.3, 6.1, 16.9 |
| GA128 | PR.AA-03, PR.DS-02 | LLM Top 10 LLM01/02/05; ASVS V5 | 3.3, 16.10 |
| GA129 | PR.AA-03, PR.DS-01 | Top 10 A01, A02; ASVS V8, V13 | 3.3, 4.1, 14.2 |
| GA130 | PR.AA-01, PR.AA-05 | NHI Top 10; ASVS V6 | 5.1, 5.4, 6.7 |
| GA131 | PR.AA-03, PR.DS-01 | Agentic Top 10; LLM Top 10 LLM01/06 | 3.3, 6.1 |
| GA132 | ID.RA-01, PR.AA-03 | LLM Top 10 LLM01 | 14.2, 18.1 |
| GA133 | PR.AA-05 | ASVS V2, V4 | 5.4, 6.1 |
| GA134 | PR.AA-04, DE.CM-03 | Agentic Top 10 | 3.3, 13.3 |
| GA135 | GV.PO-02, PR.IR-04 | — (17 U.S.C. §512) | 14.1, 17.1 |
| GA136 | PR.AA-01 | ASVS V2 (NIST SP 800-63B-4) | 5.2, 6.1 |
| GA137 | PR.AA-04 | Top 10 A02; ASVS V13, V14 | 4.1 |
| GA138 | PR.AA-03 | Top 10 A01; ASVS V8 | 3.3, 6.1 |
| GA139 | PR.AA-03, GV.SC-04 | LLM Top 10 LLM01/06; Agentic Top 10 | 2.1, 16.9 |
| GA140 | PR.AA-01 | ASVS V2 (NIST SP 800-63B-4) | 5.2, 6.1 |
| GA141 | PR.AA-01, PR.AA-04 | ASVS V2 | 6.1 |
| GA142 | PR.IP-02, RC.RP-01 | — | 11.1, 18.1 |
| GA143 | PR.AA-03, PR.DS-01 | Top 10 A01; ASVS V8 | 3.3 |
| GA144 | ID.AM-02, PR.DS-01 | Top 10 A02 | 2.1, 3.3, 4.1 |
| GA145 | PR.AA-04 | Top 10 A02; ASVS V13 | 4.1 |
| GA146 | GV.SC-04, PR.DS-06 | Top 10 A03, A08 | 2.1, 7.3, 10.4 |
| GA147 | PR.AA-05, PR.AT-01 | ASVS V2 | 5.4, 6.7 |
