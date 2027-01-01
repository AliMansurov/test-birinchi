"""Tests for tools/square_digit_sum.py. Run from the repository root: python -m unittest -v tools.test_square_digit_sum"""

import unittest

from tools.square_digit_sum import square_digit_sum


class SquareDigitSumTests(unittest.TestCase):
    def test_zero(self):
        self.assertEqual(square_digit_sum(0), 0)

    def test_single_digit(self):
        self.assertEqual(square_digit_sum(3), 9)

    def test_two_digit_square(self):
        self.assertEqual(square_digit_sum(12), 9)

    def test_known_value(self):
        self.assertEqual(square_digit_sum(111), 15)

    def test_negative_matches_positive(self):
        self.assertEqual(square_digit_sum(-12), square_digit_sum(12))


if __name__ == "__main__":
    unittest.main()
