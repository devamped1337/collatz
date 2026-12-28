---
name: theory/g0_cycles/L15529_minimum_growth_at_bounded_odd_spread/evidence
desc: |
  Enumerate four alphabets and their ordered pair residues.
  Verify the projection and iteration inequalities for all
  seventeen rows using Arb intervals.
tags: []
sources: []
created: 2026-12-26T11:34:20Z
updated: 2026-12-26T11:34:20Z
---

# theory/g0_cycles/L15529_minimum_growth_at_bounded_odd_spread/evidence

[[theory/g0_cycles/L15529_minimum_growth_at_bounded_odd_spread/_index|..]]

[[theory/g0_cycles/L15529_minimum_growth_at_bounded_odd_spread/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/g0_cycles/L15529_minimum_growth_at_bounded_odd_spread/evidence/main.py
```
or add `--quick`. Both modes take a few seconds or
less and check all rows of the [table](../_index.md).

The program compares the table to its inputs as exact
rationals. It enumerates the four alphabets in (6) of the
[proof](../_proof.md) with integer arithmetic, checks the
zero residues and the five-date example, and counts all
nonzero residues by multiplicity.

All logarithms, real powers, minima, and maxima in the
inequalities are enclosed by Arb at 160 bits using
python-flint. For the frequencies the split at $4.50$
is exact since $\log_2(4.50/4)=2\log_2 3-3$. The program
checks the coefficients of (8), the ordinary-letter bound
at $h=73/25$, and the base comparison in every row. On the
first fifteen rows it tests both endpoints in (12) and
every update in (14), starting at $j=120$. It requires
both final margins to exceed $0.000168$. In each of the last
two rows it requires $R_0-R_b>0.000039$.

Additional integer controls test the grouping of exceptional
dates. For each reduced step $a/m$ with
$0<2m-3a<2(2a-m)$ and each integral width
$1\le w<2m-3a$, use the exceptional interval $[1-w/m,1)$.
Check all chain starts on the grid of denominator $m$,
including endpoints, their exponent patterns, and the
counts of single and double chains. The full run tests
2443 choices through $m=100$. The quick run tests 13
through $m=20$.

No nontrivial positive integer cycle is known. The program
tests steps of the proof. It does not test any instance of
the limiting assertion, the separation lemma, or the
uniformity in the initial phase.
