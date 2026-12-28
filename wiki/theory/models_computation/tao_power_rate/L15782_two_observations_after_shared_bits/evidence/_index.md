---
name: theory/models_computation/tao_power_rate/L15782_two_observations_after_shared_bits/evidence
desc: |
  Check the two readings of the suffix, the ordinary
  frequency division, and the equal slopes in the
  delayed comparison.
tags: []
sources: []
created: 2026-12-27T03:23:47Z
updated: 2026-12-27T03:23:47Z
---

# theory/models_computation/tao_power_rate/L15782_two_observations_after_shared_bits/evidence

[[theory/models_computation/tao_power_rate/L15782_two_observations_after_shared_bits/_index|..]]

[[theory/models_computation/tao_power_rate/L15782_two_observations_after_shared_bits/evidence/main.py|main.py]]: ...

***

Run from the repository root with Python and the
shared tools. The full check takes about one second.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15782_two_observations_after_shared_bits/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15782_two_observations_after_shared_bits/evidence/main.py --quick
~~~

The checks use integer arithmetic for the
[[theory/models_computation/tao_power_rate/L15782_two_observations_after_shared_bits/_proof|proof]]
in Sections 2 to 4. The starts 4 and 5 agree in
site and count at step four but differ in count at
step two. Thus final agreement need not preserve a
reading inside a comparison interval.

At $n=10$ (8 in quick mode) compute every first
nonzero digit and test ordinary divisibility. Use
$s=4$, two pairs of affine rows, every prefix with
adjusted gap at most two, and all suffixes. Check the
two count readings before and after the permutation.
For frequencies with $j\ge p$ and $2|r|<2^L3^p$,
test the phases modulo $2^L$ and distinctness of
the divided frequencies.

For the delayed sites use $n=6,m=5$ (4 and 3 in
quick mode). Take three affine rows with fraction
$5/8$ in the common input, shifts 0, 3, and 11,
and all low bits and unread residues modulo $2^m$.
Compare both slopes and check the agreement event
against the same displacement on a different lift.

These are small instances of the identities. They
do not test the Subspace Theorem, the large scale
Fourier decay, or the asymptotic probability bound.
