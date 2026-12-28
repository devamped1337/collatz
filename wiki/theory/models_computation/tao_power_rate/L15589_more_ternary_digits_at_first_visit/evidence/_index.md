---
name: theory/models_computation/tao_power_rate/L15589_more_ternary_digits_at_first_visit/evidence
desc: |
  Exact rational checks for the wider digit range and the
  shorter route, with examples of recovery by forward iteration.
created: 2026-12-27T07:43:02Z
updated: 2026-12-27T07:43:02Z
---

# theory/models_computation/tao_power_rate/L15589_more_ternary_digits_at_first_visit/evidence

[[theory/models_computation/tao_power_rate/L15589_more_ternary_digits_at_first_visit/_index|..]]

[[theory/models_computation/tao_power_rate/L15589_more_ternary_digits_at_first_visit/evidence/main.py|main.py]]: ...

***

Run from the repository root with Python and the repository
tools. Both modes run 14 checks in under a second here.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15589_more_ternary_digits_at_first_visit/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15589_more_ternary_digits_at_first_visit/evidence/main.py --quick
~~~

The first seven checks cover the entropy bound, the two
denominators, the three logarithmic factors, the positive
part, the prefix choice, packing and loss of weight in
[[theory/models_computation/tao_power_rate/L15589_more_ternary_digits_at_first_visit/_proof|§§1 and 2]].
After reduction by powers of two, enclose each logarithm
on $1\le y\le2$ using $t=(y-1)/(y+1)$ and
$$
 2\sum_{i=1,3,\ldots,49}\frac{t^i}{i}
 \le\ln y\le
 2\sum_{i=1,3,\ldots,49}\frac{t^i}{i}
       +\frac{2}{51\cdot3^{51}(1-1/9)}.
$$
The next six checks start from the end of row 9 in
[[theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound/routing|Routing §9]].
At block 82 of row 10 they check the shorter precision,
cost and threshold, the crossing and multiplicity margins,
the clock and height inequalities and the final exponents.
Continuing through block 84 recovers the full row of L13795.
The earlier blocks, tree certificate and analytic estimates
of L13795 are inputs.

The last check uses every integral inverse path of units
with gaps at most seven from $1,5,7,11$ through a common
depth. Group by root, total and digit modulo three. Append
two more inverse gaps, choosing the smallest available unit
gap each time. Check distinctness in each group and recover
each endpoint by two Syracuse steps. These examples cover
261 paths at depth five in quick mode and 7876 at depth
nine in full mode. They illustrate the reconstruction only.
