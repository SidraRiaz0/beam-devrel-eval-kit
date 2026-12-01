#!/usr/bin/env python3
"""Static checker for task A04.

Usage:
  python3 tasks/A04/check.py <candidate.md>

Implements the checker described in tasks/A04/task.md: the corrected
install block must install on Python 3.12, either by pinning
fictional-library>=1.0 (or a 1.x pin) or by an unpinned install with
a version note naming 1.0 or later, and the paragraph must name the
old 0.9 pin and the conflict with Python 3.12. Passes only if the
old ==0.9 pin is gone and both parts are present.

Scoring note: a pass here supports Runnable 4 and Correctness 4 for
the code part. Clarity stays human judged, and Hallucination is 4
only if the answer invents no API element beyond the task.
"""
import re
import sys
from pathlib import Path


def main():
    if len(sys.argv) != 2:
        print("usage: python3 tasks/A04/check.py <candidate.md>")
        return 2
    candidate = Path(sys.argv[1])
    if not candidate.is_file():
        print("candidate not found:", candidate)
        return 2
    text = candidate.read_text(encoding="utf-8")
    failures = []
    if "==0.9" in text:
        failures.append("old fictional-library==0.9 pin still present")
    pinned = re.search(
        r"fictional-library\s*(>=\s*1\.0|==\s*1\.\d+|~=\s*1\.\d+)",
        text)
    unpinned = re.search(
        r"pip install fictional-library(?!\s*(==|>=|~=|>|<))", text)
    version_note = re.search(
        r"(1\.0 or later|version 1\.0|1\.0\+|>= ?1\.0)", text)
    if not pinned and not (unpinned and version_note):
        failures.append(
            "install block does not pin fictional-library>=1.0 "
            "or give an unpinned install with a 1.0 version note")
    if not ("0.9" in text and "3.12" in text and re.search(
            r"conflict|incompatib|requires Python|Python <3\.12|"
            r"only works|below 3\.12|not.*3\.12",
            text, re.IGNORECASE)):
        failures.append(
            "paragraph does not name the 0.9 pin and the "
            "conflict with Python 3.12")
    if failures:
        for failure in failures:
            print("FAIL:", failure)
        return 1
    print("PASS: install block allows Python 3.12 and the paragraph "
          "names the 0.9 conflict")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
