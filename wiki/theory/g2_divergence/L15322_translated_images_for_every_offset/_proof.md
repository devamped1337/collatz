---
name: theory/g2_divergence/L15322_translated_images_for_every_offset/_proof
desc: |
  Induct on the date to move a class of T_q onto consecutive
  integers under T. Count images class by class, and compare
  back through the multiples of q, which follow T forever.
tags: []
sources: []
created: 2026-12-25T23:18:13Z
updated: 2026-12-25T23:18:13Z
---

# theory/g2_divergence/L15322_translated_images_for_every_offset/_proof

***

For [[theory/g2_divergence/L15322_translated_images_for_every_offset/_index|L15322]].
Clause (a) uses only the definitions. Clause (b) uses (a) and
the statement of
[[theory/g2_divergence/L15072_translated_images_with_two_orders/_index|L15072]].
Clause (c) uses (a) and the sum form of T1,
`ternary_digits_interval_sum` in
`paper/parts/p07_machinery/ternary_digits.tex`.

## 1. The class translation

Let $qc=r+2^ph$, $x=r+qn$ and $X=n+c$. Then
$x=qX-(qc-r)=qX-2^ph$. Write $x_i=T_q^ix$, $X_i=T^iX$ and
$J_i=J_i(X)$. The identity
$$
 x_i=qX_i-3^{J_i}2^{p-i}h
$$
holds for $i\le p$ by induction on $i$. The case $i=0$ is the
line above. Suppose the identity holds at
some $i<p$. The term $3^{J_i}2^{p-i}h$ is even and $q$ is odd,
so $x_i\equiv X_i\pmod 2$. If both are even,
$$
 x_{i+1}=\frac{x_i}2=q\frac{X_i}2-3^{J_i}2^{p-i-1}h
        =qX_{i+1}-3^{J_{i+1}}2^{p-i-1}h .
$$
If both are odd, then $J_{i+1}=J_i+1$ and
$$
 x_{i+1}=\frac{3x_i+q}2=q\frac{3X_i+1}2-3^{J_i+1}2^{p-i-1}h
        =qX_{i+1}-3^{J_{i+1}}2^{p-i-1}h .
$$
This proves the identity and the agreement of parities for
$i<p$. The parities agree, so $J_i(x)=J_i(X)$ for $i\le p$, and
the state of $x$ at date $p$ is $\Phi(X_p,J_p)$. The map $\Phi$
is one-to-one, since $Y=(u+3^jh)/q$ is recovered from
$(u,j)=\Phi(Y,j)$.

For $r=0$ the choice $c=h=0$ satisfies $qc=r+2^ph$ for every
$p$, so $T_q^i(qX)=q\,T^iX$ at every date.

The integer $c$ is fixed modulo $2^p$ by $qc\equiv r$, and
replacing $c$ by $c+2^pu$ replaces $h$ by $h+qu$. As $x$ runs
upward through the members of an interval in the class $r$, the
index $n$ runs through consecutive integers, downward when $q<0$.
So $X$ runs through consecutive integers, and a suitable $u$
makes all of them positive.

## 2. Images

**First inequality.** Fix $k,m$, an interval
$\mathcal I=(b,b+2^m]$ and put $p=km$. The members of
$\mathcal I$ in the class $r$ modulo $|q|$ number at most
$\lceil2^m/|q|\rceil\le2^m$. By Section 1 their values of $X$
are at most $2^m$ consecutive integers, so they lie in one
interval of $2^m$ consecutive integers, and their states at
date $p$ are the images under $\Phi$ of the states of these $X$
under $T$. The class therefore contributes at most $I_1(k,m)$
distinct pairs. Summing over the $|q|$ classes gives
$I_q(k,m)\le|q|I_1(k,m)$.

**Second inequality.** Let $e=\lceil\log_2|q|\rceil$, so
$|q|\le2^e$. For an interval $\mathcal I=(b,b+2^m]$ the integers
$qX$, $X\in\mathcal I$, lie in an interval $\mathcal I'$ of
$|q|(2^m-1)+1\le2^{m+e}$ consecutive integers. By the case $r=0$
of Section 1, $(T_q^p(qX),J_p(qX))=(qT^pX,J_p(X))$ for every
$p$, which is a one-to-one relabeling. So the number of pairs of
$T$ at date $km$ on $\mathcal I$ equals the number of pairs of
$T_q$ at date $km$ on the set $q\mathcal I$. Equality of states
at one date persists at every later date, so the number of
distinct states on a fixed set does not increase with the date.
If $m\ge(k-1)e$ then $km\ge(k-1)(m+e)$, and the number above is
at most the number of pairs of $T_q$ at date $(k-1)(m+e)$ on
$q\mathcal I$, hence on $\mathcal I'$. This is at most
$I_q(k-1,m+e)$. Taking the maximum over $b$ gives
$I_1(k,m)\le I_q(k-1,m+e)$.

**Exponents.** Put
$\alpha_q(k)=\limsup_m m^{-1}\log_2I_q(k,m)$, so that
$\alpha_q=\inf_k\alpha_q(k)$. The first inequality gives
$\alpha_q(k)\le\alpha_1(k)$ for every $k$, so
$\alpha_q\le\alpha_1$. The second gives
$\alpha_1(k)\le\alpha_q(k-1)$ for $k\ge2$, since
$(m+e)/m\to1$, so $\alpha_1\le\alpha_q$. Thus $\alpha_q=\alpha_1$.

L15072 gives $k$, $s_0<0.906311$ and $m_1$ with
$I_1(k,m)\le2^{s_0m}$ for all $m\ge m_1$. Fix
$s=(s_0+0.906311)/2$. Then
$$
 I_q(k,m)\le|q|2^{s_0m}\le2^{sm}
 \qquad\text{for }m\ge m_0(q)=\max\bigl(m_1,\log_2|q|/(s-s_0)\bigr).
$$
Here $k$ and $s$ do not depend on $q$, and $\alpha_q\le s$.

## 3. Residue sums

Let $\mathcal I$, $t$, $a$, $B$ and $G$ be as in (c). Split
$\mathcal I$ into its classes modulo $|q|$. For the class $r$
apply Section 1 with $p=t$, choosing $c$ so that every value of
$X$ is positive. The class has $D_r\le D/|q|+1$ members, and
their values of $X$ form $D_r$ consecutive positive integers.
On the class $x=qX-2^th$, so $x\equiv a\pmod 3$ exactly when
$X\equiv a_r\pmod3$, where $a_r=q'(a+2^th)$ and $q'$ is the
inverse of $q$ modulo $3$, which exists since $3\nmid q$. Also
$G(T_q^tx,J_t(x))=G_r(T^tX,J_t(X))$ with $G_r=G\circ\Phi$, whose
values again have norm at most one. So the class contributes
$$
 \sum_X(3\mathbf 1_{\{X\equiv a_r\bmod3\}}-1)\,G_r(T^tX,J_t(X)),
$$
a sum over $D_r$ consecutive positive integers. By the sum form
of T1 its norm is $\ll_BD_rt^{-B}+2^t$, with a constant
depending only on $B$. Summing over the $|q|$ classes gives
$$
 \ll_B(D+|q|)t^{-B}+|q|2^t\ll Dt^{-B}+|q|2^t ,
$$
since $t^{-B}\le1\le2^t$. Empty classes contribute nothing.
