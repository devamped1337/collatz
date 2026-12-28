---
name: theory/models_computation/tao_power_rate/L16041_marked_plateau_and_response/evidence
desc: |
  Test both slope maxima, the cap by integer powers, and
  calibration on an altered cycle. Compare the integrated
  site derivative with trial changes in random order.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16041_marked_plateau_and_response/evidence

[[theory/models_computation/tao_power_rate/L16041_marked_plateau_and_response/_index|..]]

[[theory/models_computation/tao_power_rate/L16041_marked_plateau_and_response/evidence/main.py|main.py]]: ...

***

Run from the repository root with

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16041_marked_plateau_and_response/evidence/main.py
```

or add `--quick`. Both modes take a few seconds or less
and use exact fractions and integers with the standard library
and the repository harness.

On both maps check the prefix mean (10) of the
[[theory/models_computation/tao_power_rate/L16041_marked_plateau_and_response/_proof|proof]]
for the odd starts through 127 and lengths through 24 (quick
mode 31 and 8). Include two laps from 1201 under $F$. Compute
the maxima in units of $1/32$, the probabilities in units of
$1/17920$, and check support at tilt $A$. For these starts
above one and the altered cycle, test the pointwise bounds in
§5 with cap heights $3n/10$ for $n=20,30,40,520$. The smaller
values exercise clipping independently of the rank range.
For tilt $a/b$ the potential is checked by
$$
  2^{(b-a)Q_{a/b}(x)}=\min_{i\ge0}
       \frac{(U^i x)^b\,2^{a\sum_{j<i}g(x_j)}}{x^a}.
$$
This follows by telescoping $c$, and the search stops when
the power of two alone reaches $x^b$.

Check the mean over the changed cycle of odd period 41 and
ten sites with $M_d=0$. Use 1201 as one seed and calibrate
its first 513 visits. Check the scaling and the weighted
Cauchy–Schwarz equality on distinct sites of a lap. This is
a check of the formulas for a given seed, without imposing
the bound on seeds in the main limit.

For trial list lengths 3 through 8 (quick mode through 5)
repeat the site word $0,1,2$, cutting it off at the given
length. At site $i$ interpolate from probability $1/8$ to
$(2+i)/8$. Check every attainable rank by computing the
difference of the two integrated cumulative derivatives in
§6. Integrate the omitted-trial atoms by polynomial
multiplication on each outcome. Compare with the average
effect of changing each trial in uniformly random order and
grouping by site. This computes the same integral since a
given set of $k$ earlier changes among the other $m-1$ trials
has weight
$$
 \int_0^1 t^k(1-t)^{m-1-k}\,dt
       =\frac1{m\binom{m-1}k},
$$
and the event probability is affine in each trial separately.

These trial words test differentiation with repeated visits.
The checks do not evaluate the full polynomial, any infinite
limit, or any escaping trajectory.
