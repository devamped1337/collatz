---
name: theory/models_computation/tao_power_rate/L15634_the_distribution_of_the_decreasing_terminal/evidence
desc: |
  Compare exact records and products against direct descent.
  Count live first stops by forward paths and by reversed
  suffixes, retaining ties at the size cutoff.
tags: []
sources: []
created: 2026-12-26T23:00:50Z
updated: 2026-12-26T23:00:50Z
---

# theory/models_computation/tao_power_rate/L15634_the_distribution_of_the_decreasing_terminal/evidence

[[theory/models_computation/tao_power_rate/L15634_the_distribution_of_the_decreasing_terminal/_index|..]]

[[theory/models_computation/tao_power_rate/L15634_the_distribution_of_the_decreasing_terminal/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15634_the_distribution_of_the_decreasing_terminal/evidence/main.py
```
or add `--quick`. Each run takes under a second with the
repository tools and Python integer and rational arithmetic.

For each start through 1024, or 128 in quick mode, follow the
shortcut to one. At every date compare direct descent at the
running maximum allowance against descent from the current
site. Test the product identity and the odd site before each
strict increase of the maximum. At one check the terminal
power and product phase at the minimum surviving allowance
and one higher. These are the finite identities in
[[theory/models_computation/tao_power_rate/L15634_the_distribution_of_the_decreasing_terminal/_proof|the proof, (1) and (7)–(10)]].

For the stop in (4)–(5) use starting size divided by threshold
$4/3,2,17/8,8/3,4,64/9,12$. Count live first stops up to
date 16, or 10 in quick mode, on each date and height by
forward branching. Independently fix the final date and
height, recover the size from the odd count, then count
reversed suffixes satisfying the strict earlier-size tests.
Check the reflection upper bound for each possible pair.

| Cases | Full | Quick |
| --- | ---: | ---: |
| Starts | 1024 | 128 |
| Strict records before first reaching one | 7144 | 601 |
| Nonempty stop rows | 24 | 20 |
| Stopped words across the seven ratios | 158 | 76 |
| Rows exactly at threshold | 4 | 4 |

These checks concern finite paths. They test neither an escaping
component nor any asymptotic estimate.
