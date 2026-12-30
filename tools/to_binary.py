"""Print the binary form of non-negative integers. Run: python tools/to_binary.py N [N ...]"""

import sys


def to_binary(n: int) -> str:
    """Return the binary representation of a non-negative integer, without a prefix."""
    if n < 0:
        raise ValueError("to_binary expects a non-negative integer")
    return format(n, "b")


def main(argv: list[str]) -> int:
    values = argv[1:]
    if not values or not all(v.isdigit() for v in values):
        print("Usage: python tools/to_binary.py N [N ...]", file=sys.stderr)
        return 2
    for v in values:
        print(f"{v}: {to_binary(int(v))}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
