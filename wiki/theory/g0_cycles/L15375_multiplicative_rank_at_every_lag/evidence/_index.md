---
name: theory/g0_cycles/L15375_multiplicative_rank_at_every_lag/evidence
desc: |
  Check lag ranks, ratio recovery, modular divisions, and binary
  valuation order on two rows of odd returns.
created: 2026-12-27T09:20:15Z
updated: 2026-12-27T09:20:15Z
---

# theory/g0_cycles/L15375_multiplicative_rank_at_every_lag/evidence

[[theory/g0_cycles/L15375_multiplicative_rank_at_every_lag/_index|..]]

[[theory/g0_cycles/L15375_multiplicative_rank_at_every_lag/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L15375_multiplicative_rank_at_every_lag/evidence/main.py
uv run --no-sync python wiki/theory/g0_cycles/L15375_multiplicative_rank_at_every_lag/evidence/main.py --quick
~~~

Allow a few seconds per mode. The program uses Python integers,
exact fractions, and the shared tools package.

For the binary separation in the
[[theory/g0_cycles/L15375_multiplicative_rank_at_every_lag/_proof|short block argument]],
full mode pairs all four-gap words on $\{1,2,3\}$. Quick mode
pairs three-gap words. Among dates of equal $A_i-B_i$, there
are 5,508 pairs with unequal offsets $E_i$ in full mode and
294 in quick mode, counting both endpoints of the blocks as
possible dates. The program checks (10) and the strict valuation
order in each of the two lists for $\lambda$ equal to any
offset in its group or to $0,-11/6,4/9$.

Both modes close the following signed laps. The ranks in order
of increasing nonzero lag come from integer elimination on the
differences of prime valuation rows.

| Gaps | $Q$ | Ranks |
| --- | --- | --- |
| 1124 | 175 | 3, 2, 3 |
| 11113 | 115 | 4, 4, 4, 4 |
| 11114 | 13 | 4, 4, 4, 4 |
| 111122 | 473 | 5, 4, 3, 4, 5 |
| 11221133 | 11 | 6, 5, 6, 4, 6, 5, 6 |

At every origin and nonzero lag the tests include divisibility
of the intervening correction by the common part of the two
numerators, recovery from adjacent ratios, and the exact
increments (11). On each four-edge block the program alternates
signs on the selected indices to form a difference of products.
It checks the linear term after division by $Q$ on all indices,
by $Qg$ at each fixed shift, and by $QC$ at each fixed shift
and offset. These tests include $1<g<Q$ and $g=Q$. They do not
require the products to coincide.

For five consecutive edges and a shift of one, both modes
enumerate all 32 subset products. Two examples are segments
of period-1200 rational laps with gaps all 2 except one 1,
or all 1 except one 2. A third uses the positive integer
path from $2^{1200}-1$ to exercise the large real size condition
without a closed lap. All products are distinct in each example.
For $1\le m\le24$ the two paths in the alternating example
have ratio $7/5$ at exactly the even dates.

These tests do not certify the asymptotic rank and coset bounds
or realize a nontrivial positive integer cycle.
