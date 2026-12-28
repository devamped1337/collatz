---
name: theory/models_computation/tao_power_rate/L15546_gaussian_correlations_of_block_differences
desc: |
  The inner products of consecutive block differences have a
  Gaussian limit when their degrees differ by order sqrt(ln H).
  Two binary rows at a prescribed start give a test for reaching
  one. The bound that would make every start pass is missing.
tags: []
sources:
  - "Corvaja and Zannier, On the length of the continued fraction for values of quotients of power sums (2005), p. 741, Subspace Theorem"
id: L15546
statement: |
  Use T(2x)=x, T(2x+1)=3x+2 with odd count J_h before date h.
  Take the labels E, norm, blocks A_j(H), rows R, and constants
  L, kappa, C_1 of L15545. Set t=ln H and D_j=A_(j+1)-A_j.
  For u,v>=0 put i=floor(u sqrt(t)), j=floor(v sqrt(t)).
  Then sqrt(t) <D_i,D_j>/C_1 tends to exp(-kappa (u-v)^2)
  uniformly on compact squares. For i,j=O(sqrt(t)),
  ||A_i-A_j||^2/sqrt(t)=G(|i-j|/sqrt(t))+o(1), with G(w)
  the integral of C_1 exp(-kappa (u-v)^2) over [0,w]^2.
  For 0<=i<j=o(t), d=j-i, the squared norm is asymptotic
  to C_1 d^2/sqrt(t) if d=o(sqrt(t)), and to d/L if
  d/sqrt(t) tends to infinity.
  Put h=floor(sqrt(t)), q=2^h, j_r=J_h(r), v_r=T^h r.
  Uniformly for 0<=r,s<q, the squared norm of
  R(j_r,v_r,H)-R(j_s,v_s,H) divided by sqrt(t) is
  G(|j_r-j_s|/sqrt(t))+o(1). At r=m fixed positive and
  s=1 this tends to zero iff m reaches one. On a miss the
  lower limit is at least G(1/log_2(10/3)-1/2)>0.
  Under the finite-place rational Subspace Theorem all inner
  products are realized by integer marks of L15545 at fixed H
  first. In the row test average f(q(x+l)+r)-f(q(x+l)+s)
  over 0<=l<H, then take the normalized second moment as
  X tends to infinity before H grows. One may use the indicator
  of visiting five, including date zero. [map: shortcut T]
status: proved
tier: 0
depends_on: [L14132, L14558, L14665, L14683, L15545]
created: 2026-12-26T11:50:07Z
updated: 2026-12-26T11:50:07Z
---

# theory/models_computation/tao_power_rate/L15546_gaussian_correlations_of_block_differences

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15546_gaussian_correlations_of_block_differences/_proof|_proof]]: The norms of forward differences determine all derivatives
on the diagonal of a limiting kernel. A Taylor bound then
determines the kernel everywhere. Summation and a binary
prefix give the test at a fixed start.

[[theory/models_computation/tao_power_rate/L15546_gaussian_correlations_of_block_differences/evidence/_index|evidence/]]: Compare inner products from adjusted count thresholds and
pair distances. Test binary lifts and visits to five away
from the defect.

***

**The correlations of first differences across degrees have
a Gaussian limit. Summing them gives a test for a specified
start to reach one.**

## Statement

Use $T(2x)=x$, $T(2x+1)=3x+2$ and count the odd departures
before date $h$ by $J_h$. Use the labels and norm of
[[theory/models_computation/tao_power_rate/L15545_cancellation_in_averages_of_affine_sections/_index|L15545]].
Thus $E(j,v)$ denotes $x\mapsto3^j x+v$ and the squared
distance of two labels is their coalescence distance divided
by $L=L(0,1)$. For $H$ a positive integer put
$$
 \begin{aligned}
 A_j(H)&=\frac1{3^j H}\sum_{0\le v<3^j H} E(j,v),&
 D_j(H)&=A_{j+1}(H)-A_j(H),\\
 R(j,r,H)&=\frac1H\sum_{0\le l<H} E(j,3^j l+r),&
 t&=\ln H .
 \end{aligned}
$$
Write $\kappa=\ln(2/\sqrt3)$, $C_1=\sqrt{\kappa/\pi}/L$.
The arguments $H$ are suppressed when common.

**Correlations.** Take $i=\lfloor u\sqrt t\rfloor$,
$j=\lfloor v\sqrt t\rfloor$. Uniformly on $[0,B]^2$ in
$(u,v)$ for each fixed $B>0$,
$$
 \frac{\sqrt t}{C_1}\langle D_i,D_j\rangle_*
            \ \longrightarrow\ \exp(-\kappa(u-v)^2).            \tag{1}
$$
Consequently, uniformly for $0\le i,j\le B\sqrt t$,
$$
 \frac{\|A_i-A_j\|_*^2}{\sqrt t}
     =G\left(\frac{|i-j|}{\sqrt t}\right)+o(1),\qquad
 G(w)=C_1\int_0^w\int_0^w e^{-\kappa(u-v)^2}\,du\,dv.           \tag{2}
$$
For $0\le i<j=o(t)$ with $d=j-i$ we have the relative estimates
$$
 \|A_i-A_j\|_*^2\sim
 \begin{cases}
   C_1 d^2/\sqrt t & d=o(\sqrt t),\\
   d/L            & d/\sqrt t\longrightarrow\infty .
 \end{cases}                                                  \tag{3}
$$

**A prescribed start.** Put $h=\lfloor\sqrt t\rfloor$, $q=2^h$,
$j_r=J_h(r)$, and $v_r=T^h r$. Uniformly for $0\le r,s<q$,
$$
 Z_{r,s}(H)=
 \frac{\|R(j_r,v_r,H)-R(j_s,v_s,H)\|_*^2}{\sqrt t}
       =G\left(\frac{|j_r-j_s|}{\sqrt t}\right)+o(1).           \tag{4}
$$
Fix a positive integer $m$. Eventually $m,1<q$. If $m$ reaches
one then $Z_{m,1}(H)\to0$. Otherwise
$$
   \liminf_{H\to\infty} Z_{m,1}(H)
       \ \ge\ G\left(\frac1{\log_2(10/3)}-\frac12\right)>0 .   \tag{5}
$$

**Integer marks.** Assume the finite-place rational Subspace
Theorem for this interpretation only. Use any bounded real $f$
invariant outside a finite set of positive integers, zero on
nonpositive arguments, of positive natural variance $V$. This
includes the indicator of visiting five at any date from zero
onwards. Interpret $E(j,v)$ by $f(3^j x+v)$ and the inner
products by polarization of $\lim_X\mathcal E_X$ in L15545.
In particular, with $\gamma=\kappa/\ln 2$ and
$$
 W_{r,s,H}(x)=\frac1H\sum_{0\le l<H}
       \big(f(q(x+l)+r)-f(q(x+l)+s)\big),
$$
the quantity on the left of (4) is exactly
$$
  \frac1{\sqrt t}\lim_{X\to\infty}
     \frac{\sqrt{\log_2 X}}{4 L V\sqrt{\gamma/\pi}\,X}
             \sum_{1\le x\le X}|W_{r,s,H}(x)|^2                \tag{6}
$$
for every $H\ge2$. Take this limit before sending $H$ to infinity.

## What it says

The Gaussian describes inner products of individual first
differences. Its integral gives the leading profile of the
squared distance between block averages. Taking a mixed
difference in (2) cannot recover (1). The error allowed in
(2) can exceed the size of that difference.

Formula (6) tests a prescribed pair with one mark that has
positive variance whether or not there is a miss. It squares
after taking the signed average of the two rows. A visitor has
a bounded count gap from one. Every miss has a linear count gap
from one, large enough for (5).

## What it does not give

The conjecture is equivalent to $Z_{m,1}(H)\to0$ for every
fixed positive $m$. No estimate here proves that bound. The
limit in (6) discards every fixed initial segment at each $H$.
In particular the term with input $m$ itself never enters
the sum. There is no assertion for simultaneous growth of
$X$ and $H$.

## What was on file and what is new

The [[research/basin_section_rigidity/kernel_geometry|section metric]]
gives distances of individual affine labels. The
[[theory/models_computation/tao_power_rate/L14683_stable_length_of_the_coalescence_metric/_index|stable length estimate]]
describes powers of a fixed map. Here the blocks grow with the
degree and their first differences become small. The information
in (1) persists at this smaller scale. A comparison of single
binary lifts by their probability of disagreement uses a
different statistic from the square of the average in (6).

**The search behind "new".** The search on 2026-12-26 covered
the ledger, theory, research, library pages, the parts of the
paper on pairs, and pending changes. Terms included coalescence
distance, affine sections, Gaussian correlation, square-root
separation, $3^j H$, $A_j(H)$, $(u-v)^2$, and $J_h(m)-J_h(1)$.
The comparison concerns these sources. No outside literature
search was made.

## Standing

Proved at tier 0. An Astra writer proposed the Gaussian limit
and the test at a fixed start. An Astra reader independent of
the writer and the card's author examined the working proof.
The Astra author of the card read the entire argument and
derived the [proof](_proof.md), including the uniform passage
to kernels, the two relative estimates, and the separation
of visitors from misses. The inputs below are used at tier 0
without rederiving their proofs. No independent verification
record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L15545_cancellation_in_averages_of_affine_sections/_index|L15545]]
gives all fixed orders of the squared norms, the uniform
class estimate, and the integer interpretation.
[[theory/models_computation/tao_power_rate/L14558_coalescence_metric_on_affine_maps/_index|L14558 (b)]]
allows right composition by a power of three.
[[theory/models_computation/tao_power_rate/L14665_upper_bound_for_the_constant_of_a_shift/_index|L14665 (b)]]
bounds the cost of replacing a block by its first label.
[[theory/models_computation/tao_power_rate/L14683_stable_length_of_the_coalescence_metric/_index|L14683 (d)]],
specifically [[theory/models_computation/tao_power_rate/L14683_stable_length_of_the_coalescence_metric/_proof|equation (3) in its proof]],
gives $L(d,0)=d+O(1)$ for the large gaps in (3).
[[theory/models_computation/tao_power_rate/L14132_predecessors_in_every_dyadic_interval/_index|L14132]]
gives positive densities of the two visiting sets used for
the example.

Only (6) and the interpretation of the other inner products
by marks use the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
through L15545. This is the fixed-dimensional statement for
fixed independent rational forms at each of finitely many
places, including infinity, and a fixed positive exponent.
The library records **claims checked** for this statement.

## How to verify

In the [proof](_proof.md) check the derivative on the mesh,
the signs of the diagonal derivatives, the Taylor remainder,
and the order of limits in (6). The
[[theory/models_computation/tao_power_rate/L15546_gaussian_correlations_of_block_differences/evidence/_index|finite checks]]
compare two calculations of the inner products and test the
binary prefix identity with the mark of visiting five.

## Roadmap

The remaining question for the test is to bound the squared
norm of the prescribed row difference by $o(\sqrt{\ln H})$
for every fixed $m$.
