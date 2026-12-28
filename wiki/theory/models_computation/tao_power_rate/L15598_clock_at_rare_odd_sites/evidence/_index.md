---
name: theory/models_computation/tao_power_rate/L15598_clock_at_rare_odd_sites/evidence
desc: |
  Enumerate forward and reversed paths, first crossings of a
  fixed height, and exact finite clock masses for both gap laws.
tags: []
sources: []
created: 2026-12-27T07:43:02Z
updated: 2026-12-27T07:43:02Z
---

# theory/models_computation/tao_power_rate/L15598_clock_at_rare_odd_sites/evidence

[[theory/models_computation/tao_power_rate/L15598_clock_at_rare_odd_sites/_index|..]]

[[theory/models_computation/tao_power_rate/L15598_clock_at_rare_odd_sites/evidence/main.py|main.py]]: ...

***

Run from the repository root with Python and the shared tools.
The full check takes about one second.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15598_clock_at_rare_odd_sites/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15598_clock_at_rare_odd_sites/evidence/main.py --quick
~~~

Use all depths $1\le q\le6$ and clocks $q\le h\le12$.
Quick mode uses limits four and eight. The checks concern
finite word identities in the
[[theory/models_computation/tao_power_rate/L15598_clock_at_rare_odd_sites/_proof|proof]].
They do not compute the stationary density or certify
the asymptotic estimates.

## Reversal

For each positive odd $y\le17$ reverse every ordered gap
list of the given depth and clock. Compute $3^q V_q$
from reversed partial sums. Require distinct values within
each list of compositions, then form $n=2^h y-3^q V_q$.
Discard nonpositive numerators and require no survivors
when $2^h y\le3^q-2^q$. Check the resulting map of $n$
to $(h,y)$ by the forward return on every odd positive
$n<17\cdot 2^{h_{\max}}$ at each depth. This covers the
finite window because the subtracted deposit is positive.

## Stopping

Use $(y,M)=(3,2),(9,4),(17,8),(81,32)$. Follow the
inverse affine recursion, recording the first $t$ at
or below $M$. At that time check $(2M-1)/3<X_t\le M$
and the product in (6) after exponentiating the clock
identity. Compare the direct number of crossing words at
each total with the count formed by adding all first
crossings and unrestricted remaining compositions. These
are tilted comparisons because all words with the same
depth and total have equal tilted probability. Continue
the affine recursion on the independent words even if it
leaves the positive line. The small levels test only
identities that hold there.

For both success probabilities $1/2,3/4$, compare the
cumulative probabilities through each $h$ to the exact
binomial probability of at least $q$ successes in $h$
trials.

| Check | Quick | Full |
| --- | ---: | ---: |
| Positive reversed inputs | 1,407 | 21,430 |
| Excluded words | 51 | 1,151 |
| Empty rows | 7 | 23 |
| Crossing words | 129 | 2,400 |
| Crossings on the last gap | 15 | 47 |
| Subsequent sites above the level | 141 | 5,145 |
| Cumulative probabilities | 52 | 114 |
