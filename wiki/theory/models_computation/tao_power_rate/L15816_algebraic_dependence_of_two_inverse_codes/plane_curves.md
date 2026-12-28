---
name: theory/models_computation/tao_power_rate/L15816_algebraic_dependence_of_two_inverse_codes/plane_curves
desc: |
  Exclude mass on nonlinear plane curves at strict
  bias. Keep the estimate uniform at bounded degree
  for small integral coefficients.
tags: []
sources: []
created: 2026-12-27T00:30:55Z
updated: 2026-12-27T00:30:55Z
---

# theory/models_computation/tao_power_rate/L15816_algebraic_dependence_of_two_inverse_codes/plane_curves

***

This part of the [proof](_proof.md) establishes exponential
separation on plane curves for one strict bias $p>p_*$,
$p<1$. In particular it gives the estimate uniform in
the small integral coefficients on the [card](_index.md).

Let $\mu=\mu_p$ and $s=H_2(p)/p<\theta=\log_2 3$.
Use a polynomial $P(X,Y)\in\mathbb Z_3[X,Y]$
of total degree at least two, depending on both variables.
We treat two settings.

* The polynomial is fixed, irreducible over $\mathbb Q_3$,
  and has a point in $\mathbb Q_3^2$.
* It is absolutely irreducible with ordinary integer
  coefficients, degree bounded by fixed $D$ and logarithmic
  height $H=\log_2\max(1,\max_{i,j}|c_{ij}|)$. We allow
  this polynomial to vary.

In the first setting the constants may depend on $P$.
In the second they may depend on $D$. All constants
may depend on $p$. We show that any measure on pairs
with marginals bounded by $\mu$ supported on
$P(x,y)\equiv0\bmod 3^k$ has exponentially small mass
in $k$, in the second setting for $H\le ck$ with
a sufficiently small constant $c>0$.

## 1. A uniform derivative estimate

For ternary integers $u,v$ with at least one a unit form
$$
     R_{u,v}(X)=\operatorname{Res}_Y(P,uP_X+vP_Y).
$$
Here $P_X,P_Y$ are partial derivatives. Use degree
$\deg_Y P$ in both slots of the Sylvester determinant,
padding the second polynomial with zero leading terms.
This only introduces powers of the nonzero leading
coefficient of $P$ if the second degree is smaller.

A combination $uP_X+vP_Y$ cannot vanish identically.
Otherwise by a linear change of coordinates $P$ is a
univariate polynomial in a linear form. In the fixed
setting its point over $\mathbb Q_3$ then gives a root
over that field, contrary to irreducibility in degree
at least two. In the absolute setting the same reasoning
over an algebraic closure excludes every nonzero
direction over that closure. Since the combination has
smaller total degree and $P$ is primitive as a polynomial
in $Y$ over the field's polynomial ring in $X$, there
is no common factor of positive $Y$ degree over the
rational function field. Thus the resultant is nonzero.

In the fixed setting the coefficients of $R_{u,v}$
are continuous on the compact set of directions with
one coordinate a unit. At least one coefficient has
valuation bounded above uniformly. In the height setting
the corresponding bound is $O_D(1+H)$, as follows.

Write the coefficients as homogeneous integer polynomials
in $u,v$ of degree $\deg_Y P$. Their logarithmic heights
are $O_D(1+H)$ by determinant expansion. Normalize a
unit coordinate to one. In either chart the resulting
polynomials $r_i(z)$ have no common root over an
algebraic closure. Choose one nonzero $A=r_i$.
A constant suffices immediately. Otherwise some
$B=\sum_i t^i r_i$ with $t$ a nonnegative integer of
size $O_D(1)$ has no common root with $A$. Each root
of $A$ excludes at most $\max i$ choices of $t$ since
at least one $r_i$ is nonzero there. The nonzero
integer $\operatorname{Res}(A,B)$ has logarithmic
magnitude $O_D(1+H)$ and is an integral polynomial
combination of $A,B$ by the adjugate identity. This
also covers a nonzero constant $B$. Evaluating at
the integral chart coordinate bounds the minimum
valuation of the $r_i$ there, as required.

The Sylvester determinant likewise gives $R_{u,v}$ as
a polynomial combination of its two inputs over
$\mathbb Z_3[X,Y]$. Remove the common power of three
from its coefficients and apply the interpolation
estimate (4) of the proof of [[theory/models_computation/tao_power_rate/L15814_entropy_of_random_polynomial_images/_index|L15814]] to $x\sim\mu$. Its trit atoms
have the needed exponential bound by that same proof.
We obtain
$$
 \begin{aligned}
 &\mu\{x:\exists y\in\mathbb Z_3,\quad
        P(x,y)\equiv uP_X(x,y)+vP_Y(x,y)\equiv0\bmod3^j\}\\
 &\hspace{40mm}\le C2^{-c_0(j-C_0(1+H))},                     \tag{1}
 \end{aligned}
$$
uniformly in $u,v$. Take $H=0$ in the fixed setting,
absorbing dependence on the polynomial into $C_0$.
The estimate includes both individual partial derivatives.

## 2. The cuts at half precision

It suffices to exclude a sequence with $k\to\infty$,
mass $2^{-o(k)}$ and $H=o(k)$, since the desired constants
could otherwise be taken successively smaller to give
such a sequence. Apply (1) to both partials. We can
discard the points where either valuation exceeds a
bound $o(k)$ chosen much larger than $1+H$ and the
negative logarithm of the mass. The loss is negligible.
Restrict to one pair of valuations $r_x,r_y=o(k)$
with mass still $2^{-o(k)}$, since there are at most
polynomially many choices. Normalize this restriction.
Both marginals are bounded by $2^{o(k)}\mu$.

Read the two gap strings. Their marginal distributions
on any set of positions have density at most $2^{o(k)}$
against the corresponding original law by [[theory/models_computation/tao_power_rate/L15811_affine_images_and_directed_visits/_index|L15811]].
In particular each marginal divergence is $o(k)$.
Put
$$
   m=\lfloor k/2\rfloor,\quad r=\max(r_x,r_y),\quad
   l_x=m+r-r_x,\quad l_y=m+r-r_y,\quad n=m-r.
$$
Take prefixes $U,V$ of these respective gap lengths.
Write $B_U,B_V$ for the sums through these prefixes
and $H_U,H_V$ for their total durations. For the
tail codes $X,Y$ we have
$$
        x=B_U+3^{l_x}2^{-H_U}X,\qquad
        y=B_V+3^{l_y}2^{-H_V}Y .
$$
The partials at $(B_U,B_V)$ have the same valuations
as at $(x,y)$ because both changes are divisible by
$3^m$. Higher terms in the expansion of $P$ vanish
modulo $3^{2m}$. The first-order terms are divisible by
$3^{m+r}$, so $P(B_U,B_V)$ is as well. With the
partials below evaluated at $(B_U,B_V)$, division
by $3^{m+r}$ gives
$$
 \begin{aligned}
        Y&\equiv a X+b\pmod{3^n},\\
        a&=2^{H_V-H_U}W,\qquad
        W=-\frac{3^{-r_x}P_X}{3^{-r_y}P_Y},\\
        b&=-\frac{2^{H_V}P(B_U,B_V)}
                      {3^{m+r}\,3^{-r_y}P_Y}.                 \tag{2}
 \end{aligned}
$$
This affine map has unit slope and integral intercept
at three.

## 3. The slope carries too much information

Given $U$, there are at most $3^{r_y+1}$ possibilities
for $B_V\bmod3^{l_y}$. In fact two solutions $z,z'$
in one class modulo $3^{r_y+1}$ with the required
derivative valuation satisfy, if distinct,
$$
       v_3(P(B_U,z)-P(B_U,z'))=r_y+v_3(z-z').
$$
Both polynomial values vanish modulo $3^{m+r}$, so
the solutions agree modulo $3^{l_y}$. By (3) of the
proof of [[theory/models_computation/tao_power_rate/L15814_entropy_of_random_polynomial_images/_index|L15814]], $H(V\mid B_V\bmod3^{l_y})=o(k)$.
It follows that $H(V\mid U)=o(k)$.

The next $n$ input gaps given $U$ have mean conditional
divergence $o(k)$ from their reference law by the
chain rule. Giving $V$ costs at most $H(V\mid U)$.
Thus the same bound holds given the affine coefficients
$M=(a,b)\bmod3^n$ in (2), functions of $U,V$.
The output tail $Y\bmod3^n$ has entropy at most
$sn+o(k)$ by the marginal divergence bound and Section 1
of the proof of [[theory/models_computation/tao_power_rate/L15814_entropy_of_random_polynomial_images/_index|L15814]]. Apply the degree-one case of
[[theory/models_computation/tao_power_rate/L15814_entropy_of_random_polynomial_images/_index|L15814]], using $n\sim k/2$. It gives $H(M)=o(k)$.

Each duration has mean $O(k)$ by that proof. Each
therefore has entropy $O(\log k)$, by comparison
with a geometric law of that mean. Knowing the two
durations and $a$ determines $W\bmod3^n$, so
$H(W\bmod3^n)=o(k)$.

Yet each possible unit value $w$ of this residue gives
the derivative relation in (1) with
$$
           u=3^{r-r_x},\qquad v=w3^{r-r_y}.
$$
One coordinate is a unit. The combination vanishes
modulo $3^{n+r}=3^m$ at the prefixes by (2), hence
at the full point by congruence. Equation (1) and
the normalized marginal bound make each atom of
$W\bmod3^n$ at most $2^{-\Omega(k)}$.
This forces linear entropy, a contradiction.

In particular for fixed degree the exponential bound
and the allowed linear height can use a common smaller
constant. The fixed-curve assertion needs no ordinary
height bound on its ternary coefficients.
