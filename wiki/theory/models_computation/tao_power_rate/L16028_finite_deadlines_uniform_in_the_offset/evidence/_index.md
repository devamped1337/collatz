---
name: theory/models_computation/tao_power_rate/L16028_finite_deadlines_uniform_in_the_offset/evidence
desc: |
  Reconstruct positive matrices and check them with integers.
  Interpolate prices and slopes and verify the bound over the
  full density interval. Test both cuts on signed offsets.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16028_finite_deadlines_uniform_in_the_offset/evidence

[[theory/models_computation/tao_power_rate/L16028_finite_deadlines_uniform_in_the_offset/_index|..]]

[[theory/models_computation/tao_power_rate/L16028_finite_deadlines_uniform_in_the_offset/evidence/main.py|main.py]]: ...

***

Run from the repository root in the repository environment.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16028_finite_deadlines_uniform_in_the_offset/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16028_finite_deadlines_uniform_in_the_offset/evidence/main.py --quick
~~~

Allow about twenty seconds for the full run, less for quick.
The full run is needed for the seven new price bounds in
[[theory/models_computation/tao_power_rate/L16028_finite_deadlines_uniform_in_the_offset/_proof|Section 5 of the proof]].

The program builds each binary matrix by iterating the positive
operator at levels four through nine. NumPy floating point
proposes the vector only. Round to positive integers, then
verify the integer inequality on every entry directly. Quick
mode checks just the first and last rows in the program's
binary table. The ternary rates and the $d=65536$ price bound
are inputs from L13632.

The witness `assets/prices.txt` uses selected price intervals
from a numerical search. Each header gives numerator and
denominator of $p_0$, numerator and denominator of $L$,
$10^{12}R_*$, and vertex count. Each subsequent pair gives
$10^{10}\ell,10^6\mu$. The check matches the header to each
specified test and covers $152$ straight segments between
$159$ vertices. It uses 192-bit Arb balls for logarithms and
exponentials and rounds coefficients upward to multiples of
$10^{-18}$. On each of three slightly enlarged density intervals
the formula appropriate to the original interval is tested
with exact rational arithmetic. The extrapolation serves
only to cover the endpoints. A gap in the union of the
certified subintervals fails the check.

Both modes check the arithmetic for the explicit constant.
At $a=1/10$, $L=2$ test positive starts through $2048$ at
$q=\pm1,\pm3,\pm5,\pm9$ through date $40$, or $512$ and
date $28$ in quick mode. At each prefix use its least absolute
site as $m$ and its initial value as $X$. For (6) at
$\kappa=2$, $m\ge10Q$, test the record position, size, and
the parity test on the translated class. For (6a) with
$m\ge400Q$ test that the shorter prefix fits. Comparisons
at this tilt use integer powers only. The full run gives
$14690$ eligible prefixes for (6), of which $4162$ have
positive record date, and $2207$ for (6a).

The orbit checks do not prove a strip bound or an asymptotic
count. The code does not reproduce the digit estimates or
the translated image theorem.
