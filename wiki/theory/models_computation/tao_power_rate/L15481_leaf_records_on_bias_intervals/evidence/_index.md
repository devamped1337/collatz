---
name: theory/models_computation/tao_power_rate/L15481_leaf_records_on_bias_intervals/evidence
desc: |
  Enumerate the integer inverse paths for each clock.
  Compare complete record tables with the affine residue
  formula using either pruning convention.
tags: []
sources: []
created: 2026-12-26T08:34:46Z
updated: 2026-12-26T08:34:46Z
---

# theory/models_computation/tao_power_rate/L15481_leaf_records_on_bias_intervals/evidence

[[theory/models_computation/tao_power_rate/L15481_leaf_records_on_bias_intervals/_index|..]]

[[theory/models_computation/tao_power_rate/L15481_leaf_records_on_bias_intervals/evidence/main.py|main.py]]: ...

***

Use the repository tools at the repository root.

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15481_leaf_records_on_bias_intervals/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15481_leaf_records_on_bias_intervals/evidence/main.py --quick
```

Both modes take about a second and use integers and exact
fractions. Full mode takes roots $1$ through $27$ and all
depths through $9$. Quick mode takes roots $1$ through $9$
and depths through $5$.

At each positive ordinary depth compare the multiset of leaves
and odd counts with the corresponding shortcut layers. At every
shortcut depth $H$ including zero, enumerate the forward parities
at each leaf. Compare the complete table of words, residues,
and odd counts with the shorter layers using the residue formula
in [the proof](../_proof.md). The comparison divides out
$p^j q^{H-j}$ and checks the remaining coefficients exactly,
including the average over the pruned lifts when $b=0$.

Full mode uses $0\le\ell\le\min(H,3)$, $0\le b\le2$, and both
trees for $5508$ tables. Quick mode uses $0\le\ell\le\min(H,2)$,
$0\le b\le1$, and both trees for $540$ tables.
These identities do not verify the analytic input, the relative
error, or any limit.
