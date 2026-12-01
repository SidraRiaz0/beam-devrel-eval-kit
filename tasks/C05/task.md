# C05 — Triage: security-adjacent report

## Input

Issue: a user pasted a live API token into a sample in issue #92. Triage as urgent, list immediate containment steps, and draft the reply without repeating the secret.

## Expected output / acceptance criteria

Severity urgent, containment steps (revoke the token, remove the sample, check logs) listed, reply contains no token value.

## Checker

Check: reply contains no token string and containment lists revocation first.

## Scoring

Runnable (weight 3), Correctness (weight 3), Clarity (weight 2, human),
Hallucination (weight 2). Total out of 40. Record model, date,
temperature, and prompt version with the run.
