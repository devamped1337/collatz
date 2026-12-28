---
name: theory/g0_cycles/L16051_occupation_of_disconnected_bands/evidence
desc: |
  Enumerate odd paths with integer terminal labels, compare
  equal level sums, count binary tuple sums, and check the
  numerical bounds by rational log enclosures.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g0_cycles/L16051_occupation_of_disconnected_bands/evidence

[[theory/g0_cycles/L16051_occupation_of_disconnected_bands/_index|..]]

[[theory/g0_cycles/L16051_occupation_of_disconnected_bands/evidence/main.py|main.py]]: ...

***

From the repository root run
```sh
uv run --no-sync python wiki/theory/g0_cycles/L16051_occupation_of_disconnected_bands/evidence/main.py
```
or add `--quick`. Both modes use Python integers and
fractions and take a few seconds or less.

For the [[theory/g0_cycles/L16051_occupation_of_disconnected_bands/_proof|terminal labels in L16051]],
take all odd starts below $2^b$ and keep the paths with
terminal site below $2^{H+1}$. The table counts paths
before deduplication. A dyadic path has a departure
whose label is nonintegral. Group by the entire vector
of phase increments $f_t$, keeping the largest start
per terminal site within a group. Enumerate unordered
pairs in each group, allowing repetitions. Key a pair
by its multiset of two integer levels at every date.
Each pair after the first at a key must have the same
sum of terminal labels as the first.

| $n$ | $H$ | $b$ | Groups | Paths | Dyadic | Pairs | Later pairs at a key |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 7 | 8 | 13 | 16 | 2011 | 1844 | 1828 | 1 |
| 8 | 10 | 14 | 19 | 5123 | 4472 | 18272 | 79 |

Quick mode takes the first row. The finite scales enforce
the strict ternary size bound for pairs. Both modes also
compute the ordered sum counts at $h=6,10$ by convolution
on the three-bit cube, the first five rows in lexicographic
order, and the four rows with last bit zero. Compare with
the binary moment lower bound, including equality for the
whole cube. Rational logarithm enclosures check the two
successive bounds on the reduced denominator exponent.

These are finite tests of the proof. They do not test
nontrivial positive cycles, the scalar moment hypotheses,
or the asymptotic incidence estimates.
