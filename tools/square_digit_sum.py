"""Print the digit sum of the square of each integer. Run: python tools/square_digit_sum.py N [N ...]"""

import sys


def square_digit_sum(n: int) -> int:
    """Return the sum of the decimal digits of n squared."""
    return sum(int(d) for d in str(n * n))


def main(argv: list[str]) -> int:
    values = argv[1:]
    if not values or not all(v.lstrip("-").isdigit() for v in values):
        print("Usage: python tools/square_digit_sum.py N [N ...]", file=sys.stderr)
        return 2
    for v in values:
        print(f"{v}: {square_digit_sum(int(v))}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
