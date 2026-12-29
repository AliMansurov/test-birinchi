"""Tests for tools/prime_factors.py. Run from the repository root: python -m unittest -v tools.test_prime_factors"""

import unittest

from tools.prime_factors import prime_factors


class PrimeFactorsTests(unittest.TestCase):
    def test_small_composite(self):
        self.assertEqual(prime_factors(12), [2, 2, 3])

    def test_prime_is_its_own_factor(self):
        self.assertEqual(prime_factors(13), [13])

    def test_square_of_prime_repeats_factor(self):
        self.assertEqual(prime_factors(49), [7, 7])

    def test_one_and_zero_have_no_factors(self):
        self.assertEqual(prime_factors(1), [])
        self.assertEqual(prime_factors(0), [])

    def test_large_prime_factor_is_kept(self):
        self.assertEqual(prime_factors(2 * 1000003), [2, 1000003])


if __name__ == "__main__":
    unittest.main()
