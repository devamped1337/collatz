---
name: theory/models_computation/tao_power_rate/L15559_pairs_of_terminal_phase_laws/evidence
desc: |
  Check the Fejér weights, reflection, and polarization on
  four points. Compare a signed shell with a difference of
  band sums and verify a rational bound for the constant.
tags: []
sources: []
created: 2026-12-26T12:02:18Z
updated: 2026-12-26T12:03:45Z
---

# theory/models_computation/tao_power_rate/L15559_pairs_of_terminal_phase_laws/evidence

[[theory/models_computation/tao_power_rate/L15559_pairs_of_terminal_phase_laws/_index|..]]

[[theory/models_computation/tao_power_rate/L15559_pairs_of_terminal_phase_laws/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15559_pairs_of_terminal_phase_laws/evidence/main.py
```
or add `--quick`. Both modes take a few seconds or less.
The program uses integer arithmetic, exact fractions, the Python
standard library, and the shared checker.

## Scope

On the quarter circle grid take the two rows of masses
$(3,1,0,2)$ and $(0,2,1,1)$. Their reflected convolution
distinguishes the two signs. Compute its Fourier coefficients by
summing the rows directly, then compare the reflected product and
the polarization formula. For each $1\le N\le32$ compare the
mean of the first $N$ sharp sums with the triangular weights
and with the squared geometric sum at each of the four shifts,
retaining the factor $N$ throughout. The first comparisons use
$|k|\le32$. Quick mode replaces both bounds of 32 by 5.

Both modes compare the signed shell at heights 1 and 4 with
a subtraction of the two rescaled frequency sums. The finite tests
use $\theta=1/11,3/11,5/11$ with inner radius $2/11$ and outer
radius $7/11$ at the upper height. The direct shell sum uses
positive frequencies and polarization. These rational rotations
check only a finite identity in
[[theory/models_computation/tao_power_rate/L15559_pairs_of_terminal_phase_laws/_proof|Section 4 of the proof]].

Finally the program checks the Taylor and geometric sums, polynomial
division, integration of the polynomial, and rational inequality
for the comparison with $19/50$ in (4). The full run has 268
checks and quick mode has 52.

## Limits

Neither the quarter grid nor the rational rotations provide an
instance of the asymptotic theorem. No run tests the input band
limit, energy, decay, equidistribution, or any density conclusion.
The integral identities and the passage to limits need the proof.
