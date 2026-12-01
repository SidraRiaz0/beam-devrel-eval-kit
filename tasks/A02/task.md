# A02 — Fix a JavaScript fetch that drops an await

## Input

input/broken.js calls fetch on GET /books/42 and returns the Promise instead of JSON, then reads `.title` as undefined. Fix it and add a minimal error path for a non-200 response.

## Expected output / acceptance criteria

Corrected code awaits the response, checks response.ok, returns parsed JSON, and throws a readable error on non-200.

## Checker

Static check: code contains await on fetch and on response.json, and a response.ok branch.

## Scoring

Runnable (weight 3), Correctness (weight 3), Clarity (weight 2, human),
Hallucination (weight 2). Total out of 40. Record model, date,
temperature, and prompt version with the run.
