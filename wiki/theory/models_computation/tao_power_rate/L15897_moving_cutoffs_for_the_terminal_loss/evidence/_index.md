---
name: theory/models_computation/tao_power_rate/L15897_moving_cutoffs_for_the_terminal_loss/evidence
desc: |
  Compare the full marked expansion with forward
  crossings at bounded dates and terminal sites.
  Retain the exact threshold and total odd count.
tags: []
sources: []
created: 2026-12-27T03:51:07Z
updated: 2026-12-27T03:51:07Z
---

# theory/models_computation/tao_power_rate/L15897_moving_cutoffs_for_the_terminal_loss/evidence

[[theory/models_computation/tao_power_rate/L15897_moving_cutoffs_for_the_terminal_loss/_index|..]]

[[theory/models_computation/tao_power_rate/L15897_moving_cutoffs_for_the_terminal_loss/evidence/main.py|main.py]]: ...

***

From the repository root run
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15897_moving_cutoffs_for_the_terminal_loss/evidence/main.py
```
or add `--quick`. The driver uses the repository tools,
integers, and rational numbers. Both modes take about
a second or less.

Test dates zero through eight and odd terminal sites
through 17. Quick mode ends at date four and site seven.
Take phase multipliers $1,4/3,3/2,7/4$. To enumerate
all starts reaching a terminal site at most $Y$ at
date $r$, it suffices to run through $2^rY$, since
each step at least halves the site.

Keep a table of reciprocal mass by terminal site,
odd count, and exact crossed boundary. Compare the
forward table with the full expansion of
[[theory/models_computation/tao_power_rate/L15897_moving_cutoffs_for_the_terminal_loss/_proof|the proof, Section 2]],
including the initial row and the signed contributions
at each earlier date. Agreement checks all cutoffs on
the two marks at once. At site one test the left and
right endpoints on the all-even arrival separately.
These tests concern finite identities. They do not
estimate the contribution from unbounded terminal
sites or the error in the normal approximation.
