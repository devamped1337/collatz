---
name: theory/models_computation/tao_power_rate/L16158_real_dilations_of_orbit_labels/evidence
desc: |
  Enumerate both signs of the count offset, measure
  discrepancy of perturbed rational grids and check
  sums and progressions of the approximants.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16158_real_dilations_of_orbit_labels/evidence

[[theory/models_computation/tao_power_rate/L16158_real_dilations_of_orbit_labels/_index|..]]

[[theory/models_computation/tao_power_rate/L16158_real_dilations_of_orbit_labels/evidence/main.py|main.py]]: ...

***

For [[theory/models_computation/tao_power_rate/L16158_real_dilations_of_orbit_labels/_index|L16158]], run from the repository root
~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16158_real_dilations_of_orbit_labels/evidence/main.py
~~~
Use `--quick` for the smaller ranges below. Allow a few
seconds. The program uses the repository checker and exact
Python integers.

1. Iterate every low word through date nine (five in quick
   mode), including length zero. Test the mean additive
   correction $n/4$ after scaling by $2^n$. For offsets
   $k=-2,-1,0,1,2$, evaluate the terminal pair at every
   left endpoint of a common refinement of the two floors
   and at quotients one and seven. Compare the lifted site
   and count with direct iteration and check all binomial
   frequencies.
2. Take every reduced $p/q$ in $(0,1)$ with $q\le53$ (17).
   Measure interval discrepancy of the first $q$ points
   of step $a(p/q\pm 1/q^2)$ modulo one for $a=1,3,9$.
   Subtract uniform mass from empirical mass just before
   and just after the sorted points. The difference between
   extreme values, allowing repeated points, is the maximum
   discrepancy over arcs. Check it is at most $3a/q$.
   There are 5,286 grids (570).
3. In $[1,3/2]$ take $2^a3^b$ for $|b|\le8$ (4) and
   $|a|\le16$ (8). After clearing denominators, check all
   177,147 ternary sums of 11 slopes (729 sums of six).
   A collision is equivalent to a nonzero relation with
   coefficients in $\{-2,-1,0,1,2\}$. For each pair of
   slopes as endpoints, check the progression bound through
   length 40 (10). Any progression with at least two hits
   can be restricted to its first and last hits.

The tests cover finite parts of the argument. They do not
test the Subspace Theorem, Fourier decay, asymptotic
independence, or the uniform limit.
