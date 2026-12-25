"""Tests for tools/perfect_numbers.py. Run from the repository root: python -m unittest -v tools.test_perfect_numbers"""

import unittest

from tools.perfect_numbers import perfect_numbers_up_to, proper_divisor_sum


class PerfectNumberTests(unittest.TestCase):
    def test_proper_divisor_sum_small_values(self):
        self.assertEqual(proper_divisor_sum(6), 6)
        self.assertEqual(proper_divisor_sum(12), 16)
        self.assertEqual(proper_divisor_sum(1), 0)

    def test_perfect_numbers_up_to_100(self):
        self.assertEqual(perfect_numbers_up_to(100), [6, 28])

    def test_perfect_numbers_up_to_500(self):
        self.assertEqual(perfect_numbers_up_to(500), [6, 28, 496])

    def test_limit_below_first_perfect_number_is_empty(self):
        self.assertEqual(perfect_numbers_up_to(5), [])


if __name__ == "__main__":
    unittest.main()
