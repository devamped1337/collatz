---
name: theory/models_computation/tao_power_rate/L16128_averages_of_binary_length_differences
desc: |
  A Gaussian integral gives the moments of signed averages
  of binary length differences across several window sizes.
  A second formula allows weights and observation dates
  chosen after seeing all the orbits, subject to a cap on
  each shift. The resulting test still detects any component
  other than the one containing one.
tags: []
sources:
- Evertse and Ferretti, A further improvement of the Quantitative Subspace Theorem, Annals of Mathematics 177 (2013), 513-590, equation (1.1).
id: L16128
statement: |
  Assume the finite-place rational Subspace Theorem at infinity,
  2, and 3. Use T(2y)=y, T(2y+1)=3y+2, binary logs, theta=log 3,
  gamma=1-theta/2, R(y)=3y+2^v_2(y), L_j(y)=floor(log R^j(y)).
  Let x be uniform on the integers in [X,2X), B=log X,
  N=floor(B/gamma), H a positive integer, h=log H tending
  to infinity with h=o(B). Write D(k,j)=L_j(x+k)-L_j(x).
  Fix 1/2<a<=b<infinity and 0<p<=2. In each component
  under meeting at arbitrary dates use slope (l/q-theta)/
  (2 gamma) on a cycle of least T period l and odd count q,
  zero on escape. For independent slopes A,A' sampled by
  natural component densities put V_p=E abs(A-A')^p and
  c_p=gamma^(p-1/2) V_p/sqrt(pi). Then V_p vanishes iff
  every positive start reaches one.
  (a) Use any deterministic finite list varying with X,
  alpha_i in [a,b], s_i in [0,1], sum abs(c_i) bounded,
  lambda_i a probability on integers 0<=k<=H^s_i with
  maximum atom <=H^(-s_i+o(1)) uniformly. Set S=sum_i c_i
  sum_k lambda_i(k) D(k,floor(alpha_i N)). If the signed
  measures sum_i (2 alpha_i-1)c_i delta_(s_i) tend weakly
  to w, E abs(S)^p/(N^(p-1/2) sqrt h) tends to c_p I_p(w).
  For standard Brownian motion W and standard normal cdf Phi
  let P_s(z)=Phi((W_s-z)/sqrt s) for s>0, P_0(z)=1_(z<0).
  I_p(w)=integral_R E abs(integral_[0,1] (P_s(z)-P_0(z))
  dw(s))^p dz is finite, zero iff w is supported at zero.
  I_2(w)=integral_(0,1] abs(w([u,1]))^2 d(sqrt u)/sqrt(pi).
  (b) For fixed real K>=1 let R_K be the minimum of
  abs(sum pi(k,j)D(k,j)) over probabilities chosen for
  each x on 1<=k<=H, floor(aN)<=j<=floor(bN), with mass
  at most K/H per shift. E R_K^p/(N^(p-1/2) sqrt h)
  tends to c_p (2a-1)^p J_(p,K), where J_(p,K)=2 times
  integral from 0 to infinity of E (1-K+K Phi(G-z))_+^p dz
  for G standard normal. J_(p,K) is finite and positive.
  If K tends to infinity the normalized mean tends to zero.
  For fixed K, liminf N^(1/4) E sqrt(R_K)/sqrt h is at
  least E sqrt(sqrt(2) Y) J_(1/2,K)/(2 sqrt(pi gamma)),
  with Y of density y exp(-y^2/2) on positive y.
  [map: shortcut T and odd-return map R]
status: proved
tier: 0
depends_on: [L14135, L15390, L15406, L15410, L15411, L15413, L15487]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16128_averages_of_binary_length_differences

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16128_averages_of_binary_length_differences/_proof|_proof]]: Replace a finite list of random translates by Gaussian
thresholds, starting with the largest window. Control the
cost of finite sampling by a survival estimate. For the
smaller scale clip before averaging and bound the loss on
just one side of the cut.

[[theory/models_computation/tao_power_rate/L16128_averages_of_binary_length_differences/evidence/_index|evidence/]]: Count crossings on complete sets of low residues, bound
the change of threshold patterns by the inversions, and
compare trimmed endpoint formulas with exhaustive choices.

***

**Even after seeing every orbit in a window, an average
with a fixed cap on the mass per shift detects any failure
of universal visitation at the leading scale.**

## Statement

Assume the finite-place rational Subspace Theorem at infinity,
two, and three. On positive integers use $T(2y)=y$,
$T(2y+1)=3y+2$, binary logarithms, and
$$
 \theta=\log 3,\quad\gamma=1-\theta/2,\qquad
 R(y)=3y+2^{v_2(y)},\qquad L_j(y)=\lfloor\log R^j(y)\rfloor.
$$
Here $v_2$ is the exponent of two. Take $x$ uniformly on
the integers in $[X,2X)$ and put
$$
 B=\log X,\qquad N=\lfloor B/\gamma\rfloor,\qquad
 D(k,j)=L_j(x+k)-L_j(x).
$$
For positive integers $H$ let $h=\log H\to\infty$ with
$h=o(B)$. Fix $1/2<a\le b<\infty$ and $0<p\le2$.

Group starts by meeting at possibly different dates. Give
a cyclic component slope $(l/q-\theta)/(2\gamma)$ for its
least shortcut period $l$ and odd count $q$. Give escaping
components slope zero. Sample two slopes $A,A'$ independently
by the natural component densities and put
$$
 V_p=\mathbb E|A-A'|^p,\qquad
 c_p=\gamma^{p-1/2} V_p/\sqrt\pi.
$$
Then $V_p=0$ exactly when every positive start reaches one.

### 1. Signed averages at several scales

Use any deterministic finite list, possibly varying with $X$.
Take $\alpha_i\in[a,b]$, $s_i\in[0,1]$, real $c_i$ with
$\sum_i|c_i|$ bounded, and probability laws $\lambda_i$ on
the integers $0\le k\le H^{s_i}$ with largest atom at most
$H^{-s_i+o(1)}$ uniformly. Set
$$
 S=\sum_i c_i\sum_k\lambda_i(k)D(k,\lfloor\alpha_i N\rfloor),
 \qquad w_X=\sum_i(2\alpha_i-1)c_i\delta_{s_i}.
$$
If the signed measures $w_X$ converge weakly to $w$, then
$$
 \frac{\mathbb E|S|^p}{N^{p-1/2}\sqrt h}\longrightarrow
                       c_p I_p(w).                            \tag{1}
$$
For standard Brownian motion $W$ and standard normal
distribution function $\Phi$ define
$$
 \begin{aligned}
 P_s(z)&=\Phi((W_s-z)/\sqrt s)\quad(s>0),&
 P_0(z)&=\mathbf1_{\{z<0\}},\\
 I_p(w)&=\int_{\mathbb R}\mathbb E
    \left|\int_{[0,1]}(P_s(z)-P_0(z))\,dw(s)\right|^p\,dz .
 \end{aligned}
$$
These integrals are finite and
$$
 I_2(w)=\frac1{\sqrt\pi}
             \int_{(0,1]} |w([u,1])|^2\,d\sqrt u.             \tag{2}
$$
For every indicated $p$, $I_p(w)=0$ exactly for $w$ supported
at zero.

### 2. Adaptive averages

Fix a real $K\ge1$. At each $x$ minimize
$$
 R_K(x)=\min_\pi\left|\sum_{k,j}\pi(k,j)D(k,j)\right|
$$
over probability weights on integers $1\le k\le H$,
$\lfloor aN\rfloor\le j\le\lfloor bN\rfloor$ with
$\sum_j\pi(k,j)\le K/H$ for every $k$. There is no
information restriction. For $G$ standard normal set
$$
 J_{p,K}=2\int_0^\infty\mathbb E(1-K+K\Phi(G-z))_+^p\,dz .
$$
This number is finite and positive. Then
$$
 \frac{\mathbb E R_K^p}{N^{p-1/2}\sqrt h}\longrightarrow
                    c_p(2a-1)^p J_{p,K}.                     \tag{3}
$$
For $K=K_X\to\infty$ the left side tends to zero.

For fixed $K$ there is also a smaller scale that does not
require a second component. With $Y$ of density $y e^{-y^2/2}$
on $y>0$,
$$
 \liminf_{X\to\infty}\frac{N^{1/4}}{\sqrt h}
            \mathbb E\sqrt{R_K}
 \ \ge\ \frac{\mathbb E\sqrt{\sqrt2\,Y}}{2\sqrt{\pi\gamma}}\,
                                J_{1/2,K}.                    \tag{4}
$$

## What it says

For fixed $K$ the condition $\mathbb E\sqrt{R_K}=o(\sqrt h)$
along any one admissible sequence is equivalent to universal
visitation. If $h$ has order $\sqrt N$, the raw mean cannot
tend to zero even under universal visitation. The second
bound comes from differences of arrival counts.

## What it does not give

No upper estimate proves the required small order. In (3)
a growing cap gives no test at the displayed normalization.
The lower bound in (4) need not be the full limit at that
scale.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L15413_binary_length_variation/_index|L15413]]
treats one prescribed translation. The finite family law
of [[theory/models_computation/tao_power_rate/L15410_oriented_splits_and_lifetimes/_index|L15410]]
describes a cut by its fair width. Here averaging the widths
over independent translations gives a common Gaussian process
across radii. Sampling and trimming then cover the entire
window, with weights that may be chosen separately for each
start in (3).

**The search behind "new".** The comparison used the local
ledger, theory, research, and library pages for smoothing of
lengths, trimmed means, length differences, and ordered cuts,
and the results on translates and finite families. No
external literature search was made.

## Standing

GPT-6 derived the formulas from a working argument on
averaging translated lengths. The author reconstructed the
threshold comparison, the passage from finite samples to
optimized averages, and the one-sided estimate for (4).
The inputs below were read for the stated uses. No
independent verification record is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.** [[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
bounds pair survival. [[theory/models_computation/tao_power_rate/L15390_optimal_meetings_of_translates/_index|L15390]]
bounds survival for any finite set of translates.
[[theory/models_computation/tao_power_rate/L15406_growth_of_the_affine_coalescence_metric/_index|L15406]]
counts short translations in the fair metric and controls
its change at restart. [[theory/models_computation/tao_power_rate/L15410_oriented_splits_and_lifetimes/_index|L15410]]
gives the cut, labels, endpoint gap, and integer count
comparison. [[theory/models_computation/tao_power_rate/L15411_meeting_probabilities_on_two_clocks/_index|L15411]]
gives positive component densities.
[[theory/models_computation/tao_power_rate/L15413_binary_length_variation/_index|L15413]]
gives the profile of both representatives.
[[theory/models_computation/tao_power_rate/L15487_differences_of_neighboring_binary_lengths/_index|L15487]],
pair estimates Section 2, gives the early correction bound
for one row used in (4). The integer comparisons assume
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|Evertse and Ferretti (1.1)]]
over the rationals at infinity, two, and three in fixed
dimension at least two with independent local forms and a
fixed positive exponent. Its library status is statement
checked.

## How to verify

In the [proof](_proof.md) check the Gaussian covariance
after centering, the order of the two sample limits, and
the control of positive outliers in (4). The
[[theory/models_computation/tao_power_rate/L16128_averages_of_binary_length_differences/evidence/_index|finite checks]]
compare conditional counts, threshold patterns, and
fractionally trimmed endpoints.

## Roadmap

For the criterion from (3) it remains to bound the optimal
residual from above at one fixed cap.
