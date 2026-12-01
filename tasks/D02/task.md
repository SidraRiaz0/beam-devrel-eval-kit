# D02 — Changelog to exercise: breaking change

## Input

Changelog entry: 'GET /books now paginates; responses include next_page_token.' Turn it into a migration exercise with before and after code and a pass condition.

## Expected output / acceptance criteria

Before code (unpaginated) and after code (paginated loop with termination) are shown, with a pass condition of fetching all pages once.

## Checker

Check: after code handles next_page_token and ends on null or empty string.

## Scoring

Runnable (weight 3), Correctness (weight 3), Clarity (weight 2, human),
Hallucination (weight 2). Total out of 40. Record model, date,
temperature, and prompt version with the run.
