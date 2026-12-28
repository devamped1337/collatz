---
name: theory/g2_divergence/L16054_affine_dimension_of_aligned_blocks/evidence
desc: |
  Verify the five lower bounds for distinct blocks, and test
  weighted residue recovery for octal digits and variable
  shortcut words.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g2_divergence/L16054_affine_dimension_of_aligned_blocks/evidence

[[theory/g2_divergence/L16054_affine_dimension_of_aligned_blocks/_index|..]]

[[theory/g2_divergence/L16054_affine_dimension_of_aligned_blocks/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/g2_divergence/L16054_affine_dimension_of_aligned_blocks/evidence/main.py
```
or add `--quick`. Allow a few seconds using the repository
tools, Python integers, and fractions.

Both modes test the five numerical bounds of
[Section 3](../_proof.md) by an integer power comparison
and rational substitution. Use $L=64$ starts, or $L=16$
in quick mode.

For the ordinary octal recurrence use starts $8$ through
$7+L$, lengths $m=6,10$, five weighted entrances, and two
blocks per window. Check distinctness of the sums and the
residue formula of Section 2 for every coefficient vector.

For positive shortcut starts from one through $L$, take
18 words of length three, four, or five. Reserve five
words for the substitution in Section 4 and choose heights
as in that proof. For each sample with at least two
selected heights, check distinctness and exact recovery
of each sum by grouping equal words with the prescribed
powers of three. There are 142 such samples and 1096 sums,
or 13 samples and 31 sums in quick mode.

The tests cover finite formulas. They give no estimate
on infinite binary followers or on escaping trajectories.
