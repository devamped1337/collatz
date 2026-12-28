---
name: theory/models_computation/tao_power_rate/L15555_pointwise_transfer_and_cycle_entry/evidence
desc: |
  Check the shift and the threshold at eleven, the level
  crossings, and the two opposite sources in the construction
  of a positive solution.
tags: []
sources: []
created: 2026-12-26T11:43:38Z
updated: 2026-12-26T11:51:21Z
---

# theory/models_computation/tao_power_rate/L15555_pointwise_transfer_and_cycle_entry/evidence

[[theory/models_computation/tao_power_rate/L15555_pointwise_transfer_and_cycle_entry/_index|..]]

[[theory/models_computation/tao_power_rate/L15555_pointwise_transfer_and_cycle_entry/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15555_pointwise_transfer_and_cycle_entry/evidence/main.py
```
or add `--quick`. Both modes take a few seconds or less.
The program uses exact integers, rational numbers, and
the repository evidence harness.

The full limit is $384$ and the quick limit is $36$.
At each site through the limit the program checks the
shift in (2) of the [[theory/models_computation/tao_power_rate/L15555_pointwise_transfer_and_cycle_entry/_proof|proof]]
and the sign of the contraction test at $s=3/2$ by
isolating the radical before squaring. It compares
the crossing sites found by forward steps from below
each level with the inverse congruence and inequalities.
Both runs check descent to one from every start through ten.

For $q=1/3$, so $3^{s-1}=2$, each unit $x$ through the
limit supplies the two functions in (3). The forward
function sums all laps of the cycle of one geometrically.
The other function uses a power of two test, with no
truncation of the doubling chain. The program tests both
equations in (4) at the sites through $24$, on the full
forward path, and on the first eight doublings of $x$.
The sample has $256$ unit sources, or $24$ in quick mode.

The sample contains no escape or extra cycle. It does
not test summability over all sources, propagation from
growing gaps, or a uniform entry time.
