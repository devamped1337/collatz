---
name: theory/models_computation/tao_power_rate/L16025_single_products_at_moving_odd_counts
desc: |
  A signed product of two neighboring length increments has a
  uniform formula across the arrival window. At late odd counts
  even one product tests universal visitation. At the center its
  scaled mean stays positive even under universal visitation.
  The result assumes the rational Subspace Theorem.
tags: []
sources:
- Evertse and Ferretti, A further improvement of the Quantitative Subspace Theorem, Annals of Mathematics 177 (2013), 513-590, equation (1.1).
id: L16025
statement: |
  Assume the finite-place rational Subspace Theorem at infinity,
  2 and 3. Take positive integers, T(2u)=u, T(2u+1)=3u+2,
  binary logs, J_t the odd count before date t, R(y)=3y+2^v_2(y),
  L_j(y)=floor(log R^j(y)), b_j=2+L_j-L_(j+1), B_j=(b_j,b_(j+2)).
  Take x uniform on integers in [X,2X). Write P_j for the
  product of the two coordinates of B_j(x)-B_j(x+1).
  Set B=log X, theta=log 3, c=2-theta, N=floor(2B/c),
  delta=1-2c, s=B+j theta, xi=c(j-N/2)/sqrt(N).
  Put C0=2/sqrt(pi) times the limiting fair mean absolute
  odd-count gap of neighbors, finite and positive. The types
  H,C,E (hits of one, other eventual cycles, escape) have
  natural masses d,p,e, positive for each nonempty type.
  U(t) is the pair of indicators of fractional parts below c
  at t,t+delta. Draw D(t) by natural component mass, with 00
  on H, on each other cycle the pair B_0 at uniform cyclic
  odd site, on E the pair U(t+u) with u from the limiting
  escape law of log(R^j(y)/(3^j y)) at j=infinity on octaves.
  For fixed continuous complex w on [1,2] and fixed g on
  ordered pairs of bit pairs vanishing on the diagonal let
  G_DD(t) average g on two independent D(t), G_UD(t) on
  U(t),D(t) in random fair order. Write Wf(s)=integral_1^2
  w(z) f(s+log z) dz. With phi,Phi standard normal density
  and cdf put S=sqrt(pi) phi(xi), A=Phi(sqrt(2) xi)-S Phi(xi).
  Uniformly for deterministic integers j>=0 as X tends to
  infinity, sqrt(N) E[w(x/X)g(B_j(x),B_j(x+1))] equals
  C0 (A W G_DD(s)+S W G_UD(s))+o(1).
  For w=1, sqrt(N) E P_j >= (5/27) C0 d (2A(1-d)+S)-o(1),
  E abs(P_j) <= (37/13) E P_j+o(1/sqrt(N)).
  For xi tending to positive infinity append to each B_j
  the tag E,H,C according as L_j-B-j theta is at most
  sqrt(j-N/2), at least c(j-N/2)/2, or between. The same
  formula with A=1, S=0 holds for g vanishing on equal
  tagged pairs, appending the drawn type to D(t).
  Then E P_j >= (5/27) pi_X-o(1/sqrt(N)), where pi_X is
  the chance exactly one neighbor hits one. Universal
  visitation is equivalent to liminf sqrt(N) E P_j<=0 and
  to sqrt(N) E abs(P_j) tending to zero, separately.
  [map: shortcut T and odd-return map R]
status: proved
tier: 0
depends_on: [L13795, L15409, L15410, L15412]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16025_single_products_at_moving_odd_counts

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16025_single_products_at_moving_odd_counts/_proof|_proof]]: Retain both clocks on permanent disagreement. The arrival
counts select the early and late readings. An exact
subdivision of the starting angle bounds cancellation
without a numerical cutoff on escape corrections.

[[theory/models_computation/tao_power_rate/L16025_single_products_at_moving_odd_counts/evidence/_index|evidence/]]: Recompute the angular breakpoints and all pairs of cuts.
Check the cyclic bit counts and the small starts exactly.
Compare the two arrival probabilities with quadrature.

***

**A single product at lag two tests whether all positive
starts visit one, provided the reading is sufficiently late.**

## Statement

Assume the finite-place rational Subspace Theorem at infinity,
two, and three. Use binary logarithms. On positive integers
let $T(2u)=u$, $T(2u+1)=3u+2$, and let $J_t(y)$ count odd
departures before date $t$ from $y$. With $v_2$ the exponent
of two put
$$
 \begin{aligned}
 R(y)&=3y+2^{v_2(y)},& L_j(y)&=\lfloor\log R^j(y)\rfloor,\\
 b_j(y)&=2+L_j(y)-L_{j+1}(y),& B_j(y)&=(b_j(y),b_{j+2}(y)).
 \end{aligned}
$$
Take $x$ uniform on the integers in $[X,2X)$ and write
$$
 V_j=b_j(x)-b_j(x+1),\qquad P_j=V_jV_{j+2}.
$$
Set
$$
 \begin{gathered}
 \theta=\log 3,\qquad c=2-\theta,\qquad \delta=1-2c,\qquad
 B=\log X,\qquad N=\lfloor 2B/c\rfloor,\\
 \Delta=j-N/2,\qquad \xi=c\Delta/\sqrt N,\qquad s=B+j\theta,\\
 C_0=\frac{2}{\sqrt\pi}\lim_{t\to\infty}
       \mathbb E|J_t(v+1)-J_t(v)|,
 \end{gathered}
$$
with $v$ uniform from one through $2^t$. This constant exists
and belongs to $(0,\infty)$.

### The two possible readings

Components under meeting at arbitrary dates have positive
natural densities summing to one. Use types $H,C,E$ for
visits to one, eventual membership in another cycle, and
escape, respectively, of masses $d,p,e$. Escape means no
repeated site. Write $\mu$ for the weak limit on the octave
of the distribution restricted to escapes of
$$
 F_\infty(y)=\lim_{i\to\infty}\log\frac{R^i(y)}{3^i y}.
$$
It exists, has compact support, and has mass $e$.

For a common angle $t$ modulo one the early reading is
$$
 U(t)=\big(\mathbf1_{\{\{t\}<c\}},\mathbf1_{\{\{t+\delta\}<c\}}\big).
$$
Here inner braces denote fractional parts. For the late
reading $D(t)$ combine the following three measures.

* Assign mass $d$ to $00$.
* For each extra cycle $C'$ use its basin mass $d_{C'}$
  times the law of $B_0(y)$ at a uniform odd site on it.
* Add the image of $\mu$ by $u\mapsto U(t+u)$.

For a fixed complex function $g$ on ordered pairs of bit
pairs vanishing on equal arguments, write $G_{DD}(t)$ for
its mean on two independent draws of $D(t)$. Write $G_{UD}(t)$
for its mean on $U(t)$ and a draw of $D(t)$ in fair random
order. For a fixed continuous complex weight $w$ on $[1,2]$
put
$$
 (W_w f)(s)=\int_1^2 w(z) f(s+\log z)\,dz.
$$

### Across the arrival window

With $\phi,\Phi$ the standard normal density and distribution
function put
$$
 S(\xi)=\sqrt\pi\,\phi(\xi),\qquad
 A(\xi)=\Phi(\sqrt2\,\xi)-S(\xi)\Phi(\xi).
$$
Uniformly over deterministic integers $j\ge0$ as $X\to\infty$,
$$
 \begin{aligned}
 &\sqrt N\,\mathbb E\big[w(x/X)g(B_j(x),B_j(x+1))\big]\\
 &\quad=C_0\big(A(\xi) W_w G_{DD}(s)
               +S(\xi) W_w G_{UD}(s)\big)+o(1).
 \end{aligned}                                                        \tag{1}
$$
In particular this gives both sign probabilities of $P_j$.
Uniformly in the same range,
$$
 \begin{aligned}
 \sqrt N\,\mathbb E P_j
    &\ge \frac5{27}C_0d\big(2A(\xi)(1-d)+S(\xi)\big)-o(1),\\
 \sqrt N\,\mathbb E|P_j|&\le \frac{37}{13}\sqrt N\,\mathbb E P_j+o(1).
 \end{aligned}                                                        \tag{2}
$$

### Late readings

Suppose $\xi\to+\infty$. Put $u_j(y)=L_j(y)-B-j\theta$ and set
$$
 K_j(y)=
 \begin{cases}
 E & u_j(y)\le\sqrt\Delta,\\
 H & u_j(y)\ge c\Delta/2,\\
 C & \text{otherwise}.
 \end{cases}
$$
These ranges are disjoint for large $X$. Then (1) holds with
$A=1$, $S=0$ also when appending $K_j$ to each observed pair
and its type to each draw of $D$, for any fixed $g$ vanishing
on equal **tagged** pairs.

Let $\pi_X$ be the probability that exactly one of $x,x+1$
visits one. Then
$$
 \sqrt N\,\pi_X\to 2C_0 d(1-d),\qquad
 \mathbb E P_j\ge \frac5{27}\pi_X-o(N^{-1/2}).
$$
For every such choice of $j$, universal visitation is
equivalent to each of
$$
 \liminf_X\sqrt N\,\mathbb E P_j\le0,\qquad
 \sqrt N\,\mathbb E|P_j|\longrightarrow0.                          \tag{3}
$$

## What it says

The final product inside the first $N$ bits, at $j=N-3$,
suffices in (3). At any finite limiting value of $\xi$ the
scaled signed mean has strictly positive lower limit even if
all starts reach one. Mixed arrivals give the term with $S$.
The two early readings agree because they use the same angle.

## What it does not give

The test does not bound the scaled late mean by a quantity
tending to zero. The approximation has an absolute error.
It gives no relative error uniform in the mass of an
individual cycle or its period.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L15413_binary_length_variation/_index|L15413]]
gives moments of length differences.
[[theory/models_computation/tao_power_rate/L15487_differences_of_neighboring_binary_lengths/_index|L15487]]
studies increments of their ordered positive parts and
tests based on the plateau at one.
[[theory/models_computation/tao_power_rate/L16009_five_late_products_of_length_differences/_index|L16009]]
controls a window of five signed products by restrictions on
both bit strings. Here the rows keep their original order.
Their joint phases give the sign law for one product through
the transition and the late test from just this product.

**The search behind "new".** The comparison covers the
claim ledger and the local chapter on neighboring lengths,
phases, lag two, and signed products, together with the first
two parts of the paper. No outside priority is asserted.

## Standing

Recorded by the author. Working texts supplied the product,
the moving-count formula, and the length tags. A separate
GPT-6 reader examined the late product and the scope of a
joint phase comparison. The reader was distinct from the
card author and discussed inputs with that author.
Independence from the working authors is unconfirmed.
The card author (GPT-6) derived the transfer from the joint
count and label laws below, the truncations, and the angular
estimates, including a finite subdivision for two free marks.
The cited results are taken at the indicated statements and
proof steps. No independent verification record is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
This focused reading confers no tier.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L15409_permanent_disagreement_at_all_shifts/_index|L15409]]
supplies the label distributions and the allowed clock
quotients. [[theory/models_computation/tao_power_rate/L15410_oriented_splits_and_lifetimes/_index|L15410]]
gives their joint law with the oriented split, the survival
mass, and the count gap.
[[theory/models_computation/tao_power_rate/L15412_arrival_times_and_meeting_lags/_index|L15412]]
adds the count sum, bounded visits, cycle entry, and the
early count bound. These integer comparisons use the
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|finite-place Subspace Theorem, Evertse and Ferretti (1.1)]]
over $\mathbb Q$ at infinity, two, and three, in fixed
dimensions at least two, with coordinate forms except for
one sum at two and $\epsilon=1/12$. The library checked the
statement. The published proof was not rederived.
[[theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound/_index|L13795]]
gives positive density in every component using no prescribed
trits. No numerical escape bound is used.

## How to verify

In the [proof](_proof.md) check the earlier cutoff in
Section 2, the two clock projections, the common angle,
and the normalizing factor in the split integral. The
[finite checks](evidence/_index.md) cover the small odd
sites, growth comparisons, cyclic patterns, and the
angular subdivision including coincident cuts.

## Roadmap

It would suffice to prove either small-order condition in
(3). A bound at the center alone would have to account for
the mixed arrivals in (1).
