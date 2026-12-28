---
name: theory/models_computation/tao_power_rate/L15641_even_layers_at_positive_targets/evidence
desc: |
  Compare all bounded forward visits with a split by the
  final odd run and with individual inverse steps. Test
  the ratio on complete residue tables at three depths.
tags: []
sources: []
created: 2026-12-26T23:04:21Z
updated: 2026-12-26T23:04:21Z
---

# theory/models_computation/tao_power_rate/L15641_even_layers_at_positive_targets/evidence

[[theory/models_computation/tao_power_rate/L15641_even_layers_at_positive_targets/_index|..]]

[[theory/models_computation/tao_power_rate/L15641_even_layers_at_positive_targets/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15641_even_layers_at_positive_targets/evidence/main.py
```
or add `--quick`. Both runs took less than a second locally.

Using Python integers, count every visit through the budget
limits, including empty and repeated visits, from all starts
up to $2^{d_{\max}}y$. Compare with the trailing-run split
and with undoing one step at a time. In the latter recurrence
$j$ trits suffice at budget $j$ since each division by three
decreases the budget by one. This also gives a direct test of
the ratio at $d=40,64,65$ for every target residue modulo
$3^j$ at each tested budget. Check the small-depth failure
and the power and fraction comparisons in the
[[theory/models_computation/tao_power_rate/L15641_even_layers_at_positive_targets/_proof|proof]].

| Scope | Full | Quick |
| --- | ---: | ---: |
| Largest target in direct enumeration | 24 | 8 |
| Largest depth in direct enumeration | 8 | 5 |
| Largest odd budget in both tests | 6 | 3 |
| Direct comparisons | 1512 | 192 |
| Residue comparisons | 3279 | 120 |
| Checks passed | 4796 | 317 |

This test does not cover arbitrary depths or budgets. The
[[theory/models_computation/tao_power_rate/L15640_reflected_counts_with_an_odd_budget/evidence/_index|certificate for L15640]]
is separate and its full mode is required for the proof.
