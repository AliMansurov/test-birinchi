"""Tests for tools/factorial_trailing_zeros.py. Run from the repository root: python -m unittest -v tools.test_factorial_trailing_zeros"""

import unittest

from tools.factorial_trailing_zeros import factorial_trailing_zeros


class FactorialTrailingZerosTests(unittest.TestCase):
    def test_small_values_with_no_zeros(self):
        self.assertEqual(factorial_trailing_zeros(0), 0)
        self.assertEqual(factorial_trailing_zeros(4), 0)

    def test_first_zero_at_five(self):
        self.assertEqual(factorial_trailing_zeros(5), 1)

    def test_known_value_ten(self):
        self.assertEqual(factorial_trailing_zeros(10), 2)

    def test_known_value_one_hundred(self):
        self.assertEqual(factorial_trailing_zeros(100), 24)

    def test_negative_raises_value_error(self):
        with self.assertRaisesRegex(ValueError, "non-negative"):
            factorial_trailing_zeros(-1)


if __name__ == "__main__":
    unittest.main()
