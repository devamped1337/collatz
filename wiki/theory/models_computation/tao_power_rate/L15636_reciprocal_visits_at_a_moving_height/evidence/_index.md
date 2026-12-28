---
name: theory/models_computation/tao_power_rate/L15636_reciprocal_visits_at_a_moving_height/evidence
desc: |
  Compare integrated first-visit sums with their reflected
  walk expansion. Check the parent sum and cancellation
  of height shifts on shared finite paths.
tags: []
sources: []
created: 2026-12-26T23:00:50Z
updated: 2026-12-26T23:00:50Z
---

# theory/models_computation/tao_power_rate/L15636_reciprocal_visits_at_a_moving_height/evidence

[[theory/models_computation/tao_power_rate/L15636_reciprocal_visits_at_a_moving_height/_index|..]]

[[theory/models_computation/tao_power_rate/L15636_reciprocal_visits_at_a_moving_height/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15636_reciprocal_visits_at_a_moving_height/evidence/main.py
```
or add `--quick`. The full run takes about three seconds,
the quick run under a second. Both use the repository tools
and integer and rational arithmetic.

Take $1\le y\le16$, $0\le a\le5$, and integer cutoffs
$X=2^b$ for $0\le b\le8$ together with $3,13,27$.
In quick mode take $y\le8$, $a\le2$, $b\le5$ and the same
three extra cutoffs. Enumerate the first visits from all
starts through $3\max X/2$, continuing to the first repeat
and checking the known cycle.

Compute $\sum(1/x-1/X)$ directly for the zero initial
allowance and separately by
[[theory/models_computation/tao_power_rate/L15636_reciprocal_visits_at_a_moving_height/_proof|the integrated identity (5)]].
For the latter, tabulate the integrated counts by allowance.
At each date $t$ and live height $r$ use cutoff
$X3^{(t-r)/2}/2^t$ for the source and the two corresponding
shifted cutoffs. Count the kernel by first passage and check
it against the reflection difference. No later source can
contribute beyond $t=54$ or 36 respectively, checked by
$3\max X(\sqrt3/2)^t<1$ there.

At each cutoff also compare (10) truncated to even starts
through $X$ and their halves through $X/2$, including the odd
root term for odd targets greater than one. For each enumerated
start compare its path before the known cycle with that from
27. Once a shared site attains both previous maxima after
translation, check equality of the two maximum-minus-excess
values there and at every later shared site before the cycle.

| Cases | Full | Quick |
| --- | ---: | ---: |
| First passage entries | 784 | 361 |
| Integrated sums | 1152 | 216 |
| Positive integrated sums | 365 | 99 |
| Odd target and cutoff pairs | 84 | 27 |
| Shared height comparisons | 6807 | 267 |

The checks do not take a limit or supply an escaping path.
