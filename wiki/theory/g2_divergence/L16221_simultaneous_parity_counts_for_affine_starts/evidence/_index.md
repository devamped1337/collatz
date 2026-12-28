---
name: theory/g2_divergence/L16221_simultaneous_parity_counts_for_affine_starts/evidence
desc: |
  Test the change of measure on every branch of small
  binary trees with shared input and several slopes.
tags: []
sources: []
created: 2026-12-28T02:49:54Z
updated: 2026-12-28T02:49:54Z
---

# theory/g2_divergence/L16221_simultaneous_parity_counts_for_affine_starts/evidence

[[theory/g2_divergence/L16221_simultaneous_parity_counts_for_affine_starts/_index|..]]

[[theory/g2_divergence/L16221_simultaneous_parity_counts_for_affine_starts/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L16221_simultaneous_parity_counts_for_affine_starts/evidence/main.py
~~~

Use three multiplier bits and blocks of length nine.
Enumerate the input once per slope, then compare each pair
at every prefix of length up to three. Check the two
conditional moments and the integer inequalities used in
the proof.

The limits require the [[theory/g2_divergence/L16221_simultaneous_parity_counts_for_affine_starts/_proof|proof]].
