---
name: theory/models_computation/tao_power_rate/L15554_interval_moments_of_inverse_weights
desc: |
  A fixed lower bound on integer inverse weights forces large
  moments in every growing interval on every unit progression.
  At criticality a stopped sum bounds mass above a threshold.
  Positive mean log slope also gives a count. Both apply to
  the pointwise fair gap density on odd units.
tags: []
sources: []
id: L15554
statement: |
  A unit is a positive integer prime to three. Let F be finite
  and nonnegative on the units or on the odd units. Fix u,v>0.
  Suppose at every sufficiently large site y of the domain
  F(y)>=d>0 and F(y)>=sum_(e>=1) v u^(e-1) F((2^e y-1)/3),
  using only integer unit arguments. Alternatively take F finite
  and nonnegative on all positive integers or on units, assume
  F(y)>=u F(2y)+v F((2y-1)/3) eventually there with the odd
  term only for arguments in the domain, and require F>=d>0
  on a subset of the domain meeting every sufficiently late
  block of some fixed length. Then u<1. Fix r>1, A=v^r/(3(1-u^r)),
  D=ln v+u^r ln u/(1-u^r), and B mod Q with 3|Q and 3 not
  dividing B, also 2|Q and B odd for the odd-only domain. In
  every real interval of length L in [1,infinity), sum F(y)^r
  over y=B mod Q is >> L sum_(j=0..floor(log_3 L)) A^j as
  L tends to infinity. For A=1 and D>0 the sum of F(y) there
  over F(y)>=t is >> L t^(1-r) uniformly for 1<=t<=L^(D/ln 3).
  If A=1, D>0 and mu=ln 3-(ln 2)/(1-u^r)>0, the number of such
  sites with F(y)>=t is >> L t^(-r) throughout the same range.
  These bounds include u=1/2,v=3/2 and F on odd units the
  pointwise limit of 3^n Pr(sum_(i=1..n) 3^(i-1) 2^(-H_i)
  =y mod 3^n), H_i partial sums of independent positive gaps
  of probabilities 2^(-e). [map: shortcut T and odd returns]
status: proved
tier: 0
depends_on: [L13797, L13805, L14147]
created: 2026-12-26T11:37:47Z
updated: 2026-12-26T11:53:14Z
---

# theory/models_computation/tao_power_rate/L15554_interval_moments_of_inverse_weights

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15554_interval_moments_of_inverse_weights/_proof|_proof]]: Use a block of predecessors to spread the lower bound.
Each inverse gap costs one ternary digit. Strict convexity
gives a gain at every depth. Stop at a first crossing
and condition on ternary digits to count distinct sites.

[[theory/models_computation/tao_power_rate/L15554_interval_moments_of_inverse_weights/evidence/_index|evidence/]]: Check the residue classes of gap words, squared weights
on two progressions, and stopped products on a full
ternary period. Count distinct sites and pairs of stops
after restricting all prefixes.

***

**On each fixed progression of odd units the fair gap density
is at least $t$ at $\gg L/t^2$ sites in any sufficiently long
interval of length $L$, for $1\le t\le L^{1-(4/3)\log_3 2}$.**

## Statement

Use $T(2x)=x$, $T(2x+1)=3x+2$ on positive integers. A **unit**
is prime to three and may be even. Fix $u,v>0$ and put
$$
 x_e(y)=\frac{2^e y-1}{3},\qquad b_e=v u^{e-1}\quad(e\ge1).
$$
Take a finite nonnegative function $F$ with either of the
following hypotheses.

1. On all units, or just on odd units, suppose for all sufficiently
   large $y$ in the domain that $F(y)\ge d>0$ for a fixed $d$
   and
   $$
    F(y)\ \ge\!
       \sum_{e\ge1:\ x_e(y)\ {\rm an\ integer\ unit}} b_e F(x_e(y)).
                                                                    \tag{1}
   $$
2. On all positive integers, or just on units, suppose for all
   sufficiently large $y$ in the domain that
   $$
     F(y)\ \ge\ uF(2y)+vF((2y-1)/3),                              \tag{2}
   $$
   omitting the second term unless its argument is in the domain.
   Assume $F\ge d>0$ on a set in the domain that meets every
   sufficiently late block of some fixed number of consecutive
   integers.

Then $u<1$. For fixed $r>1$ put
$$
 A=\frac{v^r}{3(1-u^r)},\qquad
 D=\ln v+\frac{u^r}{1-u^r}\ln u,\qquad
 \mu=\ln 3-\frac{\ln 2}{1-u^r}.
$$
Fix integers $Q>0$ and $B$ with $3\mid Q$ and $3\nmid B$.
For the odd-only domain also require $Q$ even and $B$ odd.
Let $I$ be any interval in $[1,\infty)$ of length $L$, and
write $P=\{y\in I\cap\mathbb Z:y\equiv B\bmod Q\}$. As
$L\to\infty$,
$$
 \sum_{y\in P} F(y)^r\gg
           L\sum_{j=0}^{\lfloor\log_3 L\rfloor} A^j .               \tag{3}
$$
If $A=1$ and $D>0$, then
$$
 \sum_{\substack{y\in P\\ F(y)\ge t}} F(y)
     \gg L t^{1-r}\qquad(1\le t\le L^{D/\ln3}).                    \tag{4}
$$
If $A=1$, $D>0$ and $\mu>0$, then
$$
 \#\{y\in P:F(y)\ge t\}
     \gg L t^{-r}\qquad(1\le t\le L^{D/\ln3}).                    \tag{5}
$$
The constants may depend on the fixed data. They are uniform in
the location of the interval, its length, and the indicated $t$.

For the fair gap density take independent gaps $g_i$ with
$\Pr(g_i=e)=2^{-e}$, $e\ge1$, and $H_i=\sum_{k\le i}g_k$.
At positive odd units take
$$
 F(y)=\lim_{n\to\infty}3^n\Pr\left(
     \sum_{i=1}^n3^{i-1}2^{-H_i}\equiv y\bmod 3^n\right).
$$
Powers of two are inverted in the congruence. This $F$ meets
the first hypothesis with $u=1/2$, $v=3/2$. At $r=2$ we have
$A=1$ and $D=\mu=\ln3-\tfrac43\ln2>0$. Thus (3) gives a lower
bound of order $L\ln L$ on the sum of squares. Both (4) and
(5) hold with exponent $D/\ln3=1-\tfrac43\log_3 2$.

## What it says

Under the probabilities $b_e^r/3$ at $A=1$, $D$ is the mean
of $\ln b_e$ and $\mu$ is the mean of $\ln(3/2^e)$. We use
the first to reach the threshold in time. The second controls
how often different words can give the same integer.

In (2) the moment threshold is the sign of $u^r+v^r/3-1$,
since
$$
 A-1=\frac{u^r+v^r/3-1}{1-u^r}.
$$
Counting inverse gaps gives a larger geometric ratio than
$u^r+v^r/3$ when the latter exceeds one.

Take $s,\rho>0$ and $w$ finite and nonnegative on the domain
of (2). Suppose $\rho w(y)$ dominates the unweighted sum of $w$
on the allowed shortcut predecessors at large sites.
Then $F(y)=y^s w(y)$ satisfies (2) with
$u=2^{-s}/\rho$ and $v=(3/2)^s/\rho$. The odd predecessor is
strictly below $2y/3$. If this $F$ meets the lower bound in (2),
$$
 A=\frac{3^{sr-1}}{2^{sr}\rho^r-1}.
$$
Still assuming the lower bound on $F$, at $\rho=1$ and
$0<s<2$ the order $r=2/s$ gives $u^r=1/4$, $A=1$ and
$D=s\mu>0$. Hence we get $L\ln L$ in (3) and exponent
$D/\ln3=s(1-\tfrac43\log_3 2)>0$ in (4) and (5).
At $sr>2$ and $\rho=1$ the lower bound in (3) has order
$L^{sr-\log_3(2^{sr}-1)}$. Indeed $A=1$ at $sr=2$ and
the logarithmic derivative with respect to $sr$ is at least
$\ln3-\tfrac43\ln2>0$ thereafter.

In particular at the critical order this normalized $F$
cannot be bounded above and away from zero on the tail of one
unit progression. Such bounds would also follow from a finite
strictly positive limit along positive integers approaching a
single profinite unit. A neighborhood contains a congruence
class, which one can refine to a unit class modulo a multiple
of three.

For $u=1-p$, $v=3p$ with $1/3<p<1$, some $r>1$ gives $A>1$.
Thus (2) excludes any bounded $F$ with the stated lower bound.
In particular it excludes the restriction to the positive
integers of a nonzero nonnegative Bohr almost periodic sequence
on $\mathbb Z$. Such a sequence is bounded and the translates
that move it by less than half of one positive value in the
supremum norm have bounded gaps.

More generally a nonempty set of positive integers specified
by finitely many open conditions on phases $x\alpha_i\bmod1$
has bounded gaps. In the compact closure of the integer orbit
of $\alpha=(\alpha_i)$, translates of the open set by integer
multiples of $\alpha$ cover the closure by density. A finite
subcover puts each integer within a bounded distance of a hit,
which suffices on the positive tail.

## What it does not give

The weight bound (4) by itself allows concentration on a few
sites. The count (5) uses the additional condition $\mu>0$.
The gap inequality (1) alone cannot use the weaker lower
bound of (2). On all units the indicator of
the even units dominates every gap sum, since every inverse gap
ends at an odd site. It vanishes on every odd progression.

These estimates give no upper bound on the exceptional values
and no conclusion about whether every start reaches one.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_index|L13779]]
gives the same ratio above order two for the finite fair
densities averaged over complete ternary periods. Its limiting
tail is under Haar probability. We adapt its method of
conditioning on ternary digits in (5), imposing an offset
bound at every prefix. This separates the role of the weight
from that of the affine slope.
[[theory/models_computation/tao_power_rate/L13797_positive_sampling_of_ternary_densities/_index|L13797]]
gives convergence at positive odd integers and tests the
resulting values with a summable weight. Here the pointwise
limit is taken first and the intervals can grow arbitrarily
slowly compared with their distance from the origin.

[[theory/g1_tower/L833_inverse_weight_height_obstruction/_index|L833]]
excludes global two-sided power comparisons for specified
shortcut weights.
[[theory/g0_cycles/L901_inverse_transfer_potential_obstruction/_index|L901]]
tests powers with residue factors and finitely many rational
poles under the biased odd operator. The present hypotheses
permit general integer weights and finitely many exceptions
to the inequalities.

**The search behind "new".** On 2026-12-26 the ledger, theory,
research, library, and pending changes were searched for
superharmonic weights, inverse powers, transfer inequalities,
$F(2y)$, $(2^e y-1)/3$, $q^r+3^{r-1}p^r$, critical moments,
critical tails, first crossings, expected numbers of visits,
tilted multipliers, syndetic sets, and almost periodicity.
The comparison concerns this corpus. No outside literature
search or priority claim is made.

## Standing

Recorded at tier 0. Astra writers proposed the interval
moment argument, the stopped sum, and the lower bound from
sets with bounded gaps. A separate Astra reader examined
these arguments independently of the writers and the card's
author and suggested including the endpoint in (4).
The card's author derived the combined argument, including
the endpoint by a fourth moment bound, and the application
to the fair density. The author also derived (5) using
the method of L13779. A separate Astra reader examined this
additional argument. The cited inputs are used at their
recorded standing. No independent verification record is filed.

**Dependency roles.** [[theory/models_computation/tao_power_rate/L13805_intervals_of_exact_first_visits/_index|L13805]]
supplies a block of fixed length reaching any unit in a
bounded time, for the passage from (2) to (1).
[[theory/models_computation/tao_power_rate/L13797_positive_sampling_of_ternary_densities/_index|L13797]]
gives the finite pointwise limits in the application.
[[theory/models_computation/tao_power_rate/L14147_uniform_counts_of_strict_first_arrivals/_index|L14147]]
gives a uniform positive lower bound after summing the central
counts. All three inputs are tier 0.

## How to verify

In the [[theory/models_computation/tao_power_rate/L15554_interval_moments_of_inverse_weights/_proof|proof]]
check integrality at every gap, the first fixed gaps before
the free words, and the loss of fixed depths at both ends.
For (4) check the first crossing and its overshoot before
adding words that can occur at the same integer. For (5)
check the restriction at every prefix and the extra ternary
digit for a unit at the end.
The [[theory/models_computation/tao_power_rate/L15554_interval_moments_of_inverse_weights/evidence/_index|finite checks]]
compare actual predecessors with the two predicted classes
and test the stopped sum and the count on full periods.

## Roadmap

Does (5) hold for $A=1$ and $D>0$ when $\mu\le0$?
In this range we lack the uniform bound on the offset
relative to the slope in Section 6 of the proof.
