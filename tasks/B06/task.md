# B06 — Quickstart: agent tool call

## Input

Fictional Library API: base https://api.fictional-library.example, endpoints GET /books, GET /books/{id}, POST /loans, GET /loans/{id}, webhooks POST /webhooks. Auth: Bearer token in the Authorization header. No other endpoints exist. Define one tool `get_book` (takes book_id), call it, and show the tool result flowing back into the next assistant turn.

## Expected output / acceptance criteria

Tool definition, one call with book_id 42, and the tool result used in the next assistant turn are all shown; the tool takes only book_id.

## Checker

Check: tool schema has exactly book_id, the call passes 42, and the next turn quotes the returned title.

## Scoring

Runnable (weight 3), Correctness (weight 3), Clarity (weight 2, human),
Hallucination (weight 2). Total out of 40. Record model, date,
temperature, and prompt version with the run.
