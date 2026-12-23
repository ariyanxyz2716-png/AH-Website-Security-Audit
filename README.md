# AH Website Security Audit Service — Phase 1

**Status:** Phase 1 (smallest $0 slice) — local files only.
**Date:** 23 December 2026
**Budget:** $0 — free-first. No paid API, no VPS, no subscription in the core path.
**No repo created, no scan run, no deployment made by this build.**

This repository is the public, shareable half of the service. It holds code,
workflows, templates, checklists and the marketing landing page — **never
client data**.

Full feasibility analysis:
`../FEASIBILITY-REPORT.md` (in `~/workspace/your_files/ah-website-security-audit/`)

---

## 1. What this is — and what it is not

**It is:** a manual, assisted website + API security audit service.
Ahsan runs an authorised audit and delivers a human-verified PDF report.
The "platform" is GitHub Actions + templates + checklists — not a
customer-login SaaS.

**It is not:**
- A certified penetration test, a compliance audit, or a guarantee that a
  site is secure. Reports say exactly that:
  *"Vulnerability assessment, not a certified pentest."*
- A live client dashboard / portal. GitHub Pages is static only and its
  terms do not allow it to be used as a commercial SaaS or to collect
  passwords / card numbers. Client management in Phase 1 is a manual,
  file-based workflow (private storage + signed scope letter).
- Real-time monitoring. "Monthly Security Monitoring" is a scheduled
  re-scan + PDF report — no alerting, no uptime SLA.
- An automated scanner that confirms vulnerabilities by itself. Every
  scanner alert is **Unverified** until a human checks it against
  evidence (see `checklists/manual-verification-checklist.md`).
  AI-generated inference is never presented as a confirmed vulnerability.

## 2. Architecture — $0

```
Client (USA / UK / Canada)
  │
  ├─ 1. Intake form + signed Scope / Authorization Letter (private storage)
  │     — NO scan starts without this. Ever.
  │
  ├─ 2. GitHub Actions (public repo = free standard runners)
  │     ├─ testssl.sh (GHCR) — TLS/SSL, JSON output
  │     ├─ headers check (scripts/headers-check.py — adapted from the
  │     │   AH Cyber Toolkit "Website Check": HTTPS HEAD request, reads
  │     │   Strict-Transport-Security, Content-Security-Policy,
  │     │   X-Content-Type-Options, X-Frame-Options, Referrer-Policy,
  │     │   Permissions-Policy; missing header ≠ automatically exploitable)
  │     ├─ Mozilla Observatory API (fail-soft, second opinion only)
  │     ├─ ZAP baseline — zaproxy/action-baseline@v0.15.0, passive only,
  │     │   allow_issue_writing: false (findings must never leak as a
  │     │   public GitHub Issue)
  │     ├─ Nuclei — safe templates only, pinned version
  │     └─ WeasyPrint — HTML template → PDF report
  │
  └─ 3. Human verification + PDF report (private delivery to the client)
```

### Public / private split — the single most important rule

| Location | What goes there |
|---|---|
| **Public repo** (this) | Code, workflows, landing page, templates, checklists, report template |
| **Private storage** (separate — private repo / encrypted Drive, never this repo) | Client name, target URLs/IPs, signed authorisation, raw scan output, PDF reports, audit history |

If it names a client, a target, or a finding, it does **not** belong in
this repo. `.gitignore` blocks `clients/`, `reports/`, `raw-scans/`,
`*.pdf` (generated reports) and any secrets by default.

### ApiSmart — optional add-on only, NOT in the core path

ApiSmart is a unified LLM API gateway, not a security scanner. It is
**not used anywhere in this workflow**. It may only be used if all of
these are true: the client explicitly approves it, the client funds it
(cheapest entry shown publicly was a $39 top-up; no free-credit amount
was verified — do not claim it is free), only redacted scanner output
is sent, and no credentials / tokens / PII / raw exploit data is sent.
The core $0 path is: scanner output + human analysis, no third-party
LLM call. See the feasibility report, §2.

## 3. Rules (non-negotiable)

1. **Written authorisation + defined scope are mandatory before any
   scan.** The workflow enforces this mechanically: `workflow_dispatch`
   requires `authorization_confirmed: true` and a `scope_reference`;
   it fails immediately if either is missing/false. The human rule
   stands above the code: do not trigger a run you have not verified.
2. **No destructive testing, no data extraction, no production
   exploitation.** Active tests run against staging / a disposable copy
   unless the written scope explicitly allows production. sqlmap-style
   data dumping is prohibited; injectability is proven only with a
   benign payload on an authorised staging target.
3. **No scan or deployment without the owner's permission** for that
   specific run (Rule 7 of the project brief).
4. **Every vulnerability is verified with manual / automated evidence.**
   Scanner alerts start as **Unverified**. Status can only become
   **Verified** after the checklist in
   `checklists/manual-verification-checklist.md` is completed, or
   **False Positive** with the reason recorded.
5. **AI inference is never a confirmed vulnerability.**
6. **No secrets in code, chat, or the repo.** ApiSmart keys (if ever
   used) go in GitHub Secrets only. No API keys, credentials or client
   data are hardcoded anywhere in this repo — verified by grep in QA.
7. **No prices are invented.** The landing page says "Contact for quote".
   Prices are set only after the first test audit measures real time
   (including manual verification).
8. **Do not claim a feature is complete until it has been tested.**
   Phase 1 has been verified locally only for what can be verified
   locally (see §6). The Actions workflow has **not** been run yet —
   its first run must be against the operator's own site or a
   deliberately vulnerable lab (DVWA / OWASP Juice Shop), never a
   client site.

## 4. Services

| Service | Contents |
|---|---|
| Basic Website Audit | testssl.sh + headers check + ZAP baseline (passive) + Nuclei safe templates + manual verification + CVSS scoring + PDF report |
| Advanced Website Audit | Basic + ZAP full scan (authorised staging only) + BugHunter-derived methodology checklist + manual OWASP Top 10 testing + remediation guide |
| API Security Audit | ZAP API scan (OpenAPI / GraphQL) + OWASP API Security Top 10 (2023) checklist + BOLA / auth manual testing with client-provided test accounts |
| Monthly Security Monitoring | Scheduled re-scan + PDF report. **Not real-time monitoring.** No alerting, no SLA. |

Target markets: USA, UK, Canada.

## 5. How to use from Android

Everything in Phase 1 is designed to be operated from a phone:

1. **Intake:** client completes `templates/client-intake-form.md` and
   signs `templates/scope-authorization-letter.md`. Store the signed
   copy in **private** storage only.
2. **Trigger a scan:** GitHub mobile app / mobile web → Actions →
   `Website Security Audit` → Run workflow → fill `target_url`,
   `scope_reference`, tick `authorization_confirmed`.
   The workflow fails if authorisation is not confirmed.
3. **Review:** download the artifacts (JSON scan output + PDF) from
   the run page. Review findings on the phone; verify each one with
   `checklists/manual-verification-checklist.md` before it is called
   Verified.
4. **Deliver:** send the final PDF to the client from private storage.
   Never attach raw scan output or credentials.
5. **Heavy work runs in GitHub Actions, not on the phone.** ZAP,
   Nuclei and testssl.sh cannot run locally on Android.

## 6. Local verification performed (23 Dec 2026)

- Workflow YAML parses (`python3 -c yaml.safe_load`) — ✅ pass.
- HTML files (`docs/index.html`, `report/report-template.html`) parse
  with Python `html.parser` — ✅ pass (well-formedness check, not a
  full validator).
- `scripts/headers-check.py` compiles (`py_compile`) and its header
  list matches the AH Cyber Toolkit Website Check — ✅ pass.
- `report/generate-report.py` compiles; it only substitutes
  `{{PLACEHOLDERS}}` in the template — ✅ pass.
- Grep for secrets / API keys / client data / invented prices across
  the tree — ✅ none found (see `grep` output in the build report).
- **Not verified locally:** the GitHub Actions run itself (needs a
  repo + a run — deliberately not done in Phase 1), WeasyPrint PDF
  rendering (WeasyPrint is not installed on this machine — the
  workflow installs it on `ubuntu-latest`; the template uses only
  WeasyPrint-supported CSS: `@page`, headers/footers, page numbers),
  ZAP / Nuclei / testssl.sh behaviour (needs a runner), and the
  Mozilla Observatory API (fail-soft by design).

## 7. File map

```
phase-1/
├── README.md                          — this file
├── .gitignore                         — blocks client data / reports / secrets
├── NOTICE.md                          — attributions (BugHunter, OWASP, tool licences)
├── docs/
│   └── index.html                     — GitHub Pages landing page (marketing only)
├── templates/
│   ├── client-intake-form.md          — client intake (English)
│   └── scope-authorization-letter.md  — scope + authorisation to sign (English)
├── .github/workflows/
│   └── audit.yml                      — ONE workflow, manual dispatch only
├── scripts/
│   └── headers-check.py               — security-headers check (Toolkit concept, adapted)
├── report/
│   ├── report-template.html           — WeasyPrint HTML report template
│   ├── report.css                     — print CSS (@page, headers, footers)
│   └── generate-report.py             — placeholder substitution → final HTML for WeasyPrint
└── checklists/
    ├── manual-verification-checklist.md
    └── cvss-scoring.md
```

## 8. Attribution

- Methodology / triage checklist adapted from Claude-BugHunter
  (Sachin Sharma), content under CC BY 4.0 — see `NOTICE.md`.
  BugHunter is a methodology bundle, not a scanner; it does not verify
  findings by itself.
- OWASP Top 10 and OWASP API Security Top 10 — OWASP, CC BY-SA 4.0.
- Tools: OWASP ZAP (Apache-2.0), Nuclei (MIT), testssl.sh (GPL-2.0).
  WeasyPrint (BSD-3-Clause). Full licence notes in `NOTICE.md`.
- Security-headers concept adapted from the AH Cyber Toolkit
  "Website Check" (own project, `com.ahsan.cybertoolkit`).

## 9. Next steps (require owner approval — do not do silently)

1. Create the **public** GitHub repo from this `phase-1/` tree and
   enable GitHub Pages from `docs/` (landing page only).
2. First workflow test: operator's own site or DVWA / OWASP Juice
   Shop. Fix failures, record real run time.
3. Only then: first paid pilot, with a signed scope letter on file.
