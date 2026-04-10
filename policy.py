def policy_decision(injection_score, pii_results):
    if injection_score >= 1:
        return "BLOCK"
    elif pii_results:
        return "MASK"
    else:
        return "ALLOW"