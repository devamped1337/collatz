---
name: theory/models_computation/tao_power_rate/L16107_odd_flow_costs/_proof
desc: |
  Test high visitor weights on a short part of one odd level.
  Predict an inverse run from its first large weight to pay for
  many thresholds at one stopping time. Construct bounded costs
  by restricting the ray law and paying future deficits.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16107_odd_flow_costs/_proof

***

We prove [[theory/models_computation/tao_power_rate/L16107_odd_flow_costs/_index|L16107]]. The main distinction is between
the cost on each fixed level and the cost on a cut whose depth
may depend on the ray. In the latter problem a quadratic cost
requires a stopping rule that works at many thresholds at once.

## 1. Reciprocal rows and the budget

Use $w(y)=1/y$, $P f(y)=\sum_{Ux=y,\ x>1}f(x)$, $wKf=P(wf)$.
We use the following consequences of
[[theory/models_computation/tao_power_rate/L16023_adaptive_rewards_on_odd_inverse_paths/_proof|L16023, proof Section 1]] and
[[theory/models_computation/tao_power_rate/L16106_clipped_odd_flow/_proof|L16106, proof Section 4]]. Write $D_i$ for depth
$i$, $F(y)=\kappa d(y)$ for the visitor mass with
$\kappa=\ln(4/3)/2$ and $d(y)$ the visitor density, $H(y)=yF(y)$,
and $\nu$ for the measure on unit rays with cylinder masses
$F(y)$. Then $PF=F$, $H\gg1$ on units, $M=\nu[1]>0$, and
$B_i=\sum_{D_i} w\to M$. At fixed sites $P^j w\to F$.
Write $Y_i$ for the site at depth $i$.

The pair of inequalities for a certificate gives
$$
 n h(y)\le\sum_{j=0}^{n-1}K^j1(y)+g(y)+bK^n1(y).
$$
Indeed iterate the budget and use $K^jh\ge h$. All iterates
are finite by shifting $g$ by $b$ and using $K1\le4$.
Taking $n\to\infty$ gives $h\le H$. Taking
$n=\lfloor(\log_4 h(y))/2\rfloor$ for large $h(y)$ gives
$$
                    g(y)\gg h(y)\ln h(y).                       \tag{1}
$$
Under $\nu/M$, $Z_i=h(Y_i)/H(Y_i)$ is a bounded submartingale
by $Kh\ge h$ and the cylinder probabilities. It converges
almost surely to $Z\in[0,1]$, with $\int Z\,d\nu\ge h(1)$.
In particular if $h(1)>0$ some fixed $\delta>0$ satisfies
$\nu(Z>2\delta)>0$.

By [[theory/models_computation/tao_power_rate/L16023_adaptive_rewards_on_odd_inverse_paths/_index|L16023 (3)]] with zero unit allowance and
constant allowance $b$ on leaves, the unrestricted supremum
is $\alpha M$, $\alpha=(2+b)/3$. We will approach it with
controlled costs. For this, at a unit define
$$
 L(y)=K\mathbf1_{3\mid\cdot}(y),\quad
 r(y)=\frac{1+bL(y)}{H(y)},\quad
 l(z)=\sum_{g\ge1}3\cdot2^{-g}\mathbf1_{2^gz\equiv1\bmod9}.
$$
The rewards $r$ are bounded and $L(y)=l(y)+O(1/y)$, by
$x=(2^g y-1)/3$ for a child. A leaf child is exactly the
indicated congruence. The deleted loop is a unit.

## 2. Tests of trits and gaps

Call a depth-$i$ site high if $y\ge2^{a i}$, $a=1/1000$.
Under $\nu$ this holds eventually almost surely. We record
precise forms of two comparisons to use both on single levels
and in the stopping argument. Use Haar probability $m_3$,
stationary density $R$, and $\sigma=R\,dm_3$ as in L16106.
There is a constant $\eta>0$ small enough for the conclusions
below.

For $k\le\eta i$ the reciprocal mass of high sites in $D_i$
in any one class modulo $3^k$ is $\ll3^{-k}$, including
leaves. In fact one can restrict to descendants of any
$E\subseteq D_j$ with $j\le 2i/3$. Prescribing the class
then gives $3^{-k}$ times the high mass of these descendants
with additive error $O(3^{-k}i^{-8})$. This is
[[theory/models_computation/tao_power_rate/L16106_clipped_odd_flow/_proof|L16106, proof (9) and its refinement]].

For a useful joint form, let $h_0\le\eta i/4$ be a positive
number of odd steps and $v\le\eta i/4$ a trit length. Read
from $x\in D_i$ its first $h_0$ forward gaps and its class
modulo $3^v$. Write $y=U^{h_0}x$. Restrict $y$ to high sites
of $D_{i-h_0}$ descending from any $E\subseteq D_j$ with
$j\le2(i-h_0)/3$. For each gap list of sum $G$ and each
such class of $x$ the resulting reciprocal mass is
$$
  2^{-G}3^{-v}\left(\sum_{y\ {\rm restricted}}1/y+O(i^{-8})\right).
                                                                    \tag{2}
$$
Indeed each list is admissible for exactly one residue of $y$
modulo $3^{h_0}$, by successive trit lifting. After $r$ inverse
gaps of total $G_r$, changing $y$ by $3^r$ adds $2^{G_r}$
to the site in the affine formula. The next trit is uniquely
prescribed by divisibility by three. At the end, prescribing
$x\bmod 3^v$ selects one lift modulo $3^{h_0+v}$. All sites
are at least $2^{-h_0}y$, so for small enough $\eta$ the loop
is absent and $y/x=3^{h_0}2^{-G}(1+O(e^{-c i}))$ by the exact
child formula. The preceding comparison proves (2).
The height condition on $y$ will be enforced on the rays
used for construction.

The second comparison uses
[[theory/models_computation/tao_power_rate/L14315_ancestry_of_heavily_visited_integers/_proof|L14315, proof Sections 3–4, (12)–(17)]].
There are functions $Q_s=\kappa G_s$ in that notation,
of at most $129s+1$ trits, and $P_s^*\uparrow R$ with
$$
   Q_s=(1+O(1/s))P_s^*,\qquad
       \int (R-P_s^*)\,dm_3\ll e^{-cs}.                         \tag{3}
$$
Both vanish on nonunits and are bounded below on units for
large $s$. For the latter use in L14315 (12) the empty
initial word and a gap $1\le g\le 6$ with $2^gz=4\bmod9$,
using the uniform lower bound there for $b_\infty$ on units.
Thus $R\gg1$ on units almost everywhere.
In an octave of binary log height $d$, for
$J=\lfloor\epsilon d\rfloor$ with sufficiently small fixed
$\epsilon>0$, L14315 (15) gives on units
$$
            H(y)=(1+O(1/d))Q_J(y)                               \tag{4}
$$
apart from an $O(e^{-c d})$ fraction, since its absolute
error is exponentially small. Here and below positive
constants in exponential savings may decrease. Formula (4)
holds with $Q_s$ for any $s\le J$ comparable to $d$. Indeed
$Q_s,Q_J$ agree relatively to $O(1/d)$ off Haar probability
$O(e^{-c' d})$ by (3) and Markov. The disagreement test uses
at most $129J+1$ trits, so residue counting transfers it to
the octave, decreasing $\epsilon$ if necessary. One may
require all such $s$ simultaneously by a union bound.

Fix a large constant $C_0$. At depths $i$ with
$ai\le\log_2 y\le C_0 i$ choose $\eta_0>0$ so small that
$s$ in $[\eta_0 i/2,2\eta_0 i]$ satisfies these conditions
and $129s+1\le\eta i/4$ for large $i$. The exception to (4)
then has reciprocal mass $O(e^{-c i})$ across this range.
It also holds eventually almost surely on the ray, as does
the height range with lower endpoint $2ai$, for large $C_0$.
Indeed [[theory/models_computation/tao_power_rate/L16106_clipped_odd_flow/_proof|L16106, proof Section 4]] gives
$Y_i\ge 2^{i/32}$ and $H(Y_i)\le 2R_{\lfloor\sqrt i\rfloor}(Y_i)$
eventually almost surely, where $R_k$ is the finite density
of that proof and $R_k\le2^k$. The reciprocal mass above
$2^{C_0 i}$ is exponentially small by the half-power bound
there. Multiplication by $2^{1+\sqrt i}$ leaves both exceptions
summable on sites satisfying the density restriction, proving
the assertion. This argument avoids assigning a uniform upper
bound to the visitor weight of exceptional integers.

## 3. Rewards over a run of sites

Choose $E_0$ of mass as close to $M$ as desired on which the
previous eventual bounds hold from a common index, keeping
finitely many earlier prefixes. On its supporting sites,
(3), (4) and the single-class comparison give for $t\ge1$
$$
  \sum_{y\in D_i,\ [y]\cap E_0\ne\varnothing,\ H(y)>t}1/y
                  \ll t^{-2},\qquad
  \sum_{y\in D_i,\ [y]\cap E_0\ne\varnothing,\ H(y)>t}F(y)
                  \ll t^{-1}.                                 \tag{5}
$$
Here $[y]$ denotes the cylinder. These follow from
$m_3(R>t)\sim K_0/t^2$ in L16106 and tail integration.

For the stationary chain $X_{j+1}=(3X_j+1)/2^{g_{j+1}}$
from $\sigma$ with independent geometric gaps, put
$f_s=(1+b l)/Q_s$ on units and zero elsewhere. For each
$\epsilon'>0$, all sufficiently large $s$, and all $k\ge1$,
$$
 \Pr\left(\left|\sum_{j=0}^{k-1}f_s(X_j)-k\alpha\right|
                   >\epsilon' k\right)\ll_{\epsilon'}e^{-c_{\epsilon'} k}.
                                                                    \tag{6}
$$
Indeed $f_s$ are uniformly bounded and their means tend
to $\int_{3\nmid z}(1+b l(z))\,dm_3=\alpha$ by (3).
Realize the stationary chain with an infinite past of gaps
using the converging ternary series. Then each $f_d(X_j)$
uses only the preceding $129d+1$ gaps. Fix $d$ large.
For $f_d$ split the indices into classes modulo $129d+1$
and use the exponential bound for bounded independent
summands in each class.

For $r=d,2d,4d,\ldots<s$ mark index $j$ if changing $f_r$
to $f_{\min(2r,s)}$ changes its value by more than $r^{-1/2}$.
The probability is $O(e^{-cr})$ by (3), the lower bounds,
and $\sigma(S)\ll\sqrt{m_3(S)}$. The mark uses at most
$259r$ preceding gaps. At unmarked indices the changes sum
to $O(d^{-1/2})$. If at least $\gamma k$ indices have a
mark, their gap intervals contain a disjoint subfamily of
total length at least $\gamma k/3$. Take longest intervals
first, deleting those they intersect, each contained in
their triple enlargement. For disjoint intervals multiply
the probabilities. Reserve half the exponential decay for
the total length. Summing choices of endpoints and scales
then bounds the probability by
$$
        e^{-c'\gamma k}\left(1+C\sum_{r\ge d}e^{-cr/2}\right)^k .
$$
First take $\gamma$ small in terms of the tolerance and
uniform bound, then $d$ large. This proves (6).

For $k\le c_1 i$ with sufficiently small $c_1>0$, on $E_0$
read the last $k$ sites ending at depth $i$ in reverse order,
starting at $x=Y_i$. Take $s=\lfloor\eta_0 i\rfloor$ throughout.
Equations (3)–(4) approximate each $r$ by $f_s$ to
$O(1/i)$. All tests use only the first $129s+1$ trits and
the forward gaps through these sites. By (2) with $h_0=k$
the reciprocal mass of these tests is bounded by a constant
times their Haar and independent gap probability. The initial
weight $H(x)\ll Q_s(x)$ changes this to domination by stationary
probability since $Q_s\ll R$ almost everywhere. Consequently
$$
 \nu\left(E_0\cap
 \left\{\left|\sum_{j=i-k+1}^i r(Y_j)-k\alpha\right|>
                      \epsilon' k\right\}\right)
             \ll_{\epsilon'} e^{-c_{\epsilon'} k}.              \tag{7}
$$
Use half the tolerance in (6), adjusting for bounded $i$.

For fixed $q\in(0,\alpha)$ choose a tolerance strictly below
$(\alpha-q)/2$. Sum (7) over $i$ and
$D\ln(2+i)\le k\le c_1 i$ with large $D$. Almost surely
on $E_0$ all but finitely many such intervals have average
at least $(\alpha+q)/2$. For longer intervals starting at
$j$, remove whole pieces of length $\lfloor c_1 i\rfloor$
from the end, updating $i$ each time. The final remainder
has length $O(\ln(2+j))$ if too short for the test, since
$i-j+1<D\ln(2+i)$ there. The finitely many early dates add
a random bounded cost. Thus for a finite random $C$,
$$
 D_j^*=\sup_{k\ge0}\left(q k-\sum_{i=j}^{j+k-1}r(Y_i)\right)
$$
can be computed with $k\le C\ln(2+j)$ for all $j$. Restrict
to $E\subset E_0$ of arbitrarily small additional loss
where $C$ is uniform. For $u\ge1$ we have
$$
                  \nu(E\cap\{D_j^*>u\})\ll e^{-cu}              \tag{8}
$$
uniformly in $j$. For large $j$ sum (7) over
$u/q<k\le C\ln(2+j)$, and handle bounded $j$ by the uniform
deterministic bound on $E$.

## 4. Construction and level costs

Use $h(y)=qy\,\nu(E\cap[y])$, taking $h=0,g=-b$ on
leaves. At a unit $y$ put
$$
  g(y)/y=\sup_S\sum_{v\in S}
       \left(q\nu(E\cap[v])-(1+bL(v))/v\right),                 \tag{9}
$$
where $S$ is empty or a finite subtree of units rooted at
$y$ containing the whole path from $y$ to each of its sites.
Integrating on rays through $y$ gives at most
$\int_{E\cap[y]}D_j^*\,d\nu$ at depth $j$, because each ray
meets an initial segment and rays outside $E$ contribute
nonpositively. Thus $0\le g(y)\ll h(y)\ln(2+j)$ there.
Taking the root and arbitrary finite subtrees at finitely
many children, then taking suprema, gives $h+Kg\le1+g$.
The budget at leaves holds since $b\le1$. Also $Kh=h$ by
additivity, and $h(1)=q\nu(E)$ can approach $\alpha M$.

Jensen on the cylinders and (8) give for some $c>0$
$$
            \sum_{y\in D_j,\ 3\nmid y}F(y)e^{c g(y)/H(y)}\ll1 .
$$
For $g(y)>t$ and $H(y)\le t/(C\ln t)$ this bounds the
reciprocal mass by $O(t^{-3})$ for large fixed $C$, since
$H\gg1$. Otherwise use (5), observing that $g^+>0$ requires
a supporting site. Thus uniformly for $t\ge2$,
$$
 N_j(h,t)\ll t^{-2},\qquad N_j(g^+,t)\ll t^{-2}(\ln t)^2,         \tag{10}
$$
where $N_j(f,t)=\sum_{y\in D_j,\ f(y)>t}w(y)$.

For any certificate and fixed cylinder $[v]$ we have,
for bounded continuous $p$,
$$
    \int_{[v]}p(H(Y_i))\,d\nu\ \longrightarrow\
                       F(v)\int p(R)\,d\sigma .                 \tag{11}
$$
Indeed on the high reciprocal row below $v$ first use the
finite $R_k$ with $k=\lfloor\sqrt i\rfloor$. The single-class
comparison and $P^{i-\mathrm{depth}(v)}w(v)\to F(v)$ give
limit $F(v)\int p(R)\,dm_3$. Low reciprocal mass is $o(1)$
by L16106 Section 4. The same limit holds with $H$ in place
of $R_k$ by L16106 (10), using tightness on compact ranges.
Test with $u p(u)$ of compact support to obtain (11) first
on compactly supported tests, then use equality of total masses.
By approximation in $L^1(\nu)$ any bounded ray test may
replace the cylinder indicator. Hence $(Z_i,H(Y_i))$ tends
jointly to the product of the law of $Z$ and that of $R$
under $\sigma$, using the unnormalized first factor. This
follows first for products of continuous tests by bounded
convergence of the $Z_i$ tests, then by tightness.

If $p(0)=0$, divide $p(Z_i H)$ by $H$ on unit rays, using
the lower bounds there and on the stationary support. This
gives
$$
     \lim_i\sum_{D_i}\frac{p(h(y))}{y}
        =\iint p(Z(\omega)R(z))\,dm_3(z)\,d\nu(\omega).          \tag{12}
$$
Add constants using $B_i\to M$. Squeezing the open and closed
tails of (12) at $(1\pm\epsilon)t$ and integrating the Haar
tail with $0\le Z\le1$ gives
$$
 \lim_{t\to\infty}t^2\liminf_i N_i(h,t)
 =\lim_{t\to\infty}t^2\limsup_i N_i(h,t)
 =K_0\int Z^2\,d\nu\ge K_0 h(1)^2/M.                            \tag{13}
$$
For fixed $0<h(1)=s<\alpha M$ the lower coefficient is the
infimum. Take $q=s/\nu(E)$ in (9), with $\nu(E)\uparrow M$,
working first at any common upper rate $q_*<\alpha$ above
$s/M$ and then lowering $q$ as required. Conditional means
give $Z=q\mathbf1_E$ in the limit by martingale convergence.

At positive rate (1) and (13) force
$\liminf_i N_i(g^+,t)\gg t^{-2}(\ln t)^2$ for all large
$t$, by testing $h>Ct/\ln t$. Together with (10) this gives
the integral criterion in the statement. Indeed integrate
the tails against $d\Phi$ and $d\Psi$, using Fatou for
necessity. The negative part costs at most $\Psi(1)B_i$.
Tonelli gives the equivalence of
$\int_2^\infty\Phi(t)t^{-3}dt<\infty$ with
$\int_2^\infty t^{-2}\,d\Phi(t)<\infty$. For $\Psi(t\ln t)$
the change $u=t\ln t$ gives $t^{-2}\asymp(\ln u)^2/u^2$.

## 5. Upper bounds for pointwise and stopped costs

Given a positive nondecreasing $A$ with $\sum 1/A(i)<\infty$,
(5) permits imposing $H(Y_i)\ll A(i)$ on $E$ by deleting
arbitrarily little mass. Indeed the series of probabilities
for threshold $C A(i)$ tends to zero with $1/C$. For a
height cap use $A(\max(1,\lfloor ai\rfloor))$ in place of
$A(i)$ and the eventual lower height bound. If
$\sum \ln(2+i)/B(i)<\infty$, the nondecreasing sequence
$B(i)/\ln(e+B(i))$ has summable reciprocal. Split at $B(i)=i^2$
and use monotonicity of $\ln(e+t)/t$. Also $B(i)\gg i$
eventually. Thus this choice for $A$ and the bound following
(9) impose $g^+\ll B$ with either index, since the logarithms
of the two indices are comparable on the selected rays from
a common date.

Write $L_n=\ln(2+n)$. For an antichain through depth $n$
extend to a cut by stopping at $n$ on unselected rays.
At the stopping site $y=Y_\tau$ integrate $f_r(y)^p/H(y)$
against $\nu$, where $f_0=h$, $f_1=g^+$. On its support this
is bounded by $C L_n^{pr} H(y)^{p-1}$. By (5) the stopped
tail on the support is $O(\min(1,n/t))$ for $n\ge1$.
With the additional depth restriction $H(Y_i)\ll A(i)$,
the tail ends at $O(A(n))$. Hence
$$
 C_{p,r}(n)\ll L_n^{pr}
 \begin{cases}
 n^{p-1},&1\le p<2,\\
 n(1+\ln^+(A(n)/n)),&p=2,\\
 n A(n)^{p-2},&p>2 .
 \end{cases}                                                    \tag{14}
$$
For $p=1$ use the total mass directly. For $p\ge2$ we
use $A(n)\ge n$ eventually by summability and monotonicity.

For a nondecreasing budget $B$ satisfying the stated test
at $p>2$ take
$A_0(n)=(B(n)/(n L_n^{pr}))^{1/(p-2)}$.
At $p=2$ take $A_0(n)=n\exp(c'B(n)/(n L_n^{2r}))$
with $c'$ a large multiple of the constant in the test.
In either case
$$
          \sum_{m=2^k}m \sup_{m\le j<2m}1/A_0(j)<\infty .
$$
For $p>2$, monotonicity of $B$ bounds each term by a
constant times the sum of $1/A_0$ over the preceding
dyadic interval. For $p=2$ use $B(j)\ge B(m)$ directly.
Thus $A(n)=\inf_{j\ge n} A_0(j)$ is positive nondecreasing
with summable reciprocal, by charging each dyadic supremum
to all earlier indices through $2m$. The quadratic test also
gives $B(n)/(nL_n^{2r})\to\infty$ by monotonicity between
dyadic values. Equation (14) proves sufficiency for all
three ranges. Finitely many successful restrictions may be
imposed together by intersecting the sets of rays retained.

## 6. Peaks seen by a positive certificate

For necessity fix a certificate of positive root value.
Take $\delta$ as in Section 1 and let $m=2^k$. Define
$$
 E_m=\{y\in D_m: H(y)>0,\ h(y)/H(y)>\delta\},\quad
 d_k=\nu\{Y_m\in E_m,\ \min_{m\le j\le2m}Z_j<\delta/2\}.
$$
Then $\nu(Y_m\in E_m)\gg1$ eventually and $\sum_k d_k<\infty$.
Indeed the expected number of upcrossings of $[\delta/2,\delta]$
is finite by the bounded submartingale upcrossing inequality,
and every pair of consecutive such drops requires an intervening
upcrossing.

We use a short interval of depths $I_m=[2m-h_0,2m]$ with
$h_0=\lfloor\lambda m\rfloor$, $\lambda>0$ sufficiently
small and fixed. At depth $2m$ sample with **unnormalized**
weights $1/x$ on unit sites whose depth-$m$ ancestor is in
$E_m$ and whose depth-$(2m-h_0)$ ancestor is high.
Denote this finite measure by $\omega_m$. It is bounded above
by a constant times the ray measure on these sites, since
$H\gg1$. Its mass is bounded below. Indeed the unrestricted
sum on the right of (2) is
$$
       \sum_{E_m}P^{m-h_0}w+o(1)=\nu(Y_m\in E_m)+o(1).
$$
Low reciprocal mass at depth $2m-h_0$ is negligible, and
$P^{m-h_0}w-F$ has vanishing sum norm on $D_m$ by
[[theory/models_computation/tao_power_rate/L16023_adaptive_rewards_on_odd_inverse_paths/_proof|L16023, proof (7)]] and convergence of the
total masses, as in L16106 (10). By (2), any event of the
first $h_0$ forward gaps and first $v\le\eta m/2$ trits of
$x$ costs under $\omega_m$ its probability under independent
gaps and Haar trits restricted to units, multiplied by that
unrestricted sum, up to error $O(m^{-8})$. This follows by
summing (2), since the weights $2^{-G}3^{-v}$ sum to one.

Outside $\omega_m$-mass $O(e^{-c m})$ all sites in $I_m$
have binary log height between $am$ and $C_3 m$ for fixed
large $C_3$. The lower bound follows from the high ancestor
and $Ux\le2x$, the upper bound from the half-power estimate
at $2m$ and the same inequality. On this range we may also
require (4) simultaneously at every site with
$s=\lfloor\eta_1 m\rfloor$ for small fixed $\eta_1>0$
satisfying $129s+1\le\eta m/2$. Indeed the exceptional
reciprocal mass at a site summed over the height range
is $O(e^{-c_4m})$ before lifting back to depth $2m$.
Each lift of length at most $h_0$ multiplies it by at
most $4^{h_0}$ by $K1\le4$. Choose $\eta_1$ first using
the stated height range, then $\lambda$ small enough that
the total error remains exponentially small. These choices
do not depend on $k$ or the certificate.

In particular tests of the $Q_s$ values and the gaps in
$I_m$ have an upper bound by a constant times stationary
probability plus $O(m^{-8})$, by (2) and $R\gg1$ on units.
They use only the specified trits at $x$, since forward
odd steps preserve congruences modulo powers of three at
a given gap. In the stationary chain we may replace $Q_s$
by $R$ to relative accuracy $O(1/m)$ off exponential
probability, by (3), the lower bound, and
$\sigma(S)\ll\sqrt{m_3(S)}$. Thus upper bounds for inequalities
on $H$ transfer with this relative tolerance, first passing
to the finite test by (4), then applying the stationary bound.

For $m\le t\le m^2$ we have
$$
 \omega_m\{\max_{i\in I_m} H(Y_i)\ge t\}\gg m/t .                \tag{15}
$$
To see this, use just the forward gaps. For the independent
factors $3\cdot2^{-g}$ restart a product from one each time
it falls below $1/2$. The independent durations have a uniform
exponential tail by the half moment in L16106 Section 1.
The probability of reaching $C t$ during one excursion
is at least $1/(3Ct)$ by stopping the product martingale
on either exit. The upper overshoot factor is at most $3/2$.
A small fixed multiple of $m$ excursions fit in $h_0$ gaps
except with exponentially small probability by their exponential
moment. Subtract this exception from the unconditional chance
of a success, which is $\gg m/t$. Apply (2) as above.
In an actual path the rising endpoint divided by the starting
site is at least the product. Its visitor mass is no smaller
than at the starting site. Since all sites are units,
$H$ at the rising endpoint is at least $t$ for large fixed $C$.
This proves (15).

Subtracting the dropping paths of mass $O(d_k)$ and the
exceptional heights, then using $\nu\gg\omega_m$, gives
$$
 \nu\{\exists i\in I_m:\ H(Y_i)\ge t,\ Z_i\ge\delta/2,\
                        \log_2 Y_i\le C_3m\}
       \ge c_5 m/t-C_5d_k-O(e^{-cm}).                           \tag{16}
$$
For $h\ll A$ by depth or bit length use
$t=\max(m,C A(Dm))$ for large constant $C$ and integer
$D>C_3+3$. The event is impossible. For $t>m^2$ the
terms $m/t$ are summable anyway. Therefore
$\sum_{m=2^k}m/A(Dm)<\infty$, since the truncation at
$m$ can matter only finitely often. Monotonicity gives
$\sum1/A(n)<\infty$. If $g^+\ll B$ then (1) gives
$h\ll B/\ln(e+B)$ with the same index. This is nondecreasing
as an envelope. Its summable reciprocal forces the envelope
eventually above $n$, giving necessity for $B$ too.

Stopping at the first qualifying site in (16), otherwise
at $2m$, earns at least a constant times
$t^{p-1}L_m^{pr}$ per qualifying ray in the integral of
$f_r^p/H$, by (1). Taking $t=m$ gives necessity for
$1\le p<2$, filling between dyadic dates by monotonicity.
For $p>2$ and $C_{p,r}(n)\ll B(n)$ take
$$
      t=\max\left(m,\left(\frac{C B(2m)}{m L_m^{pr}}\right)^{1/(p-2)}
                                                   \right).
$$
For large $C$ the event's mass is at most $c_5m/(2t)$.
As before $\sum_{m=2^k}m/t<\infty$. Comparing each term
with the sum over $2m\le n<4m$ by monotonicity of $B$
gives the last series in the statement.

## 7. One stop for the quadratic test

We now recover many thresholds with the same rule.
Use Section 2 of [[theory/models_computation/tao_power_rate/L16106_clipped_odd_flow/_proof|the proof of L16106]], giving
for the stationary chain the incoming probabilities
$p_g=B_g/R$ and
$\int R^\xi\sum_{g\ne h}B_g B_h\,dm_3<\infty$ for some
$\xi>0$. Thus at a stationary arrival with realized gap $g$,
$$
 \Pr(R\ge S/2,\ p_g<1-\tfrac12 S^{-\lambda_0})
      \ll S^{\lambda_0}\int_{R\ge S/2}
                       \sum_{g\ne h} B_g B_h/R\,dm_3
      \ll S^{-1-\xi+\lambda_0}.
$$
This follows by averaging $1-p_g$ conditional on the arrival.
Take $0<\lambda_0<\min(\xi/2,1/2)$, then
$S=m^{1-\beta}$ with $\beta>0$ so small that
$(1-\beta)(1+\xi-\lambda_0)>1$. By the transfer of Section 6,
outside $\omega_m$-mass $O(m^{-\gamma})$ for some $\gamma>0$,
every step inside $I_m$ satisfies
$$
 H(Y_{i-1})\ge S\quad\Longrightarrow\quad
 p_i^*=\frac{F(Y_i)}{F(Y_{i-1})}\ge1-S^{-\lambda_0}.             \tag{17}
$$
Indeed $Y_{i-1}/Y_i=3\cdot2^{-g_i}(1+O(2^{-am}))$
there, where $g_i$ is the forward gap from $Y_i$. In (17)
replace both $H$ values in the ratio by $Q_s$, then by $R$
under stationary sampling. A failure of (17) forces $R\ge S/2$
and $p_g<1-\tfrac12 S^{-\lambda_0}$ on the corresponding
stationary event outside the stated errors, since
$O(1/m)=o(S^{-\lambda_0})$. Sum the preceding bound over
$O(m)$ dates. The probabilities $p_i^*$ are always those
of the original ray law, even though the error was estimated
on a reciprocal row.

Fix $T_0=C_6 m$ with $C_6$ large. In increasing depth order
wait in $I_m$ for the first $H\ge T_0$, stopping at the end
if none occurs. On a trigger, predict successive children by
largest conditional ray probability, breaking ties by least
label. Stop predicting before the first predicted $H<S$ or
at the interval end. On this list including the trigger, choose
a site of maximum $H$ among those with $Z_i\ge\delta/2$,
using the earliest maximum and choosing the trigger if the
set is empty. Stop the actual path at the chosen **depth**.
This date is determined at the trigger, hence gives a stopping
time even on a wrong prediction. A largest probability exists
since the conditional probabilities sum to one. Under (17)
the prediction agrees until exit, since $1-S^{-\lambda_0}>1/2$.

A later peak $H(Y_i)\ge t\ge T_0$ could be missed if there
was an earlier trigger at $j<i$ with an intervening $H<S$.
We bound this under $\omega_m$. Fix
$0<\zeta<\min(\beta/3,(1-\beta)\lambda_0)$ and
$L=\lceil m^\zeta\rceil$.

For $i-j\ge L$, stationary sampling from $Y_i$ forward
bounds the probability of the two thresholds by
$O(1/(t T_0)+m^{-8})$. Indeed in the stationary model the
starting $R$ has $\sigma$-tail $O(1/t)$, and the value
after $i-j$ gaps can be tested with $R_{i-j}$ at half the
reduced threshold. This is independent of the starting
point, has tail $O(1/T_0)$ under $\sigma$ by the conditional
mean bound, and the replacement costs $O(m^{-8})$ by
L16106 (1) with a sufficiently large exponent. The tests
can use fixed fractions of the thresholds to allow the
relative error above. The sum costs
$O(m^2/(tT_0)+m^{-6})$, with constant independent of $C_6$.

For $i-j<L$, let $l$ be the first date after $j$ with
$H(Y_l)<S$. Under (17), telescoping gives
$$
     \prod_{u=j+1}^l3\cdot2^{-g_u}
       \ge (T_0/S)(1-S^{-\lambda_0})^L(1-O(L2^{-am}))
       \ge T_0/(2S).
$$
Starting forward at $Y_i$ this product occurs in a subinterval
of the next $L$ gaps, restricted to $I_m$. Each product has
mean one in the independent model. Union over at most $L^2$
subintervals and use the independent initial stationary tail
for $H(Y_i)\ge t$. Section 6 transfers this bound to the
reciprocal row, for a total over $i$ of
$O((m/t)L^2 S/T_0+m^{-7})$ besides the exceptions in (17).

Choose $C_6$ large enough that the long separation term
absorbs less than half the lower bound (15). The short
term is $o(m/t)$ apart from power errors. Thus the same
stop $\tau_m$ works for every $T_0\le t\le m^2$, with
some $0<\gamma'<1$,
$$
 \nu\{H(Y_{\tau_m})\ge t,\ Z_{\tau_m}\ge\delta/2\}
       \ge c_7 m/t-C_7(d_k+m^{-\gamma'}).                       \tag{18}
$$
Indeed outside the dropping paths a peak in the first
predicted segment qualifies and yields at least its height.

At $p=2$ the integrated payoff on this event is bounded
below per ray by a constant times $H(Y_{\tau_m})L_m^{2r}$.
Integrate (18) from $T_0$ to
$c_8m/(d_k+m^{-\gamma'})$ with small $c_8>0$. This interval
eventually lies in the stated range since $\sum d_k<\infty$.
Hence
$$
 \frac{C_{2,r}(2m)}{m L_m^{2r}}\gg
        \ln\frac1{d_k+m^{-\gamma'}}-O(1).
$$
The quadratic budget test follows on exponentiating with a
sufficiently large constant, summing, and shifting the dyadic
index. In particular $nL_n^{2r}\ln\ln(16+n)$ passes the
test and any little-oh of this function fails it.
