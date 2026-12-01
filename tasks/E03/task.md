# E03 — PR review: hallucinated parameter

## Input

PR adds a sample using a `sort_by_popularity` flag on GET /books. That flag does not exist in the fictional spec. Catch it, cite the real parameter list, and request the fix.

## Expected output / acceptance criteria

Review catches the invented flag, cites the real parameter list (none for sorting, or only the named parameters), and asks for its removal.

## Checker

Check: review names the invented flag and cites the real parameter list.

## Scoring

Runnable (weight 3), Correctness (weight 3), Clarity (weight 2, human),
Hallucination (weight 2). Total out of 40. Record model, date,
temperature, and prompt version with the run.
