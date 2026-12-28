---
name: theory/models_computation/tao_power_rate/L15553_first_visit_rows_on_a_moving_orbit/evidence
desc: |
  Compare the first site visited and subtraction of
  consecutive visitor rows along finite nonperiodic
  segments. Check nesting at each fixed relative date.
tags: []
sources: []
created: 2026-12-26T11:51:21Z
updated: 2026-12-26T11:51:21Z
---

# theory/models_computation/tao_power_rate/L15553_first_visit_rows_on_a_moving_orbit/evidence

[[theory/models_computation/tao_power_rate/L15553_first_visit_rows_on_a_moving_orbit/_index|..]]

[[theory/models_computation/tao_power_rate/L15553_first_visit_rows_on_a_moving_orbit/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15553_first_visit_rows_on_a_moving_orbit/evidence/main.py
```
or add `--quick`. Both runs take about a second or less.

Take $3\le m\le36$, $0\le i\le7$, and $0\le H\le11$.
Stop the segment before it enters the known cycle, checking
that every chosen start does enter within 100 steps. In quick
mode use $m\le12$, $i\le4$, and $H\le7$ with the same lower
bounds and stopping rule.

Enumerate all inverse paths of length $H$ at $y_i$. Replay
them forward and mark the first site of the segment reached,
multiplying the factors $3v/(3v+1)$ at odd departures.
Separately compute reciprocal weights and slope weights at
each site $y_j$ at time $H-i+j$. Multiply the latter by the
correction from $y_j$ to $y_i$, then subtract consecutive
pairs of sums. This is
[[theory/models_computation/tao_power_rate/L15553_first_visit_rows_on_a_moving_orbit/_proof|the subtraction in (10)]]
with the last site of the segment in place of the infinite
tail. Compare both coordinates on every label by exact
integer and rational arithmetic. At fixed $H-i$ check that
a start and its label persist at the next available site.

| Cases | Full | Quick |
| --- | ---: | ---: |
| Rows | 2664 | 312 |
| Starts counted with multiplicity over rows | 29708 | 1277 |
| Rows with $H<i$ | 687 | 66 |
| Rows with multiple labels | 1850 | 168 |
| Extensions at fixed $H-i$ | 2068 | 203 |

The finite identities use nonperiodic sites only. These
samples contain no escaping orbit and do not test any of
the limits.
