---
name: theory/models_computation/tao_power_rate/L15435_conditional_moments_of_ternary_offsets/mixed_norms
desc: |
  A change of law on trits and a reverse Fourier path give a
  mixed norm estimate at every finite real order.
tags: []
sources: []
created: 2026-12-26T07:57:48Z
updated: 2026-12-26T07:57:48Z
---

# theory/models_computation/tao_power_rate/L15435_conditional_moments_of_ternary_offsets/mixed_norms

***

For [[theory/models_computation/tao_power_rate/L15435_conditional_moments_of_ternary_offsets/_index|L15435]]. Use the
[[theory/models_computation/tao_power_rate/L15435_conditional_moments_of_ternary_offsets/paths|two label costs]] and the
[[theory/models_computation/tao_power_rate/L15435_conditional_moments_of_ternary_offsets/selection|interval selection argument]].
The letters $A,T$ below are label coordinates.

## 1. The estimate

For independent pairs $D=(A,T)$ with common finite law, take
uniform choices of $N_D$ words of count $d_D$ at label $D$,
with the common length $t$. Assume a positive count has positive
probability. For $1<r<\infty$, $b,c>0$, $\lambda=1-1/r$,
and $R_D=3^{d_D}/N_D$ we claim

$$
 \mathbb E_A(\mathbb E_{T\mid A} R_D^{\lambda c})^{b/c}<1
 \ \Longrightarrow\
 \mathbb E_{\mathbf A}
    (\mathbb E_{\mathbf T\mid\mathbf A} M_r^c)^{b/c}<\infty .     \tag{1}
$$

The test uses one pair, the conclusion the full sequences.
The bound is uniform on compact sets of positive reference
laws satisfying the test on fixed alphabets.

Use the transformed numerators of the path estimate. Given
a finite list $D$ of $n$ labels let $H_D$ be the resulting
density through the total count, with Haar remainder.
It is the projection of the transformed law to these trits.
Below $A,T$ also denote the finite strings. For $u,v,w>0$ set

$$
 \mathcal N_n(u,v,w)=
     v^{-1}\ln\mathbb E_A(\mathbb E_{T\mid A}\|H_D\|_u^w)^{v/w}.
$$

By Parseval $\|H_D\|_2^2$ is the sum over paths of
$\prod_{i<n}|\phi_{D_i}(y_{i+1})|^2$. Indeed the first lift
in reverse order selects the restriction of a character to
the last block, then multiplication by $P$ and lifting by
the next power of three give the preceding frequency. Each
character on the total quotient occurs once, since $P$ is
a unit. This also follows from Section 3 by summing over trits.
The finite entropy identity
$\ln\mathbb E_\pi e^F=\sup_Q(\mathbb E_Q F-D(Q\Vert\pi))$
follows by taking divergence against the exponential tilt.
Apply it to paths, $T$ given $A$, then $A$. The supremum
of $S-C-K_A/(\lambda b)-K_T/(\lambda c)$ is

$$
 (\lambda b)^{-1}\ln\mathbb E_A
    (\mathbb E_{T\mid A}\|H_D\|_2^{2\lambda c})^{b/c}.
$$

This is uniformly bounded by the path estimate. If $r\le2$
interpolate with mass one to get $\|H_D\|_r\le\|H_D\|_2^{2\lambda}$.
For $r>2$ the bound implies $\sup_n\mathcal N_n(2,b,c)<\infty$
since $2\lambda>1$ and $\|H_D\|_2\ge1$.

For any $u>1,v,w>0$ satisfying the test in (1) at these three
exponents we have $\mathcal N_n(u,v,w)=o(n)$. Indeed the block
bound in [[theory/models_computation/tao_power_rate/L15435_conditional_moments_of_ternary_offsets/_proof|Section 4 of the proof]] applies without
splitting by count, since each label has one count. A collision
after rescaling implies one before rescaling, so merging residue
classes only increases the original power sum. In groups of $k$
labels the norm is at most $\exp(o_k(n))$ times the product of
$\max(1,\prod R_D^{1-1/u})$ over groups. After the nested
expectations each full group costs at most
$C_{v,w}(1+z^k)$, for $z<1$ the left side of the test.
Here use $(1+x)^{v/w}\le C_{v,w}(1+x^{v/w})$.
Let $n$ increase, then $k$. These arguments are uniform
on the indicated compact sets.

## 2. Extremal laws

Take $r>2$. The reference draws the labels and then, given
them, uniform independent trit segments of lengths $d_{D_i}$.
Under an arbitrary changed law $Q$ of the labels and trits $X$
on $H_D(X)>0$, put

$$
 K_X=\mathbb E D(Q(X\mid D)\Vert U_D),\qquad
 K=K_A/b+K_T/c+K_X/r,\qquad L=\mathbb E\ln H_D(X),
$$

with $U_D$ uniform at the given labels. The entropy identity gives
$\mathcal N_n(r,b,c)=\sup_Q(L-K)$ and $L\le K_X$.
If the desired finite bound fails, even allowing variation of
the reference law in the compact set,

$$
 a=\lim_{R\to\infty}\sup_{K\ge R} L/K\quad\text{satisfies}\quad
                              1\le a\le r/2 .
$$

Indeed unbounded $L-K$ forces unbounded $K$, and the square
bound gives the upper endpoint. Choose a sequence with
$K\to\infty$ and $L/K\to a$.

For every small $\epsilon>0$ the definition gives
$L\le(a+\epsilon)K+C_\epsilon$ for all lengths and laws.
Thus $\mathcal N_n$ is bounded upon dividing all three
exponents by $a+\epsilon$, with trit exponent still above one.
On increasing all three exponents slightly the test remains
strict and the bound is $o(n)$.

Consequently on a fixed interval $J$ the expected log density
increment is bounded both by

$$
 (a+\epsilon)K(J)+C_\epsilon,\qquad
 c_0 K(J)+o(|J|),\qquad c_0<1.                                  \tag{2}
$$

Here $c_0$ is the largest old-to-enlarged exponent ratio.
In $K(J)$ use the $A$ marginal divergence on $J$, the $T$
divergence there conditional on $A$ there, and the trit
divergence there conditional on all labels and all preceding
trits in physical order, with the original coefficients.
Indeed given labels and those earlier trits, the continuation
density is a mixture of translates of unit dilates of the fresh
$H_{D_J}$. First condition also on preceding words and then
average. Its norm is bounded by the fresh norm. Apply the
entropy inequality to trits and then the two label laws.
This proves (2) for any changed law, also after fixing an
additional observation. Increments always refer to the
original density factored in order of increasing trit depth.

## 3. A Fourier recursion retaining the observed trits

In this paragraph use original word order $1,\ldots,n$.
After $k$ words of total count $j$ let $z_0$ be the integer
in $[0,3^j)$ given by the observed trits and $C_k$ the combined
transformed numerator, so appending a word changes the
numerator to $P C_k+3^j C'_D(w)$. Use
$\mathrm e(u)=\exp(2\pi i u)$ and, averaging uniform words,

$$
 F_k(\xi)=3^j\mathbb E_{\rm words}\left[
 \mathbf1_{\{3^j\mid P^k z_0-C_k\}}\,
       \mathrm e\left(\xi(P^k z_0-C_k)/3^j\right)\right].
$$

Evaluate the character only on that congruence.
Thus $F_0=1$ and $F_n(0)=H_D(X)$. For the $k$th label
$D$ with count $d$ and current trit segment $z$,

$$
 F_k(\xi)=\sum_{3^d y=\xi}\mathrm e(yP^kz)
                         \phi_D(y)F_{k-1}(P y).                  \tag{3}
$$

The new quotient in the character is
$(Pv+P^k z-C'_D(w))/3^d$ given preceding quotient $v$.
Summing lifted characters imposes the divisibility by $3^d$
with the required factor $3^d$.

From now on use reverse dates $i=n-k$. Start at $\xi=0$.
At each nonzero current value put

$$
 b_y=\phi_D(y)F_{k-1}(Py),\quad
 w_i(y)=\frac{|b_y|^2}{\sum |b_u|^2},\quad
 T_i(z)=\frac{|\sum_y\mathrm e(yP^kz)b_y|^2}{\sum |b_u|^2}.
$$

Sample $y_{i+1}=y$ with law $w_i$ and continue at $P y$.
Thus the path follows the stated lift relation. The selected
value remains nonzero. Write $E$ for the carries. Given $D,E$
the function $T_i$ and $h_i=H(w_i)$ see only trits strictly
preceding this segment in physical order. At an unused zero
denominator set $T_i=1$. Orthogonality and $3\nmid P$ give

$$
 \mathbb E_{U_d}T_i=1,\qquad
 \|T_i-1\|_\infty\le C_t\sqrt{1-\max_y w_i(y)}
                               \le C_t\sqrt{h_i}.                \tag{4}
$$

Indeed bound the cross terms by the sum of
$\sqrt{w_i(y)w_i(u)}$ over distinct lifts and separate a
largest weight. A zero-count date has $T_i=1,h_i=0$.

The same calculation works when only the low $h\le d$ trits
of the last observed block are requested. Later blocks then
use the unique chosen lift zero at input zero and have no
entropy or test cost. On the crossing block use (3) at zero
with $3^h$ in place of $3^d$ and the **whole** mask. This is
the divisibility test modulo $3^h$. Its lifts are a subset
of the $3^d$ lifts of zero, so the path relation and (4)
still hold, using $U_h$. Any further observed trits beyond
the total count have uniform likelihood one with Haar remainder.

## 4. The cost of interference

At reverse date $i$ denote the trit segment by $X_i$.
Set $k_i=D(Q(X_i\mid D,X_{>i})\Vert U_{d_{D_i}})$, so
$\mathbb E\sum k_i=K_X$. Squared prefix values telescope
pointwise to

$$
 2\ln H_D(X)=\sum_i\big(-\ln w_i(y_{i+1})
        +\ln|\phi_{D_i}(y_{i+1})|^2+\ln T_i(X_i)\big).
$$

The first sum has expectation $H(E\mid D,X)=S-I(X;E\mid D)$.
Thus $2L=S-C+J$, with

$$
 J=\mathbb E\sum_i\ln T_i(X_i)-I(X;E\mid D)
      \le\min\left(K_X,\ C_t\mathbb E\sum_i\sqrt{k_i h_i}\right).
                                                                    \tag{5}
$$

Indeed given $D,E$ read the trits in physical order.
Let $Q_i'$ be the next segment law given this information
and earlier trits, and $Q_i$ the law without $E$. The information
is the sum of expected divergences of $Q_i'$ from $Q_i$.
Subtract these costs and use Jensen to bound each term by
$\ln\mathbb E_{Q_i}T_i$. Apply (4) and Pinsker to get the
second bound. Comparing instead with uniform using (4) bounds
the log sum by $K_X+I(X;E\mid D)$.

Apply (2) of the path estimate with
$\alpha_A=\lambda b,\alpha_T=\lambda c$. The first bound on
$J$ gives $B=O(K)$ since eventually $L>0$. Thus the total
expected $h_i$ is $O(K)$ and the localization (3) of that
page applies.

## 5. Trit intervals with large divergence

Fix $\delta>0$ and large $m$. For $m\le i\le n-m$ test the
interval $J_i=[i-m,i+m)$ in reverse coordinates. Set

$$
 \ell_j=\ln\left(Q(X_j\mid D,X_{>j})/U_{d_{D_j}}(X_j)\right).
$$

Choose probability kernels also on unused histories, allowing
$\ln0=-\infty$. Put $i$ in $E_0$ if some suffix in physical
order has $\sum\ell_j\ge\delta m/4$. Given all labels and
trits preceding $J_i$ the reference probability is at most
$2m e^{-\delta m/4}$ since every fixed suffix ratio has mean
one given its own past. This multiplies over disjoint intervals
by conditioning successively.

The expected number of centers with $\sum_{J_i} k_j\ge\delta m$
outside $E_0$ is $O_\delta(e^{-c_\delta m}K_X)$. Indeed stop
in physical order after reaching $\delta m/2$ in cumulative
cost. At most $4K_X/\delta$ centers reach the stop in expectation
by overlap. The remaining cost must be at least
$\delta m/2-t\ln3$. Given the past,

$$
 \mathbb E_Q(e^{-z(\ell_j-k_j)}\mid D,X_{>j})
                       \le e^{C_t z^2},\qquad 0\le z\le1/2 .
$$

This follows by Taylor expansion since $\ell_j$ has conditional
mean $k_j$ and $v^{1/2}(1+|\ln v|^2)$ is bounded on $(0,1]$,
with at most $3^t$ atoms. Iterate on the remaining at most
$2m$ dates with a small fixed $z>0$. The required downward
deviation costs exponentially little conditionally at the stop.

Use [[theory/models_computation/tao_power_rate/L15435_conditional_moments_of_ternary_offsets/selection|the selection estimate]] with data $D,X$
of divergence $K_D+K_X$. Unmarked centers in $E_0$ have
negligible expected lift entropy after division by $K$.
For the marks use the maximal family and the expanded union
$\mathcal R$. Its schedule has entropy $O(1)+o_m(1)K$,
expected length $O_\delta(1+K)$, and expected number of
components $O_\delta((1+K)/m)$. Each component has length
at least $2m$.

## 6. Charging the selected intervals

Given this schedule the components and intervening gaps are
fixed. The sum of expected interval costs $K^*$ after conditioning
is at most $K+\max(1/b,1/c,1/r)H(\mathcal S)$. Indeed product
references bound summed marginal $A$ divergences by the full
one, and for $T$ first condition on all $A$ then project.
Trit costs factor exactly in physical order given labels.
The three increases are bounded by the successive information
costs of the schedule. Write $k_i^*$ for the conditional trit
cost and $K_{\mathcal R}^*$ for the weighted cost on components.

Use the second bound of (2) on components and the first on gaps.
The original log increments sum to $\ln H_D$. Hence

$$
 L\le(a+\epsilon)K^*-(a+\epsilon-c_0)K_{\mathcal R}^*
     +O_{\epsilon,\delta}(1+(1+K)/m)
     +o_m(1)\mathbb E|\mathcal R|.
$$

Divide by $K$ and take successive limits along the sequence,
$m\to\infty$, then $\epsilon\downarrow0$. Since $a\ge1>c_0$,
$\mathbb E\sum_{\mathcal R} k_i^*/K$ tends to zero. The same
holds for $k_i$. Indeed the expected divergences of the
conditional trit kernels from the previous kernels sum to
$I(X;\mathcal S\mid D)\le H(\mathcal S)$. On at most $3^t$
atoms the absolute entropy difference is bounded by any
$\omega>0$ plus $C_{\omega,t}$ times that divergence by
uniform continuity and Pinsker. Sum over $\mathcal R$ and let
$\omega$ decrease after the two limits.

Finally split dates into bins of length $m$. Those meeting
$\mathcal A_{m,\kappa}$ number at most
$2\sum |x_{i+1}|^2/(\kappa m)$ since a bin and its predecessor
together have energy at least $\kappa m$. Ignore at most $2m$
boundary sites. A bin containing an interior center with
$\sum_{J_i} k_j<\delta m$ costs at most $\delta m$ since its
whole bin lies in $J_i$. These bins therefore cost in expectation
at most $2\delta B/\kappa$. Other interior centers outside
$E_0$ have negligible expected number. On $E_0$ use the
unmarked entropy bound and the marked trit cost bound.

Apply Cauchy–Schwarz separately to these parts of the sum in
(5) and to the complement of $\mathcal A_{m,\kappa}$.
Both total costs are $O(K)$. In order take the sequence
limit, $m\to\infty$, $\delta\downarrow0$, then $\kappa\downarrow0$,
using the path localization for the last part. This gives
$J\le o(K)$. The path estimate now implies

$$
 2L\le C_0+(K_A/b+K_T/c)/\lambda+o(K).
$$

This contradicts $a\ge1$ since $1/(2\lambda)<1$.

The finite bounds thus hold. For almost every list the
total count tends to infinity, so the projection norms
increase to the extended density norm. Use monotone convergence
twice, then restore the translation and factor $3^{e\lambda}$
in the norm. This proves (1).
