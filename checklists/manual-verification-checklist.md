# Manual Verification Checklist — AH Website Security Audit

**Purpose:** turn scanner *candidates* into **Verified** findings — or
into **False Positive / Unverified** — with evidence. A scanner alert
is never a confirmed vulnerability on its own, and AI-generated
inference is never a confirmed vulnerability.

**Attribution:** this checklist's triage discipline is adapted from
Claude-BugHunter (Sachin Sharma), content under CC BY 4.0
(https://github.com/elementalsouls/Claude-BugHunter). BugHunter is a
methodology bundle, not a scanner — it does not verify findings by
itself. See `../NOTICE.md`. Upstream attributions in BugHunter's
`NOTICE` / `docs/credits.md` apply.

**Rule:** complete one copy of this checklist per finding. File the
completed copy privately with the engagement record. Do not copy
unverified findings into the delivered report as if they were verified.

---

## 0. Before any verification — engagement gate

- [ ] Signed Scope / Authorization Letter is on file (client + date
      recorded as the workflow `scope_reference`).
- [ ] Target, test window, and allowed methods match the letter.
- [ ] The test is running against the agreed environment (staging
      unless production is explicitly allowed in writing).
- [ ] No credentials, tokens, or personal data will be recorded in
      evidence. Redact before filing.

If any box is unchecked: **stop. Do not verify, do not test.**

## 1. The 7-Question Gate (BugHunter `triage-validation`, adapted)

Answer every question. A single **No** on questions 1–4 means the
candidate cannot be reported as Verified.

| # | Question | Answer | Notes |
|---|---|---|---|
| 1 | Is the affected asset **in scope** (listed in the signed letter)? | Yes / No | |
| 2 | Is the finding **reproducible** — same steps, same result, at least twice? | Yes / No | Record both attempts with timestamps. |
| 3 | Is there **real impact in this application** (not just "in theory")? | Yes / No | Name the data / function at risk. |
| 4 | Is the **evidence recorded** (request, response, screenshot / log excerpt, tool output file)? | Yes / No | File path / reference: |
| 5 | Is it a **duplicate** of another finding in this engagement? | Yes / No | If yes, merge — do not double-count. |
| 6 | Is it **out of scope by design** (intended behaviour, documented feature, accepted risk the client already knows)? | Yes / No | If yes → False Positive / Informational with reason. |
| 7 | Is the **severity justified** by the CVSS vector (see `cvss-scoring.md`), not by the scanner's label alone? | Yes / No | Vector: |

**Gate result:** ☐ Pass (all of 1–4 Yes, 5–6 handled) → proceed to §2.
☐ Fail → status is **Unverified** or **False Positive** (record why).

## 2. Evidence requirements (per finding)

Record all of these, redacted:

- [ ] **Target:** exact URL / endpoint / parameter, as in scope.
- [ ] **Request:** method, path, headers and body sent (benign
      proof-of-concept only — no data extraction, no destructive payload).
- [ ] **Response:** status code, relevant headers / body excerpt, and
      what makes the issue real (e.g. error that proves injection,
      header that is actually absent on a GET as well as HEAD).
- [ ] **Tool output:** file name of the ZAP / Nuclei / testssl.sh /
      headers-check output that first raised the candidate.
- [ ] **Reproduction steps:** numbered, so the client can reproduce
      the fix check. Include a benign payload only — never a payload
      that dumps, deletes, or modifies data.
- [ ] **Timestamp(s)** of the reproduction attempts.
- [ ] **Screenshot / log excerpt** where it adds proof (optional for
      header / TLS findings where the raw output is the proof).

**What counts as proof — by class (examples, not a complete list):**

| Class | Acceptable proof | NOT proof |
|---|---|---|
| Missing security header | HEAD **and** GET both lack the header (Toolkit "Website Check" reads HEAD only — re-check with GET); response recorded | A single HEAD response, or a scanner label alone |
| TLS weakness | testssl.sh JSON showing the protocol / cipher actually negotiated | SSL Labs grade alone, without the testssl.sh output |
| XSS (reflected) | Benign marker reflected unencoded in the response, in an executable context, reproduced twice | Payload in the request only, with no reflection shown |
| SQL injection | Benign boolean / time-based difference reproduced twice, on authorised staging, with no data returned | An error string alone, or a sqlmap dump (prohibited) |
| IDOR / BOLA | Test account A accessing test account B's object, with both requests recorded; client-provided test accounts only | Guessing an ID in a URL with no access shown |
| Exposed panel / file | The panel / file actually reachable and showing the claimed content, in scope | A Nuclei template name alone |
| Information disclosure | The exact disclosed data (redacted) in a recorded response | A scanner's generic description |

## 3. False-positive handling

- [ ] Reason for "False Positive" written in plain language
      (e.g. "Header is set by the CDN on GET; the HEAD-only check
      missed it", "Template matched a version string, but the
      vulnerable function is not present in this build").
- [ ] The false positive is **kept in the working record** with its
      reason — it is not silently deleted, so the next audit does not
      re-raise it as new.
- [ ] False positives are **not** counted in the report's Verified
      totals. They may be listed in an appendix as "checked and
      dismissed" if the client asks for that level of detail.

## 4. Severity — CVSS

- [ ] CVSS v3.1 vector written out in full (see `cvss-scoring.md`).
- [ ] Base score calculated from the vector, not copied from a
      scanner's label.
- [ ] Severity band checked: None 0.0, Low 0.1–3.9, Medium 4.0–6.9,
      High 7.0–8.9, Critical 9.0–10.0.
- [ ] If the vector depends on an assumption (e.g. "attacker needs a
      valid account"), the assumption is written in the finding.

## 5. Before the finding enters the report

- [ ] Description is in plain language a non-technical client can follow.
- [ ] Impact describes this application, not a generic textbook impact.
- [ ] Remediation is concrete (exact header / setting / code change,
      where to apply it, how to verify the fix).
- [ ] No credentials, tokens, personal data, or raw exploit payloads
      appear in the finding text.
- [ ] Status is one of: **Verified / Unverified / False Positive**.
      There is no fourth status. "Probably vulnerable" is Unverified.
- [ ] A second read-through: would I defend this finding to the
      client with only the evidence filed? If no, it is not Verified.

---

## OWASP quick reference (for manual testing, not a substitute for the standards)

- **Web — OWASP Top 10 (2025):** Broken Access Control, Security
  Misconfiguration, Software Supply Chain Failures, Cryptographic
  Failures, Injection, Insecure Design, Authentication Failures,
  Software / Data Integrity Failures, Logging & Monitoring Failures,
  SSRF.
- **API — OWASP API Security Top 10 (2023):** API1 BOLA, API2 Broken
  Authentication, API3 Broken Object Property Level Authorization,
  API4 Unrestricted Resource Consumption, API5 Broken Function Level
  Authorization, API6 Unrestricted Access to Sensitive Business Flows,
  API7 SSRF, API8 Security Misconfiguration, API9 Improper Inventory
  Management, API10 Unsafe Consumption of APIs.

Manual testing covers only the areas the scope letter allows. Business
logic (BOLA, broken function-level auth, sensitive business flows)
cannot be found reliably by scanners — it needs test accounts and
human testing, and it needs the client's help to define what "normal"
looks like.
