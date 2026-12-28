---
name: theory/g0_cycles/L15888_total_period_below_half_odd_density/evidence
desc: |
  Check the least laps, exact denominators, and spacing of periodic
  sites. Test both window decompositions and the zero multiplicity
  estimate using scaled integer costs.
tags: []
sources: []
created: 2026-12-27T02:31:30Z
updated: 2026-12-27T02:31:30Z
---

# theory/g0_cycles/L15888_total_period_below_half_odd_density/evidence

[[theory/g0_cycles/L15888_total_period_below_half_odd_density/_index|..]]

[[theory/g0_cycles/L15888_total_period_below_half_odd_density/evidence/main.py|main.py]]: ...

***

Run from the repository root with its Python environment.

```sh
uv run --no-sync python wiki/theory/g0_cycles/L15888_total_period_below_half_odd_density/evidence/main.py
uv run --no-sync python wiki/theory/g0_cycles/L15888_total_period_below_half_odd_density/evidence/main.py --quick
```

Allow a few seconds. Both modes use integers and exact fractions.
Enumerate all words of length at most twelve, or eight in quick
mode, with $0<p\le5/8$. Iterate the rational starting site to
its first return. Check its parities, reduced denominator, and
least period, and compare the sum of periods at each length and
weight with the binomial coefficient. An exact denominator above
$2^{\lfloor n/2\rfloor}$ must give the full period. The grid
includes repetitions and cancellation.

For $p<1/2$ group sites by prefixes of lengths three and five.
Compare consecutive distinct starts using both a common
denominator and the product of denominators. On one rotation of
each least lap use the
[[theory/g0_cycles/L15888_total_period_below_half_odd_density/_proof|reflected costs]]
with $\beta=5/8$, $g=8/5$. Check the past maximum, recurrence,
and fraction of zero boundaries. For (2) use
$3^{5/8}/2<255/256$ and $Y\le128$, raising to the eighth
power.

For $a=1/3$ the slope $A$ is one. Use $8E_i$ and $15D_i$
to check the signed sum and the last zero for every window
length from one through one more than the period. The signed
lower bound in (3) is tested only when $p\le1/3$. Group windows
strictly between zeros by excursion and check the two formulas
for the zero count with multiplicity, the rounding loss in (7),
and the heavy prefix at the initial zero.

These checks concern finite identities and inequalities. They
do not prove the bounds in the limit, the Fourier estimate, or
the positive lower density of lengths in the sieve.
