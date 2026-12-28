---
name: theory/models_computation/tao_power_rate/L16087_jumps_on_mixed_grids/evidence
desc: |
  Count all balanced pairs on small mixed grids and
  recover the signed adjacent numerator. Compare the
  clock on signed fractions with inverse word counts.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16087_jumps_on_mixed_grids/evidence

[[theory/models_computation/tao_power_rate/L16087_jumps_on_mixed_grids/_index|..]]

[[theory/models_computation/tao_power_rate/L16087_jumps_on_mixed_grids/evidence/main.py|main.py]]: ...

***

For [[theory/models_computation/tao_power_rate/L16087_jumps_on_mixed_grids/_index|the mixed grids]] run
from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16087_jumps_on_mixed_grids/evidence/main.py
```
or add `--quick`. Both modes use integer arithmetic and
the shared evidence tools with no data files. Allow a few
seconds.

For [[theory/models_computation/tao_power_rate/L16087_jumps_on_mixed_grids/_proof|the signed numerator in the proof]],
take every balanced start and every center. Compute
the distance in units of $1/(QP)$ modulo one. Discard
the prescribed short distances including poles and use
the positive midpoint in the centered interval. At each
retained $r$ compare the multiplicity to the number
of continuations of $r/P$ giving exactly $k$ odd
departures. Compare twice the multiplicity at depth $i$
minus that at depth $i+1$ to the signed numerator from
(3), after clearing $i+1$. This checks (5) by coefficients,
without computing sines.

Use every even $n$ from four through eight, $0\le h\le3$
and $1\le i<n$, comparing successive tested depths.
Quick mode stops at $n=6$, $h=2$. There are 86400 cells
including discarded distances, or 4784 in quick mode.

For the clock in (8), take $1\le d\le3$ and every
starting numerator $|r|\le2\cdot3^d$, keeping the
displayed denominator. Collect the start, count
$0\le e\le d$, date $0\le t\le8$ and numerator at each
odd observation. Independently enumerate words and
odd endpoints $y$ giving $r=2^t y-3^{d-e} C_w$ in range.
Compare all multiplicities. Check the two binomial
coefficients for the time laws by counting words with
first bit unrestricted and forced odd. Quick mode
stops at $d=2$, $t=6$. There are 510 odd observations,
or 117 in quick mode.

These checks do not establish the Fourier estimate,
the approximation in summed absolute mass, or the limits
and bounds in (1) and (2) of the card.
