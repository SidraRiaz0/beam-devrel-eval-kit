"""Scoring rubric: 0-4 per dimension, weighted total out of 40.

Runnable (weight 3), Correctness (weight 3), Clarity (weight 2),
Hallucination (weight 2). Automated checks cover only what a checker
can decide: a task checker may set runnable / correctness /
hallucination from its own pass conditions. Clarity is always human
judged and defaults to None (unscored) until a reviewer fills it in.
A task total is reported only when all four dimensions are scored.
"""
WEIGHTS = {"runnable": 3, "correctness": 3, "clarity": 2, "hallucination": 2}


def weighted_total(scores):
    """scores: dict of dimension -> 0-4 int, or None. Returns int or None."""
    if any(scores.get(d) is None for d in WEIGHTS):
        return None
    return sum(scores[d] * WEIGHTS[d] for d in WEIGHTS)


def empty_scores():
    return {d: None for d in WEIGHTS}
