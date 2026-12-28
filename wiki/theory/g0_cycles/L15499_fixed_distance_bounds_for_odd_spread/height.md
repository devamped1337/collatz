---
name: theory/g0_cycles/L15499_fixed_distance_bounds_for_odd_spread/height
desc: |
  Two signed integrals and a bound on prime powers give
  an explicit exponent 4.1268 for large linear forms in
  the logarithms of two and three.
tags: []
sources: []
created: 2026-12-26T08:59:01Z
updated: 2026-12-26T08:59:01Z
---

# theory/g0_cycles/L15499_fixed_distance_bounds_for_odd_spread/height

***

For the second row of the [cycle proof](_proof.md) we
show that for integers $u\ge2^{2^{24}}$ and $a$,
$$
            |a\ln2-u\ln3|>2^{-61}u^{-4.1268}.                    \tag{2}
$$
Assume $\vartheta(y)<1.000081y$ for every $y>0$, where
$\vartheta(y)$ sums the natural logs of the primes through
$y$. This follows from
[[../library/dusart_2010_estimates_some_functions_over_primes_without_r_h/proposition_5_1|Dusart's Proposition 5.1]].
Write $\log=\log_2$.

## The two integrals

Use the [[theory/g0_cycles/L13505_cycle_spread_five_halves/_proof|integrals of L13505, Sections 3 and 4]].
Put
$$
 s=(x-35)^2,\quad v=x(70-x)=1225-s,\quad
 P(s)=s(s-25)(s-49),\quad f=P(s)/v^2.
$$
For positive odd $l$, integrate $f^l/v$ on $[35,40]$ and
$[40,42]$ to get $J_1,J_2$, respectively, and let $r$ be
its residue at zero. With $D_h=\operatorname{lcm}(1,\ldots,h)$
and $C=70\cdot2^lD_{2l}$, L13505 Lemma 3.2 and the circle
estimate inside Lemma 4.2 give
$$
 \begin{gathered}
 Cr,\quad C(J_1-r\ln(4/3)),\quad C(J_2-r\ln(9/8))\in\mathbb Z,\\
 |r|\le(73122192/9025)^l/45<8102.182^l/45 .
 \end{gathered}
$$
For $h\ge8\,000\,000$ use
$\ln D_h=\sum_{j\ge1}\vartheta(h^{1/j})$ to obtain
$$
 \frac{\ln D_h}{h}
 <1.000081\left(1+\sum_{j=2}^9 h^{1/j-1}+h^{-9/10}\log h\right)
 <1.00049.
$$
There are fewer than $\log h$ nonzero terms after $j=9$,
and the displayed variable terms decrease, so only the
lower endpoint requires evaluation. Hence
$C<70\cdot2^{3.88681l}$ for $l\ge4\,000\,000$.

We also have
$$
 |J_1|+|J_2|\le(7/1176)\,251.60^{-l},\qquad
 J_1>251.61^{-l}/2450000,\qquad J_2<0.
$$
Indeed $1176\le v\le1225$, and $f$ is positive on the first
interior and negative on the second. For
$Q_t(s)=(1225-s)^2-tP(s)$, the following polynomial checks
give the bounds.

* On $[0,25]$, take $t=251.60$. The quadratic $Q'_t$ is
  concave, negative at $10.63$, and positive at $10.64$
  and $25$. The minimum of $Q_t$ occurs in $[10.63,10.64]$.
  There $Q'_t$ is increasing with magnitude below $111$,
  while $Q_t(10.63)>32$.
* On $[25,49]$ take $t=-251.60$. The polynomial is convex,
  and its tangent at $39$ is positive at both endpoints.
* On $[10.63,10.64]$ take $t=251.61$. The polynomial is
  convex and negative at both endpoints. This range of
  $s$ contains the image of $38.261\le x\le38.2615$,
  an interval of length $1/2000$.

## The integer relation

Put $\Lambda=a\ln2-u\ln3$. Outside $19/12<a/u<2$ we
have $|\Lambda|>u/1500$ by the two endpoint values.
Inside, take $A=2a-3u$, $B=2u-a$. Both are positive and
less than $u$, with $A>u/6$, and
$\Lambda=A\ln(4/3)-B\ln(9/8)$.

Choose the least positive odd $l$ with $\lambda^l\ge u$
for $\lambda=251.60/2^{3.88681}$. Then
$4.088<\log\lambda<4.089$, so $l>4\,000\,000$.
Consequently
$$
 0<T=C(AJ_1-BJ_2)<(5/12)u\lambda^{-l}\le5/12,\qquad
 I=Cr\Lambda-T\in\mathbb Z.
$$
If $I\ne0$ then $|Cr\Lambda|>7/12$. If $I=0$, then
$r\Lambda=AJ_1-BJ_2>uJ_1/6$. With
$U=2^{3.88681}\cdot8102.182$ and $V=251.61\cdot8102.182$,
the respective bounds are
$$
 |\Lambda|>\frac{45}{140}U^{-l},\qquad
 |\Lambda|>\frac{45u}{6\cdot2450000}V^{-l}.
$$
The [interval checks](evidence/_index.md) give
$\log U/\log\lambda<4.126754$ and
$\log V/\log\lambda<5.126768$.
Taking out two powers including the constant prefactors
costs less than $36$ and $61$ bits, respectively. Apply
$\lambda^{l-2}<u$ to the remaining powers. This proves
(2) for either sign.
