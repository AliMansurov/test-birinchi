"""Print the least common multiple of a list of integers. Run: python tools/lcm_list.py N [N ...]"""

import math
import sys


def lcm_list(values: list[int]) -> int:
    """Return the least common multiple of the values. Returns 1 for an empty list."""
    result = 1
    for v in values:
        if v == 0 or result == 0:
            return 0
        result = abs(result * v) // math.gcd(result, v)
    return result


def main(argv: list[str]) -> int:
    values = argv[1:]
    if not values or not all(v.lstrip("-").isdigit() for v in values):
        print("Usage: python tools/lcm_list.py N [N ...]", file=sys.stderr)
        return 2
    print(lcm_list([int(v) for v in values]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
