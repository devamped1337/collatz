---
name: theory/models_computation/tao_power_rate/L15926_long_blocks_and_odd_cycle_spread/evidence
desc: |
  Bound the four Fourier sums by positive integer recursions.
  Check the entropy and integral estimates with rational
  enclosures for logarithms and radicals.
tags: []
sources: []
created: 2026-12-27T09:20:15Z
updated: 2026-12-27T09:20:15Z
---

# theory/models_computation/tao_power_rate/L15926_long_blocks_and_odd_cycle_spread/evidence

[[theory/models_computation/tao_power_rate/L15926_long_blocks_and_odd_cycle_spread/_index|..]]

[[theory/models_computation/tao_power_rate/L15926_long_blocks_and_odd_cycle_spread/evidence/main.py|main.py]]: ...

***

Run with Python and the shared tools from the repository
root. The full check takes about five seconds.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15926_long_blocks_and_odd_cycle_spread/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15926_long_blocks_and_odd_cycle_spread/evidence/main.py --quick
~~~

In both modes check the six class costs, role weights
and normalizers, the final slopes at both endpoints
of a rational enclosure of $\log_2 3$, and the integral
bounds in [[theory/models_computation/tao_power_rate/L15926_long_blocks_and_odd_cycle_spread/_proof|the proof]].
Use exact rational derivatives, bisection for radicals
and twenty terms of the logarithm series. On $[1,2]$
the tail plus twenty downward roundings to multiples
of $10^{-24}$ costs less than $10^{-19}$.

Generate every difference of two oriented displacements,
including zero draws, for each fixed symbol up to binary
reflection. Convolve and sum the branches using (6),
rounding upward after each step. These are upper bounds
on the maxima times $10^{24}$.

| Repeats | Tail | Choices | Upper bound |
| ---: | --- | ---: | ---: |
| 3 | BA | 27 | 196440614095775137053446180 |
| 3 | BAABABA | 27 | 1443371197355985449189989452 |
| 4 | BA | 81 | 856636359828496703631629632 |
| 4 | BAABABA | 81 | 6285651669748190061919665072 |

Quick mode omits the two rows with four repeats.
Only the full calculation checks all required sums.
Neither mode verifies the asymptotic or imported theorems.
