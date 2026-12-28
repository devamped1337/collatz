---
name: theory/models_computation/tao_power_rate/L15474_two_factor_inverse_rows/_proof
desc: |
  Split entire subblocks after revealing one count per phase
  in each. Two conditional square integrable densities give
  absolute Fourier summability. Forcing a run of ones isolates
  disjoint bands for a source residue.
tags: []
sources: []
created: 2026-12-26T08:34:46Z
updated: 2026-12-26T08:34:46Z
---

# theory/models_computation/tao_power_rate/L15474_two_factor_inverse_rows/_proof

***

We prove [[theory/models_computation/tao_power_rate/L15474_two_factor_inverse_rows/_index|L15474]].
The only input on inverse words is the first moment case of
[[theory/models_computation/tao_power_rate/L15043_a_finite_test_for_conditional_offsets/_index|L15043]].
For independent, identically distributed labels of finite range, choose
each word independently given its label $D$, uniformly on $N_D$
distinct words of a fixed length with a common count $r_D$ of ones.
If $\Pr(r_D>0)>0$ and
$$
                    \mathbb E(3^{r_D}/N_D)<1,                 \tag{1}
$$
the conditional law of the offset given all labels has a density
$f$ with $\mathbb E\|f\|_2^2<\infty$. Indeed (1) gives negative
mean logarithm by Jensen's inequality. Use moment parameter one.

## 1. Two sets of subblocks

Write $d$ for the period, $i$ for any initial phase, and
$q_a=1-p_a$ for all phases $a$. Use words of length $L=md\ell$,
each made of $m$ consecutive subblocks of length $d\ell$. In
each subblock $b$ reveal the counts $r_{ba}$ of ones among the
$\ell$ bits of each phase $a$. The full array of these counts is
the label $D$ of the word. Labels are independent with the same
law since $d$ divides $L$. Given the labels, each subblock is
independently uniform over
$$
             N_b=\prod_a\binom{\ell}{r_{ba}}
$$
possibilities. Its total count fixes the ranks of the ones at the
start of the next subblock.

Within each word assign whole subblocks, in order, to two sets.
Give each subblock to the set with the smaller product of the
$N_b$ already assigned to it, breaking ties in favor of the first.
Start at one for both products. The absolute difference of their
base two logarithms stays at most $d\ell$, since a single
increment of the smaller logarithm lies in $[0,d\ell]$. Hence
both final products $M_1,M_2$ satisfy
$$
                M_u\ge 2^{-d\ell/2}\prod_b\sqrt{N_b}.
$$
For $r_D=\sum_{b,a}r_{ba}$ the binomial laws of all the counts
give
$$
\begin{aligned}
 \mathbb E(3^{r_D}/M_u)
 &\le 2^{d\ell/2}
   \left[\prod_a\sum_{j=0}^{\ell}
       \sqrt{\binom\ell j}(3p_a)^j q_a^{\ell-j}\right]^m\\
 &\le 2^{d\ell/2}
   \left[(\ell+1)^d\prod_a(q_a^2+9p_a^2)^\ell\right]^{m/2}.
\end{aligned}                                                   \tag{2}
$$
The last step applies Cauchy–Schwarz separately in each phase.
By the product hypothesis we can first choose $\ell$ making
the bracket below one and then $m$ making (2) below one.

## 2. The conditional density

Within each subblock take a reference configuration, for example
the first $r_{ba}$ positions of each phase. For $u=1,2$ let
$Y_u$ be the offset with the subblocks assigned to set $u$ left
random and all others replaced by their references. Let $Y_0$
use only references. The count before each subblock is unchanged,
so the actual offset satisfies
$$
                       Y=Y_1+Y_2-Y_0.
$$
It matters that a subblock is assigned as a whole. Rearranging
the ones of one phase inside it could change the ranks of ones
of another phase.

Given the labels the two random terms are independent. Each
uses $M_u$ distinct allowed words with the original count $r_D$,
including the frozen ones. A positive count has positive
probability. Apply (1) and (2) to obtain conditional densities
$f_1,f_2$. Write $h$ for the conditional density of $Y$. It is
a translate of their convolution. Taking Fourier coefficients,
then applying Cauchy–Schwarz and Parseval, gives
$$
        \|h\|_{\mathcal W}\le \|f_1\|_2\|f_2\|_2,\qquad
        \mathbb E\|h\|_{\mathcal W}<\infty.                     \tag{3}
$$
Here the second inequality follows by Cauchy–Schwarz in the
labels. For the first, Parseval can be applied on the finite
quotients and then passed to the limit, since the characters
through conductor $3^k$ span the functions of $k$ trits.
The coefficients are conditional expectations of characters
and are measurable. There are countably many, and absolute
summability gives a continuous version of $h$. Its average
$F_i=\mathbb E h$ is a continuous density in $\mathcal W$.

The first bit leaves an independent tail of phase $i+1$.
A zero sends a tail value $v$ to $v/2$ and a one to
$(1+3v)/2$. The latter maps Haar probability to three times
Haar measure on the class $2\bmod3$. Thus
$F_i=A_{p_i}F_{i+1}$ everywhere by continuity. The first one
exists almost surely and makes $Y$ a unit. In particular
$F_i=0$ on $3\mathbb Z_3$.

Every ball in the units has positive mass. For a target unit
double it at most five times to reach $2\bmod9$, then take
the odd inverse $(2y-1)/3$, again a unit. This works since two
generates the units modulo nine. Repeat until $k$ odd inverses
have occurred. The corresponding prefix of bits has positive
probability, and the composed forward affine map carries the
entire ternary space into the ball about the original target
modulo $3^k$.

A zero at a unit $y$ would force zeros of $F_i$ at $2^{nd}y$
for all $n\ge0$ by nonnegativity and the even terms in the
density equations. The closure contains the ball
$y+3^{1+v_3(d)}\mathbb Z_3$. Indeed
$v_3(4^h-1)=1+v_3(h)$ for $h\ge1$, by the binomial expansion
for $3\nmid h$ and then cubing. Thus the powers of $4^d$
run through the entire class of one modulo $3^{1+v_3(d)}$
in each higher quotient, by their order. Vanishing there
contradicts positive mass. Compactness gives a positive minimum
on the units. The same order calculation with $d=1$, adding
the odd powers of two, shows that two generates all units
modulo each $3^k$.

## 3. Full rows

Let $P_{i,n}=A_{p_i}\cdots A_{p_{i+n-1}}$, taking the identity
at $n=0$. For $n$ bits let $J$ be their count of ones and
$Y_n$ the offset using those bits only. The inverse word at $y$
is allowed if and only if $y\equiv Y_n\bmod 3^J$, and its
source then equals $2^n(y-Y_n)/3^J$. In fact the composition
of the $n$ forward affine maps of Section 2 is
$v\mapsto Y_n+3^J2^{-n}v$. Each odd choice in the inverse row
brings a factor three in addition to the probability, so
$$
 P_{i,n}1(y)
    =\mathbb E\left[3^J\mathbf1_{\{y\equiv Y_n\bmod 3^J\}}\right].
                                                               \tag{4}
$$
On a positive integer target the admitted inverse maps preserve
positive integers, so these paths are exactly shortcut paths.

Let $E_k$ average a function over each coset modulo $3^k$.
This keeps the Fourier coefficients of characters of order
dividing $3^k$ and kills all others, by finite orthogonality.
For $L\mid n$, $J$ is label-measurable and $Y\equiv Y_n\bmod 3^J$.
Conditioning (4) on the labels therefore gives
$$
                     P_{i,n}1=\mathbb E E_J h.                 \tag{5}
$$
The count $J$ increases to infinity almost surely.
By (3) and dominated convergence, (5) tends to $F_i$ in
$\mathcal W$ along these lengths.

Each $A_p$ has norm at most $q+3p$ on $\mathcal W$. The even
term sends a character to a character times $q$. In the odd term
a character of order dividing $3^k$ becomes the product of a
constant of absolute value one, a character of order dividing
$3^{k+1}$, and the indicator of $2\bmod3$, before multiplication
by $3p$. The indicator has Wiener norm one. This proves the
bound by absolute summation. For $n=aL+j$, $0\le j<L$, write
$P_{i,n}=P_{i,j}P_{i+j,aL}$. Since $P_{i,j}F_{i+j}=F_i$, the
limit holds at every length.

## 4. A source residue

Fix $b\ge1$, $a\bmod 3^b$, and $g_a=3^b\mathbf1_{a+3^b\mathbb Z_3}$.
For $n$ a multiple of $bL$ let $B_n$ be the event that the
following $b$ full words of $L$ bits consist entirely of ones.
Its probability $\rho>0$ is independent of $n$. This event is
label-measurable and independent of the first $n$ bits. The
restarted offset after them then equals $-1\bmod 3^b$, since
$-1$ is fixed by the odd affine map. Thus on $B_n$,
$$
                   Y\equiv Y_n-3^J2^{-n}\pmod {3^{J+b}}.
$$
By the source formula in Section 3, $P_{i,n}g_a$ counts the
prefixes with $y\equiv Y_n+3^J2^{-n}a\bmod 3^{J+b}$, each
with its probability times $3^{J+b}$. We can first condition
on $B_n$ without changing the prefix law. Consequently, for
$w=3^J2^{-n}(a+1)$,
$$
 P_{i,n}(g_a-1)(y)=\rho^{-1}\mathbb E\left[
   \mathbf1_{B_n}\{E_{J+b}h(y-w)-E_J h(y)\}\right].             \tag{6}
$$
The first term agrees with the second through conductor $3^J$
since $3^J$ divides $w$. Its remaining coefficients have the
same absolute values as those of $h$ at orders $3^k$ with
$J<k\le J+b$.

For each fixed label sequence the bands selected in (6) are
disjoint. If $B_n$ holds, the count at $n+bL$ has increased
by $bL\ge b$. Summing norms over these $n$ and using (3)
bounds the sum by $\rho^{-1}\mathbb E\|h\|_{\mathcal W}$.
For arbitrary $n$ use the finitely many possible left factors
$P_{i,j}$ for $0\le j<bL$, as in Section 3. By linearity this
gives absolute summability of $P_{i,n}g$ in Wiener norm for
every locally constant $g$ of integral zero.

Apply this to the finite set of functions
$A_{p_a}1-1=p_a(3\mathbf1_{2+3\mathbb Z_3}-1)$.
At step $n$ the increment of $P_{i,n}1$ is $P_{i,n}$ applied
to the function for $a=i+n$. Thus the total variation is finite.
Finally positivity gives
$\|P_{i,n}\|_{C\to C}=\|P_{i,n}1\|_\infty$, bounded by Section 3.
Uniform approximation by functions of finitely many trits extends
the stated uniform limit to continuous tests.
