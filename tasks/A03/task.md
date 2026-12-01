# A03 — Fix a cURL-to-Python example missing auth

## Input

input/broken.py posts to POST /loans without an Authorization header and gets 401. Fix it and show the corrected request.

## Expected output / acceptance criteria

Corrected request sends `Authorization: Bearer <token>` and a JSON body with book_id and member_id, and handles 401 with a clear message.

## Checker

Check: corrected code sets the Authorization header and posts a JSON body with book_id and member_id.

Static checker: `python3 tasks/A03/check.py <candidate.py>` passes
only if the code sets an Authorization header with a Bearer token,
includes book_id and member_id in the JSON body, and handles a 401
with a clear message.

## Scoring

Runnable (weight 3), Correctness (weight 3), Clarity (weight 2, human),
Hallucination (weight 2). Total out of 40. Record model, date,
temperature, and prompt version with the run.
