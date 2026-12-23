# NOTICE — Attributions and licences

This project reuses free / open-source methodology and tools. Keep this
file with any copy of the project.

## Claude-BugHunter — methodology / triage checklist

- Source: https://github.com/elementalsouls/Claude-BugHunter
- Author / credit: **Sachin Sharma / Claude-BugHunter**
- The manual-verification checklist in `checklists/` is adapted from
  BugHunter's methodology, including its `triage-validation`
  7-Question Gate concept.
- Licence: code (Python / shell) — MIT; content (skill methodology,
  wordlists, regex catalogs, severity rubrics, docs) —
  **Creative Commons Attribution 4.0 International (CC BY 4.0)**.
- BugHunter is a methodology / skill bundle, not a scanner. It does not
  scan, crawl, exploit, or verify findings by itself. Every lead it
  inspires must still pass this project's manual-verification checklist.
- Upstream attributions in BugHunter's own `NOTICE` / `docs/credits.md`
  apply to the vendored skills it builds on (including
  `shuvonsec/claude-bug-bounty`). Read `LICENSE`, `LICENSE-CONTENT`
  and `NOTICE` in the BugHunter repository before shipping.

## OWASP

- OWASP Top 10 (Web) and OWASP API Security Top 10 (2023) — OWASP,
  CC BY-SA 4.0. https://owasp.org/
- CVSS scoring is implemented from the CVSS specification / vector
  tables published by FIRST.org.

## Tools used by the workflow

- OWASP ZAP (Zed Attack Proxy) — Apache License 2.0.
  https://github.com/zaproxy/zaproxy
- Nuclei + nuclei-templates (ProjectDiscovery) — MIT.
  https://github.com/projectdiscovery/nuclei
- testssl.sh — GPL-2.0. https://github.com/testssl/testssl.sh
  (If offering a scanner based on testssl.sh as a public / paid
  service, attribution is strongly encouraged by the project.)
- Mozilla HTTP Observatory — free public API, used as a second opinion
  only, fail-soft.
- WeasyPrint — BSD-3-Clause. ReportLab (BSD) is the documented
  fallback for data-heavy tables/charts.

## Own prior work reused

- Security-headers check concept (`scripts/headers-check.py`) adapted
  from the AH Cyber Toolkit "Website Check"
  (`com.ahsan.cybertoolkit`, own project): HTTPS HEAD request, reads
  Strict-Transport-Security, Content-Security-Policy,
  X-Content-Type-Options, X-Frame-Options, Referrer-Policy and
  Permissions-Policy. A missing header is not automatically exploitable.

## ApiSmart

- ApiSmart (https://www.apismart.ai/) is **not** used in this project.
  It is documented in the feasibility report only as an optional,
  client-funded AI-analysis add-on. No ApiSmart code, key, or call is
  present in this repository.
