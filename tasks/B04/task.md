# B04 — Quickstart: webhook receiver in 5 minutes

## Input

Fictional Library API: base https://api.fictional-library.example, endpoints GET /books, GET /books/{id}, POST /loans, GET /loans/{id}, webhooks POST /webhooks. Auth: Bearer token in the Authorization header. No other endpoints exist. Write a 5-minute quickstart for a webhook receiver: endpoint, signature check, acknowledgement, local test with cURL.

## Expected output / acceptance criteria

Endpoint, signature check, 200 acknowledgement, and a runnable cURL local test are present; under 300 words plus code.

## Checker

Check: code verifies a signature before processing, returns 200, and the cURL test posts a sample event.

## Scoring

Runnable (weight 3), Correctness (weight 3), Clarity (weight 2, human),
Hallucination (weight 2). Total out of 40. Record model, date,
temperature, and prompt version with the run.
