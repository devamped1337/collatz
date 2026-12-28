---
name: theory/models_computation/tao_power_rate/L15433_two_bias_thresholds_at_a_fixed_target/evidence
desc: |
  Enumerate the cuts into the known cycle and other small targets.
  Check the signed recurrence at two rational biases and the exact
  class after every short initial word.
tags: []
sources: []
created: 2026-12-26T08:29:50Z
updated: 2026-12-26T08:29:50Z
---

# theory/models_computation/tao_power_rate/L15433_two_bias_thresholds_at_a_fixed_target/evidence

[[theory/models_computation/tao_power_rate/L15433_two_bias_thresholds_at_a_fixed_target/_index|..]]

[[theory/models_computation/tao_power_rate/L15433_two_bias_thresholds_at_a_fixed_target/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15433_two_bias_thresholds_at_a_fixed_target/evidence/main.py
```
or add `--quick`. The full run took about five seconds and the
quick run less than a second. All comparisons use integers.

For every inverse path compare the earliest minimum in forward
time with all legal divisions into a strict prefix and a weak
suffix. Sixteenth powers reduce comparisons of scaled heights
to integer shifts. The program checks that each small target
reaches the cycle of one, uses the last site before entry for
cycle targets, and counts cycle starts separately.

| Run | Targets | Max steps | Visits | First visits | Nonunit cuts at units | Starts off cycle with laps |
| --- | --- | --- | --- | --- | --- | --- |
| Quick | 1 to 9 | 9 | 439 | 360 | 45 | 63 |
| Full | 1 to 25 | 14 | 5521 | 5101 | 142 | 394 |

At biases $2/5,3/5$ compute the strict row difference by direct
enumeration. Separately enumerate all complete first blocks and
convolve with the shorter differences as in
[[theory/models_computation/tao_power_rate/L15433_two_bias_thresholds_at_a_fixed_target/_proof|equation (6)]]. Compare every count at each
positive duration through the same bound, clearing denominators
with $5^l$ at duration $l$.

For each initial length $l$ through this bound and each
$P=1,3,5,9,15$, run all starts from $1$ through $2^l P$ and
their translates by $2^l P$. Check that all word and class pairs
occur and that the images of each pair begin in $[1,3^rP]$
and differ by $3^rP$ with $r$ the count in the word. This
checks the class reduction used in the
[[theory/models_computation/tao_power_rate/L15433_two_bias_thresholds_at_a_fixed_target/initial_words|initial word comparison]].

These finite checks give no estimates for the log rates, the
delay threshold, or the behavior on an escaping orbit.
