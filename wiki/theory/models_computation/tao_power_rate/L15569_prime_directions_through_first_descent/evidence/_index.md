---
name: theory/models_computation/tao_power_rate/L15569_prime_directions_through_first_descent/evidence
desc: |
  Check the signed affine determinants, valuation matrices,
  product bounds and three examples with small prime cutoffs.
tags: []
sources: []
created: 2026-12-26T19:01:37Z
updated: 2026-12-26T19:03:16Z
---

# theory/models_computation/tao_power_rate/L15569_prime_directions_through_first_descent/evidence

[[theory/models_computation/tao_power_rate/L15569_prime_directions_through_first_descent/_index|..]]

[[theory/models_computation/tao_power_rate/L15569_prime_directions_through_first_descent/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15569_prime_directions_through_first_descent/evidence/main.py
```

The [program](main.py) uses the shared tools and the Python
standard library. It needs no input files. Both modes use
exact arithmetic and take a few seconds or less. Pass
`--quick` for the smaller tests.

Full mode tests words through length seven and all affine
pairs on a small coefficient grid. It checks three finite
examples for the prime directions, including one with
only a triangular choice, and the product bounds for
6561 choices of exponent vector and distance. Quick mode
uses lengths through four and fewer products. The finite
examples ignore primes two and three. They do not test
the asymptotic cutoff on primes.

These are finite checks of steps and examples. The
[proof](../_proof.md) is the basis for the uniform estimates.
