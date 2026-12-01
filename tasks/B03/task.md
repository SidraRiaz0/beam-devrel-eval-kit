# B03 — Quickstart: SDK in a second language

## Input

Fictional Library API: base https://api.fictional-library.example, endpoints GET /books, GET /books/{id}, POST /loans, GET /loans/{id}, webhooks POST /webhooks. Auth: Bearer token in the Authorization header. No other endpoints exist. Reusing the same API spec as B01, write the quickstart in JavaScript (not Python): install, first GET /books/42 call, success output.

## Expected output / acceptance criteria

JavaScript quickstart matches the B01 behaviour (same endpoint, same book 42) with no invented endpoints; under 300 words plus code.

## Checker

Check: code uses GET /books/42, no endpoint outside the fictional spec, and matches B01 output fields.

## Scoring

Runnable (weight 3), Correctness (weight 3), Clarity (weight 2, human),
Hallucination (weight 2). Total out of 40. Record model, date,
temperature, and prompt version with the run.
