---
name: theory/models_computation/tao_power_rate/L15898_time_differences_of_binary_loss
desc: |
  At each fixed binary phase the first three time
  differences are summable to specified powers, with
  uniform bounds. The errors from the phase mean at
  the same date are summable with logarithmic weights.
tags: []
sources: []
id: L15898
statement: |
  Use the positive shortcut T and binary loss L_n(s),
  crossings W_n(x;s), theta=log_2 3 and lambda of L15647.
  Put L_n=0 for n<0, Delta L_n=L_n-L_(n-1), and
  d_n=integral_0^1 L_n(s) ds. For h=1 and p>143/10,
  h=2 and p>1, or h=3 and p=1, the supremum over
  phases s of sum_(n>=0) abs(Delta^h L_n(s))^p is
  finite. At each fixed s the subsequential limits
  of L_n(s) in the extended real line form the closed
  interval from lambda to limsup_n L_n(s). Also
  sup_s sum_(n>=2) abs(L_n(s)-d_n)/(n ln n) is finite.
  Put P f(s)=(f(s)+f(s+theta))/2, f_0=L_0, and
  f_(r+1)(s)=(1/2) sum_(x>=1) (3[x=2 mod 3]-1)
  W_r(x;s+theta) for r>=0. For 0<delta<1 let
  V_n(s)=sum_(delta n<=r<=n) P^(n-r)(f_r-integral_0^1 f_r)(s).
  Then sup_s sum_(n>=1) abs(V_n(s))/n is finite.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L328, L13897, L15646, L15647]
created: 2026-12-27T03:51:07Z
updated: 2026-12-27T03:51:07Z
---

# theory/models_computation/tao_power_rate/L15898_time_differences_of_binary_loss

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15898_time_differences_of_binary_loss/_proof|_proof]]: Sum crossing intervals at a common input before
taking variation. Apply rotation discrepancy to
short blocks of lags for first differences and
to binomial level sets for the centered errors.

[[theory/models_computation/tao_power_rate/L15898_time_differences_of_binary_loss/evidence/_index|evidence/]]: Compare time differences of a finite forced rotation
with the lag kernels for orders one through three.
Check consecutive crossing sums on the same inputs.

***

**At every fixed phase the binary loss changes by a
vanishing amount from one date to the next. Its third
differences are absolutely summable.**

## Statement

On the positive integers take $T(2x)=x$, $T(2x+1)=3x+2$.
Let $\theta=\log_2 3$, let $J_n(x)$ count odd departures
before date $n$, and put $Z_n(x)=2^n3^{-J_n(x)}T^nx$.
Use the loss and fixed-phase lower limit $\lambda$ of
[[theory/models_computation/tao_power_rate/L15647_loss_at_a_binary_threshold/_index|L15647]].
At phase $s\bmod1$ put
$$
 \begin{aligned}
 W_n(x;s)&=\sum_{k\in\mathbb Z}2^{-k-s}
                    [Z_n(x)\le2^{k+s}<Z_{n+1}(x)],\\
 L_n(s)&=\sum_{x\ge1}W_n(x;s),\qquad
 d_n=\int_0^1L_n(s)\,ds .
 \end{aligned}
$$
The mean $d_n=D'_n/\ln2$ of the loss at date $n$ tends
to $\lambda$ by
[[theory/models_computation/tao_power_rate/L15646_reciprocal_loss_at_a_fixed_shortcut_time/_index|L15646 (4)]].

Extend $L_n$ by zero at negative dates and use the
backward difference $\Delta L_n=L_n-L_{n-1}$. Then
$$
 \sup_s\sum_{n\ge0}|\Delta^h L_n(s)|^p<\infty
 \quad\text{for}\quad
 \begin{cases}
 h=1,\quad p>143/10,\\
 h=2,\quad p>1,\\
 h=3,\quad p=1 .
 \end{cases}                                                   \tag{1}
$$
For every fixed $s$ the set of subsequential limits in
the extended real line is the closed interval
$[\lambda,\limsup_n L_n(s)]$.

The error from the mean satisfies
$$
       \sup_s\sum_{n\ge2}\frac{|L_n(s)-d_n|}{n\ln n}<\infty .   \tag{2}
$$
To specify a stronger bound for recent terms, set
$$
 \begin{aligned}
 P f(s)&=\tfrac12(f(s)+f(s+\theta)),&
 f^\circ&=f-\int_0^1 f,\\
 f_0&=L_0,&
 f_{r+1}(s)&=\tfrac12\sum_{x\ge1}
                  (3[x\equiv2\bmod3]-1)W_r(x;s+\theta).
 \end{aligned}
$$
Thus $L_n-d_n=\sum_{r=0}^n P^{n-r} f_r^\circ$.
For every fixed $0<\delta<1$,
$$
 \sup_s\sum_{n\ge1}\frac1n
     \left|\sum_{\delta n\le r\le n}P^{n-r} f_r^\circ(s)\right|
                       <\infty .                              \tag{3}
$$

## What it says

The phase is chosen once for each sum. The bounds apply
also at exact crossing endpoints. If the loss at one
phase rises above its lower limit infinitely often by
a fixed amount, it approaches every intermediate value
along subsequences.

## What it does not give

These estimates leave convergence at phase zero open.
The supremum is outside the sums. In (2) the center
is the mean at the same date. Convergence of that mean
to $\lambda$ alone gives no summable rate for the
replacement.

## What was on file and what is new

L15647 gives vanishing mean absolute error at a fixed
phase, uniformly in the choice of phase. Here time
differences are controlled at every date in a power
sum, and errors from the date's mean have a convergent
weighted sum.

**Search scope.** On 2026-12-27 the ledger, related
theory, research, library cards, and proposed binary
loss results were checked for time differences,
binomial rotations, and loss at binary thresholds.
This comparison is local to the corpus.

## Standing

Proved, tier 0. The statement and argument come from
working notes on the forced rotation. The card author
(GPT-6) derived the lag estimates, the variation bound
after grouping, and the summation over scales. The
inputs below were read at their indicated scope and
taken as given. No verification record is filed.
A separate GPT-6 reader checked the argument in the working
text at the stated hypotheses. This reading confers no tier.

**Dependency roles.** At tier 0,
[[theory/models_computation/tao_power_rate/L15646_reciprocal_loss_at_a_fixed_shortcut_time/_index|L15646 (4)]]
identifies the limit of the phase means.
[[theory/models_computation/tao_power_rate/L15647_loss_at_a_binary_threshold/_index|L15647]]
gives the lower limit, the phase recursion, and the
early absolute bound in the proof of (5).
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (2)]]
controls the group coefficients at modulus three.
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]]
at tier 1 gives the denominator growth bound for the
rotation estimates through
[[../library/rhin_1987_pade_effective_measures/proposition|Rhin's Proposition on p. 160]].
The library checked the statement of that published
input. Its proof is unverified.

## How to verify

In the [proof](_proof.md) check the order of the
supremum and sum, the use of whole intervals of source
dates, and how many scales contain each fixed date.
The [[theory/models_computation/tao_power_rate/L15898_time_differences_of_binary_loss/evidence/_index|finite checks]]
compare lag kernels with direct time differences and
test the consecutive crossing sums.

## Roadmap

Summability is proved in the stated ranges. These
bounds leave the optimal ranges and convergence
at every fixed phase undetermined.
