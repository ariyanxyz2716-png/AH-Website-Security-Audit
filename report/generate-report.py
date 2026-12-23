#!/usr/bin/env python3
"""Fill the WeasyPrint report template with engagement values (Phase 1).

This script does ONE thing: replace {{PLACEHOLDER}} tokens in
report-template.html with values supplied on the command line / a
small JSON values file, and write the result as HTML for WeasyPrint.

It does NOT score findings, does NOT call any AI service, and does NOT
mark anything Verified — the auditor fills the values file by hand
after completing checklists/manual-verification-checklist.md.

Usage (as run by .github/workflows/audit.yml):
    python3 report/generate-report.py \
        --template report/report-template.html \
        --css report/report.css \
        --target https://example.com \
        --scope "Client — signed letter 2026-12-23" \
        --scan-dir scan-output \
        --out report-output/audit-report.html

Optional:
    --values values.json   JSON object of extra {{KEY}} -> value pairs
    --date 2026-12-23     audit date (defaults to today, UTC)
"""

import argparse
import datetime
import json
import re
import sys
from pathlib import Path

# Placeholders the workflow always supplies; everything else defaults
# to a visible "[TO BE COMPLETED BY AUDITOR]" so nothing is silently
# left blank in a delivered report.
DEFAULTS = {
    "CLIENT_NAME": "[TO BE COMPLETED BY AUDITOR]",
    "AUDITOR_NAME": "AH Website Security Audit",
    "EXECUTIVE_SUMMARY": "[TO BE COMPLETED BY AUDITOR — after manual verification.]",
    "SCOPE_IN": "[TO BE COMPLETED BY AUDITOR — copy from the signed scope letter.]",
    "SCOPE_OUT": "[TO BE COMPLETED BY AUDITOR — copy from the signed scope letter.]",
    "TEST_WINDOW": "[TO BE COMPLETED BY AUDITOR.]",
    "PRIORITY_1": "[TO BE COMPLETED BY AUDITOR.]",
    "PRIORITY_2": "[TO BE COMPLETED BY AUDITOR.]",
    "PRIORITY_3": "[TO BE COMPLETED BY AUDITOR.]",
    "TOOL_VERSIONS": "[TO BE COMPLETED BY AUDITOR — record the tool versions from the workflow run.]",
    "REMEDIATION_1_FINDING": "[TO BE COMPLETED BY AUDITOR.]",
    "REMEDIATION_1_FIX": "[TO BE COMPLETED BY AUDITOR.]",
    "REMEDIATION_1_VERIFY": "[TO BE COMPLETED BY AUDITOR.]",
    "REMEDIATION_2_FINDING": "[TO BE COMPLETED BY AUDITOR.]",
    "REMEDIATION_2_FIX": "[TO BE COMPLETED BY AUDITOR.]",
    "REMEDIATION_2_VERIFY": "[TO BE COMPLETED BY AUDITOR.]",
    "REMEDIATION_3_FINDING": "[TO BE COMPLETED BY AUDITOR.]",
    "REMEDIATION_3_FIX": "[TO BE COMPLETED BY AUDITOR.]",
    "REMEDIATION_3_VERIFY": "[TO BE COMPLETED BY AUDITOR.]",
}
for sev in ("CRITICAL", "HIGH", "MEDIUM", "LOW", "INFO"):
    for kind in ("VERIFIED", "UNVERIFIED", "FP"):
        DEFAULTS[f"COUNT_{sev}_{kind}"] = "0"


def main() -> int:
    parser = argparse.ArgumentParser(description="Fill the audit report template.")
    parser.add_argument("--template", required=True)
    parser.add_argument("--css", required=True, help="CSS file (copied next to the output HTML)")
    parser.add_argument("--target", required=True)
    parser.add_argument("--scope", required=True)
    parser.add_argument("--scan-dir", required=False, default="")
    parser.add_argument("--values", required=False, default="")
    parser.add_argument("--date", required=False, default="")
    parser.add_argument("--report-id", required=False, default="")
    parser.add_argument("--out", required=True)
    args = parser.parse_args()

    values = dict(DEFAULTS)
    values["TARGET_URL"] = args.target
    values["SCOPE_REFERENCE"] = args.scope
    values["AUDIT_DATE"] = args.date or datetime.date.today().isoformat()
    values["REPORT_ID"] = args.report_id or f"AH-AUDIT-{values['AUDIT_DATE']}"

    if args.values:
        extra = json.loads(Path(args.values).read_text(encoding="utf-8"))
        if not isinstance(extra, dict):
            print("Error: --values file must contain a JSON object.", file=sys.stderr)
            return 2
        values.update({str(k): str(v) for k, v in extra.items()})

    template = Path(args.template).read_text(encoding="utf-8")
    missing = sorted(set(re.findall(r"\{\{([A-Z0-9_]+)\}\}", template)) - set(values))
    if missing:
        print(f"Warning: unfilled placeholders left as-is: {missing}", file=sys.stderr)

    out_html = re.sub(
        r"\{\{([A-Z0-9_]+)\}\}",
        lambda m: values.get(m.group(1), m.group(0)),
        template,
    )

    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(out_html, encoding="utf-8")

    # Keep the CSS beside the output HTML so WeasyPrint resolves it.
    css_src = Path(args.css)
    css_dst = out_path.parent / css_src.name
    if css_src.resolve() != css_dst.resolve():
        css_dst.write_text(css_src.read_text(encoding="utf-8"), encoding="utf-8")

    if args.scan_dir:
        scan_files = sorted(str(p) for p in Path(args.scan_dir).glob("*"))
        print(f"Scan files present: {scan_files}")
    print(f"Wrote {out_path} (placeholders unfilled: {missing or 'none'})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
