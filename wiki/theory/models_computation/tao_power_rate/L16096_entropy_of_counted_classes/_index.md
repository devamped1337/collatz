---
name: theory/models_computation/tao_power_rate/L16096_entropy_of_counted_classes
desc: |
  The smallest entropy of the site and odd count in a translated
  window has an explicit rate at every order from zero through one.
  The same rate describes most placements. Strict inverse paths
  also determine the last contraction scale and a deviation law.
tags: []
sources:
  - "P. Corvaja and U. Zannier, On the length of the continued fraction for values of quotients of power sums (2005), p. 741, Subspace Theorem"
id: L16096
statement: |
  Use T(2v)=v, T(2v+1)=3v+2, binary logs, theta=log 3,
  gamma=1-theta/2, H binary entropy, p_* in (1/2,1/theta)
  solving H(p_*)=theta p_*, C=1/(1-theta p_*).
  On the 2^L consecutive positive integers from x let H_s(n)
  be the Renyi entropy of (T^n,J_n) under uniform sampling,
  J_n counting odd departures, including Shannon at s=1,
  log support size at 0 and negative log largest mass at infinity.
  For 0<=s<1 set a_s=(1-max_(0<=p<=p_*) (s H(p)+(1-s)theta p))/(1-s),
  a_1=gamma. As integer L tends to infinity, uniformly in
  integer n>=0, 0<=s<=1, inf_x H_s(n)=(L-a_s n)_+ +o(L).
  At s=1 this holds at every x uniformly. If x is uniform on
  any 2^b consecutive positive integers with b>=CL, the same
  formula holds simultaneously over n,s with error <=eps L
  except with probability 2^(-Omega_eps(L)) for fixed eps>0.
  Put D=max_y min{t>=0:t-theta J_t(y)>=L} over the window,
  infinity for absence. Every x has D>=(C-o(1))L uniformly.
  Under the rational Subspace Theorem at infinity, 2, and 3,
  the typical entropy law extends to limsup L/b<142/(95C)
  and D/L tends in probability to C there. In this extended
  range constants can depend on the margin. The D limit needs
  no such theorem if limsup L/b<1/C. Under the same theorem
  H_s(n)=(L-a_s n)_+ +o(L) for all x and n<=142L/95, 0<=s<=1.
  For s>=theta/(theta-1), c=n/L<=1/(1-theta/3),
  u=max(1/(1+3^((s-1)/s)),(1-1/c)/theta) omitting the
  second entry at zero, H_s(n)/L equals
  (s-1+c-c(theta u+s(H(u)-theta u)))/(s-1)+o(1) uniformly
  in x,n,s, by continuity at infinity, without the theorem.
  For m=ceil(cL)<=b, fixed c>C, and x uniform as above,
  the empirical law of (J_m-m/2)/L obeys large deviations
  in probability at speed L in base two with rate
  I((p-1/2)/(1-theta p))=(1-H(p))/(1-theta p) for
  0<=p<=p_*, infinity elsewhere. Its support converges in
  Hausdorff distance in probability to the finite-rate interval.
  For each fixed interior z and eps>0, with probability tending
  to one some single class at m lies within eps of z and has
  mass at least 2^(-L(I(z)+eps)).
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L14148, L14538, L15025, L15366]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16096_entropy_of_counted_classes

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16096_entropy_of_counted_classes/_proof|_proof]]: Count possible sites by stopping at first contraction and
fill a smaller interval of targets by strict inverse paths.
For Shannon entropy, one additional trit controls the effect
of removing a residue class in a translated interval.

[[theory/models_computation/tao_power_rate/L16096_entropy_of_counted_classes/evidence/_index|evidence/]]: Check the extra trit determining the starting residue and
the bounds on sites, multiplicities, and first contractions
in small and large translates.

***

**The least number of distinct site and count pairs over all
translations has the same exponential rate as at a typical translation.**

## Statement

Use the shortcut $T(2v)=v$, $T(2v+1)=3v+2$ on positive integers.
Let $J_n(y)$ count the odd sites among the first $n$ departures.
On the window $\mathcal W=\{x,\ldots,x+2^L-1\}$ group starts by
$Z_n=(T^n,J_n)$. Write $w_i$ for the positive fractions in these
classes and
$$
 H_s(n)=\frac{\log\sum_i w_i^s}{1-s},\qquad
 H_1(n)=-\sum_i w_i\log w_i,\qquad H_\infty(n)=-\log\max_i w_i.
$$
The first expression is for $0\le s<\infty$, $s\ne1$. All logarithms
are binary. Use integer $L\to\infty$, $x\ge1$, $n\ge0$. Put
$$
 \theta=\log 3,\quad \gamma=1-\theta/2,\quad
 H(p)=-p\log p-(1-p)\log(1-p),\quad f(p)=H(p)-\theta p
$$
with $0\log0=0$. Let $p_*$ be the unique zero of $f$ between
$1/2$ and $1/\theta$ and $C=1/(1-\theta p_*)$.

**(a) Small orders.** For $0\le s<1$ put
$$
 A_s=\max_{0\le p\le p_*}\{sH(p)+(1-s)\theta p\},\qquad
 a_s=(1-A_s)/(1-s),\qquad a_1=\gamma .
$$
Uniformly for $0\le s\le1$ and all dates,
$$
                 \inf_x H_s(n)=(L-a_s n)_++o(L).
$$
At $s=1$ this formula holds at every $x$ uniformly.

Draw the anchor $x$ uniformly from any $2^b$ consecutive positive
integers, $b$ integral. For $b\ge CL$ and fixed $\epsilon>0$,
$$
 \Pr\left(\sup_{n\ge0,\ 0\le s\le1}
      |H_s(n)-(L-a_s n)_+|>\epsilon L\right)
                         \le 2^{-\Omega_\epsilon(L)}.               \tag{1}
$$

**(b) Last contraction.** Write $W_t(y)=t-\theta J_t(y)$,
$\tau(y)=\min\{t\ge0:W_t(y)\ge L\}$ with infinity on absence,
and $D=\max_{y\in\mathcal W}\tau(y)$. For every anchor
$D\ge(C-o(1))L$ uniformly. For the random anchor above with
$\limsup L/b<1/C$, $D/L\to C$ in probability.

**(c) Longer observations.** Assuming the finite-place rational
Subspace Theorem at $\infty,2,3$, both (1) and the convergence
in (b) hold for $\limsup L/b<142/(95C)$, with constants allowed
to depend on the margin. Under that assumption also
$$
 H_s(n)=(L-a_s n)_++o(L)
 \quad(0\le s\le1,\quad n\le142L/95)
$$
uniformly over all anchors, dates, and indicated orders.

**(d) Large orders.** Without that additional assumption take
$s\ge\theta/(\theta-1)$ and $c=n/L\le1/(1-\theta/3)$. Put
$$
 p_s=\frac1{1+3^{(s-1)/s}},\qquad
 u=\max\{p_s,(1-1/c)/\theta\},
$$
omitting the second argument at $c=0$. Uniformly over these
parameters and all anchors,
$$
 \frac{H_s(n)}L=\frac{s-1+c-c(\theta u+s f(u))}{s-1}+o(1).
$$
At infinity take $p_\infty=1/4$ and the limiting value $1-c f(u)$.

**(e) Counts after contraction.** For the random anchor take
$m=\lceil cL\rceil\le b$ with fixed $c>C$. Put
$$
 z(p)=\frac{p-1/2}{1-\theta p},\qquad
 I(z(p))=\frac{1-H(p)}{1-\theta p}\quad(0\le p\le p_*),
$$
and $I=+\infty$ elsewhere. Let $\mu$ give one equal vote per
start to $(J_m-m/2)/L$. For each fixed closed $F$, open $G$,
and $\epsilon>0$, with probability tending to one,
$$
 \mu(F)\le 2^{-L(\inf_F I-\epsilon)},\qquad
 \mu(G)\ge 2^{-L(\inf_G I+\epsilon)} .
$$
Infinite infima give zero. For each fixed $0<p<p_*$ a single
class at $m$ has coordinate within $\epsilon$ of $z(p)$ and mass
at least $2^{-L(I(z(p))+\epsilon)}$ with probability tending to
one. The support converges in Hausdorff distance in probability
to the interval from $-1/2$ to $z(p_*)$.

## What it says

At order zero $a_0=1/C$. Even an adversarial placement has at
least $2^{L-n/C-o(L)}$ distinct pairs up to date $CL$. At order
one the leading entropy loss per step before saturation is
$\gamma$. The same strict inverse paths that force many pairs
also give the lower deviation bound for the odd counts.

## What it does not give

Crossing the slope threshold need not bring a trajectory to one.
The large deviation law describes counts at a prescribed date,
without identifying permanent classes. The upper estimate (1)
for small orders at all dates concerns random placement.

## What was on file and what is new

A ledger search covered Rényi and Shannon entropy, translated
intervals, inverse counts, and synchronized classes. L14045 and
L14049 give supremum results for orders at least one, with typical
placement estimates in L14049. L14552 and L15498 address survival
of distinct classes. The present infimum for small orders,
ranges for every placement, and bounds for the mass in one
class concern the distribution before all possible mergers.
This comparison is local to the corpus.

## Standing

A GPT-6 card author read the working arguments on window entropy,
first contraction, and local deviations and derived the proof here.
The Shannon argument derives a translated comparison directly from
the extra ternary digit estimate. The cited results are used at
their stated scope without rederiving their proofs.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14148_prescribing_the_odd_departure_profile/_index|L14148]]
supplies strict arrivals at a constant interior profile in all parts.
[[theory/models_computation/tao_power_rate/L15366_joint_syracuse_decay/_index|L15366 A]]
supplies one fresh trit at fair bias for the Shannon calculation.
[[theory/models_computation/tao_power_rate/L15025_patterns_of_a_random_predecessor/_index|L15025]]
bounds multiplicity at a single site and count in (d).
Only (c) uses
[[theory/models_computation/tao_power_rate/L14538_first_contact_at_two_deadlines/_index|L14538 (2)]],
with all letters free, and inherits through it the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|rational Subspace Theorem stated by Corvaja and Zannier]]
at $\infty,2,3$ for fixed forms, used in the residue estimate
of L14501. The library checked the printed statement and imports
the theorem. Its proof is not verified here.

## How to verify

Read the [proof](_proof.md) with each group weighted once per
start. Check the transfer from a geometric duration to a fixed
word length before the entropy estimate. In the high-order case
check both the contracted and uncontracted parts of a class.
Run both modes of the [integer tests](evidence/_index.md).

## Roadmap

The full range of orders and dates for which every translation
has the typical entropy rate remains open here.
