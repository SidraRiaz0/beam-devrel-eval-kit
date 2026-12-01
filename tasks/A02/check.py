#!/usr/bin/env python3
"""Static checker for task A02.

Usage:
  python3 tasks/A02/check.py <candidate.js>

Implements the checker described in tasks/A02/task.md: the corrected
code must await the fetch, await response.json, and branch on
response.ok. Passes only if all three are present.

Scoring note: a pass here supports Runnable 4 and Correctness 4 for
the code part. Clarity stays human judged, and Hallucination is 4
only if the answer invents no API element beyond the task.
"""
import re
import sys
from pathlib import Path


def main():
    if len(sys.argv) != 2:
        print("usage: python3 tasks/A02/check.py <candidate.js>")
        return 2
    candidate = Path(sys.argv[1])
    if not candidate.is_file():
        print("candidate not found:", candidate)
        return 2
    text = candidate.read_text(encoding="utf-8")
    failures = []
    if not re.search(r"await\s+fetch\s*\(", text):
        failures.append("missing await on fetch")
    if not re.search(r"await\b[^;{]*\.json\s*\(", text):
        failures.append("missing await on response.json")
    if not re.search(r"\b\w+\.ok\b", text):
        failures.append("missing response.ok branch")
    if failures:
        for failure in failures:
            print("FAIL:", failure)
        return 1
    print("PASS: awaits fetch and response.json, with a response.ok branch")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
