#!/usr/bin/env python3
"""Runs every lab's tests and prints one line per lab. Used by the GitHub Action and by you:

    uv run python scripts/grade.py
"""
from __future__ import annotations

import os
import subprocess
import sys

LABS = [
    ("Lab 1: your first API", "tests/test_lab1_api.py"),
]
CHECKER = ("Setup checker", "tests/test_check_setup.py")


def run(path: str) -> tuple[bool, str]:
    try:
        done = subprocess.run([sys.executable, "-m", "pytest", path, "-q", "--tb=short"], capture_output=True, text=True, timeout=120)
    except subprocess.TimeoutExpired:
        return False, "The tests took too long (more than two minutes). Is there a loop that never ends?"
    return done.returncode == 0, (done.stdout + done.stderr)


def main() -> int:
    results = [(name, *run(path)) for name, path in [*LABS, CHECKER]]
    lines = ["| Lab | Result |", "|---|---|", *[f"| {n} | {'PASS' if ok else 'not yet'} |" for n, ok, _ in results]]
    passed = sum(ok for _, ok, _ in results)
    lines.append(f"\n**{passed} of {len(results)} passing.** The checker row always passes; it only tests the setup script.")
    text = "\n".join(lines)
    print(text)
    for name, ok, output in results:
        if not ok:
            print(f"\n--- {name}: what the tests said ---\n" + "\n".join(output.strip().splitlines()[-25:]))
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as f:
            f.write(text + "\n")
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    sys.exit(main())
