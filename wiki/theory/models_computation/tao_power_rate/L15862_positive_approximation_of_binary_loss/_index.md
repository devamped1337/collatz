---
name: theory/models_computation/tao_power_rate/L15862_positive_approximation_of_binary_loss
desc: |
  On time intervals set by a convergent denominator,
  finitely many escaping starts approximate the excess
  binary loss. The error allows intersections between
  their phase intervals. The bound uses the density of
  finite heights and leaves its value open.
tags: []
sources: []
id: L15862
statement: |
  Use the positive shortcut T and W_n(x;s), L_n(s), Q(x),
  theta=log_2 3 of L15861. Let E consist of starts escaping
  to infinity, x_* = min E or infinity for E empty. Then
  kappa=lim_(Y to infinity) #{x>=1:Q(x)<=Y}/Y exists
  and is positive iff E is nonempty. Set
  lambda=(1-theta/2)(1-kappa), F_n(X;s)=sum over
  x in E through X of W_n(x;s), U(M)=(1/M) sum_(0<=n<M)
  sup_s abs(L_n(s)-lambda). For every fixed finite X>=2,
  liminf_n inf_s (L_n(s)-F_n(X;s))>=lambda. Let q grow
  through convergent denominators of theta. For each
  0<delta<1-H_2((1-1/128)/theta), with binary entropy H_2,
  c_delta kappa^(1/delta)<=liminf_(M to infinity) U(M)
  <=limsup_q U(q^2)<=C kappa, and kappa<=C_delta x_*^(-delta).
  For each fixed integer K>=1, M=floor(q/K)^2 and fixed
  real X>=2 the upper limit over q of (1/M) sum_(0<=n<M)
  sup_s abs(L_n(s)-lambda-F_n(X;s)) is at most
  C_delta (kappa/K+kappa/sqrt(log_2 X)+X^(-delta/2)).
  One increasing sequence of averaging lengths gives this
  bound without kappa/K for every fixed X>=2. All constants
  are positive and depend only on indicated subscripts.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13778, L13814, L13897, L14316, L15861]
created: 2026-12-27T02:29:53Z
updated: 2026-12-27T02:29:53Z
---

# theory/models_computation/tao_power_rate/L15862_positive_approximation_of_binary_loss

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15862_positive_approximation_of_binary_loss/_proof|_proof]]: Identify the phase mean, smooth the part before the
tilted minimum, and estimate the distribution of its
date and odd count. Count rotated crossings in blocks.
Separate limiting phases only for a finite list at a
common minimum.

[[theory/models_computation/tao_power_rate/L15862_positive_approximation_of_binary_loss/evidence/_index|evidence/]]: Enumerate strict arrivals by forward iteration, recover
the count rows from geometric gap differences, and test
the positive expansion at exact threshold endpoints.

***

**The excess over the limiting mean can be approximated by
the actual contributions of finitely many escaping starts,
with a supremum over phases taken separately at each date.**

## Statement

Use the positive shortcut $T$, binary logarithms,
$\theta=\log 3$, the odd count $J_n$, and the heights
$Z_n\uparrow Q$ of
[[theory/models_computation/tao_power_rate/L15861_individual_jumps_at_binary_thresholds/_index|L15861]].
At phase $s\bmod1$, $W_n(x;s)$ counts a boundary
$b=2^{k+s}$, $k$ integral, in $[Z_n(x),Z_{n+1}(x))$
with weight $1/b$, and $L_n$ is the sum over $x\ge1$.
Let $\mathcal E$ be the set of starts escaping to infinity,
$x_*=\min\mathcal E$, taking $x_*=\infty$ for the empty set.
The following limit exists and is positive exactly when
$\mathcal E$ is nonempty. Put
$$
 \kappa=\lim_{Y\to\infty}\frac{\#\{x\ge1:Q(x)\le Y\}}Y,
 \qquad\lambda=(1-\theta/2)(1-\kappa).
$$
For $X\ge2$ finite, define
$$
 F_n(X;s)=\sum_{\substack{x\le X\\x\in\mathcal E}}W_n(x;s),
 \qquad \mathcal M_M(V)=\frac1M\sum_{0\le n<M}\sup_s|V_n(s)|.
$$
Then
$$
 \liminf_{n\to\infty}\inf_s\big(L_n(s)-F_n(X;s)\big)
                         \ge\lambda .                           \tag{1}
$$

Let $q$ run through the convergent denominators of $\theta$.
Put $U(M)=\mathcal M_M(L-\lambda)$, $\sigma=1/128$ and
take $0<\delta<1-H_2((1-\sigma)/\theta)$ with binary
entropy $H_2$. Then
$$
 \begin{aligned}
 c_\delta\kappa^{1/\delta}
   &\le\liminf_{M\to\infty}U(M)
      \le\limsup_{q\to\infty}U(q^2)\ll\kappa,\\
 \kappa&\ll_\delta x_*^{-\delta}.
 \end{aligned}                                                   \tag{2}
$$
For every fixed integer $K\ge1$, $M=\lfloor q/K\rfloor^2$,
and every fixed real $X\ge2$,
$$
 \limsup_{q\to\infty}\mathcal M_M(L-\lambda-F(X))
 \ll_\delta\frac{\kappa}K+\frac{\kappa}{\sqrt{\log X}}
                              +X^{-\delta/2}.                   \tag{3}
$$
All constants are positive and depend only on indicated
subscripts. One increasing sequence of averaging lengths
gives the upper bound in (3) without the term $\kappa/K$
for all fixed $X\ge2$.

## What it says

For any prescribed error one can choose $K$ and then a
finite cutoff so the upper limit in (3) is within that
error for every larger fixed cutoff. Each nonzero summand
of $F_n$ lies on the projection of
$[\log Z_n(x),\log Z_{n+1}(x))$ and has size between
$1/Z_{n+1}(x)$ and $1/Z_n(x)$. Both tend to $1/Q(x)$.
Outside fixed neighborhoods of the finitely many limiting
phases $\log Q(x)$, the same bound therefore applies to
the loss minus its center alone.

## What it does not give

The contributing starts need not have distinct limiting
phases. This does not supply their list, a growth rate
for escaping orbits, a value for $\kappa$, or the stated
upper estimate at arbitrary averaging lengths.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L15861_individual_jumps_at_binary_thresholds/_index|L15861]]
controls a single jump. Here a single finite list of
starts accounts for the full excess in a mean of suprema.
The duration estimates for strict arrivals in
[[theory/models_computation/tao_power_rate/L13848_strict_arrivals_at_a_prescribed_duration/_index|L13848]]
concern exponential rates. Here the proof needs summable
errors across durations and odd counts. The argument keeps
the duration in a comparison of one extra inverse step.

**The search behind "new".** On 2026-12-27 the ledger,
related theory and research, and library cards were checked
for binary thresholds, moving phases, positive pulses,
reciprocal loss, and strict arrivals. The comparison is
local to the corpus. No external literature search was made.

## Standing

Proved, tier 0. The positive approximation and its
quantitative bounds come from working notes on the binary
loss. A separate mathematical reader (GPT-6), independent
of the writer of the notes and of the card author, read
the source argument taking a duration estimate and the
loss normalization as inputs. The card author (GPT-6)
derived those two steps from the inputs below and derived
the pre-minimum comparison, positive expansion, time
averages, and finite cutoff bounds. The source reading
carries no verification tier.

**Dependency roles.** At tier 0,
[[theory/models_computation/tao_power_rate/L15861_individual_jumps_at_binary_thresholds/_index|L15861]]
provides the loss, the absolute block bound, the escape
height comparison, and the odd departure count in its proof.
[[theory/models_computation/tao_power_rate/L14316_product_measure_on_components/_index|L14316]]
supplies weak convergence of products on escaping components.
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (2)]]
controls one trit at step one and modulus three.
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814]]
supplies (5) and (6) of its proof, the weighted prefix
bound and the extra digit estimate at prescribed total.
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]]
gives the escape density as a sum over fertile heads.
The card author read the indicated estimates, taking
them at their stated scope.

## How to verify

In the [proof](_proof.md), check the normalization by
$\ln2$, the duration convolution including initial
halvings, and the sign of the phase shift in (13).
Check that both cutoffs are fixed before separating
phases in (18). The
[[theory/models_computation/tao_power_rate/L15862_positive_approximation_of_binary_loss/evidence/_index|finite checks]]
test strict arrivals, the binomial convolution, and
the shifted positive contributions.

## Roadmap

The approximation is proved. The value of $\kappa$ and
the behavior at unrestricted averaging lengths remain open.
