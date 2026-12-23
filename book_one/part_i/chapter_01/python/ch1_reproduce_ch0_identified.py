#!/usr/bin/env python3
# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

# Authors: Lisik · Cursik · Chatik
# Project: From Document to Evidence
"""Chapter One — identified reproduction of the Chapter Zero experiment.

Confirms four things:

1. The documented Chapter Zero program has the recorded SHA-256 fingerprint.
2. The reader version contains the same experiment code.
3. Both programs reproduce the documented scores 95% / 60% / 100%.
4. The results record seeds 7 and 3, 100 training examples and 20 test examples.

The original Chapter Zero program is executed from a temporary copy so that
the companion file itself is not rewritten.

Run from the companion folder book_one/part_i/chapter_01/python/:
  python3 ch1_reproduce_ch0_identified.py
"""

from __future__ import annotations

import hashlib
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

EXPECTED_CH0_SOURCE_SHA256 = (
    "a58658cd01715b5f581fb1f14e7a314cf71227ecf56f69068543f79ffa03a616"
)
COPYRIGHT_HEADER = (
    "# AI Science Manual — Educational Companion\n"
    "# Book One · Part I\n"
    "# Copyright (c) 2026 LCC Research Lab LLC\n"
    "# Author and Scientific Director: Joseph Fox\n"
    "# https://lccresearchlab.com\n"
    "# SPDX-License-Identifier: MIT\n"
    "\n"
)


def protected_body(text: str) -> str:
    if text.startswith("#!"):
        first, rest = text.split("\n", 1)
        if not rest.startswith(COPYRIGHT_HEADER):
            raise SystemExit("RESULT: FAIL")
        return first + "\n" + rest[len(COPYRIGHT_HEADER) :]
    if not text.startswith(COPYRIGHT_HEADER):
        raise SystemExit("RESULT: FAIL")
    return text[len(COPYRIGHT_HEADER) :]


def find_companion_root(start: Path) -> Path:
    for candidate in [start, *start.parents]:
        ch0 = candidate / "book_one" / "part_i" / "chapter_0A" / "python" / "ch0_rules_vs_learning.py"
        reader = candidate / "book_one" / "part_i" / "chapter_01" / "python" / "ch0_rules_vs_learning_reader.py"
        if ch0.is_file() and reader.is_file():
            return candidate
    raise SystemExit(
        "Could not find the companion folders book_one/part_i/chapter_0A/python and book_one/part_i/chapter_01/python"
    )


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def experiment_core(text: str) -> str:
    start = text.index("HIDDEN = 6")
    stop_markers = ["\nDEFAULT_RESULTS_NAME =", "\ndef main("]
    stop = min(text.index(marker) for marker in stop_markers if marker in text[start:])
    return text[start:stop].rstrip()


def run(cmd: list[str], cwd: Path | None = None) -> str:
    completed = subprocess.run(
        cmd,
        cwd=str(cwd) if cwd is not None else None,
        check=True,
        capture_output=True,
        text=True,
    )
    return completed.stdout


def scores_from_stdout(text: str) -> tuple[float, float, float]:
    rules = re.search(r"Traditional rules accuracy on test set:\s*([0-9.]+)%", text)
    nn_test = re.search(r"Tiny neural network accuracy on test set:\s*([0-9.]+)%", text)
    nn_train = re.search(r"Tiny neural network accuracy on train set:\s*([0-9.]+)%", text)
    if not (rules and nn_test and nn_train):
        raise SystemExit("Could not read the three documented scores.\n" + text)
    return float(rules.group(1)), float(nn_test.group(1)), float(nn_train.group(1))


def main() -> None:
    root = find_companion_root(Path(__file__).resolve().parent)
    ch0 = root / "book_one" / "part_i" / "chapter_0A" / "python" / "ch0_rules_vs_learning.py"
    reader = root / "book_one" / "part_i" / "chapter_01" / "python" / "ch0_rules_vs_learning_reader.py"
    before = {
        str(ch0): sha256_file(ch0),
        str(reader): sha256_file(reader),
    }

    digest = hashlib.sha256(protected_body(ch0.read_text(encoding="utf-8")).encode("utf-8")).hexdigest()
    identity_ok = digest == EXPECTED_CH0_SOURCE_SHA256
    print("Check 1 source identity    :", digest, "MATCH" if identity_ok else "DIFFERENT")
    if not identity_ok:
        raise SystemExit("RESULT: FAIL")
    print("Companion program file     :", sha256_file(ch0))

    same = experiment_core(ch0.read_text(encoding="utf-8")) == experiment_core(
        reader.read_text(encoding="utf-8")
    )
    print("Check 2 same experiment    :", "MATCH" if same else "DIFFERENT")
    if not same:
        raise SystemExit("RESULT: FAIL")

    with tempfile.TemporaryDirectory() as tmp:
        tmp_path = Path(tmp)
        reader_out = tmp_path / "ch0_reader_results.json"
        reader_stdout = run(
            [sys.executable, str(reader), "--out-path", str(reader_out)]
        )
        ch0_copy_dir = tmp_path / "ch0_copy"
        ch0_copy_dir.mkdir()
        ch0_copy = ch0_copy_dir / "ch0_rules_vs_learning.py"
        shutil.copy2(ch0, ch0_copy)
        ch0_stdout = run([sys.executable, str(ch0_copy)], cwd=ch0_copy_dir)
        reader_data = json.loads(reader_out.read_text(encoding="utf-8"))
        ch0_data = json.loads((ch0_copy_dir / "ch0_dual_experiment_results.json").read_text(encoding="utf-8"))

    reader_scores = scores_from_stdout(reader_stdout)
    ch0_scores = scores_from_stdout(ch0_stdout)
    expected = (95.0, 60.0, 100.0)
    scores_ok = reader_scores == expected and ch0_scores == expected
    print(
        "Check 3 results            :",
        f"rules {reader_scores[0]:.2f}%, NN test {reader_scores[1]:.2f}%, NN train {reader_scores[2]:.2f}%",
        "MATCH" if scores_ok else "DIFFERENT",
    )
    if not scores_ok:
        raise SystemExit("RESULT: FAIL")

    def inputs_ok(data: dict) -> bool:
        cfg = data["training_configuration"]
        return (
            cfg["seed_data"] == 7
            and cfg["seed_nn"] == 3
            and data["n_train"] == 100
            and data["n_test"] == 20
        )

    inputs_pass = inputs_ok(reader_data) and inputs_ok(ch0_data)
    cfg = reader_data["training_configuration"]
    print(
        "Check 4 inputs recorded    :",
        f"seed_data {cfg['seed_data']}, seed_nn {cfg['seed_nn']}, "
        f"n_train {reader_data['n_train']}, n_test {reader_data['n_test']}",
        "MATCH" if inputs_pass else "DIFFERENT",
    )
    if not inputs_pass:
        raise SystemExit("RESULT: FAIL")

    after = {
        str(ch0): sha256_file(ch0),
        str(reader): sha256_file(reader),
    }
    unchanged = before == after
    print("Chapter Zero program file  :", "UNCHANGED" if unchanged else "CHANGED")
    if not unchanged:
        raise SystemExit("RESULT: FAIL")
    print("RESULT: PASS")


if __name__ == "__main__":
    main()
