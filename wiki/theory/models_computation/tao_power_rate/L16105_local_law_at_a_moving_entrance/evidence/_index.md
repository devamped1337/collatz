---
name: theory/models_computation/tao_power_rate/L16105_local_law_at_a_moving_entrance/evidence
desc: |
  Compare forward and reversed extremum dates, test the
  inverse examples, and enclose the entropy by fractions.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16105_local_law_at_a_moving_entrance/evidence

[[theory/models_computation/tao_power_rate/L16105_local_law_at_a_moving_entrance/_index|..]]

[[theory/models_computation/tao_power_rate/L16105_local_law_at_a_moving_entrance/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16105_local_law_at_a_moving_entrance/evidence/main.py
```
or add `--quick`. Allow a few seconds using Python integers,
fractions, and the shared evidence tools.

For [[theory/models_computation/tao_power_rate/L16105_local_law_at_a_moving_entrance/_index|L16105]]
enclose the entropy from above by monotonicity on $(1/2,1)$
and a rational lower bound for $1/\theta$. Start at each
integer from $R+1$ through $64R$ for $R=512$, with deadline
32. At each entrance compare the first maximizing date at
tilt $1/16$ with the reversed minimum and check the prefix
height, last step, and suffix offset. There are 24,876 entries,
9,455 with nonempty suffix to the penultimate site. Quick mode
uses $R=256$ and deadline 16, giving 6,909 and 2,059.

For depths 8 through 16 use $R=128\cdot2^L$ at depth $L$.
Check one legal root residue by complete enumeration and
follow every alternative from its lifts in $(3R/4,R]$
to verify the first date, landing site, and disjointness
condition. This gives 12,509 paths, or 2,399 through depth
10 in quick mode. The tests do not establish any asymptotic
input, uniform limit, or exponent.
