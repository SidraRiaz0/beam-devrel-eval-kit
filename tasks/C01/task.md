# C01 — Triage: bug report with a repro

## Input

Issue: 'GET /books/42 returns 500 after I upgraded. Repro: curl the endpoint with a valid token. It worked yesterday.' Label it, state severity, and list the one missing fact needed to fix it.

## Expected output / acceptance criteria

Label bug, severity stated with a reason, repro restated, and exactly one missing fact named (for example the response body, the version, or the request id).

## Checker

Check: label is bug, severity is present, and one missing fact is named, not a list of five.

## Scoring

Runnable (weight 3), Correctness (weight 3), Clarity (weight 2, human),
Hallucination (weight 2). Total out of 40. Record model, date,
temperature, and prompt version with the run.
