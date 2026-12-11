def weighted_average(scores, weights):
  current_score = sum(s * w for s, w in zip(scores, weights)) / sum(weights)
  return round(current_score, 2)

def final_score_needed(scores, weights, final_weight, target):
  total_weight = sum(weights) + final_weight
  earned = sum(s * w for s, w in zip(scores, weights))
  needed = (target * total_weight - earned) / final_weight

  if needed <= 0:
    return "achieved"
  if needed > 100:
    return "impossible"

  return round(needed, 2)