#!/usr/bin/env python3
# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

# Authors: Lisik · Cursik · Chatik
# Project: From Document to Evidence
"""Exercise 15 aggregate check for the thirteen historical Chapter Four laboratories.

The laboratories now live in current Chapters Four through Seven. This runner
resolves each historical filename from the inventory and does not require the
private research repository.
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
COMPANION = HERE.parents[3]
INVENTORY_PATH = HERE / "SEALED_SCRIPT_INVENTORY.json"


def main() -> None:
    inventory = json.loads(INVENTORY_PATH.read_text(encoding="utf-8"))
    expected = list(inventory["scripts"])
    locations = inventory["canonical_locations"]
    if inventory["expected_count"] != 13 or len(expected) != 13:
        raise SystemExit("FAIL: inventory must list exactly 13 sealed scripts")
    pass_count = 0
    for name in expected:
        script = COMPANION / locations[name]
        if not script.is_file():
            print(name, "FAIL: missing", locations[name])
            continue
        completed = subprocess.run(
            [sys.executable, str(script)],
            cwd=str(script.parent),
            capture_output=True,
            text=True,
        )
        lines = [ln for ln in completed.stdout.strip().splitlines() if ln.strip()]
        if completed.returncode != 0 or not lines:
            print(name, "FAIL")
            continue
        passed = lines[-1].endswith("-> PASS")
        pass_count += int(passed)
        print(name, "PASS" if passed else f"FAIL (final={lines[-1]!r})")
    print(f"aggregate {pass_count}/13 PASS")
    if pass_count != 13:
        raise SystemExit("FAIL: verification incomplete")


if __name__ == "__main__":
    main()
