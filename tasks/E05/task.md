# E05 — PR review: passing test that tests nothing

## Input

PR adds a test that passes but does not test the new loan validation behaviour. Explain why and write the test that would catch a regression.

## Expected output / acceptance criteria

Review explains why the test cannot fail, and supplies a regression test that fails on the old code and passes on the new code.

## Checker

Check: a regression test is supplied with an assertion on the new behaviour.

## Scoring

Runnable (weight 3), Correctness (weight 3), Clarity (weight 2, human),
Hallucination (weight 2). Total out of 40. Record model, date,
temperature, and prompt version with the run.
