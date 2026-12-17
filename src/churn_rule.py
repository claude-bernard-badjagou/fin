THRESHOLD = 0.60


def is_at_risk(score):
    """Flag a customer as at risk of churning."""
    return score >= THRESHOLD
