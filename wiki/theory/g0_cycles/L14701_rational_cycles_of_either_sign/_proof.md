---
name: theory/g0_cycles/L14701_rational_cycles_of_either_sign/_proof
desc: |
  The map cannot cross zero inside a cycle. The product of the
  odd steps gives the identity, and the logarithm is bounded
  above at each sign. The lower bounds of L14700 and of
  Corollary 6.2 of L13505 then give the ceilings.
tags: []
sources: []
created: 2026-12-24T10:50:53Z
updated: 2026-12-26T04:14:58Z
---

# theory/g0_cycles/L14701_rational_cycles_of_either_sign/_proof

***

Use the notation of
[[theory/g0_cycles/L14701_rational_cycles_of_either_sign/_index|L14701]].
Every rational of odd denominator is written $x=p/q$ in lowest terms
with $q$ odd and positive; $x$ is odd when $p$ is odd. Then $T(x)$
has odd denominator again: $x/2=(p/2)/q$ for even $p$, and
$(3x+1)/2=((3p+q)/2)/q$ for odd $p$.

## 1. Clause (a)

**One sign.** $x/2$ has the sign of $x$, and so does $(3x+1)/2$ for
$x>0$. Let $x<0$ be odd. If $x<-1/3$ then $(3x+1)/2<0$. If
$-1/3\le x<0$ then $(3x+1)/2\ge0$; it is $0$ at $x=-1/3$, and $0$ is
fixed, so the orbit never returns to $x$; and if $(3x+1)/2>0$ the
orbit stays positive and never returns to $x$. So a cycle that
contains a negative point has only negative points, and its odd
points are below $-1/3$. A cycle that contains $0$ is $\{0\}$, so the
other cycles have one sign.

**Odd points.** If $K=0$ every step halves $|x|$, and the orbit
cannot return unless $x=0$. So $K\ge1$. If an even point had the
least absolute value, its image $x/2$ would be smaller; so $\mu$ is
attained at an odd point.

**The product.** Let $x_0,\dots,x_{K-1}$ be the odd points in the
order of the cycle, $x_K=x_0$, and $e_i$ the number of steps from
$x_i$ to $x_{i+1}$. Then $2^{e_i}x_{i+1}=3x_i+1$ and
$e_0+\dots+e_{K-1}=n$. Every odd point is nonzero, so the product
of these equations gives $2^n\prod x_i=\prod(3x_i+1)$, that is
$2^n=\prod(3+1/x_i)$.

## 2. Clause (b)

Taking logarithms in (a), with all factors positive,
$$
 \Lambda=\sum_{i<K}\ln\Bigl(1+\frac1{3x_i}\Bigr).
$$

*Positive cycles.* Each term lies in $(0,1/(3x_i))$, and
$x_i\ge\mu$. So $0<\Lambda<K/(3\mu)$.

*Negative cycles.* Put $u_i=1/(3|x_i|)$. Since $x_i<-1/3$,
$0<u_i<1$ and the term is $\ln(1-u_i)<0$. For $0<u<1$,
$$
 -\ln(1-u)=\sum_{j\ge1}\frac{u^j}j<\sum_{j\ge1}u^j=\frac u{1-u}.
$$
So $0<-\Lambda<\sum_iu_i/(1-u_i)=\sum_i1/(3|x_i|-1)\le K/(3\mu-1)$;
here $3\mu-1>0$ because the least point is odd and below $-1/3$.

In both cases $\Lambda$ has the sign of the points and
$(3\mu-s)|\Lambda|<K$.

## 3. Clause (c)

By [[theory/g0_cycles/L14700_two_sided_log_bound/_index|L14700]] (b),
$|\Lambda|>2^{-53}K^{-25/6}$, so
$3\mu-s<K/|\Lambda|<2^{53}K^{31/6}$. For $K\le2^{8192}$, Corollary
6.2 of the
[[theory/g0_cycles/L13505_cycle_spread_five_halves/_proof|proof of L13505]]
gives $|\alpha-n/K|>1/(8230K^2)$ for every integer $n$, so
$|\Lambda|=K\ln2\,|n/K-\alpha|>\ln2/(8230K)$ and
$3\mu-s<8230K^2/\ln2$. The same corollary with $57$ in place of
$8230$ holds for $K\le2^{48}$.

## 4. Clause (d)

Let $U(y)=y/2$ for even $y$ and $(3y+c)/2$ for odd $y$, and put
$x=y/c$. Write $g=\gcd(y,c)$, which is odd. In lowest terms $x$ has
numerator $\pm y/g$, of the parity of $y$, and an odd denominator
dividing $|c|$. So $T(x)=x/2=U(y)/c$ for even $y$ and
$T(x)=(3y/c+1)/2=U(y)/c$ for odd $y$. A cycle of $U$ on the nonzero
integers is thus a cycle of $T$ other than $\{0\}$, with the same
number of odd points and $\mu=z/|c|$. Its points are positive when
$y$ and $c$ have the same sign, and negative otherwise. Clause (c)
gives $3z/|c|<2^{53}K^{31/6}$ in the first case and
$3z/|c|-1<2^{53}K^{31/6}$ in the second; multiply by $|c|$. The
quadratic forms follow in the same way.

## 5. Clause (e)

By (b), $|\alpha-n/K|=|\Lambda|/(K\ln2)<1/((3\mu-s)\ln2)$. If
$2K^2\le(3\mu-s)\ln2$ this is at most $1/(2K^2)$. Write $n/K=p/q$ in
lowest terms. Then $q\le K$ and $|\alpha-p/q|<1/(2q^2)$, so by
Khinchin's Theorem 19 (Legendre's criterion), $p/q$ is a convergent
of $\alpha$. By (b), $n/K<\alpha$ on a negative cycle and
$n/K>\alpha$ on a positive one. ∎

## 6. Remarks

For $|c|>1$ in (d), $y/c$ need not be an integer.
On positive cycles the bound $(3\mu)\Lambda<K$
is that of L3 (ii) and of Lemma 2.1 (iii) of the proof of L13505.
The unit lost on negative cycles, $3\mu-1$ in place of $3\mu$, is
needed: on the cycle $\{-1\}$, $3\mu-1=2$ and $|\Lambda|=\ln(3/2)$,
while $3\mu|\Lambda|=3\ln(3/2)>K=1$.
