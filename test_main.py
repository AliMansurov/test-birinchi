"""Unit tests for the arithmetic helpers in main.py."""

import unittest

from main import absolute_value, add, clamp, count_composite, count_digits, count_even, count_negative, count_nonzero, count_odd, count_positive, count_prime, count_zero, digit_sum, divide, factorial, gcd, is_even, is_leap_year, is_odd, is_palindrome, is_perfect_cube, is_perfect_square, is_power_of_two, is_prime, is_sorted, is_triangular_number, lcm, list_avg, list_max, list_median, list_min, list_product, list_range, list_sum, multiply, nth_fibonacci, reverse_digits, sign, subtract


class ArithmeticTests(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(2, 3), 5)

    def test_add_negative_and_float(self):
        self.assertEqual(add(-1.5, 4), 2.5)

    def test_subtract(self):
        self.assertEqual(subtract(7, 4), 3)

    def test_subtract_negative_result(self):
        self.assertEqual(subtract(4, 7), -3)

    def test_subtract_from_zero(self):
        self.assertEqual(subtract(0, 5), -5)

    def test_multiply(self):
        self.assertEqual(multiply(-2, 3), -6)

    def test_multiply_two_negatives(self):
        self.assertEqual(multiply(-4, -5), 20)

    def test_multiply_by_zero(self):
        self.assertEqual(multiply(0, 42), 0)

    def test_divide(self):
        self.assertEqual(divide(7, 2), 3.5)

    def test_divide_zero_numerator(self):
        self.assertEqual(divide(0, 5), 0)

    def test_divide_negative_denominator(self):
        self.assertEqual(divide(9, -3), -3)

    def test_divide_by_zero_raises_value_error(self):
        with self.assertRaisesRegex(ValueError, "Cannot divide by zero"):
            divide(1, 0)

    def test_is_even(self):
        self.assertTrue(is_even(4))
        self.assertTrue(is_even(0))
        self.assertTrue(is_even(-6))
        self.assertFalse(is_even(7))
        self.assertFalse(is_even(-3))

    def test_is_even_large_integers(self):
        self.assertTrue(is_even(1000000))
        self.assertFalse(is_even(1000001))

    def test_is_even_negative_boundary(self):
        self.assertTrue(is_even(-2))
        self.assertFalse(is_even(-1))

    def test_list_max(self):
        self.assertEqual(list_max([3, 9, -2]), 9)
        self.assertEqual(list_max([-5]), -5)

    def test_list_max_single_element(self):
        self.assertEqual(list_max([7]), 7)

    def test_list_max_with_duplicate_maximum(self):
        self.assertEqual(list_max([4, 9, 9, 1]), 9)

    def test_list_max_all_negative(self):
        self.assertEqual(list_max([-7, -3, -9]), -3)

    def test_list_max_with_zero(self):
        self.assertEqual(list_max([-4, 0, -1]), 0)

    def test_list_max_empty_raises_value_error(self):
        with self.assertRaisesRegex(ValueError, "empty list"):
            list_max([])

    def test_list_max_large_integers(self):
        self.assertEqual(list_max([10**18, -(10**18), 7]), 10**18)

    def test_list_min(self):
        self.assertEqual(list_min([3, 9, -2]), -2)
        self.assertEqual(list_min([-5]), -5)

    def test_list_min_with_duplicate_minimum(self):
        self.assertEqual(list_min([4, 1, 1, 9]), 1)

    def test_list_min_all_positive(self):
        self.assertEqual(list_min([8, 2, 5]), 2)

    def test_list_min_with_zero(self):
        self.assertEqual(list_min([4, 0, 7]), 0)

    def test_list_min_empty_raises_value_error(self):
        with self.assertRaisesRegex(ValueError, "empty list"):
            list_min([])

    def test_list_min_large_integers(self):
        self.assertEqual(list_min([10**18, -(10**18), 7]), -(10**18))

    def test_list_range_basic(self):
        self.assertEqual(list_range([3, 9, -2]), 11)

    def test_list_range_single_element_is_zero(self):
        self.assertEqual(list_range([7]), 0)

    def test_list_range_all_negative(self):
        self.assertEqual(list_range([-7, -3, -9]), 6)

    def test_list_range_duplicate_values(self):
        self.assertEqual(list_range([4, 4, 4]), 0)

    def test_list_range_empty_raises_value_error(self):
        with self.assertRaisesRegex(ValueError, "empty list"):
            list_range([])

    def test_list_range_large_integers(self):
        self.assertEqual(list_range([10**18, -(10**18), 7]), 2 * 10**18)

    def test_list_sum_basic(self):
        self.assertEqual(list_sum([1, 2, 3, 4]), 10)

    def test_list_sum_empty_list_is_zero(self):
        self.assertEqual(list_sum([]), 0)

    def test_list_sum_negative_values(self):
        self.assertEqual(list_sum([-5, -2, -1]), -8)

    def test_list_sum_mixed_signs_to_zero(self):
        self.assertEqual(list_sum([-4, 4]), 0)

    def test_list_sum_float_values(self):
        self.assertAlmostEqual(list_sum([0.1, 0.2]), 0.3)

    def test_list_sum_large_integers(self):
        self.assertEqual(list_sum([10**18, -(10**18), 7]), 7)

    def test_list_product_basic(self):
        self.assertEqual(list_product([2, 3, 4]), 24)

    def test_list_product_empty_list_is_one(self):
        self.assertEqual(list_product([]), 1)

    def test_list_product_zero_makes_product_zero(self):
        self.assertEqual(list_product([5, 0, 7]), 0)

    def test_list_product_negative_values(self):
        self.assertEqual(list_product([-2, 3, -4]), 24)

    def test_list_product_float_values(self):
        self.assertAlmostEqual(list_product([0.5, 4]), 2.0)

    def test_list_product_large_integers(self):
        self.assertEqual(list_product([10**18, -(10**18), 7]), -(10**36) * 7)

    def test_count_positive_mixed_values(self):
        self.assertEqual(count_positive([3, -1, 0, 7, -4]), 2)

    def test_count_positive_empty_list_is_zero(self):
        self.assertEqual(count_positive([]), 0)

    def test_count_positive_zero_and_negatives_only_is_zero(self):
        self.assertEqual(count_positive([0, -2, -9, 0]), 0)

    def test_count_positive_float_values(self):
        self.assertEqual(count_positive([0.001, -0.001, 2.5]), 2)

    def test_count_negative_mixed_values(self):
        self.assertEqual(count_negative([3, -1, 0, 7, -4]), 2)

    def test_count_negative_empty_list_is_zero(self):
        self.assertEqual(count_negative([]), 0)

    def test_count_negative_zero_and_positives_only_is_zero(self):
        self.assertEqual(count_negative([0, 2, 9, 0]), 0)

    def test_count_negative_float_values(self):
        self.assertEqual(count_negative([-0.001, 0.001, -2.5]), 2)

    def test_count_negative_large_integers(self):
        self.assertEqual(count_negative([-(10**18), 10**18, -(2**60)]), 2)

    def test_count_zero_mixed_values(self):
        self.assertEqual(count_zero([3, -1, 0, 7, 0]), 2)

    def test_count_zero_empty_list_is_zero(self):
        self.assertEqual(count_zero([]), 0)

    def test_count_zero_nonzero_only_is_zero(self):
        self.assertEqual(count_zero([3, -1, 7, -4]), 0)

    def test_count_zero_large_integers(self):
        self.assertEqual(count_zero([10**18, 0, -(10**18), 0]), 2)

    def test_count_nonzero_mixed_values(self):
        self.assertEqual(count_nonzero([3, -1, 0, 7, 0]), 3)

    def test_count_nonzero_empty_list_is_zero(self):
        self.assertEqual(count_nonzero([]), 0)

    def test_count_nonzero_all_zero_is_zero(self):
        self.assertEqual(count_nonzero([0, 0, 0]), 0)

    def test_count_nonzero_large_integers(self):
        self.assertEqual(count_nonzero([10**18, 0, -(10**18)]), 2)

    def test_count_even_mixed_values(self):
        self.assertEqual(count_even([1, 2, 3, 4, 5, 6]), 3)

    def test_count_even_empty_list_is_zero(self):
        self.assertEqual(count_even([]), 0)

    def test_count_even_all_odd_is_zero(self):
        self.assertEqual(count_even([1, 3, -5, 7]), 0)

    def test_count_even_counts_negative_evens_and_zero(self):
        self.assertEqual(count_even([-6, -3, 0, 8]), 3)

    def test_count_even_large_integers(self):
        self.assertEqual(count_even([10**18, 10**18 + 1, -(2**60), 2**60 + 1]), 2)

    def test_count_odd_mixed_values(self):
        self.assertEqual(count_odd([1, 2, 3, 4, 5, 6]), 3)

    def test_count_odd_empty_list_is_zero(self):
        self.assertEqual(count_odd([]), 0)

    def test_count_odd_all_even_is_zero(self):
        self.assertEqual(count_odd([2, 4, 0, -8]), 0)

    def test_count_odd_counts_negative_odds_and_excludes_zero(self):
        self.assertEqual(count_odd([-3, -1, 0, 5]), 3)

    def test_count_odd_large_integers(self):
        self.assertEqual(count_odd([10**18 + 1, -(2**60 + 1), 10**18, 2**60]), 2)

    def test_count_prime_mixed_values(self):
        self.assertEqual(count_prime([2, 4, 7, 9, 11]), 3)

    def test_count_prime_empty_list_is_zero(self):
        self.assertEqual(count_prime([]), 0)

    def test_count_prime_excludes_negatives_zero_and_one(self):
        self.assertEqual(count_prime([-7, -2, 0, 1]), 0)

    def test_count_prime_all_composite_is_zero(self):
        self.assertEqual(count_prime([4, 6, 8, 9, 49]), 0)

    def test_count_prime_counts_duplicate_primes_each_time(self):
        self.assertEqual(count_prime([3, 3, 5, 5, 5]), 5)

    def test_count_prime_large_integers(self):
        self.assertEqual(count_prime([1000003, 1000001]), 1)

    def test_count_composite_mixed_values(self):
        self.assertEqual(count_composite([2, 4, 7, 9, 11]), 2)

    def test_count_composite_empty_list_is_zero(self):
        self.assertEqual(count_composite([]), 0)

    def test_count_composite_excludes_negatives_zero_and_one(self):
        self.assertEqual(count_composite([-9, -4, 0, 1]), 0)

    def test_count_composite_excludes_primes(self):
        self.assertEqual(count_composite([2, 3, 5, 7, 97]), 0)

    def test_count_composite_counts_duplicates_each_time(self):
        self.assertEqual(count_composite([4, 4, 9, 9, 9]), 5)

    def test_count_composite_counts_squares_of_primes(self):
        self.assertEqual(count_composite([25, 49]), 2)

    def test_is_sorted_ascending_list(self):
        self.assertTrue(is_sorted([1, 2, 3, 4]))

    def test_is_sorted_unordered_list(self):
        self.assertFalse(is_sorted([2, 1]))
        self.assertFalse(is_sorted([1, 3, 2]))

    def test_is_sorted_allows_equal_neighbours(self):
        self.assertTrue(is_sorted([1, 1, 2, 2]))

    def test_is_sorted_empty_and_single_element_are_sorted(self):
        self.assertTrue(is_sorted([]))
        self.assertTrue(is_sorted([7]))

    def test_is_sorted_negative_and_float_values(self):
        self.assertTrue(is_sorted([-3, -1, 0.5, 2.5]))
        self.assertFalse(is_sorted([-1, -3]))

    def test_is_sorted_large_integers(self):
        self.assertTrue(is_sorted([-(10**18), 0, 10**18]))
        self.assertFalse(is_sorted([10**18, -(10**18)]))

    def test_is_sorted_all_equal_values(self):
        self.assertTrue(is_sorted([5, 5, 5]))
        self.assertTrue(is_sorted([-2.5, -2.5]))

    def test_list_avg(self):
        self.assertEqual(list_avg([2, 4, 6]), 4)

    def test_list_avg_single_element(self):
        self.assertEqual(list_avg([7]), 7)

    def test_list_avg_returns_float_for_non_integer_mean(self):
        self.assertEqual(list_avg([1, 2]), 1.5)

    def test_list_avg_negative_values(self):
        self.assertEqual(list_avg([-3, -1, -2]), -2)

    def test_list_avg_mixed_signs_to_zero(self):
        self.assertEqual(list_avg([-5, 0, 5]), 0)

    def test_list_avg_empty_raises_value_error(self):
        with self.assertRaisesRegex(ValueError, "empty list"):
            list_avg([])

    def test_list_avg_large_integers(self):
        self.assertEqual(list_avg([10**18, 10**18]), 10**18)

    def test_list_median_odd_count(self):
        self.assertEqual(list_median([3, 1, 2]), 2)

    def test_list_median_even_count_is_mean_of_middle_pair(self):
        self.assertEqual(list_median([1, 2, 3, 4]), 2.5)

    def test_list_median_unsorted_input(self):
        self.assertEqual(list_median([9, -4, 7, 0, 3]), 3)

    def test_list_median_does_not_modify_input(self):
        values = [5, 1, 3]
        list_median(values)
        self.assertEqual(values, [5, 1, 3])

    def test_list_median_single_element(self):
        self.assertEqual(list_median([7]), 7)

    def test_list_median_all_negative_values(self):
        self.assertEqual(list_median([-9, -1, -4]), -4)

    def test_list_median_even_count_of_negative_values(self):
        self.assertEqual(list_median([-4, -3, -2, -1]), -2.5)

    def test_list_median_empty_raises_value_error(self):
        with self.assertRaisesRegex(ValueError, "empty list"):
            list_median([])

    def test_is_prime_small_primes(self):
        for n in (2, 3, 5, 7, 11, 13):
            self.assertTrue(is_prime(n), n)

    def test_is_prime_small_composites(self):
        for n in (4, 6, 8, 9, 10, 15):
            self.assertFalse(is_prime(n), n)

    def test_is_prime_zero_and_one_are_not_prime(self):
        self.assertFalse(is_prime(0))
        self.assertFalse(is_prime(1))

    def test_is_prime_negative_numbers_are_not_prime(self):
        self.assertFalse(is_prime(-7))
        self.assertFalse(is_prime(-2))

    def test_is_prime_square_of_prime_is_not_prime(self):
        self.assertFalse(is_prime(49))
        self.assertFalse(is_prime(121))

    def test_is_prime_larger_prime(self):
        self.assertTrue(is_prime(97))

    def test_is_prime_two_is_the_only_even_prime(self):
        self.assertTrue(is_prime(2))
        self.assertFalse(is_prime(4))
        self.assertFalse(is_prime(100))

    def test_gcd_basic(self):
        self.assertEqual(gcd(12, 18), 6)

    def test_gcd_coprime_is_one(self):
        self.assertEqual(gcd(35, 64), 1)

    def test_gcd_with_zero(self):
        self.assertEqual(gcd(0, 9), 9)
        self.assertEqual(gcd(9, 0), 9)

    def test_gcd_both_zero(self):
        self.assertEqual(gcd(0, 0), 0)

    def test_gcd_negative_inputs_return_non_negative(self):
        self.assertEqual(gcd(-12, 18), 6)
        self.assertEqual(gcd(-12, -18), 6)

    def test_gcd_is_symmetric(self):
        self.assertEqual(gcd(54, 24), gcd(24, 54))

    def test_gcd_large_integers(self):
        self.assertEqual(gcd(2**40, 6**20), 2**20)
        self.assertEqual(gcd(10**18, 10**12), 10**12)

    def test_lcm_basic(self):
        self.assertEqual(lcm(4, 6), 12)

    def test_lcm_coprime_is_product(self):
        self.assertEqual(lcm(5, 7), 35)

    def test_lcm_equal_inputs(self):
        self.assertEqual(lcm(9, 9), 9)

    def test_lcm_one_divides_other(self):
        self.assertEqual(lcm(3, 12), 12)

    def test_lcm_with_zero_is_zero(self):
        self.assertEqual(lcm(0, 8), 0)
        self.assertEqual(lcm(8, 0), 0)
        self.assertEqual(lcm(0, 0), 0)

    def test_lcm_negative_inputs_return_non_negative(self):
        self.assertEqual(lcm(-4, 6), 12)
        self.assertEqual(lcm(-4, -6), 12)

    def test_lcm_is_symmetric(self):
        self.assertEqual(lcm(21, 6), lcm(6, 21))

    def test_lcm_large_integers(self):
        self.assertEqual(lcm(10**9, 2**10), 2**9 * 10**9)
        self.assertEqual(lcm(2**40, 6**20), 2**40 * 3**20)

    def test_gcd_lcm_product_identity_across_signs(self):
        for a, b in ((12, 18), (-12, 18), (-4, -6), (0, 9), (21, 6)):
            self.assertEqual(gcd(a, b) * lcm(a, b), abs(a * b), (a, b))

    def test_clamp_value_inside_range(self):
        self.assertEqual(clamp(5, 0, 10), 5)

    def test_clamp_value_below_low(self):
        self.assertEqual(clamp(-3, 0, 10), 0)

    def test_clamp_value_above_high(self):
        self.assertEqual(clamp(42, 0, 10), 10)

    def test_clamp_value_on_boundaries(self):
        self.assertEqual(clamp(0, 0, 10), 0)
        self.assertEqual(clamp(10, 0, 10), 10)

    def test_clamp_equal_bounds(self):
        self.assertEqual(clamp(7, 4, 4), 4)

    def test_clamp_negative_range(self):
        self.assertEqual(clamp(-20, -10, -5), -10)
        self.assertEqual(clamp(-1, -10, -5), -5)

    def test_clamp_float_value(self):
        self.assertEqual(clamp(2.5, 0.0, 1.0), 1.0)

    def test_clamp_low_greater_than_high_raises_value_error(self):
        with self.assertRaisesRegex(ValueError, "Lower bound"):
            clamp(5, 10, 0)

    def test_factorial_zero_and_one(self):
        self.assertEqual(factorial(0), 1)
        self.assertEqual(factorial(1), 1)

    def test_factorial_small_values(self):
        self.assertEqual(factorial(5), 120)
        self.assertEqual(factorial(10), 3628800)

    def test_factorial_large_value_is_exact(self):
        self.assertEqual(factorial(20), 2432902008176640000)

    def test_factorial_negative_raises_value_error(self):
        with self.assertRaisesRegex(ValueError, "non-negative"):
            factorial(-1)

    def test_digit_sum_zero(self):
        self.assertEqual(digit_sum(0), 0)

    def test_digit_sum_multi_digit(self):
        self.assertEqual(digit_sum(12345), 15)

    def test_digit_sum_ignores_sign(self):
        self.assertEqual(digit_sum(-907), 16)

    def test_digit_sum_single_digit(self):
        self.assertEqual(digit_sum(7), 7)

    def test_digit_sum_large_number(self):
        self.assertEqual(digit_sum(10**15), 1)
        self.assertEqual(digit_sum(2**100), 115)

    def test_is_perfect_square_zero_and_one(self):
        self.assertTrue(is_perfect_square(0))
        self.assertTrue(is_perfect_square(1))

    def test_is_perfect_square_true_for_squares(self):
        self.assertTrue(is_perfect_square(144))
        self.assertTrue(is_perfect_square(10000))

    def test_is_perfect_square_false_for_non_squares(self):
        self.assertFalse(is_perfect_square(2))
        self.assertFalse(is_perfect_square(143))
        self.assertFalse(is_perfect_square(145))

    def test_is_perfect_square_negative_is_false(self):
        self.assertFalse(is_perfect_square(-4))

    def test_is_perfect_square_large_value_near_boundary(self):
        root = 10**9
        self.assertTrue(is_perfect_square(root * root))
        self.assertFalse(is_perfect_square(root * root + 1))
        self.assertFalse(is_perfect_square(root * root - 1))

    def test_is_perfect_square_larger_value_near_boundary(self):
        root = 10**12
        self.assertTrue(is_perfect_square(root * root))
        self.assertFalse(is_perfect_square(root * root + 2))

    def test_is_perfect_cube_zero_and_one(self):
        self.assertTrue(is_perfect_cube(0))
        self.assertTrue(is_perfect_cube(1))

    def test_is_perfect_cube_true_for_cubes(self):
        self.assertTrue(is_perfect_cube(8))
        self.assertTrue(is_perfect_cube(27))
        self.assertTrue(is_perfect_cube(1000))

    def test_is_perfect_cube_false_for_non_cubes(self):
        self.assertFalse(is_perfect_cube(2))
        self.assertFalse(is_perfect_cube(26))
        self.assertFalse(is_perfect_cube(28))

    def test_is_perfect_cube_negative_cubes_are_true(self):
        self.assertTrue(is_perfect_cube(-8))
        self.assertTrue(is_perfect_cube(-27))
        self.assertFalse(is_perfect_cube(-2))

    def test_is_perfect_cube_large_value_near_boundary(self):
        root = 10**6
        self.assertTrue(is_perfect_cube(root**3))
        self.assertFalse(is_perfect_cube(root**3 + 1))
        self.assertFalse(is_perfect_cube(root**3 - 1))

    def test_is_perfect_cube_large_negative_boundary(self):
        root = 10**6
        self.assertTrue(is_perfect_cube(-(root**3)))
        self.assertFalse(is_perfect_cube(-(root**3 + 1)))
        self.assertFalse(is_perfect_cube(-(root**3 - 1)))

    def test_sign_positive(self):
        self.assertEqual(sign(42), 1)

    def test_sign_negative(self):
        self.assertEqual(sign(-7), -1)

    def test_sign_zero(self):
        self.assertEqual(sign(0), 0)

    def test_sign_float_values(self):
        self.assertEqual(sign(0.001), 1)
        self.assertEqual(sign(-2.5), -1)

    def test_sign_large_negative_integer(self):
        self.assertEqual(sign(-(10**12)), -1)

    def test_is_palindrome_single_digits_and_zero(self):
        self.assertTrue(is_palindrome(0))
        self.assertTrue(is_palindrome(7))

    def test_is_palindrome_true_for_palindromic_numbers(self):
        self.assertTrue(is_palindrome(121))
        self.assertTrue(is_palindrome(12321))

    def test_is_palindrome_false_for_non_palindromes(self):
        self.assertFalse(is_palindrome(123))
        self.assertFalse(is_palindrome(120))

    def test_is_palindrome_negative_is_false(self):
        self.assertFalse(is_palindrome(-121))

    def test_is_palindrome_even_length_numbers(self):
        self.assertTrue(is_palindrome(1221))
        self.assertTrue(is_palindrome(88))
        self.assertFalse(is_palindrome(1220))

    def test_is_palindrome_large_numbers(self):
        self.assertTrue(is_palindrome(10**20 + 1))
        self.assertFalse(is_palindrome(10**20 + 2))

    def test_is_power_of_two_true_for_powers(self):
        for n in (1, 2, 4, 8, 1024):
            self.assertTrue(is_power_of_two(n), n)

    def test_is_power_of_two_false_for_non_powers(self):
        for n in (3, 6, 10, 1023):
            self.assertFalse(is_power_of_two(n), n)

    def test_is_power_of_two_large_power_is_true(self):
        self.assertTrue(is_power_of_two(2**60))

    def test_is_power_of_two_near_miss_around_large_power(self):
        self.assertFalse(is_power_of_two(2**60 + 1))
        self.assertFalse(is_power_of_two(2**60 - 1))

    def test_is_power_of_two_zero_is_false(self):
        self.assertFalse(is_power_of_two(0))

    def test_is_power_of_two_negative_is_false(self):
        self.assertFalse(is_power_of_two(-4))

    def test_count_digits_zero_has_one_digit(self):
        self.assertEqual(count_digits(0), 1)

    def test_count_digits_multi_digit(self):
        self.assertEqual(count_digits(12345), 5)

    def test_count_digits_ignores_sign(self):
        self.assertEqual(count_digits(-907), 3)

    def test_count_digits_single_digit(self):
        self.assertEqual(count_digits(7), 1)

    def test_count_digits_large_numbers(self):
        self.assertEqual(count_digits(10**18), 19)
        self.assertEqual(count_digits(-(2**100)), 31)

    def test_reverse_digits_drops_trailing_zeros(self):
        self.assertEqual(reverse_digits(120), 21)

    def test_reverse_digits_keeps_negative_sign(self):
        self.assertEqual(reverse_digits(-120), -21)

    def test_reverse_digits_single_digit_is_unchanged(self):
        self.assertEqual(reverse_digits(7), 7)

    def test_reverse_digits_zero_is_zero(self):
        self.assertEqual(reverse_digits(0), 0)

    def test_reverse_digits_large_number(self):
        self.assertEqual(reverse_digits(123456789012), 210987654321)
        self.assertEqual(reverse_digits(-1000000000001), -1000000000001)

    def test_is_odd_positive_and_negative(self):
        self.assertTrue(is_odd(3))
        self.assertTrue(is_odd(-3))
        self.assertFalse(is_odd(4))
        self.assertFalse(is_odd(-4))

    def test_is_odd_zero_is_not_odd(self):
        self.assertFalse(is_odd(0))

    def test_is_odd_is_opposite_of_is_even(self):
        for n in (-3, -2, -1, 0, 1, 2, 3):
            self.assertEqual(is_odd(n), not is_even(n), n)

    def test_is_odd_large_integers(self):
        self.assertTrue(is_odd(1000001))
        self.assertFalse(is_odd(1000000))

    def test_nth_fibonacci_base_cases(self):
        self.assertEqual(nth_fibonacci(0), 0)
        self.assertEqual(nth_fibonacci(1), 1)

    def test_nth_fibonacci_known_values(self):
        self.assertEqual(nth_fibonacci(2), 1)
        self.assertEqual(nth_fibonacci(10), 55)
        self.assertEqual(nth_fibonacci(20), 6765)

    def test_nth_fibonacci_negative_raises_value_error(self):
        with self.assertRaisesRegex(ValueError, "non-negative"):
            nth_fibonacci(-1)

    def test_absolute_value_positive_and_zero(self):
        self.assertEqual(absolute_value(5), 5)
        self.assertEqual(absolute_value(0), 0)

    def test_absolute_value_negative(self):
        self.assertEqual(absolute_value(-7), 7)

    def test_absolute_value_float(self):
        self.assertEqual(absolute_value(-2.5), 2.5)

    def test_absolute_value_large_negative_integer(self):
        self.assertEqual(absolute_value(-(10**18)), 10**18)

    def test_is_leap_year_divisible_by_400_is_leap(self):
        self.assertTrue(is_leap_year(2000))

    def test_is_leap_year_century_not_divisible_by_400_is_not_leap(self):
        self.assertFalse(is_leap_year(1900))
        self.assertFalse(is_leap_year(2100))

    def test_is_leap_year_ordinary_years(self):
        self.assertTrue(is_leap_year(2024))
        self.assertFalse(is_leap_year(2023))

    def test_is_leap_year_year_zero_is_leap(self):
        self.assertTrue(is_leap_year(0))

    def test_is_leap_year_year_before_four_year_boundary_is_not_leap(self):
        self.assertFalse(is_leap_year(2025))
        self.assertFalse(is_leap_year(2026))
        self.assertFalse(is_leap_year(2027))

    def test_is_leap_year_century_divisible_by_400_far_future_is_leap(self):
        self.assertTrue(is_leap_year(2400))

    def test_is_triangular_number_small_values(self):
        for n in (0, 1, 3, 6, 10, 15):
            self.assertTrue(is_triangular_number(n), n)

    def test_is_triangular_number_non_triangular_values(self):
        for n in (2, 4, 5, 7, 8, 14):
            self.assertFalse(is_triangular_number(n), n)

    def test_is_triangular_number_negative_is_false(self):
        self.assertFalse(is_triangular_number(-1))
        self.assertFalse(is_triangular_number(-6))

    def test_is_triangular_number_larger_values(self):
        self.assertTrue(is_triangular_number(55))
        self.assertTrue(is_triangular_number(4950))
        self.assertTrue(is_triangular_number(5050))

    def test_is_triangular_number_near_miss_above_triangular_value(self):
        self.assertFalse(is_triangular_number(5051))


if __name__ == "__main__":
    unittest.main()
