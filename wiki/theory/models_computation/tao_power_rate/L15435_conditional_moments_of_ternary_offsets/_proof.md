---
name: theory/models_computation/tao_power_rate/L15435_conditional_moments_of_ternary_offsets/_proof
desc: |
  Refine long groups by their word multiplicities, use a
  nested norm before forgetting those types, and identify the
  only possible equality law by branch disjointness.
tags: []
sources: []
created: 2026-12-26T07:53:20Z
updated: 2026-12-26T08:17:16Z
---

# theory/models_computation/tao_power_rate/L15435_conditional_moments_of_ternary_offsets/_proof

***

For [[theory/models_computation/tao_power_rate/L15435_conditional_moments_of_ternary_offsets/_index|L15435]].
The strict bound uses the [[theory/models_computation/tao_power_rate/L15435_conditional_moments_of_ternary_offsets/mixed_norms|mixed norm estimate]]
proved for uniform choices of a single count per label.
The [[theory/models_computation/tao_power_rate/L15435_conditional_moments_of_ternary_offsets/approximation|approximation argument]] uses the
same refinement. Logarithms are natural unless marked otherwise.

## 1. Why two label costs occur

Set $\lambda=1-1/r$. Group $k$ successive labels into $A$.
Also record as $T$ the multiplicities of each word at each
label value in the group. There are at most
$L_k=(k+1)^{\sum_D N_D}$ types, where $N_D$ is the alphabet
size at $D$. Given $A,T$ there are $N=N(A,T)$ equiprobable
concatenations. Each has the same count $d=d(A,T)$ and the
same probability $v=v(A,T)$ before conditioning on $T$.
Distinct choices give distinct strings since the lengths
are fixed. With $R=3^d/N$, Hölder gives

$$
 \begin{aligned}
 \mathbb E_{T\mid A} R^\lambda
 &=\sum_T 3^{\lambda d}N^{1/r}v\\
 &\le L_k^\lambda
     \left(\sum_T 3^{(r-1)d}N v^r\right)^{1/r}
   =L_k^\lambda \prod_{i=1}^k\Delta_{D_i}.
 \end{aligned}
$$

For large fixed $k$ the expectation over $A$ of the $\gamma$th
power is strictly below one by the moment hypothesis. Apply
[[theory/models_computation/tao_power_rate/L15435_conditional_moments_of_ternary_offsets/mixed_norms|the estimate for two levels of labels]]
with outer exponent $b=\gamma$ and inner exponent $c=1$.
Writing $f^*$ for the finer conditional density gives

$$
 \mathbb E_{\mathbf A}
    (\mathbb E_{\mathbf T\mid\mathbf A}\|f^*\|_r)^\gamma<\infty .
$$

On every finite trit quotient forget $\mathbf T$ by the triangle
inequality. The projected density norms increase to the extended
norm $M_r$. Indeed boundedness gives a uniformly integrable
martingale, whose limit represents the law on every cylinder,
and Fatou and contraction give equality of the limiting norms.
This proves sufficiency. Raising $r$ slightly and taking any
$\gamma>0$ sufficiently small is possible when
$\mathbb E\ln\Delta_D<0$, by differentiation at $\gamma=0$.

## 2. Necessity

A word with local one positions $u_j$ acts on the tail by

$$
 F_w(x)=2^{-t}(C(w)+3^{d_w}x),\qquad
 C(w)=\sum_{j=1}^{d_w}3^{j-1}2^{t-u_j}.
$$

It scales Haar measure by $3^{-d_w}$. Keep the separate powers
in the sum of the branch densities. For the shift $\sigma$
this gives

$$
 M_r(\mathbf D)\ge\Delta_{D_1}M_r(\sigma\mathbf D).
$$

This holds also with extended norms. A finite norm of the sum
implies one on each positive branch, hence on the tail, and
the converse follows by the finite triangle inequality.

A finite $\gamma$-moment therefore implies
$\mathbb E\Delta_D^\gamma\le1$ by independence. Equality implies
equality in the branch inequality almost surely. A label with
$\Delta_D<1$ could then be repeated, followed by a tail of
bounded norm with positive probability, forcing a norm below
one for sufficiently many repetitions. Thus $\Delta_D=1$
identically. The branch densities now have pairwise disjoint
positivity sets up to null sets. If $S$ is the Haar size of
the positivity set, this gives

$$
 S(\mathbf D)=a_{D_1} S(\sigma\mathbf D),\qquad
 a_D=\sum_w 3^{-d_w}.
$$

Hölder gives $1\le\Delta_D a_D^\lambda$. Thus $a_D\ge1$,
and the equal distributions at both dates with $S>0$ force
$a_D=1$ almost surely. Equality in Hölder gives the specified
exception.

Finiteness of the extended norm is shift invariant. Its logarithm
is at least the sum of $\ln\Delta_{D_i}$ over any initial segment.
Positive mean forces divergence. At mean zero with positive
variance, the central limit theorem gives probability at least
one half of exceeding each fixed bound, and ergodicity then gives
infinity almost surely. With variance also zero the branch
inequality compares identically distributed variables and is
an equality. Ergodicity makes the norm a constant, and a finite
constant puts us in the exception by the moment argument.

## 3. The exceptional support

If all probabilities equal $3^{-d_w}$, any label containing
the zero word allows it alone. At all other labels the count is
positive. Thus almost surely the cumulative count grows to infinity
uniformly over allowable choices for the given labels.
The support $K(\mathbf D)$ is the nested intersection of the
prefix unions of image balls. Every prefix has positive probability
and the maximum diameter tends to zero.

Its Haar size is at most
$a_{D_1}|K(\sigma\mathbf D)|=|K(\sigma\mathbf D)|$. Equality
holds by stationarity. Ergodicity gives the constant $s$.
At $s>0$ the images of the tail support are disjoint up to
null sets almost surely, simultaneously at every shift. Thus
normalized Haar on the support gives each prefix image exactly
its product probability. Shrinking diameters identify the law.
Equivalently $s>0$ means the finite prefix unions have a common
positive lower bound in Haar size over all allowed label strings.
Each finite string has a continuation of support size $s$.
Conversely such a lower bound passes to the nested intersection.

## 4. The finite growth rate

The separate branch powers apply to $H_n$ with tail $H_{n-1}$.
Together with mass one they give both lower bounds. At fixed
labels group the words in batches of $k$, leaving a possible
shorter end, and split each batch by total count $d$. At a
specified count the product weights have total at most one
and sum of $r$th powers at most
$3^{-(r-1)d}\prod_{i\text{ in batch}}\Delta_{D_i}^r$.

Read zero as $E$ and one as $EO$ in the inverse convention of
[[theory/models_computation/tao_power_rate/L14301_weighted_inverse_blocks/_index|L14301]].
The resulting strings have no adjacent $O$'s and at most $kt$
odd letters per batch. The total ordinary length lies between
$nt$ and $2nt$. Conversion to a Haar density at total count
$s$ multiplies the counting norm by $3^{\lambda s}$.
The triangle inequality over count lists gives

$$
 \|H_n\|_r\le (kt+1)^{\lceil n/k\rceil}\exp(o_k(n))
       \prod_{\text{batches}}\max\left(1,\prod_{i\text{ in batch}}
                                            \Delta_{D_i}\right).
$$

The error is uniform at fixed $k$. After taking the $\gamma$th
power and averaging, each full batch costs at most
$1+(\mathbb E\Delta_D^\gamma)^k$ inside the product.
Take $n$th roots, let $n$ tend to infinity, and then let $k$
increase. This proves the asserted rate.

For the remaining regularity conclusions see
[[theory/models_computation/tao_power_rate/L15435_conditional_moments_of_ternary_offsets/approximation|the two approximations and derivatives]].

## 5. Growth at equality

Let $\mathbb E\Delta_D^\gamma=1$. Use the strict-region
convergence just cited, which requires only Section 1 here.
In the exception apply the maximal bound in that argument
when $s>0$. When $s=0$ the Haar sizes of the prefix unions
tend to zero, so Hölder gives divergence of the norms.

For nonconstant $\Delta_D$, strict Jensen gives
$\mathbb E\Delta_D^{\gamma'}<1$ for $0<\gamma'<\gamma$.
Thus $H_n\to f$ almost surely in $L^r$ by summability.
For constant $\Delta_D=1$ outside the exception take $1<u<r$.
Each sum $\sum_w 3^{(v-1)d_w}p_{D,w}^v$ is one at $v=1,r$
and convex, strictly so at every label violating the exception.
Thus the strict moment test holds at $u$ and $H_n\to f$
almost surely in $L^u$.

In both cases two limiting branches overlap on a set of positive
measure with positive probability over the labels. Otherwise
the formula for $S$ in Section 2 holds. Yet $\mathbb E\ln a_D>0$,
by $\mathbb E\ln\Delta_D<0$ in the nonconstant case and strict
Hölder at a violating label in the constant case. Iteration
and the law of large numbers would force $S(\sigma^n\mathbf D)$
to tend to zero, contradicting stationarity and positivity.

For nonconstant $\Delta_D$ the nonnegative difference

$$
 \|H_n(\mathbf D)\|_r^\gamma-
        \Delta_{D_1}^\gamma\|H_{n-1}(\sigma\mathbf D)\|_r^\gamma
$$

therefore converges almost surely to a limit positive with
positive probability. Fatou bounds its expectation below by
a positive constant eventually. Independence and the equality
test telescope this to the linear bound.

For constant $\Delta_D$ take the same difference with $r$
in place of $\gamma$. It is the integral of a nonnegative
cross term. The branches converge in measure for almost every
label sequence, so Fatou on a subsequence realizing the lower
limit, then a further almost everywhere convergent subsequence,
gives a positive lower limit on the overlap event. Thus on
an event $E$ of positive probability every difference at
$n\ge N$ exceeds some fixed $\epsilon>0$ for some fixed $N$.
It follows that

$$
        \|H_n\|_r^r\ge
                \epsilon\sum_{i=0}^{n-N}\mathbf1_E(\sigma^i\mathbf D).
$$

The ergodic theorem and then Fatou give the two asserted bounds.
