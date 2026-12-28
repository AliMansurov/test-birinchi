"""Tests for tools/divisor_count.py. Run from the repository root: python -m unittest -v tools.test_divisor_count"""

import unittest

from tools.divisor_count import divisor_count


class DivisorCountTests(unittest.TestCase):
    def test_one_has_one_divisor(self):
        self.assertEqual(divisor_count(1), 1)

    def test_prime_has_two_divisors(self):
        self.assertEqual(divisor_count(13), 2)

    def test_perfect_square_counts_root_once(self):
        self.assertEqual(divisor_count(36), 9)

    def test_composite_non_square(self):
        self.assertEqual(divisor_count(12), 6)

    def test_zero_and_negative_return_zero(self):
        self.assertEqual(divisor_count(0), 0)
        self.assertEqual(divisor_count(-12), 0)


if __name__ == "__main__":
    unittest.main()
