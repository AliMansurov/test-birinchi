"""Tests for tools/to_binary.py. Run from the repository root: python -m unittest -v tools.test_to_binary"""

import unittest

from tools.to_binary import to_binary


class ToBinaryTests(unittest.TestCase):
    def test_zero(self):
        self.assertEqual(to_binary(0), "0")

    def test_small_values(self):
        self.assertEqual(to_binary(1), "1")
        self.assertEqual(to_binary(5), "101")
        self.assertEqual(to_binary(10), "1010")

    def test_power_of_two(self):
        self.assertEqual(to_binary(1024), "10000000000")

    def test_large_value_round_trips(self):
        n = 2**60 + 12345
        self.assertEqual(int(to_binary(n), 2), n)

    def test_negative_raises_value_error(self):
        with self.assertRaisesRegex(ValueError, "non-negative"):
            to_binary(-1)


if __name__ == "__main__":
    unittest.main()
