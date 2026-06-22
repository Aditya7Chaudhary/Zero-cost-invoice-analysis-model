def compute_confidence(fields, vis):
    score = 0
    
    if fields.get("dealer_name"): score += 0.2
    if fields.get("model_name"): score += 0.25
    if fields.get("horse_power"): score += 0.15
    if fields.get("asset_cost"): score += 0.2
    if vis["stamp"]["present"]: score += 0.1
    if vis["signature"]["present"]: score += 0.1

    return round(score, 2)
