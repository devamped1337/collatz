---
name: theory/g2_divergence/L16097_irreducible_factor_at_the_dyadic_root/_proof
desc: |
  A weighted coefficient minimum controls the discriminant.
  Reflect roots into the disk and bound their logarithmic
  potential at the evaluation point using positivity.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g2_divergence/L16097_irreducible_factor_at_the_dyadic_root/_proof

***

Use the notation of
[[theory/g2_divergence/L16097_irreducible_factor_at_the_dyadic_root/_index|the degree and root estimates]].
Only the treatment of small repeated factors needs the
quantitative estimate in L15339.

## 1. Evaluation and coefficient weights

Put $q=2/3$, $g=-\log q$, $p=\log 3$, and $P=P_n$. Either branch gives
$2U_{i+1}X_{i+1}=3U_i(X_i+1)$. Thus
$$
 q^iU_iX_i=X_0+\sum_{j<i}q^jU_j,\qquad
 P(q)=q^{n+1}U_{n+1}X_{n+1}
     =X_0\prod_{j=0}^n(1+1/X_j).
$$
In particular $v_2(P(q))=n+1$. The linear coefficient is one
and $v_2(P(0))=1$. Hence $P$ is primitive and exactly one
irreducible factor $A$ has even constant coefficient, with
multiplicity one. Write $B=P/A$. The root zero modulo two
is simple, so it lifts uniquely to $a\in2\mathbb Z_2$ by
choosing one binary digit at a time. It belongs to $A$ since
$B$ is odd at even inputs. Dividing $P(z)$ by $z-a$ leaves
a quotient odd at $q$, giving
$v_2(q-a)=v_2(A(q))=n+1$.

For a polynomial $C(z)=\sum_{i=0}^m c_i z^i$ with integral
coefficients and $c_0c_m\ne0$, write
$$
 \mu(C)=\min_{c_i\ne0}(p v_3(c_i)-gi),\qquad
 \Delta(C)=\log M(C(qz))-\mu(C).
$$
Here $M(D)$ is the absolute leading coefficient times the
product of $\max(1,|w|)$ over roots of $D$ with multiplicity.
Equivalently $\log M$ is the circle mean of $\log|D|$.
This follows root by root from the mean of $\log|1-rz|$
being zero for $0\le r\le1$, by the log series and a limit
at one (the logarithmic singularity is integrable).
Both $\mu$ and $\Delta$ are additive on products. Indeed
$g/p$ is irrational, so there is just one minimizing index
in each factor. In the product coefficient at their sum the
unique lowest valuation survives.

The log measure is at least each of $\log|c_0|$ and
$\log|c_m|-gm$. Thus $\Delta(C)\ge0$, and for $m>0$,
$$
 \Delta(C)\ge |p(v_3(c_m)-v_3(c_0))-gm|\gg m^{-91/20}.       \tag{1}
$$
In fact the two endpoint weights lie between $\mu(C)$ and
the log measure. The absolute difference is
$|h\log3-m\log2|$ for $h=m-v_3(c_m)+v_3(c_0)$. If
$1\le h\le2m$, use
[[theory/g1_tower/L15339_rank_in_arbitrary_plateau_windows/_proof|L15339, Section 8, estimate (3)]]
at $h$ with integer target $m$. Otherwise the difference
is at least $m\log2$.

Now $q^iU_i\ge X_0/X_i$ and the constant weight is
nonnegative, so $\mu(P)\ge-H$. Distinctness gives
$\log(n+1)\le H$ and
$\sum_{j=0}^n1/X_j\le(1+\log(n+1))/4$. By positivity,
$$
 0\le\Delta(P)\le J:=\log P(q)-\mu(P)\ll H.                \tag{2}
$$
Every term in $A(q)$ has three-adic valuation times $p$
at least $\mu(A)-d\log2$, by the definition of $\mu$.
Only three can divide its denominator. Factoring the rational
value into primes therefore gives
$\log|A(q)|\ge\mu(A)+(n+1-d)\log2$.
Subtracting $\log |B(q)|$ from $\log P(q)$ and using
$\Delta(B)\ge0$ yields
$$
 (k+1)\log2\le J+\log\frac{M(B(qz))}{|B(q)|}.               \tag{3}
$$

## 2. A squarefree divisor

Let $C$ be a squarefree integral divisor of $P$, with degree
$m>0$. Write $w_i$ for the roots of $C(qz)$. Set
$\lambda_i=w_i$ inside the closed unit disk and
$\lambda_i=1/\overline{w_i}$ outside. For $0<r<1$ put
$s=-\log r$ and $l=-\log(1-r)$. We claim
$$
 \sum_{t\ge1}\frac{r^t}{t}\left|\sum_i\lambda_i^t\right|^2
 \le 2(m-1)\Delta(C)+ml+m(m-1)s/2.                           \tag{4}
$$

The discriminant of $C$ is an integer polynomial in the
coefficients, homogeneous of degree $2m-2$ and of weighted
degree $m(m-1)$ for weights $i$ on $c_i$. The derivative
resultant divided by the leading coefficient gives integrality,
and scaling the polynomial and its variable gives the degrees.
For $m=1$ take the discriminant to be one. Each nonzero monomial
has three-adic valuation times $p$ at least
$(2m-2)\mu(C)+gm(m-1)$. The discriminant is nonzero. Scaling
it by $q^{m(m-1)}$ shows that the absolute discriminant of
$C(qz)$ is at least $\exp((2m-2)\mu(C))$. The root formula
now gives
$$
 \sum_{i\ne j}\log\frac{|w_i-w_j|}
 {\max(1,|w_i|)\max(1,|w_j|)}\ge-2(m-1)\Delta(C).
$$
The quotient is at most $|1-\lambda_i\overline{\lambda_j}|$.
For opposite sides this is equality. For two inside use
$|1-z\bar w|^2-|z-w|^2=(1-|z|^2)(1-|w|^2)$, and for two
outside reflect both first. For $|u|\le1$ we have
$|1-ru|\ge\sqrt r|1-u|$ by squaring. Use this off the
diagonal and $1-r|\lambda_i|^2\ge1-r$ on the diagonal.
Expanding $-\log|1-r\lambda_i\overline{\lambda_j}|$
and summing gives (4). By Cauchy–Schwarz and
$\sum_{t\ge1}r^t/t=l$,
$$
 -\sum_i\log|1-r\lambda_i|
 \le \sqrt{l(2m\Delta(C)+ml+m^2s/2)}.                       \tag{5}
$$

## 3. Evaluation on the boundary

Assume $k>0$. Reflect the roots of $B(qz)$ as above, now
**with multiplicity**. For $\delta=1-r\le1/4$ we have
$$
 \log\frac{M(B(qz))}{|B(q)|}
 =-\sum_i\log|1-\lambda_i|
 \le -\sum_i\log|1-r\lambda_i|+O(n\sqrt\delta).             \tag{6}
$$
Indeed at most $2nt/\log2$ roots of $P(qz)$ lie within
distance $t$ of one. On the circle of radius $2t$ about one
the modulus is at most $P(q)(1+2t)^n$. The mean log modulus
minus $\log P(q)$ is the sum of
$\log^+(2t/|w-1|)$ over its roots, so every such root
contributes at least $\log2$. For a reflected root within
$t\le1/2$ the original satisfies $|w|\le2$ and
$|w-1|\le2t$. Hence $O(nt)$ reflected roots are that close.

At distance $z=|1-\lambda_i|$ the increase in the negative
logarithm is at most $\log(1+\delta/z)$. For $z\ge\sqrt\delta$
this costs at most $n\sqrt\delta$ in total. The range
$2^{-j-1}\sqrt\delta\le z<2^{-j}\sqrt\delta$ costs
$O((1+j)2^{-j}n\sqrt\delta)$ for $j\ge0$. Sum to obtain (6).

Choose $\delta=c(k/n)^2$ with $c>0$ a sufficiently small
absolute constant. Then $l=\log(1/c)+2\log(n/k)\ll H$.
Whether (5) is used once or separately on factors of total
degree $k$, the terms $m\sqrt{ls/2}$ sum to at most
$k\sqrt{l\delta}$ since $s\le2\delta$. Together with the
error in (6) this costs at most $k(\log2)/4$ by choosing
$c$ small.

For squarefree $B$ use (5) once. By (2) and (3),
$k\ll H+\sqrt{lkH}$ and so $k\ll Hl$. If $k\ge H$ then
$l\ll L$, and $k<H$ already suffices. Modulo two,
$P=z(1+z+\cdots+z^{n-1})$ with degree preserved. For odd $n$
this is squarefree since $z^n-1$ is separable, giving the
squarefree assertion.

In general apply (5) to each irreducible factor $C$ of
$B$, repeating it according to multiplicity. The terms
$\sqrt{2lm\Delta(C)}$ sum to $O(\sqrt{lkH})$ by
Cauchy–Schwarz and (2). The remaining terms $l\sqrt m$
for $m>D l^2$ sum to at most $k/\sqrt D$. Fix $D$ large
enough to absorb this into (3). For $m\le Dl^2$, (1) gives
$$
 l\sqrt m\ll l m^{1/2+91/20}\Delta(C)
          \ll_D l^{111/10}\Delta(C).
$$
Sum using (2) and absorb the square root as before.
For $k\ge H$ use $l\ll L$ again. This proves both degree
bounds. If $H=o(n)$ then $k=o(n)$. Even without the last
inequality in (1), on a subsequence with $k\ge\epsilon n$
the small degrees would be bounded, so mere irrationality
in (1) would suffice for the contradiction.

## 4. Angular distribution and primes

For $C=A$ the positive and negative parts of the log radii
each sum to at most $\Delta(A)$. Subtract respectively
$\log|c_d|-gd$ and $\log|c_0|$ from $\log M(A(qz))$ to
see this. Replacing the roots by their angular projections
therefore costs $O(H/d)$ in the mean of $f$, since
$\min(2,|t-1|)\ll|\log t|$ for $t>0$. Assume $H\le d$ and
$d\ge2$, the other cases following from boundedness.

Set $r=1-1/d$ and average the circle measures with density
$(1-|z|^2)/|v-z|^2$ at $|v|=1$ relative to $\sigma$, for
$z=\sqrt r\lambda_i$. Geometric expansion gives moments
$z^t$ for $t\ge0$. In particular these are probabilities and
the mean squared distance from $z/|z|$ is $2(1-|z|)$.
Since $1-|\lambda_i|\le|\log|w_i||$, replacing the angular
points by these measures costs $O(\sqrt{H/d})$ by
Cauchy–Schwarz. For their average $\nu$, (4) gives
$\sum_{t\ge1}|\widehat\nu(t)|^2/t\ll H/d$ because
$\log d\le H$. The restriction of $f$ to the circle has
angular derivative bounded by one almost everywhere and is
absolutely continuous. Parseval therefore gives
$\sum_{t\in\mathbb Z}t^2|\widehat f(t)|^2\le1$.
Its Fourier series converges absolutely by Cauchy–Schwarz.
Pairing the nonconstant terms with $\nu$ gives the required
bound by another application of Cauchy–Schwarz.

Along the stated escape $H=o(n)$ by separating a fixed
initial segment. Thus $d/n\to1$, and bounded Lipschitz
tests give weak convergence. For odd prime $n$, every
nonzero root modulo two has order $n$ and hence degree
$\operatorname{ord}_n(2)$ by Frobenius. Since $B(0)$ is odd
and its leading coefficient stays odd, $k>0$ forces
$k\ge\operatorname{ord}_n(2)$. If $H=o(\sqrt n/\log n)$,
the squarefree bound gives $k=o(\sqrt n)$ on odd primes.
For $n\in[Y,2Y]$ primes with order at most $R$ divide
$\prod_{1\le t\le R}(2^t-1)$, so there are
$O(R^2/\log Y)$ of them. Taking the maximum of the exceptional
$k$ in that interval (zero if none) gives
$o(Y/\log Y)$ exceptions. Dyadic summation down to $\sqrt Y$
and the trivial count below it give the same bound up to $Y$.
Finally $\pi(Y)\gg Y/\log Y$ follows with
$m=\lfloor Y/2\rfloor$ from
$4^m/(2m+1)\le\binom{2m}m\le(2m)^{\pi(2m)}$,
since each prime power contributes at most once in the
factorial valuation difference. This proves relative density one.
