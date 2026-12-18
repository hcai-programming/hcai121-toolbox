def weighted_average(scores, weights):
    total = 0
    for i in range(len(scores)):
        total += scores[i] * weights[i]
    return total / sum(weights)
def required_final_score(current_grade, final_weight, target_grade):
    weight = final_weight / 100
    required = (target_grade - current_grade * (1 - weight)) / weight

    if required <= 0:
        return 0

    if required > 100:
        return None

    return required
