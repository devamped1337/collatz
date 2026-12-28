---
name: theory/models_computation/L15423_polynomial_subspace_intervals/inequalities
desc: |
  A common twist gives the affine and absolute applications.
  Their different coefficient hypotheses lead to different
  costs for counting conjugate forms.
tags: []
sources: []
created: 2026-12-26T08:27:02Z
updated: 2026-12-26T08:27:02Z
---

# theory/models_computation/L15423_polynomial_subspace_intervals/inequalities

***

Use the [[theory/models_computation/L15423_polynomial_subspace_intervals/_index|two systems of L15423]]
and its [[theory/models_computation/L15423_polynomial_subspace_intervals/_proof|large-parameter list]]
under (H) and (M). Both transfers use one twist.

## 1. Place extensions

In the affine case raise some exponents toward their local
maxima until the total is $-\xi$. The sum of all ceilings
is $n$, so this can be done while preserving every maximum.
This only enlarges the solution set since $H^*(x)\ge1$.
In the absolute case leave the exponents unchanged. Put
$$
 Y=\begin{cases}H^*(x)&\text{affine},\\ H(x)&\text{absolute},
     \end{cases}\quad
 \lambda=1+\xi/n,\quad Q=Y^\lambda,\quad
 \delta=\xi/(n+\xi),\quad \bar a_v=n^{-1}\sum_i a_{iv}.
$$

Pass to a finite Galois extension $K'/K$ containing the
coefficients. At every $v'\mid v$ over $S$ choose a single
conjugate of the whole local tuple such that the absolute
value at $v'$ on its coefficients is the chosen one at $v$
raised to $\rho(v'/v)$. This means that for some
$\tau_{v'}\in G_K$ we use the forms $\tau_{v'}L_i^{(v)}$,
with $|\tau_{v'}z|_{v'}=|z|_v^{\rho(v'/v)}$ for every
$z\in K'$. This is possible by transitivity of the Galois
action on places over $v$. Use weights
$$
 c_{iv'}=\rho(v'/v)(a_{iv}-\bar a_v)/\lambda .
$$
Use coordinates of weight zero elsewhere. The total local
weight vanishes. The sum of maxima is
$\sum_{v\in S}(\max_i a_{iv}-\bar a_v)/\lambda$.
It is one in the affine case and at most one in the absolute
case, since there $\sum_{v\in S}\bar a_v=-\lambda$.
The determinant product satisfies
$\Delta^{1/n}=\prod_{v\in S}A_v$.

For an affine point, the local twisted maximum at $v'$ is at
most $(C_vY^{\bar a_v})^{\rho(v'/v)}$, and outside $S$ it
is at most one by integrality. Thus
$$
 H_Q(x)\le\Delta^{1/n}Y^{-\xi/n}=\Delta^{1/n}Q^{-\delta}.
 \tag{1}
$$

For an absolute point take **any** conjugate $y=\sigma x$.
Enlarge to a finite normal field containing $K'$ and the
conjugates of $x$. At every $w\mid v'$ the prescribed
automorphism on $K'$ can be extended to an automorphism of
that field over $K$ transporting the chosen place to $w$.
Indeed extend it first, then use transitivity over $K'$
to adjust the lifted place. Applying the inequality to
the inverse image of $y$, another conjugate of $x$, bounds
the local twisted maximum by
$$
 (\max_i|y_i|_w)\,(A_vY^{\bar a_v})^{\rho(w/v)} .
$$
Outside $S$ just the coordinate maximum remains. Its product
over all places is $H(y)=Y$. Multiplication gives (1) for
$y$ because $1+\sum_{v\in S}\bar a_v=-\xi/n$.

## 2. Paying for the conjugates

In the affine case each row has at most $D^n$ conjugates
by adjoining its coefficients successively. The row height
with one adjoined is at most $H_*^n$ by multiplying the
coefficient heights. In the absolute case the analogous
bounds are $D,H_*$. To bound the maximum determinant, pay
the local inhomogeneous maxima of **all distinct rows**
and use Hadamard's bound at infinity. This gives
$$
 H_0\le\begin{cases}
 n^{n/2}H_*^{nRD^n}&\text{affine},\\
 n^{n/2}H_*^{RD}&\text{absolute}.
 \end{cases}
$$
Use form bounds $R'=4n(n+RD^n)$ and $R'=6(RD)^2$ respectively,
including the coordinate rows.

For the affine cutoff, $Y>H_*$ and $Y>n^{2n/\xi}$ give
$$
 H_0^{1/R'}\le n^{1/(8(n+RD^n))} H_*^{1/4}\le Y,\qquad
 Q>n^{2/\delta}.
$$
At the inclusive absolute cutoff,
$$
 H_0^{1/R'}\le n^{n/(12(RD)^2)} H_*^{1/(6RD)}
       \le Y^{\xi/(12(RD)^2)+1/2}\le Y,\qquad
 Q\ge n^{1/\delta}.
$$
Both cases are therefore above the required thresholds.

The fixed-system list with parameters $R',\delta$ has size
$$
 O\big(n^7\delta^{-3}\ln(3R')
      \ln(2n\delta^{-1}\ln(3R'))\big).
$$
Here $\delta^{-1}\le2n/\xi$. The factor $\ln(3R')$ is
$O(n\ln(3RD))$ in the affine case and $O(\ln(3RD))$ in
the absolute case. The final logarithm is $O(\Lambda_D)$
in either case. These are the claimed powers $11$ and $10$.

For affine points intersect each space with $K^n$. The
intersection is proper since the coordinate vectors already
span the ambient algebraic space. For absolute points the
whole conjugacy orbit is in $\mathcal X(Q)$ by Section 1.
One list member therefore contains it. Intersect that space
with all its $G_K$-conjugates. The result is proper, defined
over $K$ and contains $x$. There is just one such intersection
per list member, independently of the degree of $x$.
