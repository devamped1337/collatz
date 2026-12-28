---
name: theory/g0_cycles/L15424_parity_distance_and_block_edits/evidence
desc: |
  Finite controls for the two prefix equations, signed rational
  cycles and two copies of a comparison factor after clipping
  block errors.
tags: []
sources: []
created: 2026-12-26T08:27:02Z
updated: 2026-12-26T08:27:02Z
---

# theory/g0_cycles/L15424_parity_distance_and_block_edits/evidence

[[theory/g0_cycles/L15424_parity_distance_and_block_edits/_index|..]]

[[theory/g0_cycles/L15424_parity_distance_and_block_edits/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/g0_cycles/L15424_parity_distance_and_block_edits/evidence/main.py
uv run --no-sync python wiki/theory/g0_cycles/L15424_parity_distance_and_block_edits/evidence/main.py --quick
```
The full run takes about two seconds and the quick run under
one second. Both use exact integers and fractions, the
standard library, and the repository tools.

## Aligned columns

For [Section 1 of the proof](../_proof.md), take the common
denominator in $\{1,3,5\}$ and each initial numerator from
$-4$ through $4$. Use every sequence of one through five
columns advancing the left, right, or both sides. Require
at least one match and different states at each match.

There are 35,924 eligible alignments. Of these, 12,436
have a matching stretch with zero carry and different
numbers of remaining ones. Check both cleared forms against
the actual states at every piece boundary, including the
rank before and after each matching stretch. Check the
coefficient bounds and final divisibility. For the greedy
basis gain, take the rational span of the witness and every
third coordinate axis, starting at the sum of the initial
numerators modulo three with axes indexed from zero.
The quick run uses up to three columns, with 2,788
alignments and 674 zero cases.

## Cycles and block errors

For [Section 4](../_proof.md) take all 231 primitive
binary words with a one of length at most seven. Compute
the fixed point and check sign, parity, least period, the
rotation formula, and the single-step magnitude bounds.
For every pair of first steps with equal parity check the
ratio comparison in the appropriate direction, ordering
opposite signs as in the proof. The quick run uses 21
words through length four.

For the [two low copies](../comparison.md), use four
operations. Each is a match or an error consuming zero to
two letters per side with at least one nonempty side.
Choose any two disjoint intervals of equal positive length
on the reference. Use the last vertex at each cut and keep
position indices on the actual side. This gives 78,826
cases. Check order, disjointness, contiguity, the number
and lengths of merged errors, and retained match counts.
The quick run takes three operations and gives 4,140 cases.

These checks cover finite identities. They do not control
arbitrary rational subspaces, prove an asymptotic estimate,
or test the hyperplane hypothesis of
[[theory/g0_cycles/L15424_parity_distance_and_block_edits/_index|the conditional claim]].
