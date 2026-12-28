---
name: theory/models_computation/tao_power_rate/L15635_deep_vertices_in_the_decreasing_forest/evidence
desc: |
  Construct a finite forest, compare the depth with the first
  crossing and odd budget, and count root degrees directly.
tags: []
sources: []
created: 2026-12-26T23:00:50Z
updated: 2026-12-26T23:00:50Z
---

# theory/models_computation/tao_power_rate/L15635_deep_vertices_in_the_decreasing_forest/evidence

[[theory/models_computation/tao_power_rate/L15635_deep_vertices_in_the_decreasing_forest/_index|..]]

[[theory/models_computation/tao_power_rate/L15635_deep_vertices_in_the_decreasing_forest/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15635_deep_vertices_in_the_decreasing_forest/evidence/main.py
```
or add `--quick`. Both modes take under a second with the
repository tools and integer arithmetic.

Form the forest through $X=8192$, or 512 in quick mode,
by computing parents, depths and root degrees in increasing
order. Independently follow the shortcut through the first
visit to one and at least 40 steps, or 20 in quick mode.
For each start compare the odd terminal and its date or
the odd budget for a power terminal. Check survival and
[[theory/models_computation/tao_power_rate/L15635_deep_vertices_in_the_decreasing_forest/_proof|the early power condition (3)]]
for every even date $m$ from two through that step bound,
using depth threshold $m/2$. Compare the total survival
with reflection when $2^m\le X$ so all parity blocks are
complete. Check the degree formula at every root $v$ with
children and $4v\le3X$. The integer comparisons also check
the two margins for the remaining duration and the entropy
bound in the proof.

| Cases | Full | Quick |
| --- | ---: | ---: |
| Starts | 8192 | 512 |
| Pairs of start and date meeting the depth threshold | 20427 | 806 |
| Surviving pairs below that depth | 13349 | 664 |
| Odd root degrees checked | 1024 | 64 |
| Power root degrees checked | 10 | 6 |

The checks concern implications for individual starts and
the complete-block cases. They give no estimate of a limiting
component mass or a bound on escape.
