<<<<<<< HEAD
THRESHOLD = 0.60
=======
THRESHOLD = 0.68
>>>>>>> main


def is_at_risk(score):
    """Flag a customer as at risk of churning."""
    return score >= THRESHOLD
