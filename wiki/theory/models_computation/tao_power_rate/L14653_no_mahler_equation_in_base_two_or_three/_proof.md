---
name: theory/models_computation/tao_power_rate/L14653_no_mahler_equation_in_base_two_or_three/_proof
desc: |
  Compare coefficients along a residue class. In base three each
  monomial gives its own affine map. In base two the map of top
  degree with offset -1 modulo the slope receives one coefficient,
  and an induction on the order removes all polynomials.
tags: []
sources: []
created: 2026-12-24T10:30:20Z
updated: 2026-12-24T10:30:20Z
---

# theory/models_computation/tao_power_rate/L14653_no_mahler_equation_in_base_two_or_three/_proof

***

Use the notation of [[theory/models_computation/tao_power_rate/L14653_no_mahler_equation_in_base_two_or_three/_index|L14653]].
Let (1) hold, let $D$ be a common bound for the degrees of the $P_i$
and write $P_i(z)=\sum_{0\le t\le D}p_{i,t}z^t$. The proof uses
[[theory/models_computation/tao_power_rate/L14562_independence_of_affine_sections/_index|L14562]]
in this form.

**Input.** Let $\alpha_1,\ldots,\alpha_k$ be pairwise different maps
$x\mapsto3^ax+I$ with integers $a\ge0$ and $I$. If
$\sum_ic_if(\alpha_i(n))=0$ for all large $n$ with real $c_i$, then
every $c_i=0$. For an unbounded $f$ this is the last assertion of
L14562. A bounded $f$, put equal to zero at nonpositive arguments, is
a mark of that claim. It has different values on two components, and
each component has positive natural density by
[[theory/models_computation/tao_power_rate/L13901_harmonic_endpoint_sources/_index|L13901]],
so its variance is positive and L14562 applies. The Subspace Theorem
is assumed there.

## 1. Coefficients on a residue class

Fix $0\le\rho<q^r$ and let $m=q^rn+\rho$ with $n$ so large that $m$
exceeds $D$ and the degree of $R$. The coefficient of $z^m$ in
$z^tB(z^{q^i})$ is $f((m-t)/q^i)$ if $q^i$ divides $m-t$ and $0$
otherwise; the constant term $b_0$ does not enter, since $m>t$. As
$i\le r$, the condition is $t\equiv\rho$ modulo $q^i$. So (1) gives
for all large $n$
$$
 \sum_{i=0}^r\ \sum_{\substack{0\le t\le D\\ t\equiv\rho\ (q^i)}}
 p_{i,t}\,f\Bigl(q^{r-i}n+\frac{\rho-t}{q^i}\Bigr)=0 .           \tag{2}
$$

## 2. Base three

Let $q=3$. The argument of $f$ in the term $(i,t)$ of (2) is the value
at $n$ of the map with degree $r-i$ and intercept $(\rho-t)/3^i$. The
degree determines $i$, and then the intercept determines $t$. So
different terms have different maps, and $p_{i,t}=0$ for all terms of
(2) by the input. Every pair $(i,t)$ occurs in (2) for the residue
$\rho$ of $t$ modulo $3^r$. So every $P_i=0$, and then $R=0$.

## 3. Reduction in base two

Let $q=2$. For integers $l\ge0$ and $e$ let $J$ be the number of odd
steps among the first $l$ steps from $e$. Adding $2^ln$ to the start
does not change the first $l$ parities, and
$$
 T^l(2^ln+e)=3^Jn+T^l(e) .                                       \tag{3}
$$
Here $T$ acts on all integers by the same formulas. For large $n$ all
sites are positive, so $f(2^ln+e)=f(3^Jn+T^l(e))$ by the invariance.
Thus the section $2^ln+e$ of $f$ is the section at the map
$(J,T^l(e))$.

Always $J\le l$. Equality means that all of the first $l$ parities
are odd. The first $l$ parities determine $e$ modulo $2^l$, and
$$
 T(-1+2y)=\frac{3(-1+2y)+1}2=-1+3y                               \tag{4}
$$
shows that $e=-1+2^lw$ has $l$ odd steps and
$T^l(-1+2^lw)=-1+3^lw$. So $J=l$ exactly for $e=-1+2^lw$ with an
integer $w$, and the map is then $(l,-1+3^lw)$. For $l=0$ this is the
map $(0,e)$ itself.

## 4. Base two

Suppose that not all $P_i$ are $0$, and let $i$ be the least index
with $P_i\ne0$. Let $p_{i,t_0}\ne0$ and put $l=r-i$. Choose the
residue $0\le\rho<2^r$ with $\rho\equiv t_0-2^i$ modulo $2^r$. Then
$\rho\equiv t_0$ modulo $2^i$, and
$$
 \frac{\rho-t_0}{2^i}=-1+2^lw_0
$$
for an integer $w_0$. So the term $(i,t_0)$ occurs in (2) and has the
map $\alpha=(l,-1+3^lw_0)$.

No other term $(i',t)$ of (2) with $p_{i',t}\ne0$ has this map. Indeed
$i'\ge i$ by the choice of $i$. If $i'>i$, the degree of its map is at
most $r-i'<l$. If $i'=i$ and its map is $\alpha$, the degree is $l$,
so by Section 3 its offset is $-1+2^lw$ with $-1+3^lw=-1+3^lw_0$.
Then $w=w_0$, the offsets are equal and $t=t_0$.

Collect equal maps in (2). The result is a relation between sections
of $f$ at pairwise different maps, valid for all large $n$, in which
the coefficient of $\alpha$ is $p_{i,t_0}\ne0$. This contradicts the
input. So every $P_i=0$, and then $R=0$.
