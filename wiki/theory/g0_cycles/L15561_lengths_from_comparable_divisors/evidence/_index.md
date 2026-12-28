---
name: theory/g0_cycles/L15561_lengths_from_comparable_divisors/evidence
desc: |
  Check the determinant intersections and their splits.
  Reconstruct marked words with repeated and noncoprime
  periods, and test their first returns and superposition.
tags: []
sources: []
created: 2026-12-26T12:08:24Z
updated: 2026-12-26T12:08:24Z
---

# theory/g0_cycles/L15561_lengths_from_comparable_divisors/evidence

[[theory/g0_cycles/L15561_lengths_from_comparable_divisors/_index|..]]

[[theory/g0_cycles/L15561_lengths_from_comparable_divisors/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/g0_cycles/L15561_lengths_from_comparable_divisors/evidence/main.py
```
or add `--quick`. Both modes use exact integers and rational
numbers and take about a second or less.

For $P/Q=3/4,8/9$, take all triples of period indices with
repetition in $[1,12]$ in nondecreasing order. For every
$m$ in that range check (1) of the
[[theory/g0_cycles/L15561_lengths_from_comparable_divisors/_proof|proof]]
after forming the least common multiple of the three
determinants. Sort the three intersections $\gcd(m,U_i)$
and check divisibility in (2) at each possible split.
There are $4368$ tests of triples and $m$ per base.
Quick mode uses $[1,6]$ and $336$ tests per base.

For each of $01,101,0101,0011,1110$ use the lists
$(6,10),(6,10,15),(5,7),(8,12),(6,12,18),(9,9)$
at the smallest stated block size. Quick mode takes
the first two lists. Check the positions of every
distinguishing run, balance, and total length.
Compose the branches for the returning point and iterate
it to test every parity and the first return. Compare the
joint point with the sum from the individual schedules and
test the determinant bound. These checks include both
signs and a comparison word that is a proper power.

No finite test proves the asymptotics or the existence of
the regular cuts.
