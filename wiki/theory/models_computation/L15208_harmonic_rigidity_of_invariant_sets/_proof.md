---
name: theory/models_computation/L15208_harmonic_rigidity_of_invariant_sets/_proof
desc: |
  Read f along the scales 2^h, one residue class mod q at a
  time. A finite loss sum lets only finitely many drops occur at
  almost every point, so the scales converge. A small translation
  of the limit bounds the changes at distance q, and the limit is
  invariant under dilation by 2 and by a, hence constant.
tags: []
sources: []
created: 2026-12-24T23:38:08Z
updated: 2026-12-24T23:38:08Z
---

# theory/models_computation/L15208_harmonic_rigidity_of_invariant_sets/_proof

***

This proves
[[theory/models_computation/L15208_harmonic_rigidity_of_invariant_sets/_index|L15208]].
The notation is that of the card. The proof uses no numbered claim.
It uses the Borel-Cantelli lemma, dominated convergence, the
continuity of translation in $L^1$ and the uniqueness of Fourier
coefficients. "Almost every" refers to Lebesgue measure on
$(0,\infty)$.

## 1. The maps

Let $a\ge3$ and $c$ be odd, $g(x)=x/2$ for even $x$ and $g(x)=(ax+c)/2$
for odd $x$, and let $E$ be a set of positive integers with
$x\in E\iff g(x)\in E$ whenever $x,g(x)\ge1$. Let $f=1_E$. Since
$g(2n)=n$, (A1) holds. Let $q\ge1$ divide $c$. For $n$ with
$x=2n+\varepsilon q\ge1$,

$$
g(2n+\varepsilon q)=\frac{a(2n+\varepsilon q)+c}2=an+s,\qquad
s=\frac{c+a\varepsilon q}2 .
$$

The number $c+a\varepsilon q$ is even and a multiple of the odd
number $q$, so $s$ is a multiple of $q$. Since $an+s\ge1$ for all
large $n$, (A2) holds. For $a=3$, $c=1$, $q=\varepsilon=1$ this gives
$s=2$, and for $a=3$, $c=\varepsilon q=d$ it gives $s=2d$.

## 2. Clause (b)

Let $2R=R=aR$ and $f(n)=1_R(n\bmod q)$. Multiplication by 2 and by
$a$ permutes $\mathbb Z/q$, so $x\in R\iff2x\in R\iff ax\in R$. This
gives (A1). Modulo $q$, $2n+\varepsilon q\equiv2n$ and
$an+s\equiv an$, so
$f(2n+\varepsilon q)=f(n)=f(an+s)$ whenever the arguments are
positive. This gives (A2) and shows that there is no loss, so the sum
in (H) is 0.

## 3. Clauses (a) and (e): cells

Let $q\ge1$ be odd and assume (A1) and (H). Relation (A2) and the
multiplier $a$ enter only from Section 6 on. Put $f(n)=0$ for
$n\le0$, and

$$
L(n)=f(n)\bigl(1-f(2n+\varepsilon q)\bigr),\qquad
\Delta(n)=|f(n+q)-f(n)|.
$$

For an integer $y$ and $h\ge0$ the *cell* of $y$ at level $h$ is

$$
\{x:\ 2^hx=y+\varepsilon\theta,\ 0\le\theta<q\}.
$$

It is an interval of length $q2^{-h}$. For a fixed residue
$\rho\in\mathbb Z/q$ the cells of the integers $y\equiv\rho$ at level
$h$ partition the real line. For $x>0$ let $y_h(x,\rho)$ be the
$y\equiv\rho$ whose cell contains $x$, and put
$F_h(x,\rho)=f(y_h(x,\rho))$. From the definition,

$$
F_h(2x,\sigma)=F_{h+1}(x,\sigma). \tag{1}
$$

**Halves.** Let $y=y_h(x,\rho)$ and $2^hx=y+\varepsilon\theta$. Then
$2^{h+1}x=2y+2\varepsilon\theta$. If $2\theta<q$, then $x$ lies in the
cell of $2y$ at level $h+1$. If $2\theta\ge q$, then
$2^{h+1}x=(2y+\varepsilon q)+\varepsilon(2\theta-q)$ with
$0\le2\theta-q<q$, so $x$ lies in the cell of $2y+\varepsilon q$. Both
integers are $\equiv2\rho\pmod q$. So

$$
y_{h+1}(x,2\rho)=2y\ \text{ on one half of the cell of }y,\qquad
y_{h+1}(x,2\rho)=2y+\varepsilon q\ \text{ on the other half}. \tag{2}
$$

**Range.** Let $0<\alpha<\beta$ and let $h$ be so large that
$2^h\alpha\ge2q$. For $x\in[\alpha,\beta]$ and any $\rho$ the integer
$y=y_h(x,\rho)$ differs from $2^hx$ by less than $q\le2^{h-1}\alpha$,
so

$$
q\le\alpha2^{h-1}\le y\le\beta2^{h+1}. \tag{3}
$$

In particular $2y+\varepsilon q\ge1$.

## 4. Clauses (a) and (e): the limit along the scales

Fix $\rho$ and put $\Phi_h(x)=F_h(x,2^h\rho)$. By (2) and (A1),
$\Phi_{h+1}(x)$ is $f(2y)=f(y)=\Phi_h(x)$ on one half of the cell of
$y=y_h(x,2^h\rho)$ and $f(2y+\varepsilon q)$ on the other half. Let
$D_h$ be the set of $x\in[\alpha,\beta]$ with $\Phi_h(x)=1$ and
$\Phi_{h+1}(x)=0$. It lies in the union of the second halves of the
cells of the $y$ with $L(y)=1$. Each half has length $q2^{-h-1}$. For
large $h$, (3) gives $2^{-h}\le2\beta/y$, hence

$$
|D_h|\le\sum_{\alpha2^{h-1}\le y\le\beta2^{h+1}}q2^{-h-1}L(y)
\le q\beta\sum_{\alpha2^{h-1}\le y\le\beta2^{h+1}}\frac{L(y)}y .
$$

A given $y$ occurs in this range only if
$y/(2\beta)\le2^h\le2y/\alpha$, so for at most
$1+\log_2(4\beta/\alpha)$ values of $h$. By (H), $\sum_h|D_h|<\infty$.

By the Borel-Cantelli lemma almost every $x\in[\alpha,\beta]$ lies in
finitely many $D_h$. For such an $x$ the sequence $\Phi_h(x)$ of
zeros and ones does not decrease from some $h$ on, so it is
eventually constant. Hence $\Phi_h$ converges almost everywhere on
$[\alpha,\beta]$, and by dominated convergence in
$L^1[\alpha,\beta]$. As $\alpha,\beta$ are arbitrary, for every $\rho$
there is a function $F(\cdot,\rho)$ on $(0,\infty)$ with values 0 and
1 and

$$
F_h(\cdot,2^h\rho)\to F(\cdot,\rho)\quad
\text{almost everywhere, and in }L^1\text{ on compact intervals.} \tag{4}
$$

By (1), $F_h(2x,2^h\cdot2\rho)=F_{h+1}(x,2^{h+1}\rho)$. Let $h$ tend
to infinity:

$$
F(2x,2\rho)=F(x,\rho)\quad\text{for almost every }x>0. \tag{5}
$$

## 5. Clause (e): changes at distance q

Put $t_h=q2^{-h}$. If $2^hx=y+\varepsilon\theta$, then
$2^h(x+t_h)=(y+q)+\varepsilon\theta$. So for every $x>0$ and
$\sigma\in\mathbb Z/q$

$$
y_h(x+t_h,\sigma)=y_h(x,\sigma)+q. \tag{6}
$$

For $\rho\in\mathbb Z/q$ put
$E_h(\rho)=\int_1^3|F_h(x,2^h\rho)-F(x,\rho)|\,dx$, which tends to 0
by (4). Let $t_h\le1$. Compare $F_h(\cdot,2^h\rho)$ with $F(\cdot,\rho)$
at $x+t_h$ and at $x$:

$$
\int_1^2|F_h(x+t_h,2^h\rho)-F_h(x,2^h\rho)|\,dx\le
2E_h(\rho)+\int_1^2|F(x+t_h,\rho)-F(x,\rho)|\,dx .
$$

The last integral tends to 0, since $t_h\to0$ and translation is
continuous in $L^1$ for the bounded function $F(\cdot,\rho)$ cut off
outside $[1,3]$. There are finitely many $\rho$, so the largest value
$\zeta_h$ of the left side over $\rho$ tends to 0.

Let $\sigma\in\mathbb Z/q$. Since 2 is a unit modulo $q$,
$\sigma=2^h\rho$ for some $\rho$. The cells at level $h$ of the
$y\equiv\sigma$ with $2^h+q\le y\le2^{h+1}-q$ are disjoint, lie in
$[1,2]$ and have length $q2^{-h}$. By (6) the integrand on the left
is $\Delta(y)$ on the cell of $y$. So at most $2^h\zeta_h/q$ of these
$y$ have $\Delta(y)=1$. At most two integers $y\equiv\sigma$ of the
block $[2^h,2^{h+1})$ are left out, one in $[2^h,2^h+q)$ and one in
$(2^{h+1}-q,2^{h+1})$. Summing over $\sigma$,

$$
\#\{2^h\le n<2^{h+1}:\Delta(n)=1\}\le2^h\zeta_h+2q=o(2^h).
$$

For $2^H\le X<2^{H+1}$ the number of $n\le X$ with $\Delta(n)=1$ is at
most $\sum_{h\le H}o(2^h)=o(2^H)=o(X)$. This proves (e). $\square$

## 6. Clause (a): the dilation by a

From here on assume all hypotheses of (a). Let
$\sigma\in\mathbb Z/q$, $x\in[\alpha,\beta]$, $y=y_h(x,\sigma)$ and
$y'=y_h(ax,a\sigma)$. Write $2^hx=y+\varepsilon\theta$ and
$2^hax=y'+\varepsilon\theta'$ with $0\le\theta,\theta'<q$. Then
$y'-ay=\varepsilon(a\theta-\theta')$ is a multiple of $q$, and
$a\theta-\theta'$ lies strictly between $-q$ and $aq$. So

$$
y'=ay+\varepsilon qk,\qquad 0\le k\le a-1. \tag{7}
$$

Put $s=qs'$, and let $y^-=2y$ if $\varepsilon=1$ and $y^-=2y-q$ if
$\varepsilon=-1$. For large $h$ all arguments below are positive and
(A2) holds at $y$, by (3). By (A1) and (A2),

$$
f(y)=f(2y),\qquad |f(2y)-f(2y+\varepsilon q)|=\Delta(y^-),\qquad
f(2y+\varepsilon q)=f(ay+qs').
$$

From $ay+qs'$ to $y'=ay+\varepsilon qk$ one passes by steps of length
$q$ through integers $ay+qj$ with $|j|\le a+|s'|$. Therefore

$$
|F_h(ax,a\sigma)-F_h(x,\sigma)|\le
\Delta(y^-)+\sum_{|j|\le a+|s'|}\Delta(ay+qj). \tag{8}
$$

Integrate (8) over $[\alpha,\beta]$. The right side depends only on
$y$, whose cell has length $q2^{-h}$. As $y$ runs through distinct
integers, so does $y^-$, and so does $ay+qj$ for each fixed $j$. By
(3) all of these integers are at most $C2^h$, with $C$ independent of
$h$ and $\sigma$. So

$$
\int_\alpha^\beta|F_h(ax,a\sigma)-F_h(x,\sigma)|\,dx\le
q2^{-h}\,\bigl(2a+2|s'|+2\bigr)\,\#\{m\le C2^h:\Delta(m)=1\},
$$

which tends to 0 by (e), uniformly in $\sigma$. Take
$\sigma=2^h\rho$. By (4) for the residue $\rho$ on $[\alpha,\beta]$ and
for the residue $a\rho$ on $[a\alpha,a\beta]$,

$$
F(ax,a\rho)=F(x,\rho)\quad\text{for almost every }x>0. \tag{9}
$$

## 7. Clause (a): the limit is constant

Since 2 and $a$ are units modulo $q$, there is $\omega\ge1$ with
$2^\omega\equiv a^\omega\equiv1\pmod q$. Apply (5) and (9) $\omega$
times each:

$$
F(2^\omega x,\rho)=F(x,\rho)=F(a^\omega x,\rho)
\quad\text{for almost every }x>0.
$$

Put $\phi(u)=F(2^{\omega u},\rho)$ for real $u$. Then
$\phi(u+1)=\phi(u)$ and $\phi(u+\log_2a)=\phi(u)$ for almost every
$u$. The second identity gives for the Fourier coefficients of $\phi$
on $\mathbb R/\mathbb Z$

$$
\hat\phi(k)=e^{2\pi ik\log_2a}\,\hat\phi(k)\qquad(k\in\mathbb Z).
$$

Since $a$ is not a power of 2, $\log_2a$ is irrational: from
$a^v=2^u$ with integers $u,v\ge1$ it follows that $a$ has no odd
prime factor. So $\hat\phi(k)=0$ for $k\ne0$, and $\phi$ is constant
almost everywhere. Hence there is $\delta_\rho\in\{0,1\}$ with
$F(x,\rho)=\delta_\rho$ for almost every $x>0$. By (5) and (9),
$\delta_{2\rho}=\delta_\rho=\delta_{a\rho}$. Put
$R=\{\rho:\delta_\rho=1\}$. Then $\rho\in R\iff2\rho\in R\iff
a\rho\in R$, which is $2R=R=aR$ because 2 and $a$ are units.

## 8. Clause (a): the density

By (4) with $[\alpha,\beta]=[1,2]$, and since there are finitely many
residues,

$$
\eta_h=\max_{\rho}\int_1^2|F_h(x,2^h\rho)-\delta_\rho|\,dx\to0.
$$

Let $\sigma\in\mathbb Z/q$ and $\rho=2^{-h}\sigma$. Then
$\delta_\rho=\delta_\sigma$. The cells at level $h$ of the
$y\equiv\sigma$ with $2^h+q\le y\le2^{h+1}-q$ are disjoint, lie in
$[1,2]$ and have length $q2^{-h}$. So

$$
\#\{2^h\le y<2^{h+1}:\ y\equiv\sigma\ (\mathrm{mod}\ q),\
f(y)\ne\delta_\sigma\}\le\frac{2^h}q\,\eta_h+2 .
$$

Here at most two integers $y\equiv\sigma$ of the block are left out,
one in $[2^h,2^h+q)$ and one in $(2^{h+1}-q,2^{h+1})$. Summing over
$\sigma$, the number of $n\in[2^h,2^{h+1})$ with
$f(n)\ne1_R(n\bmod q)$ is at most $2^h\eta_h+2q=o(2^h)$. For
$2^H\le X<2^{H+1}$ the number of such $n\le X$ is at most
$\sum_{h\le H}o(2^h)=o(2^H)=o(X)$. This proves (a). For $q=1$ the set
$R$ is empty or everything, and $f$ has density 0 or 1. $\square$

## 9. Clause (c)

Assume (A1) only. Put $S(Y)=\sum_{1\le k\le Y}f(k)/k$. Let $X\ge1$ be
an integer and let $N$ be the set of $1\le n\le X$ with
$2n+\varepsilon q\ge1$. First,

$$
\sum_{n\in N}\frac{f(n)}n=S(X)-e_1,\qquad
0\le e_1\le\sum_{n\le q/2}\frac1n .
$$

Next, $\frac1n-\frac2{2n+\varepsilon q}
=\frac{\varepsilon q}{n(2n+\varepsilon q)}$, so

$$
\sum_{n\in N}\frac{f(2n+\varepsilon q)}n
=\sum_{n\in N}\frac{2f(2n+\varepsilon q)}{2n+\varepsilon q}+e_2,
\qquad |e_2|\le\sum_{n:\,2n+\varepsilon q\ge1}\frac q{n(2n+\varepsilon q)},
$$

and the last series converges and depends only on $q$ and
$\varepsilon$. The numbers $2n+\varepsilon q$, $n\in N$, are odd. They
are all odd numbers from 1 to $2X$, except that odd numbers $k\le q$
may be missing and that the set may differ at odd $k$ between $2X$ and
$2X+\varepsilon q$. There are at most $(q+1)/2$ odd numbers of each of
these two kinds, and each has $2/k\le2$. So

$$
\sum_{n\in N}\frac{2f(2n+\varepsilon q)}{2n+\varepsilon q}
=\sum_{\substack{k\le2X\\k\text{ odd}}}\frac{2f(k)}k+e_3,
\qquad|e_3|\le2(q+1).
$$

By (A1) the even $k\le2X$ contribute
$\sum_{j\le X}f(2j)/(2j)=\frac12S(X)$ to $S(2X)$. So the sum over odd
$k$ is $2S(2X)-S(X)$. Together,

$$
\sum_{n\in N}\frac{f(n)-f(2n+\varepsilon q)}n
=-2\bigl(S(2X)-S(X)\bigr)-e_1-e_2-e_3 ,
$$

and $0\le S(2X)-S(X)\le\sum_{X<k\le2X}1/k\le1$. The right side is
bounded by a constant that depends only on $q$, the larger of the two
for $\varepsilon=\pm1$.

Since $f(n)-f(m)=f(n)(1-f(m))-(1-f(n))f(m)$ for values 0 and 1, the
partial sums of the loss sum and of
$\sum(1-f(n))f(2n+\varepsilon q)/n$ differ by a bounded amount. Both
have nonnegative terms, so they are finite together. $\square$

## 10. Clause (d)

**A power of 2 as multiplier.** Let $a=2^i$ with $i\ge1$ and
$s=(a/2)\varepsilon q$, with $q$ odd. For $2^h\le n<2^{h+1}$ let
$f(n)=1$ if $n<\sqrt2\cdot2^h$ and $f(n)=0$ otherwise.

- (A1) holds, since $2n$ lies in the same place of the next block.
- (A2) holds, since $an+s=2^{i-1}(2n+\varepsilon q)$ and (A1) applies
  $i-1$ times.
- (H) holds. Let $2^h>q$ and let $n\in[2^h,2^{h+1})$ be a loss. Then
  $n<\sqrt2\cdot2^h$ and $m=2n+\varepsilon q$ has $f(m)=0$. If
  $\varepsilon=1$, then $2^{h+1}\le m<2^{h+2}$, so
  $m\ge\sqrt2\cdot2^{h+1}$ and $n\ge\sqrt2\cdot2^h-q/2$. If
  $\varepsilon=-1$, then $m<2n<\sqrt2\cdot2^{h+1}$, so
  $f(m)=0$ forces $m<2^{h+1}$ and $n<2^h+q/2$. In both cases at most
  $q$ integers $n$ of the block are losses, and they add at most
  $q2^{-h}$ to the sum.
- $f$ has no natural density. The integers $n<2^h$ with $f(n)=1$
  number $\sum_{j<h}((\sqrt2-1)2^j+O(1))=(\sqrt2-1)2^h+O(h)$, a share
  that tends to $\sqrt2-1$. All integers of $[2^h,\sqrt2\cdot2^h)$
  have $f(n)=1$, so below $\sqrt2\cdot2^h$ the share tends to
  $2(\sqrt2-1)/\sqrt2=2-\sqrt2$.

A function that agrees with some $1_R(n\bmod q)$ off a set of density
zero has a natural density. So (a) fails for this $f$.

**The powers of 2.** Let $a=3$, $q=\varepsilon=1$, $s=0$ and let $f$ be
the indicator of $\{2^k:k\ge0\}$. (A1) is clear. For $n\ge1$ neither
$2n+1$ nor $3n$ is a power of 2, so $f(2n+1)=0=f(3n)$, which is (A2).
Every power of 2 is a loss, so the sum in (H) is
$\sum_{k\ge0}2^{-k}=2$. Since the powers of 2 have density zero, (a)
holds with $R=\emptyset$ and not with $R=\mathbb Z/1$. The exceptional
set is infinite.

This $f$ is the indicator of an invariant set of the map $g$ with
$g(x)=x/2$ for even $x$ and $g(x)=(3x-3)/2$ for odd $x$: here
$g(2n)=n$ and $g(2n+1)=3n$ for $n\ge1$, and $g(1)=0$ imposes no
condition, so the two relations just checked are exactly the
invariance of the set of powers of 2. $\square$
