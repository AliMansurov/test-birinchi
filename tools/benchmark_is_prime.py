"""Time main.is_prime over a range of integers. Run from the repository root."""

import os
import sys
import timeit

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

from main import is_prime  # noqa: E402


def run(limit: int) -> int:
    """Count the primes in range(limit) using main.is_prime."""
    return sum(1 for n in range(limit) if is_prime(n))


if __name__ == "__main__":
    limit = 10000
    seconds = timeit.timeit(lambda: run(limit), number=3)
    print(f"primes below {limit}: {run(limit)}")
    print(f"average over 3 runs: {seconds / 3:.4f} s")
