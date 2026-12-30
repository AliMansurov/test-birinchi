"""Print a gcd table for the integers 1..N. Run: python tools/gcd_table.py N"""

import math
import sys


def gcd_table(n: int) -> list[list[int]]:
    """Return an n-by-n table where entry [i][j] is gcd(i + 1, j + 1)."""
    return [[math.gcd(i, j) for j in range(1, n + 1)] for i in range(1, n + 1)]


def main(argv: list[str]) -> int:
    if len(argv) != 2 or not argv[1].isdigit() or int(argv[1]) < 1:
        print("Usage: python tools/gcd_table.py N   (N >= 1)", file=sys.stderr)
        return 2
    for row in gcd_table(int(argv[1])):
        print(" ".join(f"{value:3d}" for value in row))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
