---
name: theory/models_computation/L14643_polynomial_ceiling_for_near_returns/_proof
desc: |
  Before chi(m) the coefficient exceeds 1, so the orbit stays above m. The
  product identity for x then puts k ln 2 - a ln 3 below a/(3m), and
  L13505 (b) bounds m.
tags: []
sources: []
created: 2026-12-24T10:01:13Z
updated: 2026-12-24T10:01:13Z
---

# theory/models_computation/L14643_polynomial_ceiling_for_near_returns/_proof

***

For [[theory/models_computation/L14643_polynomial_ceiling_for_near_returns/_index|L14643]]
the proof uses the product identity that
[[theory/spine_potential/L13350_distinct_prefix_carry_bound/_index|L13350]]
states, which section 1 derives again, and the lower bound of
[[theory/g0_cycles/L13505_cycle_spread_five_halves/_index|L13505 (b)]].
The [exact checks](evidence/main.py) test the steps of section 2.

## 1. The product identity

Let $x_j=T^j(m)$ and let $a_N$ count the odd $x_j$ with $0\le j<N$. For
odd $x$, $T(x)=(3x/2)(1+1/(3x))$, and for even $x$, $T(x)=x/2$.
Multiplying over $j=0,\dots,N-1$ gives
$$
 \frac{x_N}{m}=\frac{3^{a_N}}{2^N}\prod_{j<N,\ x_j\ \mathrm{odd}}\Bigl(1+\frac1{3x_j}\Bigr). \tag{1}
$$

## 2. The ceiling

Let $k=\chi(m)$ and $a=a_k$, and suppose $x_k\ge m$.

*Step 1: the orbit stays above $m$ before $k$.* For $1\le j<k$, the
minimality of $k$ gives $3^{a_j}\ge2^j$, and equality is impossible
since $j\ge1$; so $3^{a_j}/2^j>1$. Identity (1) with $N=j$ gives
$x_j\ge(3^{a_j}/2^j)m>m$, since every factor of the product is at
least 1. Hence $x_j\ge m$ for $0\le j<k$.

*Step 2: a small linear form.* Identity (1) with $N=k$ and
$x_k\ge m$ gives
$$
 1\le\frac{x_k}{m}=\frac{3^a}{2^k}\prod_{j<k,\ x_j\ \mathrm{odd}}\Bigl(1+\frac1{3x_j}\Bigr)
 \le\frac{3^a}{2^k}\Bigl(1+\frac1{3m}\Bigr)^a,
$$
by Step 1. If $a=0$ the right side is $2^{-k}<1$, a contradiction, so
$a\ge1$. Put $\Lambda=k\ln2-a\ln3$. Then $\Lambda>0$ by the definition
of $\chi$, and taking logarithms,
$$
 \Lambda\le a\ln\Bigl(1+\frac1{3m}\Bigr)<\frac a{3m}.
$$

*Step 3: the bound.* L13505 (b) applies to the positive integers $k$
and $a$ with $k\ln2>a\ln3$ and gives $\Lambda>2^{-53}a^{-25/6}$. So
$a/(3m)>2^{-53}a^{-25/6}$, that is $m<(2^{53}/3)a^{31/6}$. This is
clause (a).

## 3. The consequences

Suppose $\chi(m)=k$ is finite and $m\ge(2^{53}/3)a_k^{31/6}$. By
section 2, $x_k\ge m$ is impossible, so $T^k(m)<m$ and
$\sigma(m)\le k$. Conversely, for $1\le j<k$ section 2, Step 1 gives
$T^j(m)>m$, so $\sigma(m)\ge k$; Step 1 does not use $x_k\ge m$.
Hence $\sigma(m)=\chi(m)$, which is clause (b). Here $m>1$, so
$\sigma(m)$ is defined: if $a_k\ge1$ then $m\ge2^{53}/3$, and if
$a_k=0$ then $k=1$ and $m$ is even.

If $m$ is the least element of its forward orbit, then $x_k\ge m$
holds, so $m<(2^{53}/3)a_k^{31/6}$, which rearranges to
$a_k>(3m/2^{53})^{6/31}$. This is clause (c). $\square$
