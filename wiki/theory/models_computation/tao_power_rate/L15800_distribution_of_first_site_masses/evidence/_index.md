---
name: theory/models_computation/tao_power_rate/L15800_distribution_of_first_site_masses/evidence
desc: |
  Check the tilted record, reverse congruences and one-odd
  witnesses at all six unit residues modulo nine.
tags: []
sources: []
created: 2026-12-27T00:28:47Z
updated: 2026-12-27T00:35:41Z
---

# theory/models_computation/tao_power_rate/L15800_distribution_of_first_site_masses/evidence

[[theory/models_computation/tao_power_rate/L15800_distribution_of_first_site_masses/_index|..]]

[[theory/models_computation/tao_power_rate/L15800_distribution_of_first_site_masses/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15800_distribution_of_first_site_masses/evidence/main.py
```

The [program](main.py) uses the shared tools and the Python
standard library. It needs no input files. Both modes use
exact arithmetic and take seconds. Pass
`--quick` for the smaller tests.

The full run checks 4,000 ordinary starts at seven levels and
the inverse words up to length twelve. Quick mode uses 500
starts and lengths through nine. Both modes compare exact
integer scores, recover two lifts of each retained word and
check all six unit residues modulo nine.

These are finite checks of steps and examples. The
[proof](../_proof.md) is the basis for the uniform estimates.
