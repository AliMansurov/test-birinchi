"""Tests for tools/list_divisors.py. Run from the repository root: python -m unittest -v tools.test_list_divisors"""

import unittest

from tools.list_divisors import list_divisors


class ListDivisorsTests(unittest.TestCase):
    def test_one(self):
        self.assertEqual(list_divisors(1), [1])

    def test_prime(self):
        self.assertEqual(list_divisors(13), [1, 13])

    def test_perfect_square_lists_root_once(self):
        self.assertEqual(list_divisors(36), [1, 2, 3, 4, 6, 9, 12, 18, 36])

    def test_composite_non_square(self):
        self.assertEqual(list_divisors(12), [1, 2, 3, 4, 6, 12])

    def test_zero_and_negative_return_empty(self):
        self.assertEqual(list_divisors(0), [])
        self.assertEqual(list_divisors(-12), [])


if __name__ == "__main__":
    unittest.main()
