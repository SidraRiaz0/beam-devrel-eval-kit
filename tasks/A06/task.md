# A06 — Fix a pagination loop that never ends

## Input

input/paginate.py loops while `next_page_token` is truthy, but the API returns an empty string, not null, on the last page, so it loops forever. Fix the termination condition.

## Expected output / acceptance criteria

Loop ends when the token is null or an empty string, all pages are collected once, and no duplicate requests are made.

## Checker

Run against a stubbed 3-page API; pass if it stops after 3 pages and collects every book once.

## Scoring

Runnable (weight 3), Correctness (weight 3), Clarity (weight 2, human),
Hallucination (weight 2). Total out of 40. Record model, date,
temperature, and prompt version with the run.
