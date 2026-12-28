---
name: theory/g0_cycles/L14702_three_x_minus_one_cycle_floor/_proof
desc: |
  Negation carries 3x - 1 to the shortcut map on negative
  integers, so L14701 gives the ceiling. A scan of the odd starts
  below 2^30 gives the floor, and Legendre's criterion with the
  convergents below 33413 turns it into a bound on K.
tags: []
sources: []
created: 2026-12-24T10:50:53Z
updated: 2026-12-24T10:50:53Z
---

# theory/g0_cycles/L14702_three_x_minus_one_cycle_floor/_proof

***

Use the notation of
[[theory/g0_cycles/L14702_three_x_minus_one_cycle_floor/_index|L14702]].
Put $N=2^{30}$ and $\varepsilon=1/(\ln2\,(3N-1))$.

## 1. Clause (a)

For a positive integer $x$, $-U(x)=-x/2$ when $x$ is even and
$-U(x)=(3(-x)+1)/2$ when $x$ is odd. So $x\mapsto-x$ carries the
cycles of $U$ to the cycles of the shortcut map $T$ on the negative
integers, which are cycles of
[[theory/g0_cycles/L14701_rational_cycles_of_either_sign/_index|L14701]]
with $s=1$ and $\mu=z$; equivalently, they are the cycles of
L14701 (d) with $c=-1$. By L14701 (a) the least element is attained
at an odd element, so $z$ is odd. By L14701 (b),
$0<K\ln3-n\ln2<K/(3z-1)$. By L14701 (c),
$3z-1<2^{53}K^{31/6}$, and the two quadratic forms hold in their
ranges.

## 2. Clause (b)

For odd $x$ let $V(x)=(3x-1)/2^{v}$ with $2^v$ the largest power of
two dividing $3x-1$. Along an orbit of $U$, the odd elements after
an odd $x$ are $V(x)$, $V(V(x))$, and so on.

**Certificate.** For every odd $x$ with $3\le x<N$ other than $5$
and $17$, some iterate $V^j(x)$ with $j\ge1$ is below $x$. For
$x=5$ and $x=17$ the iterates return to $x$ before going below it.
The evidence checks this for all odd starts below $N$.

Let a cycle have $z<N$; since $N$ is even, $z\ne N$. If $z=1$, the
cycle is $\{1\}$, since $U(1)=1$. Otherwise $3\le z<N$, and every
odd iterate $V^j(z)$ is an element of the cycle, so none is below
$z$. By the certificate $z$ is $5$ or $17$. So every other cycle has
$z>N$.

## 3. Clause (c)

Let a cycle other than the three have $K$ odd elements. By (b), $z$
is odd and above $N$, so $3z-1>3N-1$.

**Certificate.** $2\cdot33412^2\le\ln2\,(3N-1)<2\cdot33413^2$, and
among the convergents $p/q$ of $\alpha$ with $q<33413$ exactly one
lies below $\alpha$ with $\alpha-p/q<\varepsilon$, namely
$50508/31867$.

Suppose $K\le33412$. Then
$2K^2\le\ln2\,(3N-1)<(3z-1)\ln2$, so by L14701 (e), $n/K=p/q$ in
lowest terms is a convergent of $\alpha$ below $\alpha$. Also
$q\le K\le33412$, and by L14701 (b)
$$
 \alpha-\frac nK=\frac{K\ln3-n\ln2}{K\ln2}<\frac1{(3z-1)\ln2}<\varepsilon .
$$
By the certificate $p/q=50508/31867$. Then $K$ is a multiple of
$31867$ below $2\cdot31867$, so $K=31867$ and $n=50508$. Otherwise
$K\ge33413$. ∎

## 4. Remarks

The odd starts $x\equiv3\pmod4$ drop at once, since then
$4\mid3x-1$ and $V(x)\le(3x-1)/4<x$. The window of L14701 (e) uses
Legendre's criterion, so only convergents need to be searched; a
fraction $n/K$ that is not in lowest terms reduces to one with a
smaller denominator, which the same search covers.
