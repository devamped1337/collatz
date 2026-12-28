---
name: theory/models_computation/tao_power_rate/L15794_joint_first_integers_on_ternary_grids/evidence
desc: |
  Compare reduced rational trajectories with displayed
  residues. Check tie records, determinant divisibility
  and the identity used to separate frequencies.
tags: []
sources: []
created: 2026-12-27T03:30:54Z
updated: 2026-12-27T03:30:54Z
---

# theory/models_computation/tao_power_rate/L15794_joint_first_integers_on_ternary_grids/evidence

[[theory/models_computation/tao_power_rate/L15794_joint_first_integers_on_ternary_grids/_index|..]]

[[theory/models_computation/tao_power_rate/L15794_joint_first_integers_on_ternary_grids/evidence/main.py|main.py]]: ...

***

Run at repository root with the shared Python tools.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15794_joint_first_integers_on_ternary_grids/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15794_joint_first_integers_on_ternary_grids/evidence/main.py --quick
~~~

Allow several seconds. At every depth one through seven
(five in quick mode) take every base residue and the
four delay and shift pairs $(-2,-7),(0,0),(1,9),(3,0)$.
Compute paths with exact reduced fractions. At every
step compare the unreduced numerator modulo its
displayed denominator with (4) in the
[[theory/models_computation/tao_power_rate/L15794_joint_first_integers_on_ternary_grids/_proof|proof]].
Check the first integer restriction and the count of
odd departures. For each pair at common dates with
equal counts test the congruence at three in §8 and
constancy of the record through consecutive ties.

For each ternary unit $b$ at depth $m$ form the
three by three table of centered residues of
$b2^{m(i+j)}$ for $0\le i,j<3$. Test divisibility of
the determinant by $3^{2m}$. For every integer
$|s|\le3^m$ verify the signed digit recurrence of §2
at $t=2m,K=m$ from index zero, including possible
leading zeros. Only the algebraic identity uses these
parameters.

| Quantity | Quick | Full |
| --- | ---: | ---: |
| Row starts | 1452 | 13116 |
| Even first integers | 228 | 3148 |
| Odd departures | 5848 | 78752 |
| Tied observations | 2999 | 39524 |
| Consecutive tie comparisons | 1433 | 19933 |
| Tables | 242 | 2186 |
| Nonsingular tables | 232 | 2170 |
| Signed frequencies | 731 | 6565 |

The checks do not test mixing, concentration, the
valuation or subspace theorems, or the asymptotic
error estimates.
