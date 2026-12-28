---
name: theory/g2_divergence/L15472_height_after_a_compressed_prefix/evidence
desc: |
  Check the repeated-factor exclusions and the affine identity
  on the induced subdivisions of all seven- or ten-bit words,
  including signed numerators and changing odd denominators.
tags: []
sources: []
created: 2026-12-26T08:27:02Z
updated: 2026-12-26T08:27:02Z
---

# theory/g2_divergence/L15472_height_after_a_compressed_prefix/evidence

[[theory/g2_divergence/L15472_height_after_a_compressed_prefix/_index|..]]

[[theory/g2_divergence/L15472_height_after_a_compressed_prefix/evidence/main.py|main.py]]: ...

***

Run from the repository root with

```sh
uv run --no-sync python wiki/theory/g2_divergence/L15472_height_after_a_compressed_prefix/evidence/main.py
```

Both modes take a few seconds or less and use exact integers
and the repository tools. The full run uses all ten-bit words.
Add `--quick` for seven bits.

For every factor length from two to the word length,
[the program](main.py) cuts the first copies at all their
endpoints. It checks the excluded positions and the total
distinct length in [the factor test](../partitions.md) and
recovers the original word from the subdivision. It then tests
the affine identity, the valuation at two, and the product bound
of [§1](../_proof.md) on these pieces. It uses common denominators
$1,45,77$ with negative numerators for $45$. These identities
allow unreduced fractions. Removing the prime factors in
$\{2,3,5\}$ tests contributions inside and outside this set.
The two signed rows also test divisibility of the cross
difference at every input.

The program tests the distinct alternating inputs from
$3^{2^n}$ for the chosen length $n$. It does not test the
asymptotic height conclusions, the Subspace Theorem, or the
morphism argument.
