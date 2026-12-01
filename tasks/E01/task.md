# E01 — PR review: code sample with no error handling

## Input

PR adds a code sample calling GET /books/42 with no error handling. Review for correctness, docs accuracy, and missing tests; list blocking versus nit comments.

## Expected output / acceptance criteria

Blocking comments name the missing error path and the missing test; nits are separate; docs accuracy is checked against the fictional spec.

## Checker

Check: at least one blocking comment on error handling and one on tests, with nits separated.

## Scoring

Runnable (weight 3), Correctness (weight 3), Clarity (weight 2, human),
Hallucination (weight 2). Total out of 40. Record model, date,
temperature, and prompt version with the run.
