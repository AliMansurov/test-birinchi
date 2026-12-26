"""Print digit count and digit sum for integers. Run: python tools/digit_stats.py N [N ...]"""

import sys


def digit_stats(n: int) -> tuple[int, int]:
    """Return (number of decimal digits, sum of decimal digits) for n, ignoring its sign."""
    digits = str(abs(n))
    return len(digits), sum(int(d) for d in digits)


def main(argv: list[str]) -> int:
    values = argv[1:]
    if not values or not all(v.lstrip("-").isdigit() for v in values):
        print("Usage: python tools/digit_stats.py N [N ...]", file=sys.stderr)
        return 2
    for v in values:
        count, total = digit_stats(int(v))
        print(f"{v}: digits={count} sum={total}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
