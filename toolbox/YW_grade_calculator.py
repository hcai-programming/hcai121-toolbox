def valid_weights(weights):
    """Check whether the total weight is 100%."""
    return abs(sum(weights) - 100) < 0.000001

def calculate_grade(weights, grades):
    """Calculate the weighted final grade."""
    total = 0
    for weight, grade in zip(weights, grades):
        total += weight * grade / 100
    return round(total, 2)

def required_grade(weights, grades, graded, target):
    """Calculate the average grade needed on ungraded sections."""
    earned = 0
    remaining_weight = 0

    for weight, grade, completed in zip(weights, grades, graded):
        if completed:
            earned += weight * grade / 100
        else:
            remaining_weight += weight

    if remaining_weight == 0:
        return None

    return round((target - earned) * 100 / remaining_weight, 2)
