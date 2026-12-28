---
name: theory/models_computation/tao_power_rate/L16100_linear_cap_loss/evidence
desc: |
  Exhaust stopped deficits on finite odd trees and test
  the budget inequalities with exact rational charges.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16100_linear_cap_loss/evidence

[[theory/models_computation/tao_power_rate/L16100_linear_cap_loss/_index|..]]

[[theory/models_computation/tao_power_rate/L16100_linear_cap_loss/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16100_linear_cap_loss/evidence/main.py
```

Allow a few seconds. The program uses the repository checker,
integers and exact fractions. Keep odd inverse gaps through
seven and go to depth four, or three with `--quick`.

For [[theory/models_computation/tao_power_rate/L16100_linear_cap_loss/_index|L16100]] take terminal unit masses $1/y$
and sum to each parent to define finite reference masses.
Test the mixtures at $a=0,1/2,1$ using the truncated $K1$.
Also test a reward per unit reference mass of two at the
root, zero at depth one, twice the indicator of residue
two modulo three at depth two, and one thereafter. This
last example tests a decision made before seeing the next
branch.

With rate cap two and terminal rates $1/2,1,2$, compare
the least initial credit from (3) against all 1,227 possible
prefix-closed sets of paying sites, or 35 in quick mode.
Independently follow the 13 or 5 unit terminal sites forward
to one. Use an increasing rational profile of grid mean
$\beta$ to check the credit replacement estimate, the
pathwise maximum bound, and the maximal centered sums from
the proof. For the fourth reward take $\beta=1$.

Form stopping rules from comparison flows with terminal
multipliers $1/2,2,4,8$. Test the remaining rate through
each level and the total budget up to each rule, exercising
both interior stops and terminal survival. These finite
trees check the inequalities. They do not give bounds on
the convergence of the response curve or on visitor density.
