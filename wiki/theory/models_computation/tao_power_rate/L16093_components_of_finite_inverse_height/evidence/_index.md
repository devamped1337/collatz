---
name: theory/models_computation/tao_power_rate/L16093_components_of_finite_inverse_height/evidence
desc: |
  Compare transport under the biased law divided by slope
  with all inverse branches. Sum equal and unequal gap
  pairs separately, including repeats of a whole period.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16093_components_of_finite_inverse_height/evidence

[[theory/models_computation/tao_power_rate/L16093_components_of_finite_inverse_height/_index|..]]

[[theory/models_computation/tao_power_rate/L16093_components_of_finite_inverse_height/evidence/main.py|main.py]]: ...

***

Run from the repository root with

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16093_components_of_finite_inverse_height/evidence/main.py
~~~

or add `--quick`. Both modes use exact integers and rational
numbers and take about a second or less.

For depths one through four take every trit class. Start
with the constant row $R_0=1$. Transport the preceding row
by the forward ternary map using gaps of mass $3\cdot4^{-g}$
divided by the slope $r_g$. A class of depth $n-1$ maps
to one class of depth $n$, so density gains a factor three.
Compare with the inverse sum from each target, testing
the change of bias in Section 3 of the
[[theory/models_computation/tao_power_rate/L16093_components_of_finite_inverse_height/_proof|proof]].
Check the row mean and the average over each lower class.

For the square, sum separately over equal gaps and over
ordered unequal gaps. Powers of two repeat after
$P=2\cdot3^{n-1}$ terms modulo $3^n$. The branch weights
gain a factor $q=2^{-P}$ at each repeat. If the sum in
one period is $W$, different periods contribute
$2W^2q/((1-q)(1-q^2))$ to the unequal part, even at pairs
of equal positions in the two periods. Compare the two
parts together with the squared forward row at every target.
Check that the mean unequal part equals the increment in
the second moment. Also test all unit residues modulo nine
for the alternative branches in (7).

Quick mode stops at three trits. Neither mode tests the
infinite sum over a component, the limiting laws, or an
escaping integer orbit. No such positive orbit is known.
