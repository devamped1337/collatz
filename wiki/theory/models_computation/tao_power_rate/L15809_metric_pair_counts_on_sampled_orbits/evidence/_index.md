---
name: theory/models_computation/tao_power_rate/L15809_metric_pair_counts_on_sampled_orbits/evidence
desc: |
  Count closed walks, compare a shifted block with its
  Gram bound and check the obstruction at frequency zero.
tags: []
sources: []
created: 2026-12-27T00:30:17Z
updated: 2026-12-27T00:51:58Z
---

# theory/models_computation/tao_power_rate/L15809_metric_pair_counts_on_sampled_orbits/evidence

[[theory/models_computation/tao_power_rate/L15809_metric_pair_counts_on_sampled_orbits/_index|..]]

[[theory/models_computation/tao_power_rate/L15809_metric_pair_counts_on_sampled_orbits/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15809_metric_pair_counts_on_sampled_orbits/evidence/main.py
```

The [program](main.py) uses the shared tools and the Python
standard library. It needs no input files. Both modes use
exact arithmetic and take seconds. Pass
`--quick` for the smaller tests.

Both modes check quarter turns and interval measures.
Full mode also checks 20 combinations of frequency
blocks and trace depths and 15 masked counts. Quick
mode uses fewer samples and smaller powers.

These are finite checks of steps and examples. The
[proof](../_proof.md) is the basis for the uniform estimates.
