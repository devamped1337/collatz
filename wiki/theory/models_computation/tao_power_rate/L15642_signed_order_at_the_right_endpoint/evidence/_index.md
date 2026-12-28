---
name: theory/models_computation/tao_power_rate/L15642_signed_order_at_the_right_endpoint/evidence
desc: |
  Enumerate the two forward maps on complete dyadic blocks.
  Verify the endpoint atoms, all jumps in the exact interval,
  and the contributions at three moving cuts per date.
tags: []
sources: []
created: 2026-12-26T23:04:21Z
updated: 2026-12-26T23:04:21Z
---

# theory/models_computation/tao_power_rate/L15642_signed_order_at_the_right_endpoint/evidence

[[theory/models_computation/tao_power_rate/L15642_signed_order_at_the_right_endpoint/_index|..]]

[[theory/models_computation/tao_power_rate/L15642_signed_order_at_the_right_endpoint/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15642_signed_order_at_the_right_endpoint/evidence/main.py
```
or add `--quick`. Both runs took less than a second locally.

For every $1\le p\le p_{\max}$ use all $2^p$ starts.
Check translation to the reflected map, lowest terms, and
the product bound for each nonarrival by integer powers.
Group signs at $3^p(1-r)$ before moving any positive mass.
Independently generate the reflected arrival counts by
inverse blocks and check all the atoms in (2) of the
[[theory/models_computation/tao_power_rate/L15642_signed_order_at_the_right_endpoint/_proof|proof]].

A jump at scaled distance $b$ enters the negated upper
tail precisely when $Y>b$. Compare every jump of either
sum with the arrival formula for $b^3<3^p$. This includes
the root and tests both sides of each interior discontinuity.
A jump exactly at the far boundary stays excluded there.

For $p\ge3$ also take $Y=3^{\lfloor2p/3\rfloor}+\delta/2$
with $\delta=-1,0,1$. Compare the sums to a split by arrival,
ordinary nonarrival contribution, and displacement after
cancellation. Check the width $1/3$ condition at crossings
from starts above or on the threshold. The counts below
sum over the tested cuts.

| Scope | Full | Quick |
| --- | ---: | ---: |
| Last date | 14 | 8 |
| Moving cuts | 36 | 18 |
| Crossings | 72 | 6 |
| Total loss to displacement at these cuts | 14 | 3 |
| Checks passed | 98174 | 1606 |

These are finite tests. They do not establish the inverse-word
estimates, the error in the asymptotic comparison, or the
eventual uniform sign. The full certificate for
[[theory/models_computation/tao_power_rate/L15640_reflected_counts_with_an_odd_budget/evidence/_index|the reflected layer comparison]]
is a separate input.
