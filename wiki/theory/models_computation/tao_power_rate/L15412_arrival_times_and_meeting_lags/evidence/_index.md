---
name: theory/models_computation/tao_power_rate/L15412_arrival_times_and_meeting_lags/evidence
desc: |
  Compute first simultaneous meetings from the two actual
  trajectories. Check both kinds of increments and their
  stopped second moments on complete sets of binary residues.
tags: []
sources: []
created: 2026-12-26T08:18:26Z
updated: 2026-12-26T08:18:26Z
---

# theory/models_computation/tao_power_rate/L15412_arrival_times_and_meeting_lags/evidence

[[theory/models_computation/tao_power_rate/L15412_arrival_times_and_meeting_lags/_index|..]]

[[theory/models_computation/tao_power_rate/L15412_arrival_times_and_meeting_lags/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15412_arrival_times_and_meeting_lags/evidence/main.py
```
or add `--quick`. Each mode uses integer arithmetic and takes
a few seconds or less.

For each $1\le x\le2048$ use the shift sets $\{0,1\}$,
$\{0,1,2\}$ and $\{0,2,7\}$. In $777,279,92$ cases respectively
there is counted agreement by shortcut date $200$. For these,
compute the two first simultaneous meetings by iteration without
count tests. Their dates equal $\tau$ and $\tau+J_\tau(x)-1$.
The quick run through $128$ gives $43,12,4$. Families still
apart at the cutoff are omitted from this check.

For each of the shifts $1,2,7$, run the pair from all binary
residues at depth $12$ or depth $10$ in the quick run. Stop at
counted agreement or the depth, whichever comes first. For
each prefix before stopping verify that the joint increments
of the count gap and centered count sum are the two opposite
unit vectors on one axis, each on exactly half the completions.
Over the complete sample the second moment of the stopped gap
equals the expected number of moves. The second moment of the
stopped sum equals the expected number of holds. The mixed
moment is zero.

These checks cover finite identities in the
[[theory/models_computation/tao_power_rate/L15412_arrival_times_and_meeting_lags/_proof|proof]]. They give no evidence of absence of
escape and do not test the asymptotic transfer or process limits.
