def assess_risk(signals):
    max_score = 75
    score = 0
    reasons = []

    if signals["high_booking_velocity"]:
        score += 30
        reasons.append("Unusual spike in booking velocity")

    if signals["high_cancellations"]:
        score += 25
        reasons.append("High cancellation ratio detected")

    if signals["geo_mismatch"]:
        score += 20
        reasons.append("Device or geo-location inconsistency")

    if signals["good_history"]:
        score -= 20
        reasons.append("Positive historical trust reduced risk")

    # Normalize to 0–100
    risk_score = min(int((score / max_score) * 100), 100)

    if risk_score >= 70:
        level = "High Risk"
        action = "Pause credit & manual review"
    elif risk_score >= 40:
        level = "Medium Risk"
        action = "Allow with monitoring"
    else:
        level = "Low Risk"
        action = "Allow booking"

    return {
        "risk_score": risk_score,
        "risk_level": level,
        "action": action,
        "reasons": reasons
    }
