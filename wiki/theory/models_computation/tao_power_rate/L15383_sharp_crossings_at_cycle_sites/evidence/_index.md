---
name: theory/models_computation/tao_power_rate/L15383_sharp_crossings_at_cycle_sites/evidence
desc: |
  Test the ordinary transition at its jumps, compare four
  observations in forward and inverse order, and check the
  arc convention on a separate three-site lap.
created: 2026-12-26T10:17:02Z
updated: 2026-12-26T10:17:02Z
---

# theory/models_computation/tao_power_rate/L15383_sharp_crossings_at_cycle_sites/evidence

[[theory/models_computation/tao_power_rate/L15383_sharp_crossings_at_cycle_sites/_index|..]]

[[theory/models_computation/tao_power_rate/L15383_sharp_crossings_at_cycle_sites/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15383_sharp_crossings_at_cycle_sites/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15383_sharp_crossings_at_cycle_sites/evidence/main.py --quick
```

Allow ten CPU seconds. Both runs use exact integer and rational
arithmetic and the repository's `tools` package. The full run has
six checks. The quick run omits the fourth depth of the first test.

## The transition at one

Use all words of $n$ positive gaps with duration at most $8n$,
for $1\le n\le4$. The increasing lists of partial sums give
$\binom{8n}{n}$ words per depth, 38,112 in total. Recover the
least odd lift and its start. Check forward arrival and duration,
and that the next larger lift gives $Q_{n+1}<29/20$. The same
inequality holds for every least lift other than one in these
finite ranges.

At one use the threshold $(4/3)^n u$ for $1<u<4/3$. The direct
sum over words must equal
$$
 1+\sum_{\substack{4\le g\le6n+2\\g\ {\rm even}}}
 \frac{3}{2^g-1}\left[u<\frac{2^g}{2^g-1}\right].
$$
The checker tests every listed jump and the midpoint of every
intervening interval, including the two outer intervals. These
64 tests include the depth-one arithmetic even where the
threshold is below $29/20$. The
[[theory/models_computation/tao_power_rate/L15383_sharp_crossings_at_cycle_sites/_proof|proof of the transition]]
explains the strict inequality and the unbounded list of jumps
without the duration restriction.

## Forward and inverse weights

Separately take durations at most 16 for depths one through
eight. One enumeration uses the least odd lift of each word.
The other runs the odd return on every odd start below $2^{17}$.
At duration $h$ keep only $x<2^{h+1}$. This selects the same
representative, since raising the lift by $2\cdot3^n$ increases
the start by $2^{h+1}$, and the least lift gives a positive
start below $2^{h+1}$. Check the count at each depth.

Compare the resulting measures at every endpoint for these tests.

- Use sharp levels $29/20$ and $2$, including the left endpoint
  of a crossing and excluding the right.
- Smooth the first level by integrating the crossing on the
  clipped interval. In reverse order use the overlap of the
  reciprocal intervals instead.
- With $r=\lfloor\sqrt n\rfloor$ use the rectangular window at
  $a=r$ and the tent at $a=0$. Also use the rectangle with
  $a=0,r=1$ through depth three, retaining low product values.

Each test must have a positive contribution somewhere. Keeping
depth eight in both modes reaches the first positive tent value
from the fixed point.

## Phase convention

No extra positive cycle is known for the map in the claim.
To test the arc partition with unequal local factors, use the
odd returns of $3x+5$ on $19,31,49$. Check the lap product.
For each starting phase and seven successive lap translates,
test every left endpoint and an interior value of each interval
in product coordinates. Exactly the prescribed site must
contribute in each of the 126 comparisons.

These checks do not establish the first-visit limit, the least
period at a hypothetical extra site, or convergence of a moving
window.
