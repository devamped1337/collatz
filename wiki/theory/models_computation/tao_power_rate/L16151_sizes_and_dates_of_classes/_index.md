---
name: theory/models_computation/tao_power_rate/L16151_sizes_and_dates_of_classes
desc: |
  The same rate gives the fraction of starts near a
  time and the size exponent of almost every permanent
  class there. It also gives both extreme passage times
  to a growing initial interval.
tags: []
sources:
  - "J.-H. Evertse and R. G. Ferretti, A further improvement of the Quantitative Subspace Theorem (2013), (1.1)"
  - "P. Corvaja and U. Zannier, On the length of the continued fraction for values of quotients of power sums (2005), p. 741, Subspace Theorem"
id: L16151
statement: |
  Assume the rational Subspace Theorem at infinity, 2, 3.
  Use T(2x)=x, T(2x+1)=3x+2, J_t counting odd departures,
  binary logs, theta=log 3, gamma=1-theta/2, beta=gamma/theta.
  Write H for binary entropy, p_* in (1/2,1/theta) for the
  root of H(p)=theta p and C=1/(1-theta p_*). For 0<=p<=p_*
  put z(p)=(p-1/2)/(1-theta p), I(z(p))=(1-H(p))/(1-theta p),
  infinity off the interval D from z(0) to z(p_*).
  For integers b,L with b tending to infinity,
  limsup L/b<142/(95 C), B=b-L and f=L/sqrt(B) tending
  to infinity, sample x uniformly among integers in
  [2^b,2^(b+1)). Use the integers y in [x,x+2^L).
  Let M(y) be the window fraction agreeing with y in site
  and count at some common date. Let h be the first date
  minimizing 2^(t/16) T^t y, tau the first t with t-theta J_t
  at least L. Put q=beta(h-b/gamma)/L, q'=beta(tau/L-1/gamma).
  Missing contractions have probability tending to zero
  even across the whole window. Each coordinate under equal
  votes per start satisfies large deviations in probability
  at speed L in base two with rate I and support tending to
  D in Hausdorff distance in probability. For every eps>0
  all but o_P(f) permanent classes have
  abs(-(log M)/L-I(q clipped to D))<eps at every member.
  With one vote per class, q, the first label W of L16150
  and -(log M)/L tend empirically in probability to U,W,I(U)
  for U uniform on D independent of the natural W law.
  Thus for 0<a<1 the number of classes of mass >=2^(-aL)
  divided by f tends in probability to 2 sqrt(gamma/pi)
  times the length of {I<=a}. Each fixed interior position
  within any fixed tolerance admits a whole class of the
  lower deviation size carrying any fixed positive-mass
  mark invariant off a finite set. Both extrema and the
  deviations hold for h replaced by first passage to [1,R]
  when R>=f^d, d>1/eta, log R=o(L), eta from landing_label_tail.
  At a fixed finite target of positive visiting density the
  earliest time also has this asymptotic, and some visitor
  attains the lower estimate for the late extreme.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L16096, L16150]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16151_sizes_and_dates_of_classes

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16151_sizes_and_dates_of_classes/_proof|_proof]]: Bound the total mass of each first contraction
date and obtain single class lower bounds from
strict arrivals. Restrict the resulting class law
to a positive-probability mark.

[[theory/models_computation/tao_power_rate/L16151_sizes_and_dates_of_classes/evidence/_index|evidence/]]: Enumerate complete small octaves, count strict arrivals
within permanent classes and test the entropy bound and
passage comparison using integers.

***

**The rate for the distribution over starts also gives
the logarithmic size of almost every permanent class,
counting each class once.**

## Statement

Assume the rational Subspace Theorem at $\infty,2,3$.
Use $T(2x)=x$, $T(2x+1)=3x+2$ on positive integers and
let $J_t$ count odd departures before date $t$. Use
binary logs. With $H$ binary entropy set
$$
 \theta=\log 3,\quad \gamma=1-\theta/2,\quad
 \beta=\gamma/\theta,\quad C=(1-\theta p_*)^{-1},
$$
where $p_*\in(1/2,1/\theta)$ solves $H(p_*)=\theta p_*$.
For $0\le p\le p_*$ put
$$
       z(p)=\frac{p-1/2}{1-\theta p},\qquad
       I(z(p))=\frac{1-H(p)}{1-\theta p}.
$$
Put $D=[z(0),z(p_*)]$ and $I=+\infty$ off $D$.
Write $\widehat z$ for projection onto $D$.

Let $b,L$ be positive integers with
$$
 b\to\infty,\qquad \limsup L/b<142/(95 C),\qquad
 B=b-L,\qquad f=L/\sqrt B\to\infty.
$$
Sample $x$ uniformly among the integers in
$[2^b,2^{b+1})$. Take $\mathcal W=[x,x+2^L)\cap\mathbb Z$.
The permanent class of $y\in\mathcal W$ consists of
those starts in $\mathcal W$ agreeing with $y$ in site
and cumulative count at some common date. Let $M(y)$
be its fraction of the window. Let $h$ be the first
date minimizing $2^{t/16}T^t y$ and $\tau$ the first
$t$ with $t-\theta J_t(y)\ge L$. Put
$$
             q_y=\beta\,\frac{h-b/\gamma}{L},\qquad
             q'_y=\beta\left(\frac{\tau}{L}-\frac1\gamma\right).
$$
Use arbitrary values of $q'$ on windows with any missing
contraction. Their probability tends to zero.

**(a) Equal votes per start.** For the empirical probability
law $\nu$ of either coordinate, each fixed closed $E$,
open $G$ and $\epsilon>0$, with probability tending to one
$$
       \nu(E)\le 2^{-L(\inf_E I-\epsilon)},\qquad
       \nu(G)\ge 2^{-L(\inf_G I+\epsilon)}.                    \tag{1}
$$
An infinite infimum gives zero. The support converges
to $D$ in Hausdorff distance in probability.

**(b) Equal votes per class.** For each $\epsilon>0$,
all but $o_{\Pr}(f)$ classes satisfy at every member
$$
            \left|-\frac{\log M(y)}L-I(\widehat q_y)\right|
                                      <\epsilon.               \tag{2}
$$
Take any fixed finite set $F$ of positive integers.
Let $W$ be the first site in $F$ or in $\{x:h(x)=0\}$,
including date zero. With one arbitrary representative
per class, the empirical probability law of
$(q_y,W(y),-\log M(y)/L)$ tends weakly in probability
to the law of $(U,W_*,I(U))$, with $U$ uniform on $D$
and $W_*$ independent of $U$ with the natural limiting
law of the label on positive integers. Thus for $0<a<1$
the number of classes of mass at least $2^{-aL}$ divided
by $f$ tends in probability to
$$
          2\sqrt{\gamma/\pi}\,|\{z:I(z)\le a\}|,                \tag{3}
$$
using length on the right.

**(c) Specifying a mark.** Let $g$ be any fixed function
of positive integers with $g(Ty)=g(y)$ outside a finite
set. Fix a value of positive natural probability.
For each fixed interior $z$ of $D$ and $\epsilon>0$,
with probability tending to one there is a permanent
class of mass at least $2^{-L(I(z)+\epsilon)}$ whose
members all have the given value, a common minimizing
date and site, and both coordinates within $\epsilon$
of $z$. If the value specifies a positive-probability
first hit label in a fixed finite set, the first hit
date can also be used in place of $h$ in this conclusion.

**(d) Extreme dates.** Over the window,
$$
 \begin{aligned}
 \min h &= b/\gamma+(1-1/\gamma)L+o_{\Pr}(L),\\
 \max h &= b/\gamma+(C-1/\gamma)L+o_{\Pr}(L).
 \end{aligned}                                                 \tag{4}
$$
For $R=R_b\ge f^d$ with fixed $d>1/\eta$ and
$\log R=o(L)$, every start visits $[1,R]$ with
probability tending to one. Here $\eta$ is from
`landing_label_tail` of the paper. The first passage
times to this set satisfy (4) and give (1) and the
same support limit when used in place of $h$.

For any fixed finite set of positive visiting density
the first line of (4) holds for the earliest first hit
in the window. For every fixed $\epsilon>0$, with
probability tending to one some visitor has first hit
date at least $b/\gamma+(C-1/\gamma-\epsilon)L$.

## What it says

For a typical class with position near $z$, the
fraction of the window in that class is on the
exponential scale $2^{-LI(z)}$. A whole such class
can be found for each prescribed positive-mass mark
and fixed interior position to fixed accuracy.

## What it does not give

The error in (2) concerns a fraction of classes,
without weighting by their masses. The theorem gives
no matching upper bound for the latest first hit of
a fixed finite set. It permits permanent avoidance
of that set by other starts.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L16096_entropy_of_counted_classes/_index|L16096(e)]]
gives the rate for odd counts at a specified
date. L16150 gives the empirical positions and marks
of the permanent classes. Here the rate applies to
the class masses individually up to a vanishing
fraction of exceptions, and to dates of actual
passages into growing initial intervals. These are
comparisons within the corpus.

## Standing

A GPT-6 card author derived the estimates from the
working arguments on sizes and extreme times in
growing windows. This is an author record.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L16096_entropy_of_counted_classes/_proof|L16096, proof (6) and its extension]]
bounds upper count tails in a translated sample.
[[theory/models_computation/tao_power_rate/L16150_marks_of_growing_windows/_index|L16150]]
gives class counts, marks and uniform dates. Its
proof supplies the interior classes and their strict
arrivals. These inputs use the rational Subspace
Theorem for fixed forms in each fixed dimension at
least two at $\infty,2,3$, via
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|Corvaja and Zannier, p. 741]]
and [[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|Evertse and Ferretti (1.1)]].
The statements were checked in the library. The proofs
are assumed.

## How to verify

In the [proof](_proof.md) check the uniform upper bound
at every first contraction, then the distinction between
members supplied by strict arrivals and all members.
Run the [finite checks](evidence/_index.md).

## Roadmap

The conclusions are proved with the stated inputs.
The order of the latest visit to a fixed finite target
remains undetermined here.
