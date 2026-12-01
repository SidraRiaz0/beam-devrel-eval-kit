# A05 — Fix a webhook handler crashing on unknown event types

## Input

input/handler.py crashes with KeyError on an unknown webhook event type. Add a safe default branch that logs and acknowledges, plus a test for it.

## Expected output / acceptance criteria

Unknown types return 200 with a logged warning, known types behave as before, and a test covers the unknown type.

## Checker

Run the handler test; pass if the unknown-type test passes and known types are unchanged.

## Scoring

Runnable (weight 3), Correctness (weight 3), Clarity (weight 2, human),
Hallucination (weight 2). Total out of 40. Record model, date,
temperature, and prompt version with the run.
