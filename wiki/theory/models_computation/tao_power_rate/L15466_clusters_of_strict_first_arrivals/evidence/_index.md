---
name: theory/models_computation/tao_power_rate/L15466_clusters_of_strict_first_arrivals/evidence
desc: |
  Check two groups of strict arrivals, the common balanced
  continuations, and the character coefficients in a
  finite example of the square weight.
tags: []
sources: []
created: 2026-12-26T08:23:12Z
updated: 2026-12-26T08:23:12Z
---

# theory/models_computation/tao_power_rate/L15466_clusters_of_strict_first_arrivals/evidence

[[theory/models_computation/tao_power_rate/L15466_clusters_of_strict_first_arrivals/_index|..]]

[[theory/models_computation/tao_power_rate/L15466_clusters_of_strict_first_arrivals/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15466_clusters_of_strict_first_arrivals/evidence/main.py
```
or add `--quick`. Both modes use the repository tools and
exact arithmetic and take less than a second.

The [[theory/models_computation/tao_power_rate/L15466_clusters_of_strict_first_arrivals/_proof|translation argument]] is tested on two
triples with 19 odd departures in 38 shortcuts. Direct
iteration tests the strict heights, meeting sites, copied
bits, balancing and final affine expression. The copied
lengths are 20 through 32 with 32 translates at each
length. Quick mode uses lengths 20 and 21 with four
translates. Both include positive, negative and zero
imbalance. These are examples of the word identities.
The bases need not satisfy a large prime factor bound.

For the [[theory/models_computation/tao_power_rate/L15466_clusters_of_strict_first_arrivals/prime_weights|prime calculation]], the
program compares the expansion by reduced classes with
direct summation over a complete period, conditioned on
avoiding the roots of the middle form. It tests all
products of quadratic characters at 5, 7 and 11 (5 and
7 in quick mode). The character identity holds for arbitrary
real coefficients before squaring, so the example uses
rational coefficients for an exact check.

These checks do not address (P), the asymptotic estimates
or the existence of the claimed prime groups.
