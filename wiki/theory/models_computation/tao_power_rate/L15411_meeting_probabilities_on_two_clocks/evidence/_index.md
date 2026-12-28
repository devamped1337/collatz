---
name: theory/models_computation/tao_power_rate/L15411_meeting_probabilities_on_two_clocks/evidence
desc: |
  Compare direct lag tests with two phase readings on neighbors.
  Recover two weights from an exact mixture of cycles whose
  periods have common divisors.
tags: []
sources: []
created: 2026-12-26T08:18:26Z
updated: 2026-12-26T08:18:26Z
---

# theory/models_computation/tao_power_rate/L15411_meeting_probabilities_on_two_clocks/evidence

[[theory/models_computation/tao_power_rate/L15411_meeting_probabilities_on_two_clocks/_index|..]]

[[theory/models_computation/tao_power_rate/L15411_meeting_probabilities_on_two_clocks/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15411_meeting_probabilities_on_two_clocks/evidence/main.py
```
or add `--quick`. Both runs use exact arithmetic and take
a few seconds or less.

For $1\le x\le2048$ compare the two travel-time residues of
$x,x+1$ at the reference site one with actual meetings at
shortcut date $400$ and ordinary date $800$. The second row
also takes each extra lag from zero through six. Both rows
have reached the cycle by these dates. Equal sites then have
a count difference that persists. Of the $2048$ pairs, $777$
agree in both site and count. Of the others $115$ meet at
equal dates on both clocks, $562$ on the shortcut clock
alone, $202$ on the ordinary clock alone and $392$ on neither.
The corresponding counts for the quick run through $128$ are
$43,7,49,12,17$. In particular $90,91$ meet on both clocks
without counted agreement.

For a check on larger periods, use the two $3x+7$ cycles
through $7$ and $5$. Assign them masses $1/3,2/3$. Take
the relative time and odd-count coordinates independently
uniform modulo $12$. Check that the induced site pairs
are uniform, count the joint events by iteration for both
lags from one through six and invert. The recovered squared
masses are $1/9,4/9$ at periods $(2,3),(4,6)$ with all
other entries zero in the tested square. This example uses
stipulated masses. The checks concern the exact phase and
inversion steps of the [[theory/models_computation/tao_power_rate/L15411_meeting_probabilities_on_two_clocks/_proof|proof]].
They do not establish a limiting distribution.
