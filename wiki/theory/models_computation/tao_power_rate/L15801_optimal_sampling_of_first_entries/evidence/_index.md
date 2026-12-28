---
name: theory/models_computation/tao_power_rate/L15801_optimal_sampling_of_first_entries/evidence
desc: |
  Compare exact finite optima with the rounding formula.
  Test periods, even progressions and lists of odd counts.
tags: []
sources: []
created: 2026-12-27T00:28:47Z
updated: 2026-12-27T00:35:41Z
---

# theory/models_computation/tao_power_rate/L15801_optimal_sampling_of_first_entries/evidence

[[theory/models_computation/tao_power_rate/L15801_optimal_sampling_of_first_entries/_index|..]]

[[theory/models_computation/tao_power_rate/L15801_optimal_sampling_of_first_entries/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15801_optimal_sampling_of_first_entries/evidence/main.py
```

The [program](main.py) uses the shared tools and the Python
standard library. It needs no input files. Both modes use
exact arithmetic and take seconds. Pass
`--quick` for the smaller tests.

Full mode takes all laws on two to four symbols with
denominator through eleven and each sample size through
eleven. Quick mode stops at six. Both modes compare with
exhaustive assignments, test the least period and examine
two even-modulus classes. They check the phase calculation
for the best list of up to ten counts in full mode or five
in quick mode.

These are finite checks of steps and examples. The
[proof](../_proof.md) is the basis for the uniform estimates.
