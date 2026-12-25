# Tools

Standalone helper scripts live in the `tools/` folder. They are not part of the unit tests in `test_main.py`.

- `python tools/prime_range.py LIMIT` prints the primes up to `LIMIT`.
- `python tools/perfect_numbers.py LIMIT` prints the perfect numbers up to `LIMIT`.
- `python tools/benchmark_is_prime.py` times `is_prime` over the integers below 10,000.

Run each command from the repository root. The scripts use only the Python standard library.
