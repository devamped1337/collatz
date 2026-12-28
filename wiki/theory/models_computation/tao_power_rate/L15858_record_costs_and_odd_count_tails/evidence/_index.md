---
name: theory/models_computation/tao_power_rate/L15858_record_costs_and_odd_count_tails/evidence
desc: |
  Check exact cutoff crossings, the change of class on
  doubling, and the inequalities at a record in small
  rows of the odd-count tail.
tags: []
sources: []
created: 2026-12-27T02:24:20Z
updated: 2026-12-27T02:24:20Z
---

# theory/models_computation/tao_power_rate/L15858_record_costs_and_odd_count_tails/evidence

[[theory/models_computation/tao_power_rate/L15858_record_costs_and_odd_count_tails/_index|..]]

[[theory/models_computation/tao_power_rate/L15858_record_costs_and_odd_count_tails/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15858_record_costs_and_odd_count_tails/evidence/main.py
```
or add `--quick`. Both modes use Python integers and
the shared evidence tools. Allow a few seconds.

For [[theory/models_computation/tao_power_rate/L15858_record_costs_and_odd_count_tails/_index|L15858]] use
$m\in\{4,5,7\}$, $8\rho\in\{8,9,11,12,15\}$, and
$m\le b\le m+7$ or $m+4$ in quick mode. For every
$x\le X_b$ compare $U^m$ with the first crossing
in ordinary shortcut time, checking its preceding
record and every occurrence of the arrival at one
specified by [[theory/models_computation/tao_power_rate/L15858_record_costs_and_odd_count_tails/_proof|the proof, Section 4]].
Check the signed initial count and the doubling formula
at every consecutive pair of dates on all classes
modulo $1,3,5,9,15$.

For $3\le H\le13$ or $8$ in quick mode, enumerate
$1\le x\le2^H$. For each $1\le j<H/2$ with $J_H(x)\le j$
use the least dyadic upper cutoff containing $x$.
Check the lower edge, the site and overshoot bounds
at first attainment, and the alternative maximum and
site bounds when there is no attainment. Test the
witness $2^{H-2j}$ directly. To exercise the penalty
from odd sites above one, also use every cut before
$\min(\tau,H)$ leaving at least one odd departure
before that date, once per eligible path. Clear the
denominators in the two bounds of Section 3 using the
actual number of odds on the whole suffix.

| Cases | Full | Quick |
| --- | ---: | ---: |
| Crossings | 3188 | 1046 |
| Arrivals at the specified pivot | 1728 | 534 |
| Classes at pairs of dates | 3465 | 1980 |
| Tail triples $(H,j,x)$ | 14092 | 300 |
| Triples reaching the cutoff in record height | 428 | 55 |
| Cuts testing the odd-step penalty | 78013 | 874 |

These checks concern finite identities and bounds.
They do not test the asymptotic rates, conditional
concentration, size of the sign set, or the imported
arrival and inverse estimates.
