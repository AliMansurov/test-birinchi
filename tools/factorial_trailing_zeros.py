"""Count the trailing zeros of n! for non-negative integers. Run: python tools/factorial_trailing_zeros.py N [N ...]"""

import sys


def factorial_trailing_zeros(n: int) -> int:
    """Return the number of trailing zeros in n!, counting factors of 5 in n!."""
    if n < 0:
        raise ValueError("factorial_trailing_zeros expects a non-negative integer")
    count = 0
    power = 5
    while power <= n:
        count += n // power
        power *= 5
    return count


def main(argv: list[str]) -> int:
    values = argv[1:]
    if not values or not all(v.isdigit() for v in values):
        print("Usage: python tools/factorial_trailing_zeros.py N [N ...]", file=sys.stderr)
        return 2
    for v in values:
        print(f"{v}! has {factorial_trailing_zeros(int(v))} trailing zeros")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
