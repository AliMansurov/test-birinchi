"""Tests for tools/digit_stats.py. Run from the repository root: python -m unittest -v tools.test_digit_stats"""

import unittest

from tools.digit_stats import digit_stats


class DigitStatsTests(unittest.TestCase):
    def test_zero_has_one_digit_and_sum_zero(self):
        self.assertEqual(digit_stats(0), (1, 0))

    def test_multi_digit_positive(self):
        self.assertEqual(digit_stats(12345), (5, 15))

    def test_negative_ignores_sign(self):
        self.assertEqual(digit_stats(-907), (3, 16))

    def test_large_number(self):
        self.assertEqual(digit_stats(10**18), (19, 1))


if __name__ == "__main__":
    unittest.main()
