---
name: theory/models_computation/tao_power_rate/L15480_exact_level_expansions_at_every_root/sharpness
desc: |
  Isolate the next centered product. The absolute average
  is a Gaussian integral of a Hermite polynomial. A single
  ternary digit detects every bias derivative of the density.
tags: []
sources: []
created: 2026-12-26T08:34:46Z
updated: 2026-12-26T08:34:46Z
---

# theory/models_computation/tao_power_rate/L15480_exact_level_expansions_at_every_root/sharpness

***

Here we complete (3) and (4) of [L15480](_index.md).
By the reverse triangle inequality and [the bound (11)](_proof.md)
with $D=d+1$, we have
$$
 \sum_K b_{H,j}\|R_d(p;H,j)\|
   =\frac{\|F_p^{(d)}\|}{d!}\sum_K b_{H,j}|M_d(p;H,j)|
       +O(K^{-(d+1)/2}).
$$
The same formula holds for absolute values at any one root.
We evaluate the scalar sum with a uniform error on $I$.

## 1. The reference masses

Set $\sigma^2=pq/\rho^3$ and take $j_0$ nearest $Kp/\rho$.
Write $u=(j-j_0)/\sqrt K$, $H=K-aj$, and $w_j=b_{H,j}(p)$.
For adjacent admissible counts
$$
 \frac{w_{j+1}}{w_j}=
      \frac{p(H-j)_{1+a}}{q^{1+a}(H)_a(j+1)}.
$$
These ratios decrease. When $a=1$ the two varying factors
are $(H-j)/H$ and $(H-j-1)/(j+1)$, both decreasing.

For $|u|\le K^{1/12}$ the logarithm of the ratio agrees to
$O(K^{-1})$ with
$$
 l(s)=\ln\frac{p(1-(1+a)s)^{1+a}}{q^{1+a}(1-as)^a s},
 \qquad s=j/K.
$$
All arguments of logarithms are bounded away from zero and
infinity on a common neighborhood of the centers for $p\in I$.
At $s=p/\rho$ the value is zero and the derivative is
$$
 -\rho\left((1+a)^2/q-a^2+1/p\right)=-1/\sigma^2.
$$
Taylor expansion and summation from $j_0$ to $j$ in either
direction give
$$
 \ln(w_j/w_{j_0})=-u^2/(2\sigma^2)
     +O((|u|+|u|^3)/\sqrt K).
$$
In particular on this range the ratio equals
$\exp(-u^2/(2\sigma^2))$ times one plus a relative error
$O((|u|+|u|^3)/\sqrt K)$. Outside, monotonicity of the
successive ratios and their signs relative to one near the
two boundaries give $w_j/w_{j_0}\ll \exp(-cK^{1/6})$.
Polynomial factors in $K$ do not affect the rapid decay.

## 2. The centered product

For $g=(j-pH)/\sqrt{Hpq}$, the coefficient of $z^d$ in
$$
 P(z)=\left(1+\frac{qz}{\sqrt{Hpq}}\right)^j
       \left(1-\frac{pz}{\sqrt{Hpq}}\right)^{H-j}
$$
is $\binom Hd M_d/(Hpq)^{d/2}$. This is the same symmetric
sum as in the stopping argument. In $\ln P$ the linear
coefficient is $g$, the quadratic one is
$-1/2-(q-p)g/(2\sqrt{Hpq})$, and all coefficients from
three through fixed $d$ are $O_d(H^{-1/2})$.

On the central range above,
$$
 H=K/\rho+O(1+|u|\sqrt K),\qquad
 g=u/\sigma+O((1+u^2)/\sqrt K).
$$
In particular $|g|\ll1+|u|$. To degree $d$ the exponential
of a series without constant term uses only products of at
most $d$ coefficients. Replacing $\ln P$ through that degree
by $(u/\sigma)z-z^2/2$ costs $O_d((1+|u|)^{d+1}/\sqrt K)$
in the coefficient of the exponential. Indeed each replacement
costs at most $O_d((1+u^2)/\sqrt K)$ and at most $d-1$ other
factors remain. Using $\binom Hd=H^d(1+O_d(H^{-1}))/d!$ gives
$$
 K^{d/2} M_d(p;H,j)
    =(pq\rho)^{d/2}\operatorname{He}_d(u/\sigma)
           +O_d((1+|u|)^{d+1}/\sqrt K).
$$
Outside the central range use $|M_d|\le1$.

Take absolute values, multiply by $w_j/w_{j_0}$, sum, and
divide by $\sum_j w_j/w_{j_0}$. The sums with mesh $1/\sqrt K$
become Gaussian integrals with error $O(K^{-1/2})$. Indeed the
absolute value of a polynomial times the Gaussian has uniformly
bounded variation for the finitely many polynomials used and
$\sigma$ in a compact subset of $(0,\infty)$. On each mesh
interval the error is bounded by the mesh times the variation
there. The Gaussian tails beyond the central range are rapid and
the integral in the denominator is $\sigma\sqrt{2\pi}$. Hence
$$
 K^{d/2}\sum_K b_{H,j}|M_d(p;H,j)|
    =\frac{(pq\rho)^{d/2}}{\rho}\mathbb E|\operatorname{He}_d(G)|
       +O(K^{-1/2}),
$$
since $\sum_K b_{H,j}=1/\rho$ up to an exponentially small error.
This proves (3).

## 3. Nonvanishing

The full limiting density has integral one and is zero on
$3\mathbb Z_3$. Since $A_p$ is bounded in supremum norm,
$A_p F_p=F_p$ by taking limits in the full rows. On
$1+3\mathbb Z_3$ this says $F_p(y)=q F_p(2y)$. Multiplication
by two carries this class to $2+3\mathbb Z_3$ preserving Haar
measure. Thus
$$
 \int_{1+3\mathbb Z_3} F_p\,d\lambda=\frac{q}{1+q},\qquad
 \int_{1+3\mathbb Z_3} F_p^{(d)}\,d\lambda
       =-\frac{d!}{(2-p)^{d+1}}\quad(d\ge1).
$$
Uniform differentiability justifies the second identity.
Consequently $\|F_p^{(d)}\|_\infty\ge 3d!/(2-p)^{d+1}$.
The Wiener norm, where used, dominates this norm.
This proves the claimed sharpness in (2) and (3), since
$\operatorname{He}_d$ is monic. Also the logarithmic derivatives
at $1$ and $2$ differ by $-1/q$. At least one has magnitude
at least $1/(2q)$.

## 4. The count law

For fixed admissible $j$ the factor $b_{H,j}D_{H,j}$ is the
chosen count times $q^K t^j$ and the normalization $1$, $3/2$,
or $3^b$, common to the clock. Hence the probability of $J=j$
is $b_{H,j}D_{H,j}(y)/Z_K(y)$. The denominator is bounded below
uniformly at unit roots by (1) and positivity on the compact
parameter interval. Since
$$
       \partial_p\ln b_{H,j}=(\rho j-Kp)/(pq)
$$
on this clock, (1) gives (4)'s mean by logarithmic differentiation.

For the variation use $V_K=\sum_K b_{H,j}$. Twice the distance is
$$
 \frac{1}{Z_K(y)}\sum_K b_{H,j}
           |D_{H,j}(y)-Z_K(y)/V_K|.
$$
Replacing $Z_K(y)/V_K$ by $F_p(y)$ costs a rapid error by (1).
Now apply (3) at $d=1$ with absolute values at $y$ and use
$\mathbb E|G|=\sqrt{2/\pi}$ to obtain (4).
