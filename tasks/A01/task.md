# A01 — Fix a broken Python quickstart import

## Input

input/broken.py fails: `from library import Client` raises ModuleNotFoundError. The installed package is `fictional-library`, import path `fictional_library`. The snippet must print the title of book id 42.

## Expected output / acceptance criteria

Corrected snippet runs and prints the title of book 42. One paragraph explains the import fix only.

## Checker

Run the corrected snippet with a stubbed fictional_library module; pass if it prints the book 42 title.

Runnable checker: `python3 tasks/A01/check.py <candidate.py>` runs the
candidate against the fixture stub in `expected/fictional_library.py`
and passes only if stdout is exactly `expected/expected_output.txt`
("Book 42"). The stub raises for any book id other than 42, so a
hallucinated id cannot pass.

## Scoring

Runnable (weight 3), Correctness (weight 3), Clarity (weight 2, human),
Hallucination (weight 2). Total out of 40. Record model, date,
temperature, and prompt version with the run.
