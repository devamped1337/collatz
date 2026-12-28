---
name: theory/models_computation/tao_power_rate/L15647_loss_at_a_binary_threshold
desc: |
  At every fixed phase the mean absolute error of
  the binary threshold loss tends to zero, uniformly
  in that choice. An escaping start forces a positive
  error for moving phases even on a finite mesh.
tags: []
sources: []
id: L15647
statement: |
  Use positive T(2u)=u, T(2u+1)=3u+2. Let J_n count odd
  departures in n steps, Z_n(x)=2^n T^n(x)/3^J_n(x),
  Q=lim Z_n, kappa=lim #{x>=1:Q(x)<=Y}/Y as Y grows,
  theta=log_2 3, gamma=1-theta/2, lambda=gamma(1-kappa).
  Write L_n(s) for the sum of 1/b over all positive x and
  b=2^(k+s), k integral, with Z_n(x)<=b<Z_(n+1)(x).
  It is finite at every real s. As n grows inf_s L_n(s)
  tends to lambda and integral_0^1 abs(L_n-lambda) tends
  to zero. As M grows sup_s (1/M) sum_(0<=n<M)
  abs(L_n(s)-lambda) tends to zero. Every fixed s has
  liminf L_n(s)=lambda. No escape is equivalent to this
  liminf being at least gamma at one fixed s. For each
  escaping x the liminf of (1/M) sum_(0<=n<M)
  max_(0<=h<2^n, h integer) abs(L_n(h/2^n)-lambda)
  is at least 1/(theta Q(x))>0. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13897, L14150, L15646]
created: 2026-12-26T23:07:29Z
updated: 2026-12-27T05:04:27Z
---

# theory/models_computation/tao_power_rate/L15647_loss_at_a_binary_threshold

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15647_loss_at_a_binary_threshold/_proof|_proof]]: Average each fixed endpoint with binomial weights.
Use the first input trit to control the accumulated
error at a fixed phase, then truncate the dates.

[[theory/models_computation/tao_power_rate/L15647_loss_at_a_binary_threshold/evidence/_index|evidence/]]: Compare direct crossings with inverse counts.
Check the parents of each endpoint at three
exact phase multipliers.

***

**Fix one phase for all dates. The lower limit of the loss
detects escape. When a start escapes, the largest error
over a moving finite grid stays positive on average.**

## Statement

Use $T(2u)=u$, $T(2u+1)=3u+2$ on positive integers.
Let $J_n$ count the odd departures before time $n$ and put
$Z_n(x)=2^n3^{-J_n(x)}T^nx$. Thus $Z_0=x$ and $Z_n\uparrow Q$,
allowing infinity. Write $\theta=\log_2 3$, $\gamma=1-\theta/2$,
$\kappa$ for the asymptotic number of starts with $Q(x)\le Y$ divided
by $Y$ as $Y\to\infty$. By [[theory/models_computation/tao_power_rate/L15646_reciprocal_loss_at_a_fixed_shortcut_time/_index|L15646]] $\kappa>0$ exactly on existence of an
escaping integer. For $s\bmod1$ define
$$
 \begin{aligned}
 W_n(x;s)&=\sum_{k\in\mathbb Z} 2^{-k-s}
            [Z_n(x)\le 2^{k+s}<Z_{n+1}(x)],\\
 L_n(s)&=\sum_{x\ge1} W_n(x;s),\qquad
                \lambda=\gamma(1-\kappa).
 \end{aligned}
$$
Thus each input either contributes the reciprocal of a single
crossed boundary in this phase or contributes nothing.
At every phase $\sum_n W_n(x;s)\le2/x$.
The phase average of $W_n$ is
$(1/Z_n(x)-1/Z_{n+1}(x))/\ln2$.

**Fixed phase and moving phase.**

For every $s$,
$$
 \boxed{\displaystyle
   \liminf_{n\to\infty} L_n(s)=\lambda,\qquad
   \lim_{M\to\infty}\sup_s\frac1M
       \sum_{n<M}|L_n(s)-\lambda|=0 .}                         \tag{1}
$$
In fact $\inf_s L_n(s)\to\lambda$ and
$\int_0^1|L_n(s)-\lambda|\,ds\to0$ without averaging over
dates. Thus a single phase with $\liminf L_n(s)\ge\gamma$
would imply no escape. The order of supremum and average in
(1) matters. If any $x$ escapes, then
$$
 \liminf_{M\to\infty}\frac1M\sum_{n<M}
             \sup_s |L_n(s)-\lambda|\ \ge\ \frac{1}{\theta Q(x)} .
                                                                    \tag{2}
$$
The same lower bound holds with the supremum restricted
to phases $h2^{-n}$ with integer $0\le h<2^n$.
There is no assumption that the excess in (2) identifies an
individual positive start effectively.

A test using integers alone is available at $s=0$. For each
$j\le n$ and $m\ge1$ put
$y_{j,m}=\lfloor3^j/2^m\rfloor$.
Then
$$
 L_n(0)=2^{-n}+\sum_{\substack{1\le j\le n,\ 1\le m\le\theta j\\
          y_{j,m}\ {\rm odd},\ 3(3^j\bmod 2^m)<2^m}}
     2^{m-n}\#\{x\ge1:T^nx=y_{j,m},\ J_n(x)=j\}.               \tag{3}
$$

## What it says

At each fixed shift of the logarithmic grid, most dates
have loss near the same constant. The limit inferior equals
$\gamma$ at one fixed phase if and only if there is no escape.
Formula (3) uses only integer operations through input $2^n$.

## What it does not give

This does not evaluate $\kappa$, imply convergence at each
fixed phase or exclude extra cycles. The mesh in (2) gives
a lower bound on the limit inferior of the averages.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L15646_reciprocal_loss_at_a_fixed_shortcut_time/_index|L15646]] controls the integrated loss and identifies
the fixed-site limits. Here the test retains exact boundaries
at one prescribed shift. It distinguishes averaging after
choosing a phase from choosing it at each date.

**The search behind "new".** On 2026-12-26 the ledger,
theory, research and library cards were searched for
binary and dyadic thresholds, loss, completed heights,
moving phases and reciprocal drops. The comparison is
local to the corpus. No external priority search was made.

## Standing

Proved, tier 0. The Codex (GPT-6) card author derived the
phase recursion and both bounds. A separate Codex (GPT-6)
reader reconstructed the argument and checked the finite
mesh qualification. No verification record is filed.

**Dependency roles.** At tier 0,
[[theory/models_computation/tao_power_rate/L15646_reciprocal_loss_at_a_fixed_shortcut_time/_index|L15646]] supplies the endpoint and integrated
limits and the escape criterion for $\kappa$.
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897]] supplies (2) on a complete binary
block for modulus three. Only the elementary reciprocal
bound in [[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|L14150]] is used for an escaping start.
The statements are taken as inputs at that scope.

## How to verify

In the [proof](_proof.md) check the half-open interval at
an odd step and the order of summation in (5). The
[[theory/models_computation/tao_power_rate/L15647_loss_at_a_binary_threshold/evidence/_index|finite check]] compares (3)
with direct crossings and checks the first-step recursion.

## Roadmap

An eventual lower bound $\gamma-o(1)$ in (3) would rule out
escape. The required estimate remains open.
