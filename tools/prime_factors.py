"""Print the prime factorisation of positive integers. Run: python tools/prime_factors.py N [N ...]"""

import sys


def prime_factors(n: int) -> list[int]:
    """Return the prime factors of n in ascending order, with repeats. Returns [] for n < 2."""
    factors = []
    d = 2
    while d * d <= n:
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 1
    if n > 1:
        factors.append(n)
    return factors


def main(argv: list[str]) -> int:
    values = argv[1:]
    if not values or not all(v.isdigit() for v in values):
        print("Usage: python tools/prime_factors.py N [N ...]", file=sys.stderr)
        return 2
    for v in values:
        factors = prime_factors(int(v))
        print(f"{v}: {' * '.join(str(f) for f in factors) if factors else 'no prime factors'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
