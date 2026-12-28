---
name: theory/models_computation/tao_power_rate/L15694_adjacent_odd_counts_at_one_date/evidence
desc: |
  Compare direct and inverse sums at both counts and reconstruct
  the full cut. Check the opposite signs of a single term and
  a lap sum using exact binomial weights.
tags: []
sources: []
created: 2026-12-27T09:59:25Z
updated: 2026-12-27T09:59:25Z
---

# theory/models_computation/tao_power_rate/L15694_adjacent_odd_counts_at_one_date/evidence

[[theory/models_computation/tao_power_rate/L15694_adjacent_odd_counts_at_one_date/_index|..]]

[[theory/models_computation/tao_power_rate/L15694_adjacent_odd_counts_at_one_date/evidence/main.py|main.py]]: ...

***

From the repository root use Python with the shared tools.
The checks take a few seconds and use integers and rational
numbers.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15694_adjacent_odd_counts_at_one_date/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15694_adjacent_odd_counts_at_one_date/evidence/main.py --quick
~~~

For the [[theory/models_computation/tao_power_rate/L15694_adjacent_odd_counts_at_one_date/_proof|cut identity (3)]]
use both counts $k=j-1,j$ at each date $6\le n\le16$ and
each integer site $3\le y\le48$. Quick mode stops at date
10 and site 24. Direct iteration through $48\cdot 2^n/3^{j-1}$
starts, with 24 replacing 48 in quick mode, suffices by the
forward affine formula. Use the first minimum of the exact
integer scores $2^i(T^ix)^{16}$.

For each reversed parity word with ones at
$b_1<\cdots<b_k$ in $[1,n]$, solve
$$
            2^n y=3^k x+\sum_{i=1}^k3^{i-1}2^{n-b_i}
$$
by a congruence in $y$ and take every lift in the site range.
Compare the reciprocal sums with the forward calculation.
Separately grow the inverse tree from $y$, retaining the
minimum tilted score across the suffix. At each allowed
cut attach the strict arrivals enumerated backwards from
the cut site. Compare all masses grouped by count, endpoint,
cut site and suffix length. A cut site divisible by three
has only the all-even prefix.

| Count | Quick | Full |
| --- | ---: | ---: |
| Nonempty groups | 99 | 303 |
| Groups cut at a multiple of three | 3 | 11 |
| Date and site pairs with positive difference | 37 | 150 |
| Date and site pairs with negative difference | 13 | 29 |

To test the role of the sign in §4, use the cycle starting
at 19 under the different rule $(3x+5)/2$ on odd sites.
Its five steps have three odd departures. With the binomial
probabilities from (4) put
$$
 d_i=p_{n-5i}(j-3i-1)-p_{n-5i}(j-3i).
$$
For $n=100,400,1600$ check $9/10<nd_0<1$ and
$-5/4<\sqrt n\sum_{0\le i\le n/5}d_i<-1$.
Quick mode uses $n=100$. This example supplies a mesh for the
binomial calculation only. It gives no additional cycle for
the map in the claim. None of these checks proves a limiting
estimate or the vanishing of a peak.
