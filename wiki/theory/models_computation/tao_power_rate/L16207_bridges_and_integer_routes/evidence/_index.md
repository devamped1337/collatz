---
name: theory/models_computation/tao_power_rate/L16207_bridges_and_integer_routes/evidence
desc: |
  Enumerate labelled routes on small rings and check the finite
  integer closure test, native traffic and altered records.
tags: []
sources: []
created: 2026-12-27T11:49:47Z
updated: 2026-12-27T11:55:10Z
---

# theory/models_computation/tao_power_rate/L16207_bridges_and_integer_routes/evidence

[[theory/models_computation/tao_power_rate/L16207_bridges_and_integer_routes/_index|..]]

[[theory/models_computation/tao_power_rate/L16207_bridges_and_integer_routes/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16207_bridges_and_integer_routes/evidence/main.py
~~~

The program uses Python integers and exact fractions, the repository
checker and `evidence/util/gap_records.py` in L16206.
Allow tens of seconds. The full enumeration takes every multiset
of $N$ odd entry phases, every stop histogram of mass $N$ and every
duration $S$ in the stated range. Compare the traffic formula with
direct enumeration of all ordered positive compositions of $S$.

| Ring size | $N$ | $S$ | Cases | Feasible | Positive continuation everywhere | Gap lists over all starts |
| --- | --- | --- | --- | --- | --- | --- |
| 2 | 1 to 5 | $N$ to 12 | 190 | 83 | 63 | 1585 |
| 6 | 1 to 4 | $N$ to 10 | 19024 | 1323 | 85 | 4650 |

The option `--quick` reduces the two pairs of upper limits to
$(3,7)$ and $(2,8)$. Both modes check the binomial bounds through
80. For the first seven gaps from 27 at modulus nine, verify the ten
routes and bracket the real shift after multiplication by $2^{30}$
between 655297269 and 655297270 by exact sign comparisons.

For each odd start through 199 (29 with `--quick`), stop after 70 odd
returns, on reaching one or before reusing a source. Check actual
traffic, nested route counts and exponentiated entropy bounds at
precisions one through seven, adding precision eight for 27. Compare
all eight counts and minimum classification errors for the 41 returns
and 70 shortcut outputs from 27. At precision four compare feasibility
with integer cycle covers for every set of one to three odd labels
through 15 and every duration $S\ge N$ with $2^S<2\cdot3^N$.
Also check the uncapped singleton with gap eight modulo nine.

For $3x-1$, $3x+5$, $3x+7$ and $5x+1$ check the specified laps
and the first rejected precision and reason under the native test.
Include 512 odd steps of $5x+1$ from seven. Compare the two rational
laps starting at $1/17$ and $19/5$ through precision six with their
cleared numerator records. Check all three routes from 445, the
single edit at $10^{12}+3$, its unedited first arrival at one after
162 shortcuts and the scalar product example with sources 3 and 7.

As explained in the [proof](../_proof.md), the two histograms omit
the pairing. A feasible coarse record need not realize a particular
integer matching.
