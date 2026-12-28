---
name: theory/models_computation/tao_power_rate/L16088_counting_by_shortcut_lead
desc: |
  In an escaping component, the largest shortcut lead at
  each odd level determines a counting exponent. Below the
  critical slope it gives a count at every scale and determines
  whether the exponent converges.
tags: []
sources: []
id: L16088
statement: |
  Use T(2v)=v, T(2v+1)=3v+2 on positive integers, J_t the odd
  count before shortcut date t. Fix a unit o (prime to six)
  with T^n o tending to infinity. For every x meeting o by
  T^t x=T^n o write k(x)=n-t, j(x)=J_n(o)-J_t(x).
  Put K_i=max k(x) over units at j=i. Use binary logs,
  theta=log 3, Delta=limsup_(i to infinity) K_i/i in [1,theta].
  For fixed integer q, C_q(X) counts x<=2^X in this component
  with k>=q. C_q^* counts its units and A_q^* its units with
  k=q. Write f(p)=H_2(p)-theta p with binary entropy.
  For T0,D>=0 let E(T0,D) maximize t f(p) over 0<=t<=T0,
  1/4<=p<=1/2, t(1-theta p)<=D. Set E=0 for a negative input.
  If Delta<theta, log C_q and log C_q^* both equal
  max_(i>=1) E(K_i-q,X-theta i+K_i)+o(X).
  Let p in [1/3,1/2] solve 3p(1-p)^(Delta-1)=1,
  L=Delta f(p)/(theta(1-Delta p)), z=theta(1-Delta p).
  For every Q with A_q^*<=Q<=C_q,
  limsup log Q(X)/X=L, also for Delta=theta.
  For Delta<theta this quotient converges iff K_i/i converges.
  In that case of Delta<theta, along any sequence with
  log C_q(X)/X tending to L and for each fixed epsilon>0,
  all but a fraction O(2^(-c X)) of C_q(X) for some c>0 have
  |i-X/z|+|K_i-Delta i|+|t-Delta i|+|r-pt|<epsilon X,
  where t is time to the least future site y including time
  zero, i=j(y), and r=J_t(x). The same holds taking y to
  minimize A(u)=lim_h 2^h 3^(-J_h(u)) T^h u along that orbit.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L14148, L15489]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16088_counting_by_shortcut_lead

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16088_counting_by_shortcut_lead/_proof|_proof]]: Count possible least future sites, then bound inverse segments
by a family of linear functions of time and log size. Equality
singles out the level and the two times. Unit arrivals attain
the required exponents.

[[theory/models_computation/tao_power_rate/L16088_counting_by_shortcut_lead/evidence/_index|evidence/]]: Trace finite inverse segments, cut at each kind of minimum,
and maximize the exponent on integer rows with exact arithmetic.

***

**The largest leads on successive odd levels determine how
many starts can meet an escaping orbit using a given saving
in shortcut time.**

## Statement

Use $T(2v)=v$, $T(2v+1)=3v+2$ on positive integers. Write
$J_t(x)$ for the number of odd departures at dates $0$ through
$t-1$. Call a positive integer prime to six a unit. Fix a unit
$o$ with $T^n o\to\infty$. Its component consists of all $x$
such that $T^t x=T^n o$ for some $t,n\ge0$. At any such meeting
put
$$
 k(x)=n-t,\qquad j(x)=J_n(o)-J_t(x).
$$
Call $k$ the lead and $j$ the odd level. Both are signed integers.
Use binary logarithms and put
$$
 K_i=\max_{x\ \mathrm{unit},\ j(x)=i} k(x),\qquad
 \theta=\log 3,\qquad \Delta=\limsup_{i\to\infty}K_i/i .
$$
These labels and maxima are well defined for all integer levels,
and $1\le\Delta\le\theta$.

Fix an integer $q$. Among the starts in this component up to
$2^X$, let $C_q(X)$ count those with $k\ge q$, $C_q^*(X)$
the units with $k\ge q$, and $A_q^*(X)$ the units with $k=q$.

**Count at each scale.** For binary entropy $H_2$ put
$f(p)=H_2(p)-\theta p$. For $U,D\ge0$ define
$$
 E(U,D)=\max\{t f(p):0\le t\le U,\quad
            1/4\le p\le1/2,\quad t(1-\theta p)\le D\},
$$
with real $t,p$. Set $E=0$ if either argument is negative.
If $\Delta<\theta$, then for $C=C_q$ and for $C=C_q^*$,
$$
 \log C(X)=\max_{i\ge1} E(K_i-q,X-\theta i+K_i)+o(X).
 \tag{1}
$$

**Exponent and convergence.** Let $p\in[1/3,1/2]$ be the
unique solution of
$$
 3p(1-p)^{\Delta-1}=1,\qquad
 z=\theta(1-\Delta p),\qquad L=\Delta f(p)/z .
$$
Every function $Q$ satisfying
$A_q^*\le Q\le C_q$ has
$$
 \limsup_{X\to\infty}\frac{\log Q(X)}X=L .                    \tag{2}
$$
This includes $\Delta=\theta$. For $\Delta<\theta$,
$$
 \frac{\log Q(X)}X\text{ converges as }X\to\infty
 \quad\Longleftrightarrow\quad K_i/i\text{ converges as }i\to\infty .
 \tag{3}
$$

**Concentration.** Suppose $\Delta<\theta$ and take any sequence
$X\to\infty$ with $\log C_q(X)/X\to L$. For a start counted by
$C_q$, let $t$ be the time to the least value $y$ on its
forward orbit, allowing time zero. Put $i=j(y)$ and $r=J_t(x)$.
For each $\epsilon>0$, all but a fraction $O(2^{-cX})$ of the
count for some $c>0$ satisfy
$$
 |i-X/z|+|K_i-\Delta i|+|t-\Delta i|+|r-pt|<\epsilon X.
 \tag{4}
$$
The same conclusion holds if $y$ instead minimizes the
completed height
$$
 A(u)=\lim_{h\to\infty}2^h3^{-J_h(u)}T^h u
$$
along that orbit, with $t,i,r$ defined using this choice.

Estimates are for fixed $o,q$, with $c$ also allowed to
depend on $\epsilon$.

## What it says

A positive $q$ requires the counted paths to save at least $q$
steps to a meeting. The two arguments in (1) are the time and
the logarithmic size available for inverse paths from level $i$.
The exponent runs from $\log_3(3/2)$ at $\Delta=1$ to one at
$\Delta=\theta$. Restricting to a single lead and to units
still gives the upper exponent, even if the level maxima grow
irregularly.

## What it does not give

No escape is exhibited or excluded. Formula (1) does not count
the single lead $k=q$ alone. At the critical slope the argument
for the reverse implication in (3) loses control of the number
of relevant levels. An exponent of one gives no positive
density conclusion.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L15343_critical_records_in_every_escaping_component/_index|L15343]]
uses the maximum shortcut labels to characterize zero lower
density of winning odd levels.
[[theory/models_computation/tao_power_rate/L15489_counting_one_odd_level_on_escape/_index|L15489]]
fixes the difference of odd counts and allows arbitrary
differences of durations. Here we impose a lower bound or an
equality on the difference of durations and allow the difference
of odd counts to vary. This gives (1) and the two directions in
(3), with the concentration in (4).
[[theory/models_computation/tao_power_rate/L15548_nonintegral_sites_of_a_dyadic_lift/_index|L15548]]
counts nonintegral sites of a specified dyadic lift under its
finiteness hypothesis. This comparison concerns the stated
results only. No outside priority claim is made.

## Standing

Proved at tier 0. The counting question and the argument using
level maxima come from a working text. The GPT-6 card author
read the argument, derived the proof for integer components
using ordinary minima and a family of linear upper bounds, and
checked finite examples. No independent verification record is
filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.** The [proof](_proof.md) uses the uniform
inverse count in display (3) of the proof of
[[theory/models_computation/tao_power_rate/L15489_counting_one_odd_level_on_escape/_index|L15489]]
at each fixed tilt in $(0,1]$. It uses the existence part of
[[theory/models_computation/tao_power_rate/L14148_prescribing_the_odd_departure_profile/_index|L14148]]
at a constant profile for the matching lower bounds at unit
targets. Both are taken at their stated scope. Their proofs
are not rederived here.

## How to verify

In the [proof](_proof.md) check the count of least sites with
fixed labels, the direction of the rounding in (1), and the
equality conditions for the linear bound at the tilt selected
by $\Delta$. Run the [finite checks](evidence/_index.md) for
inverse segments and the maximum defining $E$.

## Roadmap

The conditional counting statements are complete. A reverse
criterion for convergence at the critical slope would require
another estimate there.
