---
name: theory/models_computation/tao_power_rate/L15437_critical_moments_in_two_clocks
desc: |
  Power moments of inverse rows at real orders above one.
  The same branch integral gives the critical coefficient in
  both clocks and the law of a sampled root. A continuous
  positive source can approach the coefficient arbitrarily slowly.
tags: []
sources: []
id: L15437
statement: |
  Assume the rational Subspace Theorem at infinity, 2, and 3.
  Take real r>1, 0<p<1, q=1-p and bounded real g on Z_3.
  For a=0,1 put Z_k=0 for k<0, Z_0=g, Z_k(y)=q Z_(k-1)(2y)
  +3p 1_(y=2 mod 3) Z_(k-1-a)((2y-1)/3) for k>=1. For
  nonnegative g of positive mean the Haar rth moments are bounded
  iff B_r=q^r+3^(r-1)p^r<1. Their kth roots tend to max(1,rho)
  where q^r/rho+3^(r-1)p^r/rho^(1+a)=1, and the kth roots of
  the essential supremum norms to max(1,(3p)^(1/(1+a))). At B_r=1 use
  f,A,B,C,theta,nu of L15436. Take (R_k,m,lambda) equal to
  (Z_k,int g/(1+ap),1+a theta) or to (k-trit projection of f,
  1,theta). For C finite, k^(-1) int |R_k|^r tends to
  |m|^r C/lambda. For C infinite the limit is infinite on
  projections and nonnegative g of positive mean. For theta
  above log_3 2 there is a constant term with rapid remainder
  on projections and sources with rapid first norm trit
  approximation, while one continuous positive source can
  have arbitrarily slow convergence after division by k.
  With C finite and m nonzero, the root weighted by |R_k|^r
  has variation distance o(1) from a prefix of uniformly
  chosen length below floor(k/lambda), with bias theta and
  independent residual of density (f^r-A^r-B^r)/C. Its log
  height has Gaussian fluctuations around nu times the sampled
  length. Orders r+s/k give a locally uniform complex moment
  limit with all fixed derivatives. [map: shortcut and ordinary]
status: proved
tier: 0
depends_on: [L14046, L14301, L15052, L15054, L15435, L15436]
created: 2026-12-26T08:10:39Z
updated: 2026-12-26T08:29:50Z
---

# theory/models_computation/tao_power_rate/L15437_critical_moments_in_two_clocks

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15437_critical_moments_in_two_clocks/_proof|_proof]]: Scale each bit weight by its cost to obtain the exponential
rate. A scalar recursion gives the lower bound at equality
and the correction for rapidly approximable sources.

[[theory/models_computation/tao_power_rate/L15437_critical_moments_in_two_clocks/continuous_sources|continuous_sources]]: A continuous mean-one source lies between one half and three
halves. In both clocks the excess over the linear term can
be larger than any prescribed sublinear rate on a subsequence.

[[theory/models_computation/tao_power_rate/L15437_critical_moments_in_two_clocks/distribution|distribution]]: Expand the critical power into measures on prefixes.
Keeping the residual coordinate gives a coupling for the
log height, the root, and the sampled length.

[[theory/models_computation/tao_power_rate/L15437_critical_moments_in_two_clocks/evidence/_index|evidence/]]: At the fair square exponent test the projection split,
the signed prefix identity, and the scalar recurrence with
exact rational arithmetic in both clocks.

[[theory/models_computation/tao_power_rate/L15437_critical_moments_in_two_clocks/leading_term|leading_term]]: Compare a narrow band of row heights with the density on
slightly wider limits. A lower bias rules out late crossings,
and a convex truncation controls the projection loss.

[[theory/models_computation/tao_power_rate/L15437_critical_moments_in_two_clocks/leaf_records|leaf_records]]: Keep the unnormalized joint mass of the last letters
and source residue. Its derivative errors have a common
majorant in every strictly subcritical finite norm.

***

**Weight a ternary root by a critical power of its inverse
count. A uniformly chosen prefix length and tilted bits then
describe its law in total variation.**

## Statement

Use Haar probability $du$ on $\mathbb Z_3$, natural logarithms,
$0<p<1$, $q=1-p$, and real $r>1$. Set $B_r=q^r+3^{r-1}p^r$.
In shortcut time put $a=0$ and in ordinary time $a=1$.
For bounded real measurable $g$ let $Z_k=Z^a_k(p,g)$ be zero
for $k<0$, equal to $g$ for $k=0$, and for $k\ge1$ put

$$
 Z_k(y)=q Z_{k-1}(2y)
     +3p\,\mathbf1_{y\equiv2\bmod3}Z_{k-1-a}((2y-1)/3).
$$

Thus a bit word $w$ of length $H$ and count $d$ costs $H+ad$.
The full and pruned rows take $g=1$ and
$g=\tfrac32\mathbf1_{\mathbb Z_3^\times}$ respectively.

For $g\ge0$ of positive mean the $r$th moments of $Z_k$ are
bounded exactly when $B_r<1$. For the unique $\rho>0$ with
$q^r/\rho+3^{r-1}p^r/\rho^{1+a}=1$,

$$
 \lim_k\left(\int Z_k^r\,du\right)^{1/k}=\max(1,\rho),\qquad
 \lim_k\|Z_k\|_\infty^{1/k}=\max(1,(3p)^{1/(1+a)}).               \tag{1}
$$

In the strict bounded range there is also
[[theory/models_computation/tao_power_rate/L15437_critical_moments_in_two_clocks/leaf_records|rapid convergence of the marked rows]]
with a common $L^{r+\eta}$ bound for some $\eta>0$, including
fixed derivatives in $p$ on compact subintervals.

### Critical powers

Assume $B_r=1$. Equivalently $1/3<p<p_*$ and $r$ is the
critical order in [[theory/models_computation/tao_power_rate/L15436_critical_tails_of_biased_offsets/_index|L15436]], with $p_*$ the positive
root of $-p\ln p-(1-p)\ln(1-p)=p\ln3$. Use the density $f$ of
the infinite offset $\sum_{j\ge1}3^{j-1}2^{-s_j}$, for one
positions $s_j$ in independent bits of bias $p$ numbered
from one. Put

$$
 \begin{aligned}
 A(y)&=q f(2y), & B(y)&=f(y)-A(y),\\
 \Phi(v,w)&=|v+w|^r-|v|^r-|w|^r, & C&=\int\Phi(A,B)\,du,\\
 \theta&=3^{r-1}p^r, & \nu&=q^r\ln q+\theta\ln(3p)>0 .
 \end{aligned}
$$

Let $P_k$ denote averaging over the first $k$ low trits.
There are two choices of $R_k$, with prefix cost $c(w)$,
mean cost per tilted bit $\lambda$, and limiting factor $m$.

| $R_k$ | $c(w)$ | $\lambda$ | $m$ |
| --- | --- | --- | --- |
| $W_k=P_k f$ | $d$ | $\theta$ | $1$ |
| $Z_k$ | $H+ad$ | $1+a\theta$ | $\int g\,du/(1+ap)$ |

Write $M_k=\int |R_k|^r\,du$. If $C<\infty$, including every
$\theta>\log_3 2$, then

$$
                  M_k/k\ \longrightarrow\ |m|^r C/\lambda.       \tag{2}
$$

If $C=\infty$ the limit is infinite for the projections and
every nonnegative source of positive mean. Thus an $O(k)$
bound in any one of these cases is equivalent to weak
$L^r$ for $f$, meaning $\sup_{T>0} T^r\Pr(f>T)<\infty$.

For $\theta>\log_3 2$ the projections, and rows with
$\|g-P_jg\|_1\ll_D(1+j)^{-D}$ for every $D>0$, satisfy

$$
              M_k=|m|^r C k/\lambda+D_0+O_D((1+k)^{-D})           \tag{3}
$$

for each $D>0$, with [[theory/models_computation/tao_power_rate/L15437_critical_moments_in_two_clocks/_proof|explicit constant]] $D_0$.
This includes Hölder sources. For any prescribed
$\epsilon_k\downarrow0$ of positive numbers, a single
[[theory/models_computation/tao_power_rate/L15437_critical_moments_in_two_clocks/continuous_sources|continuous source]] of mean one in
$[1/2,3/2]$ gives an excess over the linear term of at least
$k^{1-o(1)}$ along a subsequence with excess divided by
$\epsilon_k k$ tending to infinity, for each such bias and
each clock.

### The root law

Take $C<\infty$, $m\ne0$. For a word $w$ let

$$
 Y(w)=\sum_{j=1}^d 3^{j-1}2^{-s_j},\qquad
 F_w(z)=Y(w)+3^d2^{-H}z,\qquad
                    d\pi=\Phi(A,B)\,du/C .
$$

Sample a root with law $|R_k|^r\,du/M_k$. Up to $o(1)$ in
total variation its law for large $k$ is given as follows.

1. Draw $N$ uniformly from $0,\ldots,\lfloor k/\lambda\rfloor-1$.
2. Draw $N$ independent bits of bias $\theta$ to form $w_N$,
   and independently draw $z$ with law $\pi$.
3. Return $y=F_{w_N}(z)$.

The error is $O(k^{-1/2})$ under the hypotheses of (3).
For $\mu_\theta$ the infinite offset law at bias $\theta$
and $\sigma^2=\theta(1-\theta)\ln^2(3p/q)$, there is a
coupling to this experiment with

$$
 \left(y,\frac{\lambda N}k,\frac{\ln|R_k(y)|-\nu N}{\sqrt{N\vee1}}\right)
   \ \Longrightarrow\
    \mu_\theta\otimes\operatorname{Unif}[0,1]\otimes
                                   \mathcal N(0,\sigma^2).          \tag{4}
$$

Allow $m=0$ as well in the next limit. For any continuous
$\varphi$ on $\mathbb Z_3$, locally uniformly for complex $s$
and with each fixed derivative,

$$
 \lim_k \frac1k\int\varphi |R_k|^{r+s/k}\,du
     =\frac{|m|^r C}{\lambda}\left(\int\varphi\,d\mu_\theta\right)
                             \int_0^1 e^{s\nu x/\lambda}\,dx .     \tag{5}
$$

Use value zero at zero when the real part of the exponent
is positive. The [[theory/models_computation/tao_power_rate/L15437_critical_moments_in_two_clocks/distribution|prefix measure identity]]
also gives the leading term before normalization in variation
norm, with bounded error under the hypotheses of (3).

## What it says

The same $C$ controls the clipped moment of $f$ and growth in
all three rows. The mean cost $\lambda$ is taken at bias
$\theta$, whereas the normalization $m$ uses the original $p$.
For fixed $r$ the critical bias is the unique interior root
of $B_r=1$. Indeed this is strictly convex in $p$, decreasing
at zero and above one at one. At $1/3$ it is strictly below
one. At the interior root strict convexity in the exponent
forces $B'_1<0$, giving $p<p_*$. These roots decrease to
$1/3$ with increasing $r$, by the same convexity and divergence
of $B_r$ with $r$ at every $p>1/3$.

## What it does not give

No estimate here applies to a prescribed positive integer.
The critical leading term for signed sources assumes finite
$C$. Finiteness remains undecided here when
$\theta\le\log_3 2$. The essential supremum rate in (1)
does not decide boundedness at $p=1/3$.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L15052_level_counts_for_two_clocks/_index|L15052]]
and [[theory/models_computation/tao_power_rate/L15054_the_digits_and_parities_nearest_the_leaf/_index|L15054]]
give rapid row and terminal record estimates below $p_*$.
Their first norm comparison is used here. The marked estimate
keeps the unnormalized errors with fixed derivatives and
places a common majorant in every strictly allowed finite norm.
[[theory/models_computation/tao_power_rate/L14046_power_sums_of_ternary_offsets/_index|L14046]]
already gives projection growth rates at real orders.
For the full and pruned shortcut rows the two rates in (1)
are contained in
[[theory/models_computation/tao_power_rate/L14051_moments_and_deviations_of_inverse_levels/_index|L14051]]
and [[theory/models_computation/tao_power_rate/L14047_uniform_growth_of_inverse_levels/_index|L14047]].
Take weight $3p/q$ per one and factor out $q^k$.
Nonunit roots allow only zeros. See also
[[theory/models_computation/tao_power_rate/L14177_weighted_levels_of_the_inverse_tree/_index|L14177]]
for the weighted maximum. The calculation here includes
the other clock and arbitrary bounded nonnegative sources
of positive mean. At $p=1/4$ the conditional uniform results
of [[theory/models_computation/tao_power_rate/L15076_uniform_derivatives_at_one_quarter/_index|L15076]]
and [[theory/models_computation/tao_power_rate/L15077_short_leaf_records_at_every_unit/_index|L15077]]
cover every unit for derivatives and short records.

At $p=1/2$, [[theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_index|L13779]]
and [[theory/models_computation/tao_power_rate/L14028_joint_tails_of_parent_weights/_index|L14028]]
give the projection coefficient and a stronger remainder.
Their coefficient is $C/\theta$ here. The collision laws of
[[theory/models_computation/tao_power_rate/L15035_shared_word_and_durations_in_a_collision/_index|L15035]]
and [[theory/models_computation/tao_power_rate/L15036_local_limits_at_a_collision/_index|L15036]]
retain the two durations at the fair square exponent.
[[theory/models_computation/tao_power_rate/L15048_essential_norms_of_syracuse_powers/_index|L15048]]
gives operator and essential norms even on mean-zero inputs
for that gap transfer. Here the coefficient and the root law
hold for a fixed bounded source in two time scales at real
critical order. Even a single continuous positive source can
give arbitrarily slow convergence of the coefficient.

**The search behind "new".** On 2026-12-26 the ledger, theory,
research, and library Markdown were searched for those results,
L15033, L15046 to L15050, L15314, tilted and geometric offsets,
critical moments, weighted inverse levels, row growth, and $3^{r-1}p^r$. This compares
with that corpus only. No outside literature search was made.

## Standing

Recorded at tier 0. The Astra working arguments supplied the
row growth and marked estimates, the critical band comparison,
and the correction for locally constant nonnegative sources.
A second Astra reader checked the critical estimates and
supplied the continuous example and the prefix experiment.
The Astra card author read both arguments, rederived the
comparisons, and extended the correction and variation bound
to signed rapidly approximable sources using the difference
of absolute powers. A further Astra reader, separate from
the working writer and the card author, read the critical
argument, the prefix experiment, and the continuous example.
The initial readings are not assumed independent.
No independent verification record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L15435_conditional_moments_of_ternary_offsets/_index|L15435]] gives the subcritical real norm bounds and
rapid projection convergence. [[theory/models_computation/tao_power_rate/L15436_critical_tails_of_biased_offsets/_index|L15436]] gives
the tail, clipped moment, and higher overlap estimates.
[[theory/models_computation/tao_power_rate/L14301_weighted_inverse_blocks/_index|L14301]]
controls the scaled finite rows.
[[theory/models_computation/tao_power_rate/L14046_power_sums_of_ternary_offsets/_index|L14046]]
gives the projection rate above criticality.
[[theory/models_computation/tao_power_rate/L15052_level_counts_for_two_clocks/_index|L15052]]
and [[theory/models_computation/tao_power_rate/L15054_the_digits_and_parities_nearest_the_leaf/_index|L15054]]
supply the row comparisons from `ph_level_density` and
`ph_leaf_comparison` in
`paper/parts/p04_backward_tree/prescribed_histories.tex`.
These are tier 0 inputs. The density arguments use the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|rational Subspace Theorem]]
at infinity, two, and three with fixed dimension at each
use for the path and digit estimates behind the density
and comparisons. The library records a checked theorem
statement and imports the theorem.

## How to verify

Read [[theory/models_computation/tao_power_rate/L15437_critical_moments_in_two_clocks/_proof|the rates and scalar recursions]],
[[theory/models_computation/tao_power_rate/L15437_critical_moments_in_two_clocks/leaf_records|the marked estimate]], and
[[theory/models_computation/tao_power_rate/L15437_critical_moments_in_two_clocks/leading_term|the leading coefficient proof]].
Check the [[theory/models_computation/tao_power_rate/L15437_critical_moments_in_two_clocks/distribution|root law]] and the
[[theory/models_computation/tao_power_rate/L15437_critical_moments_in_two_clocks/continuous_sources|continuous example]] separately.
The [[theory/models_computation/tao_power_rate/L15437_critical_moments_in_two_clocks/evidence/_index|finite tests]] compare direct
enumeration, branch expansions, and scalar renewal weights.

## Roadmap

A finite-overlap bound in the remaining range of L15436
would remove the alternative in (2).
