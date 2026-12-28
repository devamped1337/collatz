---
name: theory/models_computation/tao_power_rate/L15637_recovering_initial_parity_from_late_sites/evidence
desc: |
  Check posterior averages under both observation
  maps, the final clocks and a finite fair prefix
  with a continuation depending on the count.
tags: []
sources: []
created: 2026-12-26T23:02:15Z
updated: 2026-12-26T23:02:15Z
---

# theory/models_computation/tao_power_rate/L15637_recovering_initial_parity_from_late_sites/evidence

[[theory/models_computation/tao_power_rate/L15637_recovering_initial_parity_from_late_sites/_index|..]]

[[theory/models_computation/tao_power_rate/L15637_recovering_initial_parity_from_late_sites/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15637_recovering_initial_parity_from_late_sites/evidence/main.py
```
or add `--quick`. Both modes take seconds or less with
the repository tools.

Take all positive starts through 1024 and dates 0 to
160 (128 and 100 in quick mode). With rational arithmetic
compare two successive projections of the initial parity
to the projection directly onto the later observation,
for both sites and pairs. Check removal of the count at
every positive date. Verify entry at one and compare
each final pair to the value given by the phase and the
excess at first visit. These are finite tests of the
partitions in [[theory/models_computation/tao_power_rate/L15637_recovering_initial_parity_from_late_sites/_proof|the proof]].

For every fair prefix length $1\le r\le12$ (8 in quick
mode), append three shortcut steps from each positive
integer through two plus the number of odd bits. Give
each resulting history unit mass. This weights each
prefix by a function of its height, which preserves
exchangeability conditional on that height. Group by
the total excess and final site. Check that the mean
first sign equals the mean prefix height divided by
$r$ in each class and that the height differs from
the negative excess by at most three in mean.

| Cases | Full | Quick |
| --- | ---: | ---: |
| Dates on which retaining the count refines the sites | 160 | 100 |
| Restart labels | 377 | 152 |
| Labels mixing prefix heights | 109 | 35 |
| Checks | 2261 | 735 |

The restart is finite and artificial. These tests do
not estimate the trit coupling, the limit on escape
or the mutual information asymptotic.
