import unittest
from src.churn_rule import THRESHOLD, is_at_risk


class TestChurnRule(unittest.TestCase):
    def test_at_threshold_is_at_risk(self):
        self.assertTrue(is_at_risk(THRESHOLD))

    def test_low_score_is_safe(self):
        self.assertFalse(is_at_risk(0.40))
