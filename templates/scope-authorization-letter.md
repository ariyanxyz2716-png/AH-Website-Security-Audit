# Scope and Authorization Letter — Website / API Security Audit

> **This letter must be signed by an authorised representative of the
> asset owner before any testing begins. No scan, probe, or test of any
> kind may start without it on file.**
>
> Keep the signed original in **private storage only**. Never commit a
> signed letter to a public repository.

---

**Date:** _______________

**Client (asset owner):**

- Organisation: _______________
- Registered address: _______________
- Country: _______________

**Authorised representative (the person signing this letter):**

- Name: _______________
- Role: _______________
- Email: _______________
- Phone: _______________

**Auditor:**

- Name / business: AH Website Security Audit
- Contact: via GitHub — https://github.com/ariyanxyz2716-png

---

## 1. Authorization

The Client authorizes AH Website Security Audit to perform a security
assessment of the targets listed in Section 2, using the methods
listed in Section 4, during the test window in Section 3, and subject
to the limits in Section 5.

The signatory confirms that they are authorised to grant this
permission on behalf of the Client, and that the Client owns the
targets listed, or has the owner's written permission to have them
tested.

## 2. Scope — in scope

List every target precisely. **Anything not listed here is out of scope.**

| # | Target (URL / domain / IP / API base URL) | Environment |
|---|---|---|
| 1 | | Staging / Production |
| 2 | | Staging / Production |
| 3 | | Staging / Production |
| 4 | | Staging / Production |

API specification (if applicable): _______________
Test accounts provided (usernames only): _______________

## 3. Test window

- Start date: _______________
- End date: _______________
- Allowed hours (with timezone): _______________
- Blackout periods: _______________

Testing outside this window requires a new written agreement.

## 4. Authorized methods

The following methods are authorized **within the scope and window
above**:

- [ ] Passive / non-intrusive checks: DNS resolution, TLS/SSL
      configuration review, HTTP security-header review
- [ ] Automated scanning with OWASP ZAP (baseline / passive), Nuclei
      (safe templates only), testssl.sh
- [ ] Manual review of OWASP Top 10 and OWASP API Security Top 10
      issues, using only benign proof-of-concept requests
- [ ] API testing from the provided specification, using client-provided
      test accounts
- [ ] Other (describe precisely): _______________

## 5. Prohibited — NOT authorized under any circumstances

- Destructive testing, denial-of-service testing, or any test intended
  to disrupt availability.
- Data extraction, downloading, or exfiltration of production data,
  user data, or credentials.
- Production exploitation beyond a benign proof of concept.
- Testing of any system, subdomain, IP, or third-party service not
  listed in Section 2.
- Social engineering, phishing, or physical testing.
- Retaining, sharing, or publishing client credentials, tokens, or
  personal data discovered during testing.

If a finding appears to expose live data, the Auditor will stop that
line of testing, notify the Client contact immediately, and record
only the minimum evidence needed to describe the issue.

## 6. Data handling and confidentiality

- All findings, raw scan output, and reports are confidential and are
  delivered only to the Client contact named above.
- Raw scan output is stored privately and is not published or shared
  with third parties without the Client's written consent.
- Credentials and tokens, if provided for testing, are used only for
  the agreed testing, stored only as long as needed, and then deleted.
- No client data is sent to any third-party AI service unless the
  Client has separately approved the optional AI-analysis add-on in
  writing, in which case only redacted findings are sent.

## 7. Deliverables

- A PDF report containing: executive summary, scope and methodology,
  verified findings with CVSS scores and evidence, remediation
  guidance, and an appendix.
- Findings are labelled **Verified**, **Unverified**, or
  **False Positive**. Unverified findings are never presented as
  confirmed vulnerabilities.

## 8. Nature of the service — limitation

This service is a **vulnerability assessment, not a certified
penetration test** and not a compliance audit. It does not guarantee
that the targets are secure, and it does not certify compliance with
any standard. Findings are limited to the scope and test window in
this letter.

## 9. Liability — placeholder (seek local legal advice)

*[Placeholder — this clause must be reviewed and completed with local
legal advice for the Client's jurisdiction (USA / UK / Canada) before
the first paying engagement. Do not rely on this template as legal
advice. Suggested points to cover: limitation of liability, indemnity,
governing law, and what happens if testing unintentionally causes an
outage despite the prohibitions in Section 5.]*

- Governing law / jurisdiction: _______________
- Liability cap (if any): _______________

## 10. Emergency contact

If testing causes an unexpected problem, the Auditor will contact:

- Name: _______________
- Phone: _______________
- Email: _______________

...and stop testing immediately until the Client confirms it may resume.

## 11. Signatures

**Client — authorised representative:**

| | |
|---|---|
| Name (printed) | |
| Role | |
| Signature | |
| Date | |

**Auditor:**

| | |
|---|---|
| Name (printed) | |
| Signature | |
| Date | |

---

*End of letter. A copy signed by both parties is the authorization
record for this engagement. Reference this letter's date and the
client name as the `scope_reference` when triggering the audit
workflow.*
