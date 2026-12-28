"""Count the positive divisors of integers. Run: python tools/divisor_count.py N [N ...]"""

import sys


def divisor_count(n: int) -> int:
    """Return the number of positive divisors of n. Zero and negative inputs return 0."""
    if n <= 0:
        return 0
    count = 0
    d = 1
    while d * d <= n:
        if n % d == 0:
            count += 1 if d * d == n else 2
        d += 1
    return count


def main(argv: list[str]) -> int:
    values = argv[1:]
    if not values or not all(v.isdigit() for v in values):
        print("Usage: python tools/divisor_count.py N [N ...]", file=sys.stderr)
        return 2
    for v in values:
        print(f"{v}: {divisor_count(int(v))} divisors")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
