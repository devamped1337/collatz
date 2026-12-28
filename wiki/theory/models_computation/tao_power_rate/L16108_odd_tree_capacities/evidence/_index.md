---
name: theory/models_computation/tao_power_rate/L16108_odd_tree_capacities/evidence
desc: |
  Check finite strict visits at both stops and the expanded
  capacity on even sites. Test every local splitting case
  and all paths of several generations of the construction.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16108_odd_tree_capacities/evidence

[[theory/models_computation/tao_power_rate/L16108_odd_tree_capacities/_index|..]]

[[theory/models_computation/tao_power_rate/L16108_odd_tree_capacities/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16108_odd_tree_capacities/evidence/main.py
```

Allow a few seconds. The program uses exact integers and
fractions with the repository checker.

For [[theory/models_computation/tao_power_rate/L16108_odd_tree_capacities/_index|L16108]], take all odd units in
$\lbrack 2^b,2^{b+1})$ with $b=13$ in full mode, or $b=9$
with `--quick`. Test strict arrival at one by comparing
128th powers at every date, retaining paths longer in odd
steps than or equal to $\lfloor b/4\rfloor$. There are
2,728 retained paths in full mode and 170 in quick mode.
Check their mass through that odd depth and the first odd
crossing of $2^{\lfloor b/2\rfloor}$, with 39 and six
crossing sites respectively. Check conservation after
expanding the cut paths into shortcut edges. Scale to
the odd caps for $H(j)=j$ and test the implied bound on
every inserted even site using the exact geometric tail.

Check all six unit classes for the ordered gap bounds
and the integer tenth-power inequalities in Section 10
of the proof. From five test every split for six generations,
or four in quick mode. Verify unit edges, growth, total mass,
and the cumulative bound at each child. The numbers of
terminal sites are 4,096 and 256.

The checks do not certify any infinite construction, the
asymptotic bounds, or their inputs.
