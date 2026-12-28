---
name: theory/models_computation/tao_power_rate/L16216_entrance_mass_of_an_unresolved_class
desc: |
  For the largest unresolved class in an odd interval,
  Subbarao’s initial entrance mass is between c/A and
  C A^(-0.0917) with no additive error.
tags: []
sources: []
id: L16216
statement: |
  Use L16212 on the positive odd sites I_X through X>=27.
  Group by the last odd site before exit or by the eventual
  cycle without exit. A is the least member coprime to 3
  outside the class of 1. Let m(h) be the largest mass f_(I_X)
  of a class other than that of 1, counting starts whose first
  exit takes more than h odd steps. Then 1/A << m(0)
  <<_g A^(-g) whenever 0<g<1-s_0 in the paper's sparse-image
  bound, in particular g=0.0917. On the stronger image input
  L15440(d) one may take g=0.094053. With u=log_2(X/A),
  a=log_2(4/3), r=log_2(3/2) and B>=0 fixed, the bounds
  hold for 0<=h<=(1/a+1/r)u+B sqrt(u) for sufficiently
  large X depending on B, with constants allowed to depend
  on B. For a class C with target z let U consist of all its
  odd units. Then sup_Y #(U through Y)/Y is comparable to #U/X,
  at most an absolute constant times f_(I_X)(C), in turn
  at most an absolute constant times d(z), the density
  of visitors to z. [map: odd Syracuse S]
status: proved
tier: 0
depends_on:
- L15440
- L16212
- L16215
- L16217
created: 2026-12-28T02:49:54Z
updated: 2026-12-28T02:49:54Z
---

# theory/models_computation/tao_power_rate/L16216_entrance_mass_of_an_unresolved_class

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16216_entrance_mass_of_an_unresolved_class/_proof|_proof]]: Count visitors below the ceiling. Distinct nonperiodic
exterior parents have disjoint trees, and a periodic
exterior parent has time for at most one lap.

[[theory/models_computation/tao_power_rate/L16216_entrance_mass_of_an_unresolved_class/evidence/_index|evidence/]]: For three finite ceilings compare the sum over external
parents with the internal subtraction. Test survival by
two methods.

***

**The largest initial unresolved mass bounds the first
unresolved unit at each ceiling.** A small mass certifies
a long resolved interval in principle. The constants here
are ineffective.

## Statement

Use the odd map $S$, the cutoff $I_X$ of positive odds through
$X\ge27$, and the weights $f_{I_X}$ of
[[theory/models_computation/tao_power_rate/L16212_positive_entrances_at_tilted_minima/_index|L16212]].
Set $\tau(x)=\min\{j\ge1:S^j x>X\}$, with value infinity
if no exit occurs. Label finite exits by $S^{\tau(x)-1}x$
and nonexits by the eventual cycle up to rotation.
Let $W$ be the class of one. Write
$$
 \begin{aligned}
 A&=\min\{x\in I_X\setminus W:3\nmid x\},\\
 p_C(h)&=\sum_{x\in C,\ \tau(x)>h} f_{I_X}(x),&
 m(h)&=\max_{C\ne W}p_C(h)
 \end{aligned}
$$
for integral $h\ge0$. Use $\theta=\log_2 3$, $\alpha=2-\theta$,
$r=\theta-1$, $c_*=1/\alpha+1/r$, and $u=\log_2(X/A)$.
For every $0<g<1-s_0$ with $s_0=0.9082961851\ldots$ in the
paper's sparse-image theorem,
$$
                1/A\ll m(0)\ll_g A^{-g}.
$$
For fixed $B\ge0$ the same bounds, with a lower constant
depending on $B$, hold for
$$
       0\le h\le c_*u+B\sqrt u,\qquad X\ge X_0(B).
$$
In particular the bounds for $m(0)$ apply at $g=0.0917$.
Using the visitor bound deduced from the pair count in part (a) of
[[theory/g2_divergence/L15440_weighted_projections_of_parity_windows/_index|L15440]],
as stated in part (d), gives all these estimates at $g=0.094053$.

## What it says

Let $z$ be the last site of an exit class $C$ or any
cycle member of a nonexiting class $C$, and let $C^\times$
be its sites prime to three. Write $d(z)$ for the natural
density of all positive starts visiting $z$. Then
$$
 \sup_{Y\ge1}\frac{\#(C^\times\cap[1,Y])}{Y}
       \asymp\frac{\#C^\times}X\ll f_{I_X}(C)\ll d(z).
$$
For arbitrary $y\in I_X$ prime to three, its own class
therefore receives $\gg1/y$ at date zero.

Every start reaches one exactly when $m(0)$ tends to zero,
equivalently when its lower limit is zero. Indeed $A$ is
nondecreasing and tends to infinity precisely in that case.
Every odd site has a successor prime to three.

## What it does not give

The bound concerns a single class at a time. If the conjecture
holds, the initial mass outside $W$ still has positive limit by
L16212. The survival range here depends on $X/A$. It need
not include $4\log_2 X$.

## What was on file and what is new

Muralidhara Subbarao defines the entrance weights in (16.2)
on p. 84 and the labels and maxima in Chapter 17. His
[[../library/subbarao_2026_collatz_companion/equation_17_1|inequality (17.1)]]
has additive errors smaller than every inverse logarithmic
power and an upper exponent $0.04630649\ldots$. The present
initial estimate removes both errors. We use a bound on the
whole path for the lower estimate. For the upper
estimate we separate the exterior parents by their trees.

## Standing

Proved, tier 0. The proof uses the
incoming weights from L16212, the
[[theory/models_computation/tao_power_rate/L16215_strict_arrivals_below_a_ceiling/_index|two height bounds in L16215]],
the [[theory/models_computation/tao_power_rate/L16217_maximal_fractions_of_visitors/_index|maximal estimate in L16217]],
and the paper's theorem on minima and first visits. The latter
uses the finite-place Subspace Theorem and a finite computation.

## How to verify

Check disjointness of the exterior trees off cycles and the
number of returns on a cycle. Check the first shortcut image
and the last step out of the interval. The
[[theory/models_computation/tao_power_rate/L16216_entrance_mass_of_an_unresolved_class/evidence/_index|finite calculations]]
use odd exits and exact weights. Independent mathematical
readers (GPT-6) checked the timing, exterior-parent argument,
and finite comparisons.

## Roadmap

A decay estimate for the initial maximum just along a
sequence of growing ceilings would settle the conjecture.
The estimates give no such decay on their own.
