---
name: theory/models_computation/tao_power_rate/L15548_nonintegral_sites_of_a_dyadic_lift/evidence
desc: |
  Enumerate formal sites by individual inverse shortcuts and
  by reflected first visits. Compare their exact values and
  relative heights and check the repeated laps at two.
tags: []
sources: []
created: 2026-12-26T11:38:12Z
updated: 2026-12-26T11:46:42Z
---

# theory/models_computation/tao_power_rate/L15548_nonintegral_sites_of_a_dyadic_lift/evidence

[[theory/models_computation/tao_power_rate/L15548_nonintegral_sites_of_a_dyadic_lift/_index|..]]

[[theory/models_computation/tao_power_rate/L15548_nonintegral_sites_of_a_dyadic_lift/evidence/main.py|main.py]]: ...

***

Run from the repository root with

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15548_nonintegral_sites_of_a_dyadic_lift/evidence/main.py
~~~

or add `--quick`. Both modes take about a second or less.
Use integers and fractions with the root height as unit.
For $C=3,5,7,9,21$, take all nonintegral formal sites of
relative height at most $3^p$ with $p=9$, or $p=6$ in quick
mode.

The first enumeration starts on the ray with relative height
$B^n$. It reverses individual shortcut steps down to the last
nonintegral denominator. A formal site is recorded by its
doubled binary coordinate, the doubling count, and its dyadic
value. This identifies the original pair and the count.
Repeated descriptions must agree in height. The second
enumeration builds the reflected tree without the loop at
one and generates each site from (1) and (2) of the
[[theory/models_computation/tao_power_rate/L15548_nonintegral_sites_of_a_dyadic_lift/_index|claim]].
It checks that there are no repetitions and that the reduced
denominator is $2^{k-e}$. The two enumerations must agree
on all sites and heights.

It suffices to take $n\le\lfloor7p/2\rfloor$ in the first
enumeration. Indeed $t<p$ and $k<3(p-t)$ by $B^3>3$.
Also $r(v)\le5t/2$ by $(4/3)^5>4$ and the size bound in
[[theory/models_computation/tao_power_rate/L15547_reflected_series_for_a_dyadic_ray/_proof|the reflected tree calculation]].
Thus $n=r(v)+t+k$ fits the range, and extra padding only
repeats a site.

In the indicated order of $C$, the full run gives $306$
nonintegral sites for each $C$ and $270,291,280,279,287$
farther than $1/16$ from an integer. The quick counts are
$88$ for each $C$ and $71,82,84,75,80$ respectively.

For $C=3$ a further check starts at two, reverses a gap of
one to reach one, and inserts up to $p$ extra laps. The
binary coordinates distinguish the vertices, and the ratio
of the real value to the relative height falls by a factor
$3/4$ per lap.

These finite comparisons test the formulas in relative units.
They do not test the convergence assumption, any asymptotic
exponent, or the uniform estimate on nonperiodic paths.
