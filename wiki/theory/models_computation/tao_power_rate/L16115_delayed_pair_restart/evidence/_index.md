---
name: theory/models_computation/tao_power_rate/L16115_delayed_pair_restart/evidence
desc: |
  Test the ternary lifts in both row orders, the drift
  at ties, and strict ballot multiplicities.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16115_delayed_pair_restart/evidence

[[theory/models_computation/tao_power_rate/L16115_delayed_pair_restart/_index|..]]

[[theory/models_computation/tao_power_rate/L16115_delayed_pair_restart/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16115_delayed_pair_restart/evidence/main.py
```
or add `--quick`. Allow a few seconds. The program uses
Python integers and the shared evidence tools.

For [[theory/models_computation/tao_power_rate/L16115_delayed_pair_restart/_proof|Sections 1–3 of the proof]]
use $(d,I)=(0,1),(1,-7),(2,5),(0,-2)$. For all binary
prefixes of length nine (five in quick mode) iterate
the affine pair directly on 27 successive lifts.
The predicted ternary residue from the word offset
and the initial class must match in all three extra
positions. Check the two counts, reconstruction in
the terminal order, and coverage of every lift.

For each length through 13 (seven in quick mode) sum
the absolute gap over all neighboring low words and
compare with the total number of departures from
ties. Independently enumerate all sign walks of
each length. Compare strict avoidance counts by
endpoint with the ballot factor of Section 7.
These finite tests do not establish the entropy
decay, a limit law, or any statement about the
existence of escaping components.
