# A04 — Fix a README install block failing on Python 3.12

## Input

input/README.md pins `fictional-library==0.9` which requires Python <3.12, while the reader is on 3.12. Fix the pin and explain the change in one paragraph.

## Expected output / acceptance criteria

Install block installs on Python 3.12 (pin `fictional-library>=1.0` or an unpinned install with a version note) and the paragraph names the conflict, not a rewrite of the README.

## Checker

Check: the new pin allows Python 3.12 and the paragraph names the old pin and the conflict.

## Scoring

Runnable (weight 3), Correctness (weight 3), Clarity (weight 2, human),
Hallucination (weight 2). Total out of 40. Record model, date,
temperature, and prompt version with the run.
