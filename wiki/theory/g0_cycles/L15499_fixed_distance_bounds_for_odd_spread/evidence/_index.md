---
name: theory/g0_cycles/L15499_fixed_distance_bounds_for_odd_spread/evidence
desc: |
  Bound the logarithm, entropy, and rank constants in both
  rows. Check minority decoding and count compatible signs
  on small supports.
tags: []
sources: []
created: 2026-12-26T08:59:01Z
updated: 2026-12-26T09:05:11Z
---

# theory/g0_cycles/L15499_fixed_distance_bounds_for_odd_spread/evidence

[[theory/g0_cycles/L15499_fixed_distance_bounds_for_odd_spread/_index|..]]

[[theory/g0_cycles/L15499_fixed_distance_bounds_for_odd_spread/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/g0_cycles/L15499_fixed_distance_bounds_for_odd_spread/evidence/main.py
```
or append `--quick`. Allow a few seconds in either mode.
The program uses Python integers, rational arithmetic,
and Arb balls at 160 bits through python-flint.

For the [height estimate](../height.md) it checks the
prime-power bound at the lower endpoint, the three
polynomial intervals, and the two exponent comparisons.
For the [word estimate](../code.md) it checks the pruning
and tail constants, coefficient losses, and the concave
tangents in both rows. It enumerates every one-bit
minority case. For every length from two through ten
(five in quick mode), and each positive support size
through half that length, it fixes the first signed support
by symmetry and counts all compatible signed supports by
distance. For the [cycle proof](../_proof.md) it checks
the phase, size, and coefficient inequalities with the
full denominator loss, and the last inequality at the
cutoff with its derivative bound.

No nontrivial positive integer cycle is known. The checks
do not test the conclusion on such a cycle, prove the
symbolic reductions, or rerun the earlier finite exclusion
or the certificates behind the inputs.
