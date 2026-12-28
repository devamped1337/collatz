---
name: theory/models_computation/tao_power_rate/L15435_conditional_moments_of_ternary_offsets/approximation
desc: |
  A new Fourier character forces more than logarithmic
  path cost. Forgetting the refined labels gives rapid
  approximation, also after differentiation.
tags: []
sources: []
created: 2026-12-26T07:58:34Z
updated: 2026-12-26T07:58:34Z
---

# theory/models_computation/tao_power_rate/L15435_conditional_moments_of_ternary_offsets/approximation

***

For [[theory/models_computation/tao_power_rate/L15435_conditional_moments_of_ternary_offsets/_index|L15435]]. Use the
[[theory/models_computation/tao_power_rate/L15435_conditional_moments_of_ternary_offsets/paths|path penalty]] and the
[[theory/models_computation/tao_power_rate/L15435_conditional_moments_of_ternary_offsets/mixed_norms|mixed norm bound]].

## 1. Fourier tails at one count per label

Use the uniform choices and rescaled numerators of the path
estimate with a single label coordinate. Suppose
$\mathbb E R_D^\alpha<1$ at some $\alpha>0$. We prove, for
the conditional law $\mu$ with those labels and every $A>0$,

$$
 \mathbb E\left(\sum_{\operatorname{ord}\chi>3^j}
                  |\widehat\mu(\chi)|^2\right)^\alpha
                       \ll_A(1+j)^{-A},                           \tag{1}
$$

uniformly on compact sets of positive label laws satisfying
the test with the same alphabets.

In original order let $s_n$ be the total count after $n$ labels.
The Fourier energy of the rescaled law on orders in
$(3^{s_{n-1}},3^{s_n}]$ is the Parseval sum on paths of
$n$ dates with first carry nonzero. Indeed later words have
no effect at these orders. The first reverse lift is nonzero
precisely for new characters, and $M$ is prime to three.

For laws supported on these paths,

$$
             \inf (B+K_D)/\ln n\longrightarrow\infty.
$$

Call the labels regular if every interval of length at least
$n^{1/3}$ has drift at least half the common positive lower
bound for the mean times its length. Reference failure costs
$O(n^2 e^{-c n^{1/3}})$ by bounded independent increments.
If the changed law gives failure probability at least one
half, projection to this event gives $K_D\gg n^{1/3}$.
Otherwise use the regular half. The initial active date has
input zero and depth $n$. The separated-sum argument in
`ph_zero_carries` of
`paper/parts/p04_backward_tree/prescribed_histories.tex`
gives at least $k$ active dates in $[\delta m,m)$ at every
dyadic $n^{2/3}\le m\le n$, for each fixed power of two $k$
and sufficiently large $n$. Here $\delta>0$ depends on the
common drift bound and $t$, independently of $k$. Those
intervals overlap boundedly. Thus the expected number of
active dates divided by $\ln n$ tends to infinity. It is
$O_t(B)$.

Apply the finite entropy identity on the restricted paths and
then the labels. For their sum $Z_n^+$ of products of squared
masks, $\alpha^{-1}\ln\mathbb E(Z_n^+)^\alpha$ is the supremum
of $S-C-K_D/\alpha$ there, with zero sum harmless. By the
path penalty this is smaller than $-A\ln n$ eventually for
every $A$. Sum over $n>j/t$ using Minkowski for $\alpha\ge1$
and subadditivity of the power otherwise. Restoring scale
$3^e$ gives $3^e$ preimages of each character, lowering depths
above $e$ by $e$. For $j<e$ bound by the full square sum,
including the trivial character. This proves (1).

## 2. Two finite approximations

Return to arbitrary counts and probabilities. On the indicated
compact sets choose $r_+>r,\gamma_+>\gamma$ with a common
strict test. Use the same sufficiently large grouping length
in [[theory/models_computation/tao_power_rate/L15435_conditional_moments_of_ternary_offsets/_proof|the type reduction]]. The finitely many allowed
type probabilities are bounded away from zero uniformly.
The mixed bound gives $\mathbb E\|f\|_{r_+}^{\gamma_+}\ll1$.
Its strict test for the refined labels gives
$\mathbb E R^\zeta<1$ for a common $\zeta>0$ by Jensen,
taking at most the smaller path exponent. Thus for the refined
density $f^*$, (1) gives

$$
 \mathbb E\|f^*-P_j f^*\|_2^{2\zeta}\ll_A (1+j)^{-A}.
$$

The mean first norm has the same rapid decay, using the
bound two if $2\zeta<1$. After $m$ groups of $k$ words the
refined Haar-remainder density equals $P_{s_m}f^*$.
Except with exponentially small probability $s_m\ge c m$
for a common small $c>0$. On this event the first norm error
is at most twice the error at $\lfloor cm\rfloor$ by contraction.
Forget the types by averaging. This proves rapid decay for
$\mathbb E\|H_{km}-f\|_1$. Put any extra words at the beginning,
where their averaged affine action contracts the first norm.

For any fixed label sequence with $f\in L^u$, $u>1$,

$$
                         \|H_n\|_u\le u\|f\|_u .                 \tag{2}
$$

Indeed for a nonnegative test $g$, on a chosen prefix the Haar
replacement integrates $g$ by its average on the image ball.
At every actual continuation in that ball this is at most
$\sup_j P_j g$. Average over the prefixes and apply Hölder
and the martingale maximal inequality at $u/(u-1)$.

By (2) the higher norm errors have bounded $\gamma_+$-moments.
Interpolate the trit norm between one and $r_+$ and apply
Hölder in labels. Every fixed positive moment of the first
norm error is rapid by the bound two and Jensen. This gives
the assertion for $H_n$. Since $H_{\lfloor n/t\rfloor}$ is
constant at depth $n$, contraction gives the projection result.

## 3. Fixed derivatives

Fix the label law and cover a parameter compact set by finitely
many closed coordinate boxes inside the strict region. At
fixed labels and root, $H_{n+1}-H_n$ is polynomial of degree
at most $n+1$. The polynomial Markov inequality on a box bounds
each derivative of order $h$ in supremum norm by
$C_h(n+1)^{2h}$ times the original supremum. By the same
estimate at order one that supremum is at most twice the
maximum on a grid of mesh $c(n+1)^{-2}$ for small fixed $c$.

Bound this maximum by a sum, take the root norm and the label
moment, using Minkowski if $\gamma\ge1$ and subadditivity
of the power otherwise. The uniform estimate in Section 2 on
the grid absorbs every polynomial loss. Summing the resulting
bounds on absolute derivative suprema over successive increments
with arbitrary polynomial weights gives an $L^r$ function with
finite outer $\gamma$-moment. This yields uniform convergence
of the derivative series almost surely in $L^r$ and at almost
every root. Take a countable exhaustion for a common version.

For almost every label list infinitely many labels allow a
positive count, with the corresponding probabilities bounded
below on each box. Thus the conditional chance of failing to
reach any fixed depth tends to zero uniformly there, by the
product bound on the exponential of minus the cumulative count.
The limit represents the correct cylinder law at **every**
parameter. Summing tails proves the required derivative
estimates, using positivity of $P_n$ to move the supremum
inside the projection for the second error.
