"""Basic arithmetic utilities with a small interactive demo."""

from math import isqrt


def add(a: float, b: float) -> float:
    """Return the sum of two numbers (integers or floats)."""
    return a + b


def subtract(a: float, b: float) -> float:
    """Return a minus b (the first argument minus the second)."""
    return a - b


def multiply(a: float, b: float) -> float:
    """Return the product of two numbers (integers or floats)."""
    return a * b


def divide(a: float, b: float) -> float:
    """Return a divided by b; raise ValueError when b is zero."""
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a / b


def is_even(n: int) -> bool:
    """Return True if the integer n is divisible by 2, including negative integers."""
    return n % 2 == 0


def is_odd(n: int) -> bool:
    """Return True if the integer n is not divisible by 2, including negative integers.

    is_odd(-3) returns True, and is_odd(0) returns False.
    """
    return n % 2 != 0


def is_prime(n: int) -> bool:
    """Return True if the integer n is a prime number.

    Numbers less than 2 (including negatives, 0, and 1) are not prime.
    """
    if n < 2:
        return False
    divisor = 2
    while divisor * divisor <= n:
        if n % divisor == 0:
            return False
        divisor += 1
    return True


def is_perfect_square(n: int) -> bool:
    """Return True if the integer n is the square of an integer.

    Zero counts as a perfect square. Negative integers are never perfect squares.
    """
    if n < 0:
        return False
    root = isqrt(n)
    return root * root == n


def is_perfect_cube(n: int) -> bool:
    """Return True if the integer n is the cube of an integer.

    Zero counts as a perfect cube, and negative cubes are included, so
    is_perfect_cube(-8) returns True while is_perfect_cube(-2) returns False.
    """
    if n == 0:
        return True
    root = round(abs(n) ** (1 / 3))
    while root**3 < abs(n):
        root += 1
    while root**3 > abs(n):
        root -= 1
    return root**3 == abs(n)


def is_palindrome(n: int) -> bool:
    """Return True if the decimal digits of the integer n read the same both ways.

    Negative integers are never palindromes because of the leading minus sign,
    so is_palindrome(-121) returns False.
    """
    if n < 0:
        return False
    text = str(n)
    return text == text[::-1]


def is_power_of_two(n: int) -> bool:
    """Return True if the integer n is a positive power of two (1, 2, 4, 8, ...).

    Zero and negative integers are not powers of two.
    """
    return n > 0 and n & (n - 1) == 0


def is_leap_year(year: int) -> bool:
    """Return True if year is a leap year in the Gregorian calendar.

    A year is a leap year when it is divisible by 4, except century years,
    which must also be divisible by 400. So is_leap_year(2000) returns True,
    and is_leap_year(1900) returns False.
    """
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


def is_triangular_number(n: int) -> bool:
    """Return True if n equals k * (k + 1) / 2 for some non-negative integer k.

    The triangular numbers start 0, 1, 3, 6, 10, 15. Negative integers are never
    triangular numbers, so is_triangular_number(-1) returns False.
    """
    if n < 0:
        return False
    return is_perfect_square(8 * n + 1)


def gcd(a: int, b: int) -> int:
    """Return the greatest common divisor of two integers, always non-negative.

    gcd(0, 0) returns 0. Negative inputs are treated by their absolute values.
    """
    a, b = abs(a), abs(b)
    while b:
        a, b = b, a % b
    return a


def lcm(a: int, b: int) -> int:
    """Return the least common multiple of two integers, always non-negative.

    If either input is 0, the result is 0. Negative inputs are treated by their
    absolute values.
    """
    if a == 0 or b == 0:
        return 0
    return abs(a * b) // gcd(a, b)


def clamp(value: float, low: float, high: float) -> float:
    """Return value limited to the inclusive range [low, high].

    Values below low return low, and values above high return high.
    Raises ValueError when low is greater than high.
    """
    if low > high:
        raise ValueError("Lower bound must not be greater than upper bound.")
    return max(low, min(value, high))


def factorial(n: int) -> int:
    """Return n! for a non-negative integer n, with factorial(0) equal to 1.

    Raises ValueError when n is negative.
    """
    if n < 0:
        raise ValueError("Factorial is only defined for non-negative integers.")
    result = 1
    for factor in range(2, n + 1):
        result *= factor
    return result


def nth_fibonacci(n: int) -> int:
    """Return the nth Fibonacci number, where nth_fibonacci(0) is 0 and nth_fibonacci(1) is 1.

    Raises ValueError when n is negative.
    """
    if n < 0:
        raise ValueError("Fibonacci index must be non-negative.")
    previous, current = 0, 1
    for _ in range(n):
        previous, current = current, previous + current
    return previous


def digit_sum(n: int) -> int:
    """Return the sum of the decimal digits of n, ignoring its sign.

    digit_sum(0) returns 0.
    """
    return sum(int(digit) for digit in str(abs(n)))


def count_digits(n: int) -> int:
    """Return the number of decimal digits in n, ignoring its sign.

    count_digits(0) returns 1, since zero is written with one digit.
    """
    return len(str(abs(n)))


def reverse_digits(n: int) -> int:
    """Return n with its decimal digits reversed, keeping the sign.

    Trailing zeros disappear from the result, so reverse_digits(120) returns 21
    and reverse_digits(-120) returns -21.
    """
    reversed_value = int(str(abs(n))[::-1])
    return -reversed_value if n < 0 else reversed_value


def absolute_value(n: float) -> float:
    """Return the distance of n from zero, so negative inputs become positive.

    absolute_value(0) returns 0, and absolute_value(-2.5) returns 2.5.
    """
    return n if n >= 0 else -n


def sign(n: float) -> int:
    """Return -1 if n is negative, 1 if n is positive, and 0 if n is zero."""
    if n > 0:
        return 1
    if n < 0:
        return -1
    return 0


def list_max(values: list[float]) -> float:
    """Return the largest value in a non-empty list.

    If several values are equal to the maximum, the value itself is returned,
    so the result is the same regardless of which copy is picked.
    Raises ValueError when the list is empty.
    """
    if not values:
        raise ValueError("Cannot take the maximum of an empty list.")
    return max(values)


def list_min(values: list[float]) -> float:
    """Return the smallest value in a non-empty list.

    The result is one of the values in the list.
    Raises ValueError when the list is empty.
    """
    if not values:
        raise ValueError("Cannot take the minimum of an empty list.")
    return min(values)


def list_range(values: list[float]) -> float:
    """Return the difference between the largest and smallest values in a non-empty list.

    A single-element list has a range of 0. Raises ValueError when the list is empty.
    """
    if not values:
        raise ValueError("Cannot take the range of an empty list.")
    return max(values) - min(values)


def list_sum(values: list[float]) -> float:
    """Return the sum of the values in a list, with an empty list summing to 0.

    Unlike the other list helpers, an empty list is not an error here.
    """
    return sum(values)


def list_product(values: list[float]) -> float:
    """Return the product of the values in a list, with an empty list giving 1.

    The empty product is 1, so list_product([]) returns 1. A zero in the list
    makes the product 0. Unlike the other list helpers, an empty list is not an error.
    """
    product = 1
    for value in values:
        product *= value
    return product


def count_positive(values: list[float]) -> int:
    """Return how many values in a list are strictly greater than zero.

    Zero and negative values are not counted, and an empty list returns 0.
    """
    return sum(1 for value in values if value > 0)


def count_negative(values: list[float]) -> int:
    """Return how many values in a list are strictly less than zero.

    Zero and positive values are not counted, and an empty list returns 0.
    """
    return sum(1 for value in values if value < 0)


def count_zero(values: list[float]) -> int:
    """Return how many values in a list are exactly zero.

    Positive and negative values are not counted, and an empty list returns 0.
    """
    return sum(1 for value in values if value == 0)


def count_nonzero(values: list[float]) -> int:
    """Return how many values in a list are not zero.

    Zero values are not counted, and an empty list returns 0.
    """
    return len(values) - count_zero(values)


def count_even(values: list[int]) -> int:
    """Return how many integers in a list are even.

    Negative even integers are counted, and an empty list returns 0.
    """
    return sum(1 for value in values if is_even(value))


def count_odd(values: list[int]) -> int:
    """Return how many integers in a list are odd.

    Negative odd integers are counted, zero is not counted, and an empty list returns 0.
    """
    return sum(1 for value in values if is_odd(value))


def count_prime(values: list[int]) -> int:
    """Return how many integers in a list are prime.

    Negative integers, 0, and 1 are not counted, and an empty list returns 0.
    """
    return sum(1 for value in values if is_prime(value))


def count_composite(values: list[int]) -> int:
    """Return how many integers in a list are composite.

    A composite is an integer greater than 1 that is not prime, so negative
    integers, 0, 1, and primes are not counted. An empty list returns 0.
    """
    return sum(1 for value in values if value > 1 and not is_prime(value))


def is_sorted(values: list[float]) -> bool:
    """Return True if the values are in non-decreasing order.

    An empty list or a single-element list is sorted. Equal neighbours are
    allowed, so is_sorted([1, 1, 2]) returns True, while is_sorted([2, 1])
    returns False.
    """
    return all(a <= b for a, b in zip(values, values[1:]))


def list_avg(values: list[float]) -> float:
    """Return the arithmetic mean of a non-empty list as a float.

    Raises ValueError when the list is empty.
    """
    if not values:
        raise ValueError("Cannot average an empty list.")
    return sum(values) / len(values)


def list_median(values: list[float]) -> float:
    """Return the median of a non-empty list as a float.

    For an odd number of values, the middle value of the sorted list is returned.
    For an even number of values, the mean of the two middle values is returned.
    The input list is not modified. Raises ValueError when the list is empty.
    """
    if not values:
        raise ValueError("Cannot take the median of an empty list.")
    ordered = sorted(values)
    middle = len(ordered) // 2
    if len(ordered) % 2 == 1:
        return float(ordered[middle])
    return (ordered[middle - 1] + ordered[middle]) / 2


if __name__ == "__main__":
    first = float(input("Enter the first number: "))
    second = float(input("Enter the second number: "))

    print(f"Addition: {add(first, second)}")
    print(f"Subtraction: {subtract(first, second)}")
    print(f"Multiplication: {multiply(first, second)}")
    try:
        print(f"Division: {divide(first, second)}")
    except ValueError as error:
        print(error)
