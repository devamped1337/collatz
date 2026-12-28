---
name: theory/models_computation/tao_power_rate/L16154_final_gaps_at_linear_depth/evidence
desc: |
  Enumerate one complete class in each of six intervals.
  Check strict first visits and replay the two adjacent
  paths through the end of the signed sum.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16154_final_gaps_at_linear_depth/evidence

[[theory/models_computation/tao_power_rate/L16154_final_gaps_at_linear_depth/_index|..]]

[[theory/models_computation/tao_power_rate/L16154_final_gaps_at_linear_depth/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16154_final_gaps_at_linear_depth/evidence/main.py
~~~

The [program](main.py) uses exact integers, rational bounds
and the repository tools. Allow a few seconds. For each
row take $X=2^B$, $\lambda=n/B$ and
$$
    \epsilon=2\left(\frac{c(1-c\lambda)}{1+c}-\frac14\right).
$$
This gives $B/4\le L<B/4+1$ in (3) of the
[proof](../_proof.md). On $1/8\le\lambda\le15/116$
the bounds $29/70<c<5/12$ give $0<\epsilon<1/16<g(\lambda)$
and $\epsilon(3c-1)(1+c)/8<17/6144$.

Each row counts all odd candidates $t$ in the prescribed
class on $(3Y/4,Y]$ and those passing both tests in (5).
The last two columns are minima over the passing choices.
The full run covers the table. Use $N=\lfloor2B/c\rfloor$
to end the observation. With $(B,n)=(224,28)$ for instance,
$a=160$, $N=1079$ and the allowed dates are 265 through 280.

| $B$ | $n$ | Candidates | Pass | $l-k$ | Signed sum |
| --- | --- | --- | --- | --- | --- |
| 224 | 28 | 192 | 21 | 15 | 138 |
| 232 | 30 | 96 | 12 | 15 | 163 |
| 232 | 29 | 192 | 16 | 19 | 114 |
| 240 | 30 | 384 | 49 | 16 | 125 |
| 240 | 31 | 96 | 13 | 17 | 159 |
| 272 | 35 | 384 | 40 | 19 | 164 |

The quick run takes the first two rows. Add the option
`--quick` to select it. Both modes bound $\log_2 3$
by consecutive multiples of $1/100000$ using the bit
length of $3^{100000}$. They certify both endpoints of
the time window by squaring the distances to the center.
A shortcut path stops at its first visit to one or at
the last admissible date. Sixteenth powers check all
the earlier heights.

For each passing choice the program recovers $C$ from
the initial rational site of L16048 and the endpoint
$101/47$. Direct shortcut steps verify both dates, both
endpoints and both minima. Iterating $R$ independently
checks the first arrival index $k$, the odd sites (6)
and the signed sum, including the terms outside $[k,l)$.
The program compares the sum with $17N/6144$.
It does not establish any asymptotic count, any effective
threshold for the count or the assumed arithmetic input.
