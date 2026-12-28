---
name: theory/models_computation/tao_power_rate/L16024_initial_credit_on_the_odd_inverse_tree/evidence
desc: |
  Compare the cost recursion to direct flow allocation
  and enclose the three-level gain by exact fractions.
  Cut paths at two tilts and compare the cheapest retained
  delays with their common-horizon formula.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16024_initial_credit_on_the_odd_inverse_tree/evidence

[[theory/models_computation/tao_power_rate/L16024_initial_credit_on_the_odd_inverse_tree/_index|..]]

[[theory/models_computation/tao_power_rate/L16024_initial_credit_on_the_odd_inverse_tree/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16024_initial_credit_on_the_odd_inverse_tree/evidence/main.py
```
or add `--quick`. Both modes use integers and exact fractions
and take a few seconds or less.

Both modes certify the
[[theory/models_computation/tao_power_rate/L16024_initial_credit_on_the_odd_inverse_tree/_proof|three-level comparison in Section 4]].
For $K^j1(y)/y$ sum the reciprocals of all odd inverse
endpoints with gaps at most $28$, deleting the root loop.
Use $y=1$ at $1\le j\le3$ and $y=85$ at $1\le j\le2$.
Add $j4^j2^{-28}/y$ for upper bounds. Use lower bounds on
the costs of common horizons, and upper bounds on positive
costs and lower bounds on subtracted costs in the branch test.

For $a=0,2/3,1$ and $\phi=\mathbf1_{x\equiv3\bmod12}$,
compute (3) at every unit including the bottom level,
retaining the gaps in the reward at that level too.
Check the finite slope recursion. Independently allocate
the flow among the children by filling intervals in order
of increasing marginal price, using the child cost curves.
Compare the resulting root credit for that subtree with
the maximum over integers in the dual. Test zero, all
thresholds of the parent and of the summed child capacities,
one unit above the last parent threshold, and all intervening
midpoints. Masses and costs here are in the units obtained
by dividing by the site.

For the row decomposition (8) use all positive odd starts
prime to three below the bound in the table, closing under
odd returns to one. Fail if any needs $500$ shortcut steps.
Use weight $(x\bmod60)/(60x)$ and retain the fraction
$(1+(z\bmod7))/7$ at head $z$. Compare direct weighted
rows at every target and odd count with recombination at
the strict cut. At tilt $1/16$ the samples give only one
head delay. Repeat with tilt $1/8$ to test distinct delays.
For both, give each observed head test mass $1/z$ and
compare retention in increasing delay order with the last
supremum in Section 6 for all thirteen fractions $j/12$.

| Mode | Levels | Gap limit | Unit sites | Allocations per allowance |
| --- | ---: | ---: | ---: | ---: |
| Full | 5 | 9 | 77 | 463 |
| Quick | 3 | 8 | 8 | 48 |

| Mode | Start bound | Closed sites | Rows per tilt | Delays at tilt $1/8$ |
| --- | ---: | ---: | ---: | ---: |
| Full | 1024 | 589 | 7013 | 21 |
| Quick | 128 | 85 | 1169 | 8 |

These finite masses test the allocation and partition
identities. They give no estimates for the limiting head
weights, delay sum, or infinite-horizon cost.
