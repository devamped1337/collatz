---
name: theory/g0_cycles/L15896_shapes_with_a_small_side/evidence
desc: |
  Evaluate the four and three vertices in the two
  parameter polygons. Check the finer scales and
  the identities at stationary points.
tags: []
sources: []
created: 2026-12-27T03:53:13Z
updated: 2026-12-27T03:53:13Z
---

# theory/g0_cycles/L15896_shapes_with_a_small_side/evidence

[[theory/g0_cycles/L15896_shapes_with_a_small_side/_index|..]]

[[theory/g0_cycles/L15896_shapes_with_a_small_side/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/g0_cycles/L15896_shapes_with_a_small_side/evidence/main.py
```
or add `--quick`. Both modes take under a second
and use Python integers and rational arithmetic.

For the [[theory/g0_cycles/L15896_shapes_with_a_small_side/_proof|proof of L15896]]
both modes test (7) and (8) at the four vertices
for $q=9/50$ and the three for $q=21/125$, with
both endpoints of the auxiliary band. Both evaluate
the third derivative test on the outer range, the
endpoint inequalities in Section 4, and the strict
comparison at the transition between fine scales.

For every integer $1\le h<m\le40$, or $m\le12$ in
quick mode, substitute $y=m/(m-h)$ in the stationary
equation and the scaled curvature. Compare the
exponential of the stationary value divided by $A$
to $h^h(m-h)^{m-h}/m^m$.

These are finite identities and exponent checks.
The analytic estimates and the reduction to these
parameter ranges require separate reading.
