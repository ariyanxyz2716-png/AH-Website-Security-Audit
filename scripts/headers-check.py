#!/usr/bin/env python3
"""Security-headers check for AH Website Security Audit (Phase 1).

Concept adapted from the AH Cyber Toolkit "Website Check"
(com.ahsan.cybertoolkit): an HTTPS HEAD request, reading the same six
response headers. No exploit attempt, no body download, no credential.

A missing header is recorded as a finding to verify — it is NOT
automatically exploitable, and it is NOT a confirmed vulnerability.

Usage:
    python3 scripts/headers-check.py --url https://example.com \
        --out scan-output/headers.json

Exit code 0 even when headers are missing (that is a result, not a
failure). Exit code 2 on invalid input / unreachable target.
"""

import argparse
import json
import sys
import urllib.request
import urllib.error

# Same six headers the AH Cyber Toolkit Website Check reads.
CHECKED_HEADERS = [
    "Strict-Transport-Security",
    "Content-Security-Policy",
    "X-Content-Type-Options",
    "X-Frame-Options",
    "Referrer-Policy",
    "Permissions-Policy",
]

# Minimal expected-value notes — used only to label the result
# "present" / "missing" / "present-but-weak" for a human to verify.
# These are heuristics, not verdicts.
WEAK_VALUES = {
    "X-Content-Type-Options": {"nosniff"},
    "X-Frame-Options": {"deny", "sameorigin"},
}


def check(url: str) -> dict:
    if not url.startswith("https://"):
        raise ValueError("Only https:// URLs are allowed.")
    request = urllib.request.Request(url, method="HEAD")
    request.add_header("User-Agent", "AH-Security-Audit/1.0 (headers-check)")
    try:
        with urllib.request.urlopen(request, timeout=15) as response:
            status = response.status
            headers = dict(response.headers.items())
    except urllib.error.HTTPError as exc:
        # An HTTP error status still carries headers worth recording.
        status = exc.code
        headers = dict(exc.headers.items()) if exc.headers else {}
    except Exception as exc:  # network / DNS / TLS failure
        return {
            "url": url,
            "reachable": False,
            "error": str(exc),
            "headers": {},
            "note": "Target unreachable — no header conclusion can be drawn.",
        }

    lowered = {k.lower(): v for k, v in headers.items()}
    results = {}
    for name in CHECKED_HEADERS:
        value = lowered.get(name.lower())
        if value is None:
            results[name] = {"status": "missing", "value": None}
        elif name in WEAK_VALUES and value.strip().lower() not in WEAK_VALUES[name]:
            results[name] = {"status": "present-but-weak", "value": value}
        else:
            results[name] = {"status": "present", "value": value}

    return {
        "url": url,
        "reachable": True,
        "http_status": status,
        "headers": results,
        "note": (
            "A missing header is not automatically exploitable. "
            "HEAD responses may differ from GET. Verify manually "
            "before reporting."
        ),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Check security headers over HTTPS.")
    parser.add_argument("--url", required=True, help="https:// target URL")
    parser.add_argument("--out", required=True, help="Output JSON path")
    args = parser.parse_args()

    try:
        result = check(args.url.strip())
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2

    with open(args.out, "w", encoding="utf-8") as fh:
        json.dump(result, fh, indent=2, ensure_ascii=False)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
