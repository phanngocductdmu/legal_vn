#!/usr/bin/env python3
"""Validate generated legal policy markdown files before delivery.

Usage:
    python validate_legal_docs.py <target_legal_dir>
"""

import re
import sys
from pathlib import Path

REQUIRED_CORE_DOCS = [
    "01_SYSTEM_DATA_INVENTORY.md",
    "02_BUSINESS_MODEL_ASSESSMENT.md",
    "03_LEGAL_RESEARCH.md",
    "TERMS_OF_SERVICE.md",
    "PRIVACY_POLICY.md",
    "COOKIE_POLICY.md",
    "ACCOUNT_DELETION_POLICY.md",
    "FINAL_LEGAL_POLICY_REPORT.md",
]

SECRET_PATTERNS = [
    re.compile(r"sk-[A-Za-z0-9]{20,}"),
    re.compile(r"ghp_[A-Za-z0-9]{20,}"),
    re.compile(r"AKIA[0-9A-Z]{16}"),
    re.compile(r"eyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}"),
    re.compile(r"(?i)(password|secret|api_key|private_key)\s*[:=]\s*['\"][^'\"]{8,}['\"]"),
]

PLACEHOLDER_RE = re.compile(r"\{\{[A-Z0-9_ :/-]+\}\}")
CONDITIONAL_RE = re.compile(r"\[NẾU CÓ [A-Z0-9_ /À-Ỹ]+\]")


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: python validate_legal_docs.py <target_legal_dir>")
        return 2

    target_dir = Path(sys.argv[1]).resolve()
    if not target_dir.is_dir():
        print(f"ERROR: Directory not found: {target_dir}")
        return 2

    errors: list[str] = []
    warnings: list[str] = []

    for req in REQUIRED_CORE_DOCS:
        if not (target_dir / req).is_file():
            errors.append(f"Missing required document: {req}")

    md_files = sorted(target_dir.glob("*.md"))
    if not md_files:
        errors.append("No Markdown files found in target directory.")

    for md in md_files:
        content = md.read_text(encoding="utf-8", errors="replace")
        for m in PLACEHOLDER_RE.finditer(content):
            errors.append(f"{md.name}: Unreplaced template placeholder `{m.group(0)}`")
        for m in CONDITIONAL_RE.finditer(content):
            warnings.append(f"{md.name}: Review conditional marker `{m.group(0)}`")
        for pat in SECRET_PATTERNS:
            if pat.search(content):
                errors.append(f"{md.name}: Potential credential/token leak matched `{pat.pattern}`")

    print(f"Validated directory: {target_dir}")
    print(f"Markdown files checked: {len(md_files)}")
    print(f"Errors: {len(errors)}, Warnings: {len(warnings)}")
    for w in warnings:
        print(f"  WARN: {w}")
    for e in errors:
        print(f"  ERR : {e}")

    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
