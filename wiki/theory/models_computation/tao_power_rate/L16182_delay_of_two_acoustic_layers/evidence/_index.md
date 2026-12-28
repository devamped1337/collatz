---
name: theory/models_computation/tao_power_rate/L16182_delay_of_two_acoustic_layers/evidence
desc: |
  Check the layer equations, mechanical denominators, first drops
  below the floor and rounded terms in the disjoint path bound.
tags: []
sources: []
created: 2026-12-27T10:47:19Z
updated: 2026-12-27T10:55:41Z
---

# theory/models_computation/tao_power_rate/L16182_delay_of_two_acoustic_layers/evidence

[[theory/models_computation/tao_power_rate/L16182_delay_of_two_acoustic_layers/_index|..]]

[[theory/models_computation/tao_power_rate/L16182_delay_of_two_acoustic_layers/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16182_delay_of_two_acoustic_layers/evidence/main.py
~~~

The program uses Python integers and exact fractions, the repository
checker and `evidence/util/acoustic_layers.py` in L16182.
Allow tens of seconds. The full calculation uses no precomputed
descent table. The option `--quick` reduces two ranges as specified
below and keeps the entire budget calculation.

**Layer equations.** For each slope $1/2,3/2$ check the reflection
coefficient, angular derivative and positive line multiplier squared.
Check the flux identity on the 289 ordered integer pairs in
$[-8,8]^2$.

**Descent.** For every odd $x$ with $3\le x<9\cdot2^{19}$, apply the
shortcut until the first value strictly below $x$. Fail if this has
not occurred by step 1000. The 2359295 starts must have maximum
first drop time 224, first attained at 1126015. Quick mode takes
$x<9\cdot2^{11}$ and checks strict descent without the full-range
extremum.

**Budget.** Check the distortion over 401 steps, the net coefficient
and the geometric ratio using rational bounds for the square roots.
For each $19\le n\le400$ sum the three positive parts with multiplicity
$\binom{n-1}{j-1}$ for $1\le j\le n$. A vanishing first part allows
both others to be skipped. Round each scaled octave up separately in
trillionths. The sum must be 553917225206 and the tail, rounded up
once, must be 28788685. Check their sum 553946013891 and its strict
comparison with $10^{12}(14/25)$.

**Mechanical words.** For coprime $0<p<S$ with $d=2^S-3^p>0$,
close the periodic delay recurrence on differences of successive
floors of $ip/S$. Through length 64 this covers 794 pairs. Quick
mode stops at length 12. Check strict contrast below three, the full
denominator $d$, and rotations sharing all but the last two bits with
delay difference $2^S/d$ in absolute value. In both modes also test
the ceiling pairs $(1,2),(3,5),(5,8),(17,27),(41,65)$ for distinct
marks, contrast and denominator.

The descent and rounded sums supply finite inputs to the
[proof](../_proof.md). The program does not justify the open-path
count, the infinite geometric majorization or the all-period
mechanical argument.
