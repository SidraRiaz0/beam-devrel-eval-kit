# B02 — Quickstart: CLI tool

## Input

Fictional Library API: base https://api.fictional-library.example, endpoints GET /books, GET /books/{id}, POST /loans, GET /loans/{id}, webhooks POST /webhooks. Auth: Bearer token in the Authorization header. No other endpoints exist. Write a quickstart for the `libcli` CLI: install, auth, first command `libcli books get 42`, expected output, one common error and its fix.

## Expected output / acceptance criteria

Install, auth, first command, expected output, and one common error with its fix are present; the command is exactly `libcli books get 42`.

## Checker

Check: text contains the exact command, an auth step, expected output, and an error plus fix.

## Scoring

Runnable (weight 3), Correctness (weight 3), Clarity (weight 2, human),
Hallucination (weight 2). Total out of 40. Record model, date,
temperature, and prompt version with the run.
