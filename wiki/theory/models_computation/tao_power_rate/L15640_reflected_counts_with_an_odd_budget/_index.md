---
name: theory/models_computation/tao_power_rate/L15640_reflected_counts_with_an_odd_budget
desc: |
  At first visits to one for the reflected shortcut, increasing
  the number of even departures by one multiplies the count by
  at most 15/8 from level two on. The bound holds for every
  cumulative odd budget, including infinity. It gives no such
  bound at an exact odd count.
tags: []
sources: []
id: L15640
statement: |
  On positive integers let U(2v)=v, U(2v+1)=3v+1. For integers
  d>=0 and j in {0,1,...,infinity}, let A(d,j) count positive
  starts whose first visit to one uses exactly d even and at
  most j odd departures. Include the empty visit. Then A(0,j)
  and A(1,j) are one, A(2,j)=1+[j>0], and for every d>=2
  one has 8 A(d+1,j)<=15 A(d,j). [map: reflected shortcut U]
status: proved
tier: 0
depends_on: []
created: 2026-12-26T23:04:21Z
updated: 2026-12-26T23:04:21Z
---

# theory/models_computation/tao_power_rate/L15640_reflected_counts_with_an_odd_budget

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15640_reflected_counts_with_an_odd_budget/_proof|_proof]]: Separate large ternary valuations by the exact binary
denominators of path sums. Charge them to descendants
with budget left. A finite upper table treats the one
positive cost at distance two by a second such charge.

[[theory/models_computation/tao_power_rate/L15640_reflected_counts_with_an_odd_budget/evidence/_index|evidence/]]: Recompute all eight lower bounds, the two rational tail
bounds, and the upper tables through distance 24. Only
the full run checks the upper tables.

***

**After two even departures the next level of first visits
to one is at most $15/8$ times the present level, for every
odd budget.**

## Statement

Use $U(2v)=v$, $U(2v+1)=3v+1$ on positive integers. Write
$A(d,j)$ for the number of positive starts whose first visit
to one uses exactly $d$ even and at most $j$ odd departures.
Count time zero as a visit. For every $j\in\{0,1,\ldots,\infty\}$,
$$
 \begin{aligned}
 A(0,j)&=A(1,j)=1,\qquad A(2,j)=1+[j>0],\\
 A(d+1,j)&\le(15/8) A(d,j)\qquad(d\ge2).
 \end{aligned}
$$

## What it says

The ratio is bounded strictly below two after the initial
levels, even if the odd budget changes with the level at
which the comparison is made. Use the same budget on the
two sides of each comparison. The second level shows why
the restriction $d\ge2$ is needed.

## What it does not give

The estimate cannot be differenced in the odd budget to
deduce a bound at each exact odd count. It does not assert
that every start reaches one, or that the ratio converges.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L15547_reflected_series_for_a_dyadic_ray/_index|L15547]]
gives exponential base $3/2$ for the full reflected rows
of odd starts, also on restricting to starts prime to three.
[[theory/models_computation/tao_power_rate/L14451_fixed_ternary_addresses/_index|L14451]]
bounds counts of inverse lists at fixed addresses. Here the
comparison is between two individual levels, includes the
even starts, and keeps the full range of odd budgets.

**The search behind "new".** On 2026-12-26 the ledger, nearby
theory, research pages, and library cards were checked for the
reflected shortcut, the minus map, even departures, inverse
words, and odd budgets. No outside literature search was made.

## Standing

Proved, tier 0. The card author, Codex (GPT-6), derived the
spacing and the initial layer comparison. A separate working
argument supplied the $15/8$ score, the two tail charges, and
the finite bounds used here. An independent Codex (GPT-6)
reader, separate from both writers, read the two arguments,
checked the charge sums, and inspected the certificate logic.
The reader took the large table outputs as inputs. The card
author derived the stronger comparison, including the budget
exit at residue zero, wrote an integer implementation in
valuation order, and ran both it and the source certificate.
There is no independent verification record.

**Dependency roles.** No prior claim is required. The lower
and upper tables in the full evidence run are finite parts
of the proof.

## How to verify

In the [proof](_proof.md) check the maximal path in Section 2,
the leftover budget in Section 3, and the order of the two
corrections in Section 5. In particular the repeated cost at
distance two is positive. Run the
[[theory/models_computation/tao_power_rate/L15640_reflected_counts_with_an_odd_budget/evidence/_index|full table certificate]]
to check all the minima and the uniform upper bound.

## Roadmap

The layer comparison is complete. Determining an optimal
uniform factor would need a matching lower example or a
sharper comparison.
