# D05 — Changelog to exercise: deprecation

## Input

Changelog entry: 'API keys are deprecated; use Bearer tokens.' Turn it into a find-and-replace exercise across a small sample repo.

## Expected output / acceptance criteria

Sample repo snippet uses an API key, the learner replaces it with a Bearer token in every place, and the pass condition is no key usage remaining.

## Checker

Check: exercise lists the files to change and the pass condition is zero remaining key uses.

## Scoring

Runnable (weight 3), Correctness (weight 3), Clarity (weight 2, human),
Hallucination (weight 2). Total out of 40. Record model, date,
temperature, and prompt version with the run.
