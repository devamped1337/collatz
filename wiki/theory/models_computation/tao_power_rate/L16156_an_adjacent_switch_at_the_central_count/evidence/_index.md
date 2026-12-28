---
name: theory/models_computation/tao_power_rate/L16156_an_adjacent_switch_at_the_central_count/evidence
desc: |
  Check the two opposite-sign probabilities by complete
  angular sums. Count adjacent switches on integer octaves
  from the three consecutive lengths.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16156_an_adjacent_switch_at_the_central_count/evidence

[[theory/models_computation/tao_power_rate/L16156_an_adjacent_switch_at_the_central_count/_index|..]]

[[theory/models_computation/tao_power_rate/L16156_an_adjacent_switch_at_the_central_count/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16156_an_adjacent_switch_at_the_central_count/evidence/main.py
```

Both modes use Python integers and the shared evidence
tools. Allow a few seconds.

For the split and double terms of
[[theory/models_computation/tao_power_rate/L16156_an_adjacent_switch_at_the_central_count/_index|L16156]] enumerate a circle of $q$ cells,
an arc of $a$ cells, and a displacement of $-a$ cells.
Give equal weight to a zero row, optionally each phase
of the word $10010$, and each of a list of rotation offsets.
Use the empty list, the singleton one, and the three
offsets $0,2,\lfloor q/8\rfloor$ in cells. Compare the
direct counts of opposite signs with both first-moment
and absolute-difference formulas after clearing denominators.
A single positive offset together with a zero row gives
a nonzero split contribution and zero double contribution.
These are artificial angle tests.

Both modes use $(q,a)=(53,22)$. Full mode also checks
$(82,34)$ and $(207,86)$. On actual integer octaves, compute
$N$ as the largest integer with $4^N\le X^2 3^N$.
For all starts in the octave, take shifts one, seven, and
16 and all nine dates within four of the central index.
Test that the product is exactly minus the indicator of
the two opposite bit words. Count with multiplicity over
dates and shifts.

| Mode | $X$ | $\lfloor N/2\rfloor$ | Switches |
| --- | ---: | ---: | ---: |
| `--quick` | 256 | 19 | 30 |
| Full | 1024 | 24 | 64 |

These checks do not test a Gaussian limit, an arrival
estimate, or the limiting rate of the events.
