"""Report whether integers are perfect squares. Run: python tools/square_check.py N [N ...]"""

import math
import sys


def is_square(n: int) -> bool:
    """Return True when n is the square of an integer. Negative numbers are never squares."""
    if n < 0:
        return False
    root = math.isqrt(n)
    return root * root == n


def main(argv: list[str]) -> int:
    values = argv[1:]
    if not values or not all(v.lstrip("-").isdigit() for v in values):
        print("Usage: python tools/square_check.py N [N ...]", file=sys.stderr)
        return 2
    for v in values:
        print(f"{v}: {'square' if is_square(int(v)) else 'not a square'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
