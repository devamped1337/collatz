---
name: theory/models_computation/tao_power_rate/L15336_sharp_band_coverage_in_eighteen_returns/evidence
desc: |
  Enumerate inverse paths and verify exact cutoff intervals,
  all periodic exceptional classes, the linear loss coefficient,
  sharp margins and the equality example.
tags: []
sources: []
created: 2026-12-26T05:32:13Z
updated: 2026-12-26T09:29:59Z
---

# theory/models_computation/tao_power_rate/L15336_sharp_band_coverage_in_eighteen_returns/evidence

[[theory/models_computation/tao_power_rate/L15336_sharp_band_coverage_in_eighteen_returns/_index|..]]

[[theory/models_computation/tao_power_rate/L15336_sharp_band_coverage_in_eighteen_returns/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15336_sharp_band_coverage_in_eighteen_returns/evidence/main.py
```

The [program](main.py) uses the standard library and `tools`
with integer and rational arithmetic. It needs no data files.
Both modes perform all checks and take a few CPU seconds.

At each depth the check generates inverse paths with a bound
on the sum of the gaps and replays them in the forward direction.
It verifies the order of the affine interval endpoints for all
nonnegative parameters. It checks the reduction to $X<40y$,
the linear coefficient at twelve returns, the twelve base rows
with all their restrictions, the six periodic counts, the sharp
margin witnesses and the equality progression. It also tests
the individual examples and runs the 528 starts at $X=3171$ to
one, requiring maximum first arrival time 78.

The [proof](../_proof.md) gives the reason for the duration bounds,
the reduction for smaller targets and the passage from these
finite computations to all positive integer cutoffs.
