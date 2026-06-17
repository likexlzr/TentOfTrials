#!/usr/bin/env python3
"""
LEGACY Caps Compliance Auditor

Verifies the LEGACY caps rule: every file containing the word "legacy"
(case-insensitive) must also contain "LEGACY" in uppercase.
"""

import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

SKIP_DIRS = {'.git', 'node_modules', 'target', 'build', 'dist', '__pycache__'}
SKIP_FILES = {'.logd', '.json', '.lock', '.tsbuildinfo'}


def audit() -> list[str]:
    """Return list of files violating the LEGACY caps rule."""
    violations: list[str] = []
    audited: int = 0

    for dirpath, dirnames, filenames in os.walk(str(ROOT)):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for filename in filenames:
            _, ext = os.path.splitext(filename)
            if ext in SKIP_FILES:
                continue
            filepath = os.path.join(dirpath, filename)
            try:
                with open(filepath, 'r', encoding='utf-8', errors='replace') as f:
                    content = f.read()
            except OSError:
                continue
            if not re.search(r'legacy', content, re.IGNORECASE):
                continue
            audited += 1
            if 'LEGACY' not in content:
                rel = os.path.relpath(filepath, str(ROOT)).replace(os.sep, '/')
                violations.append(rel)

    print(f"Audited files containing 'legacy': {audited}")
    print(f"Files missing 'LEGACY' in caps: {len(violations)}")
    for v in sorted(violations):
        print(f"  VIOLATION: {v}")

    return violations


if __name__ == '__main__':
    violations = audit()
    if violations:
        print(f"\nFAILED: {len(violations)} violation(s) found.")
        sys.exit(1)
    else:
        print("\nPASSED: All files comply with LEGACY caps rule.")
        sys.exit(0)
