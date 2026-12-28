---
name: theory/models_computation/tao_power_rate/L14695_gap_principle_for_carries_of_a_unit/evidence
desc: |
  Integer arithmetic checks the bound on zero runs, the windows
  and the count for every unit modulo 3^11, the extremal units
  through p = 80 and seeded low frequencies. A complete search
  finds the least number of nonzero carries through length 50.
tags: []
sources: []
created: 2026-12-24T10:38:15Z
updated: 2026-12-24T10:38:46Z
---

# theory/models_computation/tao_power_rate/L14695_gap_principle_for_carries_of_a_unit/evidence

[[theory/models_computation/tao_power_rate/L14695_gap_principle_for_carries_of_a_unit/_index|..]]

[[theory/models_computation/tao_power_rate/L14695_gap_principle_for_carries_of_a_unit/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14695_gap_principle_for_carries_of_a_unit/evidence/main.py
~~~

Allow one minute. With `--quick` the ranges are smaller and the run
takes a few seconds. The program uses Python integers and the
repository checker, and it needs no external data. It checks:

* $4.81<1/\gamma<4.82$, by comparing integer powers;
* for every unit modulo $3^{11}$, that the run of zero carries from
  each position $1\le p\le10$, cut at the end of the list, satisfies
  $2\cdot4^\ell<3^{p+\ell}$, that every window
  $1\le x\le y\le10$ with $y\ge x/\gamma$ contains a nonzero carry,
  and that the number of nonzero carries meets the count in (c),
  tested with $4.81$ in place of $1/\gamma$, which asks for no less;
* for $u=4^{-p}$ with $1\le p\le80$, the two ends and the length of the
  run in (b). At $p=5,10,20$ the lengths are $16,35,73$;
* for 1000 seeded low frequencies with $60\le n\le400$, that the
  shortest window from each $x$ inside the range
  $4^L|q_j|<1/2$ contains a nonzero digit;
* the least number of nonzero carries among $c_1,\ldots,c_{L-1}$ for
  $2\le L\le50$. It first takes the values 1, 2, 3, 4, 5 at
  $L=3,10,19,39,50$, and it satisfies the count in (c).

The search for the least number follows every list of
carries that starts with $S_1=1$ and has at most the allowed number of
nonzero entries. The change of sign $u\mapsto-u$ covers $S_1=-1$.
Clause (a) of L14694 makes the lists correspond to the units, so the
search is complete. These values are observations. The proof does
not use them, and they show no rate of growth.
