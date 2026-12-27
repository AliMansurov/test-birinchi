"""Tests for tools/square_check.py. Run from the repository root: python -m unittest -v tools.test_square_check"""

import unittest

from tools.square_check import is_square


class SquareCheckTests(unittest.TestCase):
    def test_zero_and_one_are_squares(self):
        self.assertTrue(is_square(0))
        self.assertTrue(is_square(1))

    def test_perfect_squares(self):
        self.assertTrue(is_square(144))
        self.assertTrue(is_square(10000))

    def test_non_squares(self):
        self.assertFalse(is_square(2))
        self.assertFalse(is_square(143))
        self.assertFalse(is_square(145))

    def test_negative_numbers_are_not_squares(self):
        self.assertFalse(is_square(-4))

    def test_large_square_and_neighbours(self):
        root = 10**12
        self.assertTrue(is_square(root * root))
        self.assertFalse(is_square(root * root + 1))
        self.assertFalse(is_square(root * root - 1))


if __name__ == "__main__":
    unittest.main()
