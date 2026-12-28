---
name: theory/models_computation/tao_power_rate/L16183_green_profiles_on_cycles/evidence
desc: |
  Compare forward and reverse ring responses, affine and edited
  laps, and exact bounds for the profile separation constants.
tags: []
sources: []
created: 2026-12-27T10:47:19Z
updated: 2026-12-27T10:55:41Z
---

# theory/models_computation/tao_power_rate/L16183_green_profiles_on_cycles/evidence

[[theory/models_computation/tao_power_rate/L16183_green_profiles_on_cycles/_index|..]]

[[theory/models_computation/tao_power_rate/L16183_green_profiles_on_cycles/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16183_green_profiles_on_cycles/evidence/main.py
~~~

The program uses Python integers and exact fractions, the repository
checker and `evidence/util/acoustic_layers.py` in L16182.
Allow tens of seconds. The option `--quick` reduces the exhaustive
ring sweep to length four and retains all named examples and
integral cells.

**Rings.** Take every marked binary word of lengths one through
eight, 510 words including repeats. Close the affine recurrence in
each direction and check parity, sign, common grid, trace and trace
denominator, the arc congruence and both Green sums. For positive
$2^S-3^p$ check the envelope and both arc splits. Compare trace and
determinant of the transfer products in opposite orders at
$z=-1,1,2/3$, omitting the identical scalar normalization. For the
primitive words 10111001000 and 10011101000 require delay sum 82
and respective denominator pairs $(95,19)$ and $(19,95)$.

**Controls.** Reconstruct eleven laps from the gap lists in the
[proof](../_proof.md). The laws include the native shortcut, offsets
$-1,5,7$, rational starts $1/17$ and $19/5$, and multiplier five.
Check reduced numerators, primitive closure, the edge residuals,
initial delays and both denominators. For multiplier five from 7
check distinctness only through step 512.

For the three loops from 445 use first images 668, 664 and 656,
send 167 to 250 if reached, and use the ordinary shortcut elsewhere.
Require 27 distinct sites, 17 odd departures, respective first odd
successors 167, 83 and 41, and respective unique nonzero errors
$-4,-16,-48$. The forward denominators must all be 5077565.
The reverse denominators must be 5077565, 5077565 and 1015513.

**Numerical inequalities.** Check all 30 factorial weight residues.
Enclose natural logarithms of 2, 3, 5 and 7 with the first 150 terms
of the odd power series in $t=(x-1)/(x+1)$ and remainder bound
$2t^{301}/(301(1-t^2))$. Check the base and exponent comparisons,
the concentration threshold and the spread improvement above
$1/200000$. On each of 6000 closed cells of width $1/12000$
in $[1,3/2]$, bound the absolute linear factors separately and
divide their squared product by the cube of the left endpoint.
The largest upper bound must be below $1/400$ and round up to
2431 millionths.

Sampling three phases does not prove polynomial equality.
Neither the limiting profile comparison nor the arbitrary-period
concentration estimate follows from these tests.
