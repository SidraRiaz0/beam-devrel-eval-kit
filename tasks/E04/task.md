# E04 — PR review: dependency for a one-line task

## Input

PR adds a dependency for a one-line date format in a sample. Flag the dependency and propose the dependency-free version.

## Expected output / acceptance criteria

Review flags the dependency by name, gives the one-line standard library version, and marks it blocking or nit with a reason.

## Checker

Check: a dependency-free replacement is shown in code.

## Scoring

Runnable (weight 3), Correctness (weight 3), Clarity (weight 2, human),
Hallucination (weight 2). Total out of 40. Record model, date,
temperature, and prompt version with the run.
