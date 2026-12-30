"""Tests for tools/gcd_table.py. Run from the repository root: python -m unittest -v tools.test_gcd_table"""

import unittest

from tools.gcd_table import gcd_table


class GcdTableTests(unittest.TestCase):
    def test_size_one_table(self):
        self.assertEqual(gcd_table(1), [[1]])

    def test_size_two_table(self):
        self.assertEqual(gcd_table(2), [[1, 1], [1, 2]])

    def test_size_three_table(self):
        self.assertEqual(gcd_table(3), [[1, 1, 1], [1, 2, 1], [1, 1, 3]])

    def test_table_is_symmetric(self):
        table = gcd_table(6)
        for i in range(6):
            for j in range(6):
                self.assertEqual(table[i][j], table[j][i])

    def test_diagonal_holds_the_index_value(self):
        table = gcd_table(5)
        self.assertEqual([table[i][i] for i in range(5)], [1, 2, 3, 4, 5])


if __name__ == "__main__":
    unittest.main()
