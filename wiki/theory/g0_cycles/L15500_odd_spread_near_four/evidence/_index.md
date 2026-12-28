---
name: theory/g0_cycles/L15500_odd_spread_near_four/evidence
desc: |
  Arb intervals for the exponent margins, integer paths
  testing the corrected floors, rational rotations testing
  the pairs, and unordered sums with repeated offsets.
tags: []
sources: []
created: 2026-12-26T08:55:49Z
updated: 2026-12-26T09:05:11Z
---

# theory/g0_cycles/L15500_odd_spread_near_four/evidence

[[theory/g0_cycles/L15500_odd_spread_near_four/_index|..]]

[[theory/g0_cycles/L15500_odd_spread_near_four/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/g0_cycles/L15500_odd_spread_near_four/evidence/main.py
```
or add `--quick`. Both modes take a few seconds or less.
The checks use integers and 192-bit Arb intervals in the
repository environment.

In the [proof](../_proof.md) the checks cover the strict
inequality in (6), the two terms of the maximum from the
signed estimate, and the product of exponents used in (3).

For $M=2^h$, $1\le h\le10$ in full mode or $h\le5$ in
quick mode, take every odd start in $[M,4M)$. Follow
at most eight odd returns, stopping at the first exit.
Compute the corrected floor from the bit length of
$2^{G_i}x_i$. Check the range, recurrence (5), and
reconstruction modulo $3^i$ from that list and the
marks. At $M=8$ the start $25$ has corrected floor eight
at the fourth return, where the uncorrected floor is seven.

For each $3\le K\le31$ in full mode or $K\le9$ in
quick mode, take every coprime step $3K/2<A<2K$ and
every initial rank. Count the dates with $f=1$ on each
prefix of two laps and test that they are isolated.
For offset sets of sizes two, five, and seventeen
(nine in place of seventeen in quick mode), compare
every two distinct unordered pairs with repetitions.
At the rank opposite the largest uncancelled offset,
check that the mark sum difference is exactly its
signed multiplicity. Both constant choices of the mark
on positive indices are tested.

No nontrivial positive integer cycle is known. These
checks test steps of the proof on finite data. They
do not test the limiting argument, the logarithm
hypothesis, or either conclusion on a nontrivial cycle.
