---
name: theory/models_computation/tao_power_rate/L15936_copying_dates_at_the_least_minimizer/evidence
desc: |
  Compare phase cuts to exact subword discrepancies, test
  the parity bijection and disjoint climb counts, and align
  two actual paths with both signs of the lag.
tags: []
sources: []
created: 2026-12-27T07:43:02Z
updated: 2026-12-27T07:43:02Z
---

# theory/models_computation/tao_power_rate/L15936_copying_dates_at_the_least_minimizer/evidence

[[theory/models_computation/tao_power_rate/L15936_copying_dates_at_the_least_minimizer/_index|..]]

[[theory/models_computation/tao_power_rate/L15936_copying_dates_at_the_least_minimizer/evidence/main.py|main.py]]: ...

***

From the repository root run with Python and the shared tools.
Allow a few seconds for either command.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15936_copying_dates_at_the_least_minimizer/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15936_copying_dates_at_the_least_minimizer/evidence/main.py --quick
~~~

The checks use integers and exact fractions for parts 3 and 4
of the [[theory/models_computation/tao_power_rate/L15936_copying_dates_at_the_least_minimizer/_proof|proof]].

* Through length ten (seven in quick mode), compare rotation
  factors at the phase cuts $\lceil j\alpha\rceil-j\alpha$
  with exhaustive binary words whose every subword has absolute
  discrepancy below one. Compute floors by comparing powers of
  two and three. For each length $n$ also run all positive starts
  through $2^n$. Check the parity bijection and the length bound
  for rotation words with distinct departure sites.
* Repeat twelve ones and seven zeros six times (three in quick
  mode). Partition the resulting word into the fewest rotation
  pieces by dynamic programming. Testing pieces through length
  19 suffices because any longer factor of this word contains
  three ones or two zeros consecutively, both forbidden.
  Check the disjoint charges to boundaries on climbs from height
  at most four to strictly above six.
* On the paths from 27 and 31 use 32 steps (16 in quick mode).
  Check the scaled difference identity at every aligned date
  for each nonzero lag of magnitude at most 16 (eight in quick
  mode) admitting a multiplier in $[1/2,1]$.

These checks do not produce an escape, establish the probabilistic
projection or test the asymptotic partition hypothesis.
