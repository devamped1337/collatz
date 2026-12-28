---
name: theory/models_computation/tao_power_rate/L15320_lower_tail_of_one_ternary_residue
desc: |
  For a fair word of fixed length, the lower tail of its
  normalized ternary residue has a normal transition. The
  limiting ratio below the transition is the first product
  moment on escape. The centered harmonic sum over a period
  has increments of finite total variation. Neither estimate
  rules out escape.
tags: []
sources: []
id: L15320
statement: |
  Take T(2v)=v, T(2v+1)=3v+2 on positive integers. Let E be
  the starts tending to infinity, p_E their natural density,
  q(x) on E the product of 3u/(3u+1) over all odd departures
  u from x, and kappa_a the limit of X^(-1) sum_(x<=X in E)
  q(x)^a for real a>=0. Put c=ln(4/3)/2, sigma=ln(3)/(2c).
  In a uniform n-bit word, number positions from one at the
  right. For ones at h_1<...<h_j set R_n=sum_(i=1..j)
  3^(i-1) 2^(-h_i), r_n the least positive representative
  of R_n mod 3^j using modular inverses, Z_n=r_n/3^j,
  delta_n=(r_n-R_n)/3^j in the reals. Use r_n=1 for j=0.
  For 0<t<=1 with X=2^n t tending to infinity put
  z=(n-ln(X)/c)/(sigma sqrt(ln(X)/c)). For a_n>0 tending
  to finite a>=0 with a_n sqrt(ln X) tending to infinity,
  Pr(delta_n^(1-a_n) Z_n^(a_n)<=t)/t=1-Phi(z)(1-kappa_a)+o(1)
  with Phi standard normal. Here kappa_0=p_E. For a>0,
  p_E-kappa_a=sum_(odd v in E) lambda_v q(v)^a
  ((1+1/(3v))^a-1), lambda_v the natural density visiting v.
  For E nonempty and a>0, 0<kappa_a<p_E. Put F_n=E[1/Z_n],
  K_n(v)=E[3^j [r_n=v mod 3^j]], H_n=sum_(1<=v<=3^n)
  (K_n(v)-1)/v. Then H_n=F_n-n ln(3)/2-EulerGamma+O((2/3)^n).
  With Delta f_n=f_(n+1)-f_n, Delta H_n tends to c kappa_1
  and Delta F_n to ln(3)/2+c kappa_1, both with summable
  absolute successive differences. Thus H_n/n tends to zero
  iff no positive integer escapes. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13901, L14130, L14131, L14132, L14316, L15319]
created: 2026-12-25T22:38:29Z
updated: 2026-12-25T22:38:34Z
---

# theory/models_computation/tao_power_rate/L15320_lower_tail_of_one_ternary_residue

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15320_lower_tail_of_one_ternary_residue/_proof|_proof]]: Transfer the residue cutoff to the binary grid. Split at the
first small site, retaining its arrival time and label. Sum
the tail law over logarithmic scales. Transport the signed
change in a ternary period to control successive increments.

***

**A single ternary residue detects escape through its lower
tail. The harmonic sum over one period detects the same
quantity through successive differences.**

## Statement

Take $T(2v)=v$, $T(2v+1)=3v+2$ on the positive integers.
Let $E$ be the starts tending to infinity, $p_E$ their natural
density, and $\lambda_v$ the natural density of all starts
ever visiting $v$, including at time zero. For $x\in E$ and
real $a\ge0$ put
$$
 q(x)=\prod_{i\ge0,\ T^i x\ {\rm odd}}
           \frac{3T^i x}{3T^i x+1},\qquad
 \kappa_a=\lim_{X\to\infty}\frac1X
              \sum_{x\le X,\ x\in E}q(x)^a .
$$
These are the moments of the limiting measure on escape
in L14316, with $\kappa_0=p_E$.

Draw a uniform binary word of length $n$. Number its positions
from one at the right and list its ones at $h_1<\cdots<h_j$.
Use modular inverses of two to set
$$
 R_n=\sum_{i=1}^j3^{i-1}2^{-h_i},\qquad
 r_n\equiv R_n\pmod{3^j},\qquad 1\le r_n\le3^j .
$$
Put $Z_n=r_n/3^j$ and $\delta_n=(r_n-R_n)/3^j$, taking
the difference in the reals. Both equal one when $j=0$.

Let $c=\tfrac12\ln(4/3)$, $\sigma=(\ln3)/(2c)$, and let
$\Phi$ be the standard normal distribution function. For any
$0<t=t_n\le1$ with $X=2^n t\to\infty$ set
$$
                  z=\frac{n-\ln X/c}{\sigma\sqrt{\ln X/c}} .
$$
For any $a_n>0$ with finite limit $a\ge0$ and
$a_n\sqrt{\ln X}\to\infty$,
$$
 \frac{\Pr(\delta_n^{1-a_n} Z_n^{a_n}\le t)}{t}
      =1-\Phi(z)(1-\kappa_a)+o(1).                             \tag{1}
$$
For $a>0$,
$$
 p_E-\kappa_a=
 \sum_{v\in E,\ v\ {\rm odd}}\lambda_v q(v)^a
             \left((1+1/(3v))^a-1\right).                     \tag{2}
$$
If $E$ is nonempty then $0<\kappa_a<p_E$ for every $a>0$.

For $n\ge0$ put
$$
 F_n=\mathbb E[1/Z_n],\qquad
 K_n(v)=\mathbb E\left[3^j {\bf1}_{r_n\equiv v\bmod3^j}\right],
 \qquad H_n=\sum_{v=1}^{3^n}\frac{K_n(v)-1}{v}.
$$
With $\Delta f_n=f_{n+1}-f_n$ and Euler's constant
$\gamma_{\rm E}$,
$$
 \begin{aligned}
 H_n&=F_n-\tfrac n2\ln3-\gamma_{\rm E}+O((2/3)^n),\\
 \Delta H_n&\longrightarrow c\kappa_1,\qquad
 \Delta F_n\longrightarrow \tfrac12\ln3+c\kappa_1,\\
 \sum_{n\ge0}\left(|\Delta^2 H_n|+|\Delta^2 F_n|\right)&<\infty .
 \end{aligned}                                                  \tag{3}
$$

## What it says

Take $t=2^{-n}e^{sn}$ for fixed $0<s<c$. With $a_n=1$
the ratio $\Pr(Z_n\le t)/t$ tends to $\kappa_1$.
At $s=c$ the limit is $(1+\kappa_1)/2$, and at
$c<s\le\ln2$ it is one. In the first range using
$a_n=n^{-1/4}$ in (1) gives $p_E$ itself, at the cost of
using the real offset too. An identically zero exponent
would give just the uniform grid.

By (3), $H_n/n\to c\kappa_1$. A subsequence with
$H_n/n\to0$ or $\Delta H_n\to0$ is equivalent to absence
of escape.

## What it does not give

The formulas supply no upper bound forcing $\kappa_1=0$.
Every eventual cycle contributes zero to the surviving
product. Excluding escape by this test would still allow
additional cycles.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13788_zero_trits/_index|L13788]]
uses balanced words or a fixed number of independent geometric
gaps. There escape forces an excess at a small residue cutoff.
[[theory/models_computation/tao_power_rate/L13846_harmonic_law_of_ternary_representatives/_index|L13846]]
uses a fixed number of gaps and the least positive odd lift
with a reciprocal weight.
[[theory/models_computation/tao_power_rate/L15049_harmonic_sampling_and_reflection/_index|L15049]]
gives exact harmonic increments on odd representatives.
[[research/kills_and_linear_floor/open_leads|Item 9 on divergence]]
reports the slope for the corresponding odd sum.

Here the shortcut duration is fixed, the odd count varies,
and the period sum includes all sites. The lower tail uses
the unweighted word law. Its transition identifies the
limit of the individual harmonic increments. The two
cutoffs in L15319 address all misses, including cycles.

**The search behind "new".** On 2026-12-25 the ledger,
theory, research, and library were searched for lower tail,
least positive representative, ternary densities, harmonic
sampling, the offset $3^{i-1}2^{-h_i}$, the differences
$K_{n+1}-K_n$, and references to L13846, L13901, and L14316.
No external literature search was made.

## Standing

Proved, tier 0, recorded by Plasma AI. Working notes gave the
fixed-exponent tail formula, the visitor sum, and the harmonic
slope. The card author derived the proof, including the
extension to moving exponents and the transport estimate for
increments. A separate reader checked the threshold argument,
the harmonic correction, and the variation bound. These are
paper arguments using the inputs below at tier 0.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L15319_two_ternary_cutoffs_for_misses/_index|L15319, proof Section 1]]
gives the exact grid and product identity.
[[theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima/_index|L14130]]
gives the first-site law and tightness of the tilted minimum.
[[theory/models_computation/tao_power_rate/L14131_joint_landing_time_and_label/_index|L14131]]
gives the normal approximation with the first site retained.
[[theory/models_computation/tao_power_rate/L14316_product_measure_on_components/_index|L14316]]
supplies the limiting measure on escape and its proof bounds
the reciprocal tail on distinct paths.
[[theory/models_computation/tao_power_rate/L14132_predecessors_in_every_dyadic_interval/_index|L14132]]
gives the visitor densities and their positivity at sites
prime to three.
[[theory/models_computation/tao_power_rate/L13901_harmonic_endpoint_sources/_index|L13901 (2), (4)]]
supplies the mean difference bound for successive periods
used in (3).

## How to verify

In the [proof](_proof.md), check the miss probability before
increasing the finite target, the time left on a cycle when
$a_n$ shrinks, and the first term of the harmonic sum in each
residue class. For the increments, check the incoming mass
across the truncation and the loss of absolute mass under
discounted transport. No computation is needed.

## Roadmap

It would suffice to prove that the centered harmonic
increment has nonpositive lower limit. The variation bound
controls the changes in this increment without forcing
its limit to vanish.
