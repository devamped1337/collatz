---
name: theory/models_computation/tao_power_rate/L15334_deciding_splits_through_five_maps/evidence
desc: |
  Build the projection tables for three monitored pairs using
  integer arithmetic. Check 38 pairs of specified parameters,
  203 candidates for the third, and all surviving matchings.
  For partitions also treat a triangle and a separate pair.
tags: []
sources: []
created: 2026-12-26T06:14:10Z
updated: 2026-12-26T06:14:10Z
---

# theory/models_computation/tao_power_rate/L15334_deciding_splits_through_five_maps/evidence

[[theory/models_computation/tao_power_rate/L15334_deciding_splits_through_five_maps/_index|..]]

[[theory/models_computation/tao_power_rate/L15334_deciding_splits_through_five_maps/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15334_deciding_splits_through_five_maps/evidence/main.py
```

Allow a few seconds. With `--quick` the calculation is identical.
It uses Python integers, sets, and the repository evidence harness.
It reads no tables.

The [program](main.py) evaluates the two branches at lower
arguments zero and one. It constructs the three projection
levels, checks closure where needed, and shows how 38 pairs
of parameters can force a gap above two in at most six steps.
It combines them with the 203 possible third parameters,
deletes triples with no matching still allowed, and checks
the three facts in the
[[theory/models_computation/tao_power_rate/L15334_deciding_splits_through_five_maps/_proof|decision proof]].

The reduction to those tables and the final use of actual
shared bits are mathematical arguments. The program does
not run the full decision or enumerate relations at the
uniform horizon.

For the [general partition argument](../five_partitions.md)
the [additional check](util/triangles.py) keeps the actual
choices inside a triangle and allows either matching to the
separate pair. It verifies the projection bounds and 92 possible
triangle shapes. With the 15 possible external edges, the last
calculation starts at 414 candidates and retains 86, 58, 55,
then 55 again. The check tests the delay before a terminal
and the two exceptional shapes in the common even case.
