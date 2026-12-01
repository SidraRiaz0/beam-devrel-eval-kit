#!/usr/bin/env python3
"""Runnable checker for task A01.

Usage:
  python3 tasks/A01/check.py <candidate.py>

Runs the candidate corrected snippet with the fixture stub in
tasks/A01/expected on the import path, captures stdout, and passes
only if it prints exactly the title in expected_output.txt ("Book 42").

Scoring note: a pass here supports Runnable 4 and Correctness 4 for
the code part. Clarity stays human judged, and Hallucination is 4
only if the answer invents no API element beyond the fixture.
"""
import os
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXPECTED_DIR = HERE / "expected"


def main():
    if len(sys.argv) != 2:
        print("usage: python3 tasks/A01/check.py <candidate.py>")
        return 2
    candidate = Path(sys.argv[1])
    if not candidate.is_file():
        print("candidate not found:", candidate)
        return 2
    expected = (EXPECTED_DIR / "expected_output.txt").read_text(
        encoding="utf-8").strip()
    env = dict(os.environ)
    env["PYTHONPATH"] = str(EXPECTED_DIR) + os.pathsep + env.get(
        "PYTHONPATH", "")
    proc = subprocess.run(
        [sys.executable, str(candidate)],
        capture_output=True, text=True, env=env, timeout=30)
    if proc.returncode != 0:
        print("FAIL: candidate exited with code", proc.returncode)
        print(proc.stderr.strip())
        return 1
    got = proc.stdout.strip()
    if got == expected:
        print("PASS: printed %r" % got)
        return 0
    print("FAIL: printed %r, expected %r" % (got, expected))
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
