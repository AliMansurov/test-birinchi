"""Print the primes up to a limit using a sieve of Eratosthenes."""

import sys


def primes_up_to(limit: int) -> list[int]:
    """Return all primes less than or equal to limit."""
    if limit < 2:
        return []
    is_candidate = [True] * (limit + 1)
    is_candidate[0] = is_candidate[1] = False
    for n in range(2, int(limit ** 0.5) + 1):
        if is_candidate[n]:
            for multiple in range(n * n, limit + 1, n):
                is_candidate[multiple] = False
    return [n for n, flag in enumerate(is_candidate) if flag]


def main(argv: list[str]) -> int:
    if len(argv) != 2 or not argv[1].isdigit():
        print("Usage: python tools/prime_range.py LIMIT", file=sys.stderr)
        return 2
    print(" ".join(str(p) for p in primes_up_to(int(argv[1]))))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
