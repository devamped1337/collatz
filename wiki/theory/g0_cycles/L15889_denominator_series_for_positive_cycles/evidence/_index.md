---
name: theory/g0_cycles/L15889_denominator_series_for_positive_cycles/evidence
desc: |
  Check the selected cuts through two laps and compare the
  coefficients from the first-minimum factorization with direct
  enumeration, including ties and failed intermediate tests.
tags: []
sources: []
created: 2026-12-27T02:31:30Z
updated: 2026-12-27T02:31:30Z
---

# theory/g0_cycles/L15889_denominator_series_for_positive_cycles/evidence

[[theory/g0_cycles/L15889_denominator_series_for_positive_cycles/_index|..]]

[[theory/g0_cycles/L15889_denominator_series_for_positive_cycles/evidence/main.py|main.py]]: ...

***

Run from the repository root with its Python environment.

```sh
uv run --no-sync python wiki/theory/g0_cycles/L15889_denominator_series_for_positive_cycles/evidence/main.py
uv run --no-sync python wiki/theory/g0_cycles/L15889_denominator_series_for_positive_cycles/evidence/main.py --quick
```

Allow a few seconds. Use integer arithmetic on all binary words
through length twelve, or eight in quick mode. For the
[[theory/g0_cycles/L15889_denominator_series_for_positive_cycles/_proof|two cuts]]
use $0<p\le1/3$ with $\rho=3/5$, or $3/5\le p\le5/8$.
Select each origin at the individual density and test the past
bound and all completed boundaries through two laps. In the
lower range compare the forward parse with strict past records
found independently by looking back one lap. Test (2) at every
partial block, including ties in the full run.

For each block rule use **all** words for the series identity
in Section 2 of the proof, without a density restriction.
At each length $u$ and weight $j$ remove the common Bernoulli
mass of a single word. Write $q_{u,j}$ for the number of complete
lists passing every boundary and $W_{u,j}$ for the sum of $1/r$
over complete lists of $r>0$ blocks passing the final test.
Multiply by a common multiple of all possible $r$ to compare
the coefficients in
$$
 u q_{u,j}=\sum_{v=1}^u\sum_{s=0}^v v W_{v,s}q_{u-v,j-s}.
$$
This is the logarithmic derivative identity in the length
variable. The grid includes lists that pass the final test
and fail an earlier one in both ranges.

The checks do not bound the tails of the series or establish
the asymptotic orders. The
[[theory/g0_cycles/L15888_total_period_below_half_odd_density/evidence/_index|lower rows of L15888]]
test the word construction used in both ranges.
