---
name: theory/g0_cycles/L16163_period_and_odd_range/evidence
desc: |
  Check short rational approximants, the denominator estimate,
  interval products and both ranges of the itinerary count.
tags: []
sources: []
created: 2026-12-27T10:47:08Z
updated: 2026-12-27T10:55:41Z
---

# theory/g0_cycles/L16163_period_and_odd_range/evidence

[[theory/g0_cycles/L16163_period_and_odd_range/_index|..]]

[[theory/g0_cycles/L16163_period_and_odd_range/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L16163_period_and_odd_range/evidence/main.py
~~~

Allow a few seconds. The program uses Python integers, exact fractions,
the repository checker and the logarithm helper in
`L16161_periodic_excess_clock/evidence/util/clock_arithmetic.py`.
It uses no data files.

**Periods.** For each $17\le i\le511$ the program selects a
rational approximant from the Euclidean algorithm and checks
coprimality, both denominator bounds and the error at both ends
of the interval for $\log_2 3$. The logarithm tail starts at
exponent 1301. It checks the least common multiple estimate for
every argument from 1 through 4096 and the factorial weights in
all 30 residue classes.

**Large periods and odd range.** The program bounds the absolute
product on all 200 hundredth intervals covering $[2,4]$ and checks
the lower bound on $[3.60,3.61]$. It verifies the coefficient and
exponential comparisons. The phase checks use 53 grid points.
At $(t,h)=(17,4),(512,16)$ the rounded logarithm gives the initial
itinerary bound. The separate derivative test uses
$$
 \frac{10^6}{693147t}+\frac{5000h}{53\cdot1584}<1
$$
for the unrounded expression. The logarithm checks include
$0.693147<\ln 2<0.694$.

With `--quick` the approximant indices run from 17 through 40,
the logarithm tail for those approximants starts at exponent 201,
and the least common multiple check ends at 256. Both modes use
the full mesh and check both derivative bounds. The induction,
integral denominator argument and injection from a hypothetical
lap to the gap strings require the proof.
