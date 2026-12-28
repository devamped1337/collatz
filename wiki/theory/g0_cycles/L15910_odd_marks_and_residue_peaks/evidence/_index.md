---
name: theory/g0_cycles/L15910_odd_marks_and_residue_peaks/evidence
desc: |
  Exact arithmetic for the integral bound, envelope sweep,
  six odd-mark histograms, and divisor comparisons.
tags: []
sources: []
created: 2026-12-27T09:20:15Z
updated: 2026-12-27T09:20:15Z
---

# theory/g0_cycles/L15910_odd_marks_and_residue_peaks/evidence

[[theory/g0_cycles/L15910_odd_marks_and_residue_peaks/_index|..]]

[[theory/g0_cycles/L15910_odd_marks_and_residue_peaks/evidence/main.py|main.py]]: ...

***

Run the [program](main.py) from the repository root.
Allow a minute for full mode. Both modes use integers
and rational bounds throughout.

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L15910_odd_marks_and_residue_peaks/evidence/main.py
uv run --no-sync python wiki/theory/g0_cycles/L15910_odd_marks_and_residue_peaks/evidence/main.py --quick
~~~

## Interval checks

After extracting powers of two, for $1\le x\le2$ put
$z=(x-1)/(x+1)$. Bound $\ln x$ from below by
$2\sum_{j=1,3,\ldots,39}z^j/j$, and add
$2z^{41}/(41(1-z^2))$ for an upper bound by geometric
summation. Apply these bounds to the two factorial
estimates and to the entropy and binomial constants.
Check the least common multiples through 8000, all
8000 mesh intervals, the coefficient inequality, the
single-run comparisons through 282, and the sixth
power at 4100 in the [proof](../_proof.md).

## Counts

Full mode tests all 4723 eligible pairs through 4100.
Quick mode checks the 136 through 200. Compare the
full count against $6kD/13$ away from the unique
equality at $7kD/13$. At that pair the histogram
also checks the retained count.

Full mode reconstructs the six histograms in the
[table](../_index.md), quick mode the first three.
A repeated bit mask tests cyclic transitions and
periods. Bin increments in a byte array raise on
overflow. Compare total size, zero bin, peak, first
maximizer, and sum of squares. Fold the $(8,13)$ row
modulo 233 to check the peak at 217 with zero empty.
In full mode fold $(17,27)$ modulo $D/5=1015513$
to check the zero bin and peak both equal 34.

Further comparisons in both modes check a peak at
zero of seven at $(7,11)$ modulo 139 for offset
$-1$, three at $(3,5)$ modulo one for offset five,
and two at $(2,7)$ modulo seven for denominator
dividing 17. These are separate from the positive
unit-offset integer test. Check the two-extra-step
examples at odd counts three, five, and seven.
No computation here proves a uniform peak bound.
