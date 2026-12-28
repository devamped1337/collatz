---
name: theory/models_computation/tao_power_rate/L15480_exact_level_expansions_at_every_root
desc: |
  At every ternary root the level sizes and odd counts admit
  expansions for either clock, with sharp first omitted terms
  in the root norm. The supremum estimate covers both
  equal-weight cases and stops short of bias one third.
tags: []
sources: []
id: L15480
statement: |
  Assume the finite-place rational Subspace Theorem at infinity,
  2, and 3. Use the supremum norm on ternary roots y for compact
  intervals I in (0,p2), where 0<p2<1 solves h(p2)=2p2 ln 3 with
  binary entropy h in nats. Also use the absolute Fourier sum
  norm for I in (0,1/5). For H shortcut inverse steps with j
  odd moves let D(H,j) be 3^j/binom(H,j) times the full count,
  or 3/2 times this normalization on unit leaves, or 3^b times
  this normalization on leaves of a specified residue mod 3^b.
  Here b<=C ln(H+2) with fixed C. Let F_p be the full limiting
  density of L15476, q=1-p, a=0 or 1, rho=1+ap, b(H,j) the
  binomial mass at p, and M_d(p) the expected product of B_i-p
  over the first d positions of a uniform word B of H bits with
  j ones, with M_0=1. Write R_d(p)=D(H,j) minus the sum over
  0<=i<d of M_i(p) F_p^(i)/i!, with bias derivatives. For fixed
  positive integers L,d, at x=j/H in I,
  R_(2L)(x)=(-x(1-x))^L F_x^(2L)/(2^L L! H^L)+O(H^(-L-1)).
  For p in I sum over H+aj=K. The sum of b(H,j) D(H,j) with
  common leaf test equals F_p/rho to every inverse power of K,
  also after any fixed number of derivatives. The sum of
  K^(d/2) b(H,j) norm(R_d(p)) equals
  (pq rho)^(d/2) E abs(He_d(G)) norm(F_p^(d))/(rho d!)
  + O(K^(-1/2)), with G standard normal and He_d the probabilists'
  Hermite polynomial. This holds also with absolute value at
  any y in place of the norm. The leading coefficients of both
  remainders are nonzero in norm. At every unit root y give a
  path of count j weight (3p/q^(1+a))^j. Its mean count equals
  Kp/rho-apq/rho^2+(pq/rho) F'_p(y)/F_p(y) to every inverse
  power of K. The count law differs in total variation from
  the law proportional to b(K-aj,j) by
  sqrt(pq rho/(2 pi K)) abs(F'_p(y)/F_p(y))+O(1/K).
  All bounds are uniform.
  [map: shortcut and ordinary]
status: proved
tier: 0
depends_on: [L15476]
created: 2026-12-26T08:34:46Z
updated: 2026-12-26T08:34:46Z
---

# theory/models_computation/tao_power_rate/L15480_exact_level_expansions_at_every_root

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15480_exact_level_expansions_at_every_root/_proof|_proof]]: Use a one-trit leaf test to control each binomial coefficient
of the row difference. Extract a prescribed count by sampling
without replacement and sum the remainders at a stopped cost.

[[theory/models_computation/tao_power_rate/L15480_exact_level_expansions_at_every_root/evidence/_index|evidence/]]: Compare the row convolution and two clock sums with direct
counts. Check the centered products and their leading
Hermite coefficients by rational arithmetic.

[[theory/models_computation/tao_power_rate/L15480_exact_level_expansions_at_every_root/sharpness|sharpness]]: Isolate the next centered product. The absolute average
is a Gaussian integral of a Hermite polynomial. A single
ternary digit detects every bias derivative of the density.

***

**The expansion at a specified root works on a whole bias interval,
including equal weights in both clocks.**

## Statement

Assume the finite-place rational Subspace Theorem at infinity, two,
and three through L15476. On $\mathbb Z_3$ use Haar probability
$\lambda$. For
$$
 h(p)=-p\ln p-(1-p)\ln(1-p),
 \qquad h(p_2)=2p_2\ln 3,\qquad 0<p_2<1,
$$
take a compact interval $I\subset(0,p_2)$. Use the supremum norm
over all ternary roots. On $I\subset(0,1/5)$ every norm estimate
also holds in the Wiener norm $\|f\|_{\mathcal W}=\sum_\chi
|\widehat f(\chi)|$ over the continuous characters of $\mathbb Z_3$.

From $y$ take $H$ inverse steps for the shortcut map
$T(2v)=v$, $T(2v+1)=3v+2$. A zero bit sends $z$ to $2z$.
A one bit requires $z\equiv2\bmod3$ and sends it to $(2z-1)/3$.
For $0\le j\le H$ multiply the number of legal words with $j$
ones by $3^j/\binom Hj$ to obtain $D^0_{H,j}$. Use $D_{H,j}$
for any one of the following normalized counts.

- The full count is $D^0_{H,j}$.
- For the pruned count keep only leaves prime to three and
  multiply the result by $3/2$.
- For $D^{b,u}_{H,j}$ keep only leaves congruent to $u$ modulo
  $3^b$ and multiply the result by $3^b$. Take any integer
  $0\le b\le C\ln(H+2)$ with fixed $C>0$.

Here a leaf is the endpoint in inverse order. All three densities
have integral one. Let $F_p$ be the continuous limiting density of
the full rows in [[theory/models_computation/tao_power_rate/L15476_uniform_rows_below_half_entropy/_index|L15476]].
Put $q=1-p$ and
$$
 b_{H,j}(p)=\binom Hj p^j q^{H-j},\qquad a\in\{0,1\},
 \qquad \rho=1+ap .
$$
Each sum with subscript $K$ below ranges over $H+aj=K$,
$0\le j\le H$. Use one leaf test throughout such a sum, fixed in
differentiation. The indicated bound on $b$ can equivalently use
$C\ln(K+2)$ by changing $C$.

For any fixed integer $s\ge0$ and $A>0$, uniformly for $p\in I$,
$$
 Z_K=\sum_K b_{H,j}(p)D_{H,j},\qquad
 \left\|\partial_p^s\left(Z_K-F_p/\rho\right)\right\|
           \ll_{I,C,s,A} K^{-A}.                                      \tag{1}
$$
For a uniform binary word $B$ with $j$ ones in $H$ places put
$$
 M_d(p;H,j)=\mathbb E\prod_{i=1}^d(B_i-p),\quad
 M_0=1,\qquad
 R_d(p;H,j)=D_{H,j}-\sum_{i<d} M_i(p;H,j)\frac{F_p^{(i)}}{i!}.
$$
Superscripts in parentheses denote bias derivatives.
At $x=j/H\in I$, for every fixed integer $L\ge1$,
$$
 R_{2L}(x;H,j)=
 \frac{(-x(1-x))^L}{2^L L! H^L}F_x^{(2L)}+O(H^{-L-1}).               \tag{2}
$$
Let $G$ have the standard normal law. Define $\operatorname{He}_d$
by $\exp(vz-z^2/2)=\sum_{d\ge0}\operatorname{He}_d(v)z^d/d!$.
For each fixed integer $d\ge1$, uniformly for $p\in I$,
$$
 K^{d/2}\sum_K b_{H,j}(p)\|R_d(p;H,j)\|=
 \frac{(pq\rho)^{d/2}}{\rho d!}
  \mathbb E|\operatorname{He}_d(G)|\cdot\|F_p^{(d)}\|+O(K^{-1/2}).
                                                                        \tag{3}
$$
One may replace both norms in (3) by absolute values at any one
root $y$. The leading coefficients in (2) and (3) are nonzero
in both norms. All bounds are uniform in the indicated parameters
for fixed $I,C$ and fixed orders.

## What it says

At an integer root $z$ and depth $N\ge1$ use $a=0$, $K=N$,
and $y=z$ in shortcut time. For the ordinary map, with odd step
$3v+1$ and even step $v/2$, take $a=1$. At an even $z$ append
the forward halving to $y=z/2$ and set $K=N+1$. At an odd $z$
the first inverse move must double, leaving the even case at depth
$N-1$, so $y=z$ and $K=N$. In forward order pair each odd step with
its following halving. Every expanded shortcut path ends with the
halving from $2y$, so this is a bijection preserving the odd count
and the leaf.

At every unit $y$, give each admitted path weight $t^j$ for
$t=3p/q^{1+a}$. The two clocks $a=0,1$ give equal weights at
$p=1/4$ and $p=(5-\sqrt{21})/2$ respectively. Both lie below
$p_2$, since $h(1/4)>(\ln 3)/2$ and $h(p)/p$ decreases strictly.
Write $J$ for the odd count, and $\Pi_K$ for the law proportional
to $b_{K-aj,j}(p)$. For every $A>0$ the [count formulas](sharpness.md)
give
$$
 \begin{aligned}
 \mathbb E_y J
   &= Kp/\rho-apq/\rho^2+\frac{pq}{\rho}\frac{F_p'(y)}{F_p(y)}
       +O(K^{-A}),\\
 \sqrt K\,d_{\rm TV}(\mathcal L_y(J),\Pi_K)
   &= \sqrt{\frac{pq\rho}{2\pi}}\,
         \left|\frac{F_p'(y)}{F_p(y)}\right|+O(K^{-1/2}).
 \end{aligned}                                                         \tag{4}
$$
The leading variation term is positive at one or both of $1,2$
for each $p$. In (2) the case $L=1$ gives the correction
$-x(1-x)F_x''/(2H)$ to the density at a fixed count.
[[theory/models_computation/tao_power_rate/L15481_leaf_records_on_bias_intervals/_index|L15481]]
uses two such layers to estimate the first forward parities at the leaf.

## What it does not give

The first omitted coefficient may vanish at an individual root.
The estimates count repeated visits and have no first-visit restriction.
The supremum assertion excludes $p=p_2$. The Wiener assertion
excludes $p=1/5$ and does not cover either equal-weight case.
None of the estimates bounds the forward stopping time of $y$.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L15052_level_counts_for_two_clocks/_index|L15052]]
and [[theory/models_computation/tao_power_rate/L15053_the_first_correction_to_the_odd_count/_index|L15053]]
give the depth and count formulas with integrable error envelopes
or at almost every unit, on a larger bias range. Under a signed history
estimate [[theory/models_computation/tao_power_rate/L15076_uniform_derivatives_at_one_quarter/_index|L15076]]
gives uniform limits with a stronger rate at the single bias $1/4$.
The [manuscript](../../../../../paper/parts/p04_backward_tree/prescribed_histories.tex)
gives the extraction and martingale arguments at
`ph_level_density`, `ph_count_shift`, and `ph_all_units`.
Here the residue bound at each count in L15476 yields estimates uniform
on bias intervals at all roots. Equation (3) identifies the size
of every successive error after summing absolute values.

**The search behind “new”.** On 2026-12-26 a search of the claim
ledger, theory, research, and library Markdown used “inverse row”,
“degree elevation”, “joint count law”, “centered products”, “Hermite
polynomial”, “bias one quarter”, “individual depths and exact counts”,
and “uniform estimate for nearby biases”. It found the comparisons
above. L15025 concerns empirical pattern frequencies. L15086 gives
quantitative bounds on the signed shift at $1/4$. The search found
no matching all-order estimate (3) on bias intervals. No separate
literature search was made.

## Standing

Tier 0, author-recorded. An Astra working argument applies the
manuscript's formulas with a stronger estimate on the individual
count errors. A second Astra reader separate from the writer and
card author read the working argument in full. The Astra card
author read and derived the argument, including the coefficient
estimates, and added the sharp remainders (2) and (3). The second
reader checked those derivations as well. These are author checks
without a claim of independent verification.

**Dependency roles.** [[theory/models_computation/tao_power_rate/L15476_uniform_rows_below_half_entropy/_index|L15476(a) and (b)]]
supply the limiting full density and positivity on the units,
and the weighted estimate at a specified count and residue.
The
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place Subspace Theorem]]
enters only through this input at infinity, two, and three over the
rationals. Its statement was checked in the library. This argument
assumes the input throughout and does not check the theorem's proof.

## How to verify

Read the [coefficient and layer argument](_proof.md) and the
[sharp count estimate](sharpness.md). The [exact checks](evidence/_index.md)
compare finite rows with the convolution, test both clocks, and
check the centered products and their first omitted coefficient.

## Roadmap

The proof reduces uniformity on a larger interval to rapid control
of the individual count and residue errors there. A bound on the
sum before taking absolute values would leave that step unresolved.
