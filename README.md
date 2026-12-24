# test-birinchi

A small Python arithmetic demo and reusable helper functions.

## Run the interactive demo

```bash
python main.py
```

The demo accepts two numbers and prints their sum, difference, product, and quotient. Division by zero is reported without a traceback.

## Run the tests

The project uses Python's built-in `unittest`; no third-party packages are required. The tests live in `test_main.py` and cover the add, subtract, multiply, and divide helpers, including the divide-by-zero error, as well as `is_even`, `is_odd`, `list_max`, `list_min`, `list_range`, `list_sum`, `list_product`, `count_positive`, `count_negative`, `count_zero`, `count_nonzero`, `count_even`, `count_odd`, `count_prime`, `count_composite`, `is_sorted`, `list_avg`, `list_median`, `is_prime`, `is_perfect_square`, `is_perfect_cube`, `gcd`, `lcm`, `clamp`, `factorial`, `nth_fibonacci`, `digit_sum`, `sign`, `is_palindrome`, `is_power_of_two`, `count_digits`, `reverse_digits`, `absolute_value`, `is_leap_year`, and `is_triangular_number`.

Run the tests from the repository root so that `test_main.py` can import `main.py`:

```bash
python -m unittest -v
```

The helpers can be imported from `main.py`:

- `add`, `subtract`, `multiply`, and `divide` perform basic arithmetic. `divide` raises `ValueError` if its denominator is zero. `multiply` returns `0` when either operand is `0`, whether it is the first or the second. Two negative operands give a positive product, so `multiply(-4, -5)` returns `20`.
- `is_even(n)` returns `True` when the integer `n` is divisible by 2. This includes negative integers, such as `-6`.
- `is_odd(n)` returns `True` when the integer `n` is not divisible by 2. This includes negative integers, so `is_odd(-3)` returns `True`. Zero is not odd, so `is_odd(0)` returns `False`.
- `is_prime(n)` returns `True` when the integer `n` is a prime number. Numbers less than 2, including negatives, `0`, and `1`, return `False`. `2` is the only even prime, so `is_prime(2)` returns `True` and `is_prime(100)` returns `False`. For example, `is_prime(97)` returns `True` and `is_prime(49)` returns `False`.
- `is_perfect_square(n)` returns `True` when the integer `n` is the square of an integer. Zero counts as a perfect square, and negative integers always return `False`. For example, `is_perfect_square(144)` returns `True` and `is_perfect_square(145)` returns `False`.
- `is_perfect_cube(n)` returns `True` when the integer `n` is the cube of an integer. Zero counts as a perfect cube, and negative cubes count too, so `is_perfect_cube(-8)` returns `True`. For example, `is_perfect_cube(27)` returns `True` and `is_perfect_cube(26)` returns `False`.
- `is_palindrome(n)` returns `True` when the decimal digits of the integer `n` read the same forwards and backwards. Negative integers always return `False`, so `is_palindrome(-121)` returns `False`. For example, `is_palindrome(12321)` returns `True` and `is_palindrome(123)` returns `False`.
- `is_power_of_two(n)` returns `True` when the integer `n` is a positive power of two, such as `1`, `2`, `4`, or `1024`. Zero and negative integers return `False`. For example, `is_power_of_two(1024)` returns `True` and `is_power_of_two(10)` returns `False`.
- `is_leap_year(year)` returns `True` when the Gregorian calendar year is a leap year. A year is a leap year when it is divisible by 4, except century years, which must also be divisible by 400. For example, `is_leap_year(2000)` returns `True`, and `is_leap_year(1900)` returns `False`.
- `is_triangular_number(n)` returns `True` when the integer `n` equals `k * (k + 1) / 2` for some non-negative integer `k`. The triangular numbers start `0, 1, 3, 6, 10, 15`. Negative integers always return `False`, so `is_triangular_number(-1)` returns `False`.
- `gcd(a, b)` returns the greatest common divisor of two integers, always non-negative. Negative inputs use their absolute values, so `gcd(-12, 18)` returns `6`. `gcd(0, 0)` returns `0`. For any pair of integers, `gcd(a, b) * lcm(a, b)` equals `abs(a * b)`.
- `lcm(a, b)` returns the least common multiple of two integers, always non-negative. If either input is `0`, the result is `0`. Negative inputs use their absolute values, so `lcm(-4, 6)` returns `12`. For example, `lcm(4, 6)` returns `12`.
- `clamp(value, low, high)` limits `value` to the inclusive range `[low, high]`. Values below `low` return `low`, and values above `high` return `high`. It raises `ValueError` if `low` is greater than `high`. For example, `clamp(42, 0, 10)` returns `10`.
- `factorial(n)` returns `n!` for a non-negative integer `n`, with `factorial(0)` equal to `1`. It raises `ValueError` if `n` is negative. For example, `factorial(5)` returns `120`.
- `nth_fibonacci(n)` returns the nth Fibonacci number, where `nth_fibonacci(0)` is `0` and `nth_fibonacci(1)` is `1`. It raises `ValueError` if `n` is negative. For example, `nth_fibonacci(10)` returns `55`.
- `digit_sum(n)` returns the sum of the decimal digits of the integer `n`, ignoring its sign. For example, `digit_sum(-907)` returns `16`, and `digit_sum(0)` returns `0`.
- `count_digits(n)` returns the number of decimal digits in the integer `n`, ignoring its sign. Zero counts as one digit. For example, `count_digits(-907)` returns `3`, and `count_digits(0)` returns `1`.
- `reverse_digits(n)` returns `n` with its decimal digits reversed, keeping the sign. Trailing zeros disappear from the result, so `reverse_digits(120)` returns `21` and `reverse_digits(-120)` returns `-21`.
- `absolute_value(n)` returns the distance of `n` from zero. Negative inputs become positive, so `absolute_value(-2.5)` returns `2.5`, and `absolute_value(0)` returns `0`.
- `sign(n)` returns `1` if `n` is positive, `-1` if `n` is negative, and `0` if `n` is zero. It works for floats as well as integers. For example, `sign(-2.5)` returns `-1`.
- `list_max(values)` returns the largest value in a non-empty list. It raises `ValueError` if the list is empty. Zero is handled like any other value, so `list_max([-4, 0, -1])` returns `0`.
- `list_min(values)` returns the smallest value in a non-empty list. It raises `ValueError` if the list is empty. Zero is handled like any other value, so `list_min([4, 0, 7])` returns `0`.
- `list_range(values)` returns the difference between the largest and smallest values in a non-empty list. A single-element list has a range of `0`. It raises `ValueError` if the list is empty. For example, `list_range([3, 9, -2])` returns `11`.
- `list_sum(values)` returns the sum of the values in a list. Unlike the other list helpers, an empty list is not an error and sums to `0`. For example, `list_sum([1, 2, 3, 4])` returns `10`.
- `list_product(values)` returns the product of the values in a list. Unlike the other list helpers, an empty list is not an error and returns `1`, the empty product. A zero in the list makes the product `0`. For example, `list_product([2, 3, 4])` returns `24`.
- `count_positive(values)` returns how many values in a list are strictly greater than zero. Zero and negative values are not counted, and an empty list returns `0`. For example, `count_positive([3, -1, 0, 7, -4])` returns `2`.
- `count_negative(values)` returns how many values in a list are strictly less than zero. Zero and positive values are not counted, and an empty list returns `0`. For example, `count_negative([3, -1, 0, 7, -4])` returns `2`.
- `count_zero(values)` returns how many values in a list are exactly zero. Positive and negative values are not counted, and an empty list returns `0`. For example, `count_zero([3, -1, 0, 7, 0])` returns `2`.
- `count_nonzero(values)` returns how many values in a list are not zero. Zero values are not counted, and an empty list returns `0`. For example, `count_nonzero([3, -1, 0, 7, 0])` returns `3`.
- `count_even(values)` returns how many integers in a list are even. Negative even integers are counted, and an empty list returns `0`. For example, `count_even([1, 2, 3, 4, 5, 6])` returns `3`.
- `count_odd(values)` returns how many integers in a list are odd. Negative odd integers are counted, zero is not counted, and an empty list returns `0`. For example, `count_odd([-3, -1, 0, 5])` returns `3`.
- `count_prime(values)` returns how many integers in a list are prime. Negative integers, `0`, and `1` are not counted, and an empty list returns `0`. For example, `count_prime([2, 4, 7, 9, 11])` returns `3`.
- `count_composite(values)` returns how many integers in a list are composite. Negative integers, `0`, `1`, and primes are not counted, and an empty list returns `0`. For example, `count_composite([2, 4, 7, 9, 11])` returns `2`.
- `is_sorted(values)` returns `True` when the values are in non-decreasing order. An empty or single-element list is sorted, and equal neighbours are allowed. For example, `is_sorted([1, 1, 2])` returns `True`, and `is_sorted([2, 1])` returns `False`.
- `list_avg(values)` returns the arithmetic mean of a non-empty list as a float. It raises `ValueError` if the list is empty. For example, `list_avg([1, 2])` returns `1.5`.
- `list_median(values)` returns the median of a non-empty list as a float. For an odd number of values it returns the middle value of the sorted list, and for an even number it returns the mean of the two middle values. A single-element list returns that one value as a float. The input list is not modified. It raises `ValueError` if the list is empty. For example, `list_median([1, 2, 3, 4])` returns `2.5`.

## Contributing

See `CONTRIBUTING.md` for the contribution guidelines, including running the tests and keeping each change focused.

## Daily scripts

Small daily example scripts are stored as `daily_script_YYYYMMDD.py` at the repository root. Each one prints a greeting with its date when run directly, for example `python daily_script_20261027.py`. Today's script is `daily_script_20261224.py`.
