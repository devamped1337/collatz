---
name: theory/models_computation/tao_power_rate/L16107_odd_flow_costs/evidence
desc: |
  Check that path deficits pay for finite subtree choices,
  and that prediction gives actual cuts within the optimal
  quadratic stopping cost, including when the path deviates.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16107_odd_flow_costs/evidence

[[theory/models_computation/tao_power_rate/L16107_odd_flow_costs/_index|..]]

[[theory/models_computation/tao_power_rate/L16107_odd_flow_costs/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16107_odd_flow_costs/evidence/main.py
```

Use exact integers and fractions with the repository evidence
tools. Allow a few seconds.

For [[theory/models_computation/tao_power_rate/L16107_odd_flow_costs/_index|L16107]], take all unit paths with gaps through
nine to depth seven, or five with `--quick`, giving 1,389
or 154 paths respectively. At depth $d$ give a terminal $x$
weight $1+\lfloor 2^{4d}/x\rfloor$ and normalize to total one.
Restrict to terminals $1\bmod4$ and take rate $3/5$.
For allowance zero and payments before the terminal level,
compare the subtree credit recursion with the integrated
maximum future deficit on the selected rays.

At triggers $1,2,4$ and exit thresholds half as large,
predict the most likely branch and schedule a stop from
the predicted list. Check the selected peak on correct runs,
require both correct and erroneous runs, and test that every
path meets each resulting cut exactly once. Compare its
quadratic cost with the optimum by backward recursion.

The terminal weights are finite substitutes. These checks
do not estimate the asymptotic mass or the error probability
of predictions under the visitor measure.
