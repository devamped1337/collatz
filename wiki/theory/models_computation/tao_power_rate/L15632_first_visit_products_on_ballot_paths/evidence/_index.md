---
name: theory/models_computation/tao_power_rate/L15632_first_visit_products_on_ballot_paths/evidence
desc: |
  Enumerate first visits to one and compare four
  product tests against the signed recursion with
  exact rational arithmetic.
tags: []
sources: []
created: 2026-12-26T22:59:32Z
updated: 2026-12-26T22:59:32Z
---

# theory/models_computation/tao_power_rate/L15632_first_visit_products_on_ballot_paths/evidence

[[theory/models_computation/tao_power_rate/L15632_first_visit_products_on_ballot_paths/_index|..]]

[[theory/models_computation/tao_power_rate/L15632_first_visit_products_on_ballot_paths/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15632_first_visit_products_on_ballot_paths/evidence/main.py
```
or add `--quick`. Both modes take about a second or less.


Use all inverse histories to one for $0\le t\le22$,
or $0\le t\le12$ in quick mode. Run each start
forward to remove earlier arrivals. Compare the
product of $3u/(3u+1)$ over odd departures $u$
with $x3^{J_t}2^{-t}$. Test the row at each
$0\le h\le t$ with $1,q,q^2/2,|q-3/4|$ on $[0,1]$.
Compare the direct sums to the signed convolution
in [[theory/models_computation/tao_power_rate/L15632_first_visit_products_on_ballot_paths/_proof|the proof, equation (4)]].
The latter uses the killed transition recurrence,
the transformed product at odd predecessors, and the
exclusion of the step from one to two.

| Cases | Full | Quick |
| --- | ---: | ---: |
| Visits | 3465 | 177 |
| First visits | 1518 | 86 |
| First visits respecting the barrier | 1034 | 56 |
| Height, date, and test triples | 1104 | 364 |

These integer and rational checks do not test all
bounded Lipschitz functions or any limiting assertion.
