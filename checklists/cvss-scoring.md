# CVSS Scoring Guide — AH Website Security Audit

**Source of truth:** the CVSS specification published by FIRST.org.
This guide summarises the CVSS v3.1 base metrics so an auditor can
score a finding by hand. If this summary and the FIRST.org
specification disagree, the specification wins. Do not hard-code a
calculator URL — FIRST.org publishes the calculator; check its current
address before citing it in a report.

**Rule:** score from the vector, not from a scanner's label. Two
findings with the same scanner label can have very different vectors.

## 1. Severity bands (CVSS v3.1 base score)

| Band | Base score |
|---|---|
| None | 0.0 |
| Low | 0.1 – 3.9 |
| Medium | 4.0 – 6.9 |
| High | 7.0 – 8.9 |
| Critical | 9.0 – 10.0 |

## 2. Base metrics — what each value means

### Attack Vector (AV) — how the attacker reaches the vulnerable component

| Value | Meaning |
|---|---|
| N — Network | Remotely exploitable over the network (e.g. a web request). |
| A — Adjacent | Same local network / Bluetooth / adjacent segment required. |
| L — Local | Local access required (not over the network). |
| P — Physical | Physical interaction with the device required. |

### Attack Complexity (AC) — conditions beyond the attacker's control

| Value | Meaning |
|---|---|
| L — Low | No special conditions; repeatable. |
| H — High | Requires conditions the attacker cannot control (e.g. a race, a specific configuration, victim interaction beyond the UI metric). |

### Privileges Required (PR) — what the attacker must already have

| Value | Meaning |
|---|---|
| N — None | No privileges / no account needed. |
| L — Low | Basic user privileges needed. |
| H — High | Administrative / significant privileges needed. |

Note: PR values are weighted differently when Scope is Changed (S:C).

### User Interaction (UI) — does a victim have to do something?

| Value | Meaning |
|---|---|
| N — None | No victim action needed. |
| R — Required | A victim must click / open / submit something. |

### Scope (S) — does the impact escape the vulnerable component?

| Value | Meaning |
|---|---|
| U — Unchanged | Impact stays within the vulnerable component's authority. |
| C — Changed | Impact affects a component beyond the vulnerable one (e.g. sandbox escape, cross-tenant access). |

### Confidentiality / Integrity / Availability (C / I / A) — impact

| Value | Meaning |
|---|---|
| N — None | No impact on that property. |
| L — Low | Limited loss (e.g. some non-sensitive data disclosed; limited modification; reduced performance). |
| H — High | Total loss (e.g. all data disclosed; arbitrary modification; service fully unavailable). |

## 3. Writing a vector

Format: `CVSS:3.1/AV:N/AC:L/PR:N/UI:R/S:U/C:L/I:L/A:N`

Read it left to right: network-reachable, low complexity, no
privileges, user interaction required, scope unchanged, low
confidentiality impact, low integrity impact, no availability impact.

**Worked examples (illustrative — score the real finding, not the example):**

1. **Missing Content-Security-Policy, reflected XSS possible only if a
   victim clicks a crafted link:**
   `CVSS:3.1/AV:N/AC:L/PR:N/UI:R/S:U/C:L/I:L/A:N` — base **5.3 (Medium)**.
   UI:R because the victim must click; C:L/I:L because the impact is
   limited to the victim's session in this application.
   *If the same XSS ran with no click needed, UI would be N and the
   score would rise — that is why the vector matters, not the label.*

2. **TLS 1.0 still enabled, no sensitive data in transit on that
   endpoint, downgrade requires a man-in-the-middle position:**
   typically AV:A or AV:N with AC:H — score the actual configuration
   and the actual data at risk. Do not copy the scanner's severity:
   testssl.sh reports the protocol; the *impact* depends on what
   travels over it.

3. **IDOR — test account A reads test account B's invoice (BOLA):**
   `CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:N/A:N` — base **6.5 (Medium)**.
   PR:L because a (low-privilege) account is required; C:H because
   another customer's data is disclosed. If the object could also be
   *modified*, I would rise and the score with it.

4. **Missing X-Frame-Options on a page with no sensitive actions:**
   score low — clickjacking needs a sensitive action to frame. A
   missing header alone, with no exploitable action behind it, is
   typically Low or Informational, not High. Record the reasoning.

## 4. Common scoring mistakes

- **Copying the scanner's severity.** ZAP / Nuclei labels are a
  starting point. Re-score from the vector for *this* application.
- **Forgetting UI:R.** Reflected XSS and CSRF almost always need a
  victim action — UI:N inflates the score.
- **Scoring the theoretical maximum.** Score what was actually
  demonstrated with evidence, in this scope — not the worst case
  imaginable in a different application.
- **Ignoring Scope.** If exploitation escapes the component (another
  tenant, the host, another application), S:C changes the score
  significantly — and it must be proven, not assumed.
- **Leaving the vector out of the report.** A score without a vector
  cannot be checked. Every scored finding in the report carries its
  full vector (see `report/report-template.html`, findings table).

## 5. Temporal / environmental metrics

Phase 1 scores **base metrics only**. Temporal (exploit maturity,
remediation level) and environmental (collateral damage, target
distribution) metrics are out of scope for the standard report — if a
client needs them, note it as a follow-up, do not invent values.

## 6. CVSS v4.0 note

FIRST.org has published CVSS v4.0. Phase 1 standardises on **v3.1**
because tooling and client familiarity are widest there. If a client
contract requires v4.0, score in v4.0 as well and label which version
each score belongs to — never mix a v3.1 vector with a v4.0 score.
