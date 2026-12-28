---
name: theory/models_computation/tao_power_rate/L15494_cost_of_a_prescribed_start/evidence
desc: |
  Test the scaled edge equation at both parities, solve for
  an exact correction of a signed source, and compare explicit
  path mixtures with shortest paths under a dual charge.
tags: []
sources: []
created: 2026-12-26T08:36:06Z
updated: 2026-12-26T08:36:06Z
---

# theory/models_computation/tao_power_rate/L15494_cost_of_a_prescribed_start/evidence

[[theory/models_computation/tao_power_rate/L15494_cost_of_a_prescribed_start/_index|..]]

[[theory/models_computation/tao_power_rate/L15494_cost_of_a_prescribed_start/evidence/main.py|main.py]]: ...

***

From the repository root run
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15494_cost_of_a_prescribed_start/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15494_cost_of_a_prescribed_start/evidence/main.py --quick
```
The program takes about a second in full mode and less
in quick mode. It uses the repository harness, integers,
and exact fractions.

For the edge identity used in
[[theory/models_computation/tao_power_rate/L15494_cost_of_a_prescribed_start/_proof|the upper bound (4)]],
take $2\le n\le8$ (through four in quick mode). Project a
signed top row of sum zero to the previous level and test
every $1\le x\le3^n/6$. Recover the exact difference by
removing the scalar, inactive branch, and lift terms.

For the [[theory/models_computation/tao_power_rate/L15494_cost_of_a_prescribed_start/corrections|correction (10)]],
use depths one through four (through three in quick mode).
Compute the stationary law by exact elimination for the
transition matrix $P$. Starting with the function supported
at $1,2$ with values $1,-n$, remove its nonzero stationary
mean by the last digit adjustment. Solve for the potential
by adding the matrix of ones to $2I-2P$ and using twice
the negative adjusted source as the right hand side.
Check the Haar normalization and the cancellation of the
original source at every lower depth, class by class.

For the [[theory/models_computation/tao_power_rate/L15494_cost_of_a_prescribed_start/paths|path comparison (15)]],
test $m=2,4$ for $2\le n\le40$ (through six in quick mode).
At two, mix the parallel edges to one. At four, mix the paths
on the card. Check the claimed edges and budget, then search
by increasing charged distance from $m$ until reaching a
smaller integer. The shortest distance must equal the cost
of the given probability law.

The checks do not solve for the maximum of the full Poisson
program. They give no absolute error constant, no asymptotic
estimate, and no test of an additional component.
