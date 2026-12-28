---
name: theory/models_computation/tao_power_rate/L15870_component_masses_at_large_terminal_cutoffs/evidence
desc: |
  Check terminal descent at both cutoff conventions, the
  early crossing bound, the represented size, and the
  reflected live mass by exact integer counts.
tags: []
sources: []
created: 2026-12-27T02:36:37Z
updated: 2026-12-27T02:36:37Z
---

# theory/models_computation/tao_power_rate/L15870_component_masses_at_large_terminal_cutoffs/evidence

[[theory/models_computation/tao_power_rate/L15870_component_masses_at_large_terminal_cutoffs/_index|..]]

[[theory/models_computation/tao_power_rate/L15870_component_masses_at_large_terminal_cutoffs/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15870_component_masses_at_large_terminal_cutoffs/evidence/main.py
```
or add `--quick`. Both modes take a few seconds or less
using the repository tools and Python integers.

Test [[theory/models_computation/tao_power_rate/L15870_component_masses_at_large_terminal_cutoffs/_proof|the proof, Sections 1–4]]
on every positive start through 1024, every initial
allowance from zero through four, and every duration
from one through twelve. Quick mode uses bounds 128,
two, and six. Before crossing compare direct descent
with descent from the represented input. After crossing
test oddness and the lower size bound. Check the exact
first branch at strict and inclusive terminal cutoffs
$2,3,8,11,32,64$. Independently propagate fair counts
until killing and compare each height and total with
reflection.

| Cases | Full | Quick |
| --- | ---: | ---: |
| Ties at cutoffs | 478 | 114 |
| Prefixes with a crossing | 18310 | 770 |
| Surviving prefixes | 43130 | 1534 |

These are finite identities and inequalities. No
component density or asymptotic estimate is tested.
