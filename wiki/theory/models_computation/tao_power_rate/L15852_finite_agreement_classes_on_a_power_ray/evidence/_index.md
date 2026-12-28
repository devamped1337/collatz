---
name: theory/models_computation/tao_power_rate/L15852_finite_agreement_classes_on_a_power_ray/evidence
desc: |
  Check the finite correction product, cycle invariant, and
  the binary changes after negating a common carry.
tags: []
sources: []
created: 2026-12-27T02:24:20Z
updated: 2026-12-27T02:24:20Z
---

# theory/models_computation/tao_power_rate/L15852_finite_agreement_classes_on_a_power_ray/evidence

[[theory/models_computation/tao_power_rate/L15852_finite_agreement_classes_on_a_power_ray/_index|..]]

[[theory/models_computation/tao_power_rate/L15852_finite_agreement_classes_on_a_power_ray/evidence/main.py|main.py]]: ...

***

Run from the repository root with
~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15852_finite_agreement_classes_on_a_power_ray/evidence/main.py
~~~
or add `--quick`. Both modes take a few seconds or less using
integers, exact fractions, the standard library, and the
repository evidence helpers.

For $n=1,2,5$ and $0\le j\le40$, or through 12 in quick
mode, iterate $3^j n$ through 1024 steps. For each of one
and two require a visit and check the distinct prefix,
then compare the product of the correction factors with
the exact starting and final sites and counts. Group by
site and adjusted count at the common deadline. Check
constancy of twice the cycle invariant $j+r-t/2$ formed
at the first visit. There are 136 comparisons after the
first member of each group, or 18 in quick mode, counting
the two targets separately.

Use $H=2,7,11$ and in full mode also $20,41,53$. For
$n=1,7,31$ take intervals of $H$ exponents starting at
zero or 19 and $R=1,\lfloor H/2\rfloor+1,H+2$.
For each qualifying exponent check the exact affine
identity in the [[theory/models_computation/tao_power_rate/L15852_finite_agreement_classes_on_a_power_ray/_proof|digit argument]]
with the same multiplier throughout its interval. Bound
the digit sum of the carry by adding the digit sums of
its terms, at most $R^2$ since $3^l$ has at most $2l+1$
binary places. Compare the changes of adjacent bits before
and after modular negation. There are 1312 qualifying
cases, or 203 in quick mode.

No escaping orbit or second positive cycle is tested.
The checks establish neither the reciprocal sum estimate
nor the limiting conclusions.
