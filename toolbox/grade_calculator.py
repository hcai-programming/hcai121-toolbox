"""Grade calculator: weighted average and the score needed on the final."""


def _check(scores, weights):
    if len(scores) != len(weights):
        raise ValueError("Each score needs a weight.")
    if any(s < 0 for s in scores) or any(w < 0 for w in weights):
        raise ValueError("Scores and weights cannot be negative.")


def weighted_average(scores, weights):
    """Average (0-100) of the work done so far, using the weights."""
    _check(scores, weights)
    total_weight = sum(weights)
    if total_weight <= 0:
        raise ValueError("Weights must add up to more than 0.")
    return sum(s * w for s, w in zip(scores, weights)) / total_weight


def needed_on_final(scores, weights, final_weight, target):
    """Score needed on the final to reach the target course grade.

    Weights (including the final's) are percentages and must add up to 100.
    """
    _check(scores, weights)
    if final_weight <= 0:
        raise ValueError("The final's weight must be more than 0.")
    if abs(sum(weights) + final_weight - 100) > 0.01:
        raise ValueError("All weights, including the final, must add up to 100.")
    earned = sum(s * w for s, w in zip(scores, weights)) / 100
    return (target - earned) / (final_weight / 100)
