# Test notes

The unit tests live in `test_main.py` and use Python's built-in `unittest` module.

Run the full suite from the repository root:

```bash
python -m unittest -v
```

The tests import helpers from `main.py`, so the command must be run from the repository root.

## Standalone tools

Two helper scripts sit outside the test suite:

- `tools/prime_range.py` prints every prime up to a limit using a sieve of Eratosthenes. Example: `python tools/prime_range.py 30`.
- `tools/benchmark_is_prime.py` times `is_prime` from `main.py` over a fixed range of integers. Run it from the repository root with `python tools/benchmark_is_prime.py`.

Neither script is required for the tests to pass.
