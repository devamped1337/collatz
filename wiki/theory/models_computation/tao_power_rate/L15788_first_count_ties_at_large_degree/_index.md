---
name: theory/models_computation/tao_power_rate/L15788_first_count_ties_at_large_degree
desc: |
  At large initial count gaps the excess distance tends
  to a common constant for shifts of bounded exponential
  height. The probability of an early count tie has the
  same leading term for every shift, without a height bound.
tags: []
sources:
  - "P. Corvaja and U. Zannier, On the length of the continued fraction for values of quotients of power sums, J. Théor. Nombres Bordeaux 17 (2005), 737–748, finite-place rational Subspace Theorem on p. 741"
id: L15788
statement: |
  Use T(2x)=x, T(2x+1)=3x+2 on Z_2. For U Haar, d a
  nonnegative integer and r=z/3^b reduced (b=0 for zero)
  put V=3^d U+r, D_t=d+J_t(V)-J_t(U) with J_t counting odd
  departures before t. Put L_t(d,r)=E abs(D_t), L=lim L_t.
  For integer 0<=h<=d let K_(d,h)(r) be the law of
  T^t V-3^h T^t U on first reaching D_t=h, allowing t=0.
  (a) There are laws nu_h on strictly negative integers
  with nu_g K_(g,h)=nu_h for g>=h, kappa=E_(w~nu_0)L(0,w)
  finite and >=1. For each fixed C>0, some c>0, uniformly
  for abs(r)<=2^(Cd), b<=Cd, the total variation distance
  from K_(d,h)(r) to nu_h is O_C(exp(-c(sqrt d-sqrt h)))
  and L-d=kappa+O_C(exp(-c sqrt d)).
  In (b)-(d) take d to infinity and n a positive integer
  with c_0 ln d<=lambda=d^2/n<=d^(1/3-eta), c_0>0 and
  0<eta<1/3 fixed. Write P=exp(-lambda)/sqrt(pi lambda),
  G=d P/(2 lambda), E=1/lambda+d^(-eta/4),
  gamma=1-(log_2 3)/2, N(r)=max(log_2(max(1,abs(r)))/gamma,2b).
  (b) Uniformly for all r, the first tie tau=min{t:D_t=0}
  satisfies Pr(tau<=n)=P(1+O(E)). Given a tie by n,
  lambda(n-tau)/n tends in law to a mean-one exponential.
  Also 0<=L_n-d<=G(1+O(E)).
  (c) Uniformly on N(r)<=n,
  -o(G)<=L-d-kappa<=G(1+O(E)).
  (d) Assume the finite-place rational Subspace Theorem at
  infinity, two and three. If n=ceil N(r), L-d-kappa is
  at least a positive constant times (n/lambda)^(1/4) P.
  If N(r)>=2n, L-d is at least a positive constant times
  n^(1/4) P. Both constants are uniform in the shifts.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L14135, L14401, L15785]
created: 2026-12-27T03:28:03Z
updated: 2026-12-27T03:28:03Z
---

# theory/models_computation/tao_power_rate/L15788_first_count_ties_at_large_degree

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15788_first_count_ties_at_large_degree/_proof|_proof]]: Compare descents after exposing a linear number of
bits. Tilt the signs of the count changes to control
their clock even on the rare event of an early tie.

[[theory/models_computation/tao_power_rate/L15788_first_count_ties_at_large_degree/evidence/_index|evidence/]]: Check both upper word residues, restart the finite
excess on fresh suffixes and count walk crossings.

***

**Two paths can first tie in adjusted odd count while
their sites are still far apart.** Even for shifts of
unbounded height the probability of such a count tie
by an early deadline has a uniform relative estimate.
The distance after a tie depends on the remaining shift.

## Statement

Use $T(2x)=x$, $T(2x+1)=3x+2$ on $\mathbb Z_2$ and
count odd departures before date $t$ by $J_t$. For
Haar $U$, integer $d\ge0$ and $r=z/3^b\in\mathbb Z[1/3]$
in lowest terms ($b=0$ at zero), write
$$
 \begin{split}
 V&=3^dU+r,\qquad D_t=d+J_t(V)-J_t(U),\\
 L_t(d,r)&=\mathbb E|D_t|,\qquad L(d,r)=\lim_t L_t(d,r),\\
 \tau_h&=\min\{t\ge0:D_t=h\},\qquad \tau=\tau_0 .
 \end{split}
$$
For integers $0\le h\le d$ let $K_{d,h}(r)$ be the law
of $T^{\tau_h} V-3^h T^{\tau_h}U$ on $\mathbb Z[1/3]$.

**(a) Descent.** There are probability measures $\nu_h$
on the strictly negative integers, consistent in that
$\nu_g K_{g,h}=\nu_h$ for $g\ge h$. Put
$\kappa=\int L(0,w)\,d\nu_0(w)$. Then $1\le\kappa<\infty$.
For each $C>0$ some $c=c(C)>0$ gives, uniformly on
$|r|\le2^{Cd}$ and $b\le Cd$,
$$
 \begin{split}
 \|K_{d,h}(r)-\nu_h\|_{\rm TV}&\ll_C e^{-c(\sqrt d-\sqrt h)},\\
 L(d,r)-d&=\kappa+O_C(e^{-c\sqrt d}).
 \end{split}
$$

In the rest take $d\to\infty$ and a positive integer
$n$ with $c_0\ln d\le\lambda=d^2/n\le d^{1/3-\eta}$
for fixed $c_0>0$, $0<\eta<1/3$. Put
$$
 \begin{split}
 P=P_d(n)&=\frac{e^{-\lambda}}{\sqrt{\pi\lambda}},
 \qquad G=G_d(n)=\frac{dP}{2\lambda},\qquad
 E=\lambda^{-1}+d^{-\eta/4},\\
 \gamma&=1-\tfrac12\log_2 3,\qquad
 N(r)=\max(\gamma^{-1}\log_2\max(1,|r|),2b).
 \end{split}
$$

**(b) Early ties.** Uniformly for every $r$,
$$
 \Pr(\tau\le n)=P(1+O(E)),\qquad
 0\le L_n(d,r)-d\le G(1+O(E)).
$$
Given $\tau\le n$, the variable $\lambda(n-\tau)/n$
converges in law to a mean-one exponential, also for
varying shifts.

**(c) Inside the height bound.** Uniformly on $N(r)\le n$,
$$
 -o(G)\le L(d,r)-d-\kappa\le G(1+O(E)).
$$

**(d) Lower bounds.** Assume the finite-place rational
Subspace Theorem at infinity, two and three. Uniformly
in the indicated ranges,
$$
 \begin{array}{ll}
 L(d,r)-d-\kappa\gg(n/\lambda)^{1/4} P & (n=\lceil N(r)\rceil),\\
 L(d,r)-d\gg n^{1/4}P & (N(r)\ge2n).
 \end{array}
$$
The thresholds in (d) need not be effective.

## What it says

A large gap loses its initial shift on descent through
many square root scales. On the shorter time interval
in (b), the count changes at about half the dates up
to the first tie, even at the relative precision
needed to measure that rare event.

## What it does not give

A count tie does not require equal sites. The kernel
at a finite entrance can still give a nonintegral
intercept. Part (c) is an upper estimate with a
one-sided error below the constant, and gives no
matching lower term of order $G$ for every shift.
There is no rare-event transfer to individual positive
starts or conclusion on cycles or escape.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14682_coalescence_metric_on_the_affine_group/_index|L14682]]
provides the rational affine framework.
[[theory/models_computation/tao_power_rate/L14685_coalescence_metric_is_not_hyperbolic/_index|L14685(b)]]
bounds the excess by a constant on the integral range
$d\ge17\ln(2+|r|/(1+3^d))$.
[[theory/models_computation/tao_power_rate/L15408_shortest_affine_pairs_and_neighbor_bias/_index|L15408]]
gives the lower bound $L(d,r)\ge d+L(1,1)-1$
for $d\ge1$. Part (a) identifies a limiting
correction and the law of the intercept producing it.

The paper after the pair chain lemma T2 cites
*Sharp synchronization tails for growing blocks of
Collatz trajectories*, Lemmas 3 and 4, for a first
tie law and intercept bounds with integral shifts.
This comparison uses the paper's account only.
The deadline comparison of
[[theory/models_computation/tao_power_rate/L15406_growth_of_the_affine_coalescence_metric/_index|L15406]]
uses bounded $d/\sqrt n$ and asks for agreement in
site and adjusted count. Here $d/\sqrt n$ diverges.
The proof estimates the count alone to relative
precision, then uses the size of the remaining
intercept to bound the excess. The comparisons
cover the internal ledger on count gaps, first
ties, affine distance and deadlines. No literature
search was made for priority.

## Standing

Proved at tier 0 with the stated input in (d),
recorded by Plasma AI. The working proof *Descent
of a counted pair from a large gap* supplies the
contraction. *Descent audit and a rare disagreement
law for integer intervals* checks its equation (7),
including the rational restart and the stopped
integrability argument. *Rare first ties and a sharp
envelope for far separated counts* supplies the
clock and height estimates. *Audit of rare first
ties and transfer to counted meetings* checks
equations (1) through (12) there with the translated
residue used in (8) of this proof. The readings
concern the source arguments. The source records do
not establish the models or independence of those
readers. The card author (GPT-6) reconstructed the
proof, including the passage from contraction to
(a) and the two residual estimates. The inputs below were
read at the indicated scope and used as given.
No formal proof or independent verification record
is claimed.

A separate GPT-6.3 Astra reader, independent of the source
and card authors, reconstructed the descent contraction,
rational restart, rare ties and both height estimates from
the working proofs at the stated inputs.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
at tier 0 bounds the failure of counted meeting
for the two upper inputs.
[[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_index|L14401, proof section 1]]
at tier 0 bounds the excess after an integral restart.
Section 1 derives the bound on holding at a nonzero
gap in the pair chain lemma T2(vi) of the paper's
two paths with common bits argument.

For (d) alone
[[theory/models_computation/tao_power_rate/L15785_finite_time_separation_of_affine_paths/_index|L15785(a)]]
at tier 0 gives the quarter power lower bound on
translation cost. It imports the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
as stated by Corvaja and Zannier on printed page
741. The forms in the application are fixed over
the rationals in fixed dimension at infinity, two
and three. The library checked the statement against
the page image. The theorem is assumed.

## How to verify

In the [[theory/models_computation/tao_power_rate/L15788_first_count_ties_at_large_degree/_proof|proof]]
check uniformity of (6) in the target level, both
residues in (8), the tilt on unused signs in (11),
and the lower error in (14). The
[[theory/models_computation/tao_power_rate/L15788_first_count_ties_at_large_degree/evidence/_index|finite checks]]
test the intercept formulas, restart and walk estimates.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15788_first_count_ties_at_large_degree/evidence/main.py
~~~

## Roadmap

How small can $L(d,r)-d-\kappa$ be at the exact
boundary $n=\lceil N(r)\rceil$? A sharper bound
would measure how much a sparse exceptional family
can save at that boundary.
