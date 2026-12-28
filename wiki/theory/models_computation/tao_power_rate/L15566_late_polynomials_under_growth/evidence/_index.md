---
name: theory/models_computation/tao_power_rate/L15566_late_polynomials_under_growth/evidence
desc: |
  Check grouping, nonzero leading coefficients and lifting
  into the events for terminal and prefix growth.
tags: []
sources: []
created: 2026-12-26T19:01:37Z
updated: 2026-12-26T19:03:16Z
---

# theory/models_computation/tao_power_rate/L15566_late_polynomials_under_growth/evidence

[[theory/models_computation/tao_power_rate/L15566_late_polynomials_under_growth/_index|..]]

[[theory/models_computation/tao_power_rate/L15566_late_polynomials_under_growth/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15566_late_polynomials_under_growth/evidence/main.py
```

The [program](main.py) uses the shared tools and the Python
standard library. It needs no input files. Both modes use
exact arithmetic and take a few seconds or less. Pass
`--quick` for the smaller tests.

The two modes test integral cuts, the noncancellation of
signed leading terms and counting on exact binary periods.
They also include dates beyond the period length. Full mode
runs the lifting tests through length fourteen. Quick mode
stops at nine and uses fewer cut and sign cases.

These are finite checks of steps and examples. The
[proof](../_proof.md) is the basis for the uniform estimates.
