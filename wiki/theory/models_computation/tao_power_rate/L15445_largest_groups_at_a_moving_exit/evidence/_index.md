---
name: theory/models_computation/tao_power_rate/L15445_largest_groups_at_a_moving_exit/evidence
desc: |
  Compare first visits plus full laps with direct counts.
  Check the phase shift, prefix likelihoods and the six-state
  inequality for the basin bound.
tags: []
sources: []
created: 2026-12-26T08:36:06Z
updated: 2026-12-26T08:36:06Z
---

# theory/models_computation/tao_power_rate/L15445_largest_groups_at_a_moving_exit/evidence

[[theory/models_computation/tao_power_rate/L15445_largest_groups_at_a_moving_exit/_index|..]]

[[theory/models_computation/tao_power_rate/L15445_largest_groups_at_a_moving_exit/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15445_largest_groups_at_a_moving_exit/evidence/main.py
```
or add `--quick`. Allow a few seconds for either run.

The full run takes $1\le y\le4096$ and dates
$0,9,30,60,97,120,251$. The quick run takes $y\le512$ and
the first four dates. Use odd branches $(3x+1)/2$ and
$(3x+5)/2$ separately. The latter is a control for the
finite identities only.

One count scans every site through each date and tests
distinctness. The other stops at the first repeat or last
date, records every first visit and adds positive whole laps.
Compare the two complete tables, including $1,2$. Where a
cycle is seen, compare the rational first-visit products on
each edge with the factor predicted by the phase shift.

For $x\ge3$ at date $60$ the full sample gives peaks
$(50,0)$ for first visits and repeats under the usual map.
The control gives $(16,230)$. Its group at $(x,k)=(38,33)$
has $13$ first visits and $201$ repeats. In the quick sample
the corresponding peaks are $(8,0)$ and $(2,37)$ and the
control group at $(49,35)$ splits as $1+25$.

Check the exact binomial likelihood in the
[[theory/models_computation/tao_power_rate/L15445_largest_groups_at_a_moving_exit/_proof|proof]]
for $1\le h\le8$, all prefix and total counts and lengths
$r=12,30,75$ (only $12$ in quick mode). For the cycle
inequality check all odd units modulo $2^5 3^5$. This fixes
the halving count through four and both capped valuations
in those cases. The slope and constant for longer runs are
checked as rationals.

The checks do not establish any limit or detect an
exceptional component.
