"""Print the positive divisors of integers in ascending order. Run: python tools/list_divisors.py N [N ...]"""

import sys


def list_divisors(n: int) -> list[int]:
    """Return the positive divisors of n in ascending order. Returns [] for n < 1."""
    if n < 1:
        return []
    small = []
    large = []
    d = 1
    while d * d <= n:
        if n % d == 0:
            small.append(d)
            if d * d != n:
                large.append(n // d)
        d += 1
    return small + large[::-1]


def main(argv: list[str]) -> int:
    values = argv[1:]
    if not values or not all(v.isdigit() for v in values):
        print("Usage: python tools/list_divisors.py N [N ...]", file=sys.stderr)
        return 2
    for v in values:
        print(f"{v}: {' '.join(str(d) for d in list_divisors(int(v)))}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
