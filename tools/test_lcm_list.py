"""Tests for tools/lcm_list.py. Run from the repository root: python -m unittest -v tools.test_lcm_list"""

import unittest

from tools.lcm_list import lcm_list


class LcmListTests(unittest.TestCase):
    def test_empty_list_is_one(self):
        self.assertEqual(lcm_list([]), 1)

    def test_single_value(self):
        self.assertEqual(lcm_list([7]), 7)

    def test_small_list(self):
        self.assertEqual(lcm_list([4, 6, 10]), 60)

    def test_coprime_values_multiply(self):
        self.assertEqual(lcm_list([3, 5, 7]), 105)

    def test_zero_makes_result_zero(self):
        self.assertEqual(lcm_list([4, 0, 6]), 0)

    def test_negative_values_give_non_negative_result(self):
        self.assertEqual(lcm_list([-4, 6]), 12)


if __name__ == "__main__":
    unittest.main()
