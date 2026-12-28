---
name: theory/g2_divergence/L16188_translated_intervals_on_disjoint_paths/evidence
desc: |
  Check variable parity weights, the packing exponent and entropy.
tags: []
sources: []
created: 2026-12-27T11:49:02Z
updated: 2026-12-27T11:55:10Z
---

# theory/g2_divergence/L16188_translated_intervals_on_disjoint_paths/evidence

[[theory/g2_divergence/L16188_translated_intervals_on_disjoint_paths/_index|..]]

[[theory/g2_divergence/L16188_translated_intervals_on_disjoint_paths/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L16188_translated_intervals_on_disjoint_paths/evidence/main.py
~~~

Allow a few seconds using the repository checker, integers and
exact fractions. For each length from one through seven, alternate
weights 83/50 and 5/4. Enumerate all binary residues, verify the
parity permutation and the affine lift, and square the correlation
at each cyclic shift after clearing denominators.

The logarithm series with a geometric remainder uses the first
omitted odd power 81, or 401 for the pressure. Check both endpoints
for the entropy, the derivative and curvature estimates, the
completed square, the summability power and the height comparison.
The other two evidence programs share the arithmetic in this folder.

With `--quick` the word lengths end at four. Both modes check all
constants. Finite words do not establish the asymptotic packing
bound or give a starting scale for separation.
