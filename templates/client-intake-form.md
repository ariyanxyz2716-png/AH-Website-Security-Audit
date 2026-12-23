# Client Intake Form — AH Website Security Audit

> Complete this form and return it with the signed Scope / Authorization
> Letter (`scope-authorization-letter.md`). **No testing starts until the
> signed letter is on file.**
>
> Store completed forms in **private storage only**. Never commit a
> completed form to a public repository.

## 1. Client

| Field | Answer |
|---|---|
| Company / organisation name | |
| Client contact name | |
| Client contact role (must be authorised to approve testing) | |
| Client contact email | |
| Client contact phone | |
| Country | USA / UK / Canada / other: ______ |
| Billing contact (if different) | |

## 2. Service requested

- [ ] Basic Website Audit
- [ ] Advanced Website Audit
- [ ] API Security Audit
- [ ] Monthly Security Monitoring (scheduled re-scan + PDF report — not real-time monitoring)

## 3. Targets — in scope

List every URL, domain, IP address, and API base URL to be tested.
Add rows as needed. Anything not listed here is **out of scope**.

| # | Target (URL / domain / IP) | Environment (staging / production) | Notes |
|---|---|---|---|
| 1 | | | |
| 2 | | | |
| 3 | | | |
| 4 | | | |

API details (if applicable):

| Field | Answer |
|---|---|
| API base URL | |
| API specification (OpenAPI / Swagger / GraphQL schema URL or file) | |
| Authentication method | |
| Test account(s) provided? (usernames only — **never send real passwords here**; test credentials are shared separately through an agreed secure channel) | Yes / No |
| Rate limits / WAF in front of the API? | |

## 4. Targets — explicitly OUT of scope

| Target / area | Reason |
|---|---|
| | |
| | |

## 5. Test window

| Field | Answer |
|---|---|
| Preferred start date | |
| Preferred end date | |
| Allowed test hours (timezone) | |
| Blackout dates / times | |
| Production testing allowed? | Yes (only if stated in the signed letter) / No — staging only |

## 6. Technical contacts

| Role | Name | Email | Phone |
|---|---|---|---|
| Technical contact (for questions during testing) | | | |
| Incident contact (if testing causes an issue) | | | |

## 7. Known constraints

- [ ] Web Application Firewall (WAF) in place — vendor / rules: ______
- [ ] Rate limiting / bot protection in place
- [ ] Third-party services in scope (list): ______
- [ ] Previous audit report available to share? Yes / No
- [ ] Other constraints: ______

## 8. Data handling

- Reports and raw scan output are delivered to the client contact named
  above and stored privately. Raw output is not published.
- The client must confirm whether any personal data, credentials, or
  production data may appear in test traffic, and how it must be handled.

## 9. Optional add-on — AI-assisted analysis (NOT included by default)

- [ ] The client requests AI-assisted summarising of **redacted**
  findings (optional, separately approved and client-funded).
- [ ] The client does **not** want any third-party AI analysis.

If requested, only redacted scanner output is sent. No credentials,
tokens, personal data, or raw exploit data is ever sent to a
third-party AI service. See the feasibility report for the cost basis
(ApiSmart: prepaid top-up; cheapest entry shown publicly was $39 — no
free-credit amount was verified).

## 10. Declaration

By submitting this form, the client confirms that the person named in
Section 1 is authorised to request security testing of the targets
listed in Section 3, and that the Scope / Authorization Letter will be
signed by an authorised representative before any testing begins.

| | |
|---|---|
| Name (printed) | |
| Signature | |
| Date | |
