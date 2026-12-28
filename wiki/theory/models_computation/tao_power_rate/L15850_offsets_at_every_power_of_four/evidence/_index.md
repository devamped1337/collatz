---
name: theory/models_computation/tao_power_rate/L15850_offsets_at_every_power_of_four/evidence
desc: |
  Compare first visits with the final count and test the phase
  and cutoff identities on periodic words.
tags: []
sources: []
created: 2026-12-27T02:24:20Z
updated: 2026-12-27T02:24:20Z
---

# theory/models_computation/tao_power_rate/L15850_offsets_at_every_power_of_four/evidence

[[theory/models_computation/tao_power_rate/L15850_offsets_at_every_power_of_four/_index|..]]

[[theory/models_computation/tao_power_rate/L15850_offsets_at_every_power_of_four/evidence/main.py|main.py]]: ...

***

Run from the repository root with
~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15850_offsets_at_every_power_of_four/evidence/main.py
~~~
or add `--quick`. Both modes take a few seconds or less using
integers, exact fractions, the standard library, and the
repository evidence helpers.

For each start through 512, or 64 in quick mode, locate
the first visits to one and two within 256 steps. For
each $1\le j\le128$ including that visit by $2j$, compare
the residue formula for $k$ in the
[[theory/models_computation/tao_power_rate/L15850_offsets_at_every_power_of_four/_proof|proof]]
with the actual odd count. There are 114050 such triples,
or 15350 in quick mode. Also test the lift at $j=3,27,89$,
$b=0,1,3$, and $n=5$, including offsets before arrival.
For bit lengths one through 32, or eight in quick mode,
check the disagreement in the
[[theory/models_computation/tao_power_rate/L15850_offsets_at_every_power_of_four/_index|small visit set example]].

Test (6) with $\theta$ replaced by $317/200$, $u=29/3$,
$v=u-1$, on four binary words of lengths two, five, seven,
and twenty. Use $j=1,\ldots,32$ or through eight, with
$t=0,2j-1,2j,2j+1,2j+5$ and $r=0,\lfloor t/2\rfloor,t$.
Direct summation of the periodic letters, backwards for
negative durations, tests the extension of the affine
formulas beyond the cutoff. These are algebra tests only.
No positive cycle other than the one through one is used.
The program establishes no asymptotic or uniform estimate.
