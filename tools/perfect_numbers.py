"""List perfect numbers up to a limit. Run: python tools/perfect_numbers.py LIMIT"""

import sys


def proper_divisor_sum(n: int) -> int:
    """Return the sum of the proper divisors of n, which are divisors less than n."""
    total = 0
    for d in range(1, n // 2 + 1):
        if n % d == 0:
            total += d
    return total


def perfect_numbers_up_to(limit: int) -> list[int]:
    """Return every perfect number n with 2 <= n <= limit."""
    return [n for n in range(2, limit + 1) if proper_divisor_sum(n) == n]


def main(argv: list[str]) -> int:
    if len(argv) != 2 or not argv[1].isdigit():
        print("Usage: python tools/perfect_numbers.py LIMIT", file=sys.stderr)
        return 2
    print(" ".join(str(n) for n in perfect_numbers_up_to(int(argv[1]))))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
