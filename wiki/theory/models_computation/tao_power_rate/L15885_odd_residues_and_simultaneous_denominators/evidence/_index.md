---
name: theory/models_computation/tao_power_rate/L15885_odd_residues_and_simultaneous_denominators/evidence
desc: |
  Test signed arrivals to each walk cell, the padded
  mixed orders, and arcs between record successors.
  Close paths to one after appending laps and check
  cancellation and the exact periods of the full cases.
tags: []
sources: []
created: 2026-12-27T02:36:37Z
updated: 2026-12-27T02:36:37Z
---

# theory/models_computation/tao_power_rate/L15885_odd_residues_and_simultaneous_denominators/evidence

[[theory/models_computation/tao_power_rate/L15885_odd_residues_and_simultaneous_denominators/_index|..]]

[[theory/models_computation/tao_power_rate/L15885_odd_residues_and_simultaneous_denominators/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15885_odd_residues_and_simultaneous_denominators/evidence/main.py
```
or add `--quick`. Both modes use exact integers and take a
few seconds or less.

For Section 2 of the [[theory/models_computation/tao_power_rate/L15885_odd_residues_and_simultaneous_denominators/_proof|proof of L15885]] enumerate all
walks of lengths one through 14, or eight in quick mode.
Compare the counts at endpoint and minimum with reflection
and test the two incoming counts separately off the boundary.
Swap a mixed pair followed by two zeros and compare minima.

For Sections 4 and 6 enumerate sign words with positive
total through length 11, or six in quick mode. Locate every
strict record successor by backward sums. Compare their
number with the total and check the excess on the arcs
between consecutive successors, including the closing arc.

For Section 5 follow each start from three through 256,
or through 32 in quick mode, to its first visit to one,
failing if it is missed within 500 steps. Append one through
four laps. Compare the affine carry with the endpoint
formula and the common divisor in (16). At full denominator
iterate the rational point to its first return and compare
the entire word with the integer path.

| Cases | Full | Quick |
| --- | ---: | ---: |
| Interior walk cells | 308 | 70 |
| Padded swaps | 2047 | 31 |
| Positive-total sign words | 1872 | 49 |
| Full denominators | 908 | 105 |
| Denominators with cancellation | 108 | 15 |

The sign words need not be integer cycles. The ordinary
cycle tests the algebra only, without the ballot or scaling
conditions. No extra positive integer cycle is known, so
these are not instances of (2) through (4). The checks
do not test the asymptotic law (1).
