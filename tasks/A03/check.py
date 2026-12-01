#!/usr/bin/env python3
"""Static checker for task A03.

Usage:
  python3 tasks/A03/check.py <candidate.py>

Implements the checker described in tasks/A03/task.md: the corrected
code must set an Authorization header with a Bearer token, post a
JSON body with book_id and member_id, and handle a 401 with a clear
message. Passes only if all three are present. The check is
library-agnostic, so a urllib or requests fix can both pass.

Scoring note: a pass here supports Runnable 4 and Correctness 4 for
the code part. Clarity stays human judged, and Hallucination is 4
only if the answer invents no API element beyond the task.
"""
import re
import sys
from pathlib import Path


def main():
    if len(sys.argv) != 2:
        print("usage: python3 tasks/A03/check.py <candidate.py>")
        return 2
    candidate = Path(sys.argv[1])
    if not candidate.is_file():
        print("candidate not found:", candidate)
        return 2
    text = candidate.read_text(encoding="utf-8")
    failures = []
    if not re.search(
            r"Authorization['\"]?\s*[:=]\s*['\"]?Bearer\b", text):
        failures.append("missing Authorization header with Bearer token")
    if not re.search(r"['\"]book_id['\"]", text):
        failures.append("missing book_id in JSON body")
    if not re.search(r"['\"]member_id['\"]", text):
        failures.append("missing member_id in JSON body")
    if not re.search(r"401", text) or not re.search(
            r"(except|status\s*==|code\s*==|\.code\b)", text):
        failures.append("missing 401 handling with a clear message")
    if failures:
        for failure in failures:
            print("FAIL:", failure)
        return 1
    print("PASS: Authorization Bearer header, JSON body with "
          "book_id and member_id, and 401 handling")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
