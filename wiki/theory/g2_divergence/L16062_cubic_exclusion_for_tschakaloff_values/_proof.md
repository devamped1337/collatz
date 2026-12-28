---
name: theory/g2_divergence/L16062_cubic_exclusion_for_tschakaloff_values/_proof
desc: |
  Center a Hankel determinant at a negative index. Estimate its
  first nonzero term at the chosen place and remove its forced
  polynomial factors before taking a number field norm.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g2_divergence/L16062_cubic_exclusion_for_tschakaloff_values/_proof

***

Use the notation of [the statement](_index.md). Set $\xi=T_q(z)$.
The quadratic decay gives convergence at $v$. Assume $|z|\ne1$
in ordinary absolute value, since $|q|\ne1$ and
$T_q(qz)=1+zT_q(z)$ preserves algebraicity and degree.

## 1. The shifted polynomial

Put $p_s=s(s+1)/2$ for all integers $s$ and take
$$
 w_{-1}=X,\qquad w_s=U^s w_{s-1}-z^s .
$$
For negative $s$, use $w_{s-1}=U^{-s}(w_s+z^s)$.
Each entry is a polynomial of $U$-degree at most $p_s$ with
coefficient $U^{p_s}$ on $X$. For $|s|=O(n)$ the coefficients
have common denominator dividing $D^{O(n)}$ for fixed $D$,
since only powers of $z$ with exponents $O(n)$ occur.
Their absolute sum is $\exp(O(n))$.

For $n$ a positive multiple of three, $A=-n/3$, put
$$
 F_n(U,X)=\det(w_{A+i+j})_{0\le i,j<n}.
$$
Pairing in increasing order maximizes the cross terms $ij$,
so
$$
 \deg_U F_n\le\sum_{i<n}p_{A+2i}=\frac7{18}n^3+O(n^2).
                                                               \tag{1}
$$

## 2. Nonvanishing at the chosen place

The recurrence gives for every integer $s$
$$
 w_s(q,\xi)=\sum_{r\ge1}z^{s+r} q^{-p_r-sr}.
$$
This holds at $s=-1$ by reindexing and then in both directions.
Factor out the powers of $z$ depending only on the row or
column. Applying Cauchy–Binet to the remaining moments at
$q^{-r}$ and using the Vandermonde formula twice gives
$$
\begin{aligned}
 F_n(q,\xi)&=z^{nA+n(n-1)}
 \sum_{1\le r_1<\cdots<r_n}
 \left(\prod_{j=1}^n z^{r_j}q^{-p_{r_j}-Ar_j}\right)
 \prod_{j<k}(q^{-r_k}-q^{-r_j})^2.                           \tag{2}
\end{aligned}
$$
Apply the finite identity first. The quadratic in each $r_j$
gives convergence, absolute at the real place, for fixed $n$.

Set $r_j=j+e_j$. After removing the $z$ factors and
$(1-q^{-(r_k-r_j)})^2$, the magnitude of a summand is $Q^{-S}$
with
$$
 S=\sum_{j=1}^n\big(p_{r_j}+(A+2(n-j))r_j\big).
$$
Relative to $r_j=j$, this cost increases by at least
$\sum_j(j+A+2(n-j))e_j\ge(2n/3)\sum_j e_j$.
At a finite place all removed difference factors have magnitude one.
At the real place put
$$
 B=\sum_{d\ge1}\left|\log |1-q^{-d}|\right|<\infty .
$$
Indeed the tail is bounded by a constant times a geometric
series. In a ratio to the first term, pairs of unchanged indices
cancel. For each changed index, every positive distance occurs
at most twice among its incident pairs in each list. The total
absolute log correction is thus at most $8B$ per changed index,
counting even pairs with two changed indices. Including
$|z|_v^{\sum e_j}$, the sum of all other absolute ratios is
bounded by
$$
       (1-KQ^{-2n/3})^{-n}-1=o(1)
$$
for a fixed $K$ and large $n$, by summing over unrestricted
nonnegative $e_j$ after the bound. The first term dominates
with either sign of $q$ or $z$. Its cost is
$\sum_{j=1}^n(p_j+(A+2(n-j))j)=n^2(n+1)/3$. The other
factors have log magnitude $O(n^2)$ there. Therefore
$$
          0<|F_n(q,\xi)|_v=Q^{-n^3/3+O(n^2)} .                \tag{3}
$$

## 3. Removing a power of the variable

Write $S$ now for the shift in $s$ by $-1$ and
$W_{l,s}=\big(\prod_{r=0}^{l-1}(1-zU^r S)w\big)_s$.
The factor $1-zS$ kills the forcing sequence $z^s$.
Commuting the operators past $U^s$ gives for $l\ge1$
$$
 W_{l,s}=U^s(W_{l-1,s-1}-zU^{-1}W_{l-1,s-2}).
$$
Hence $\operatorname{ord}_U W_{l,s}\ge ls-l^2$ by induction
from polynomial entries. The smaller lower bound comes from
$s-1+(l-1)(s-2)-(l-1)^2=ls-l^2$.

In descending order of $j$, replace column $j$ by these entries
with $l_j=\min(j,n/3)$. Each operation adds a combination of
earlier columns. As $l_j$ is nondecreasing, reverse pairing
minimizes the total lower bound, proving divisibility by $U^{b_n}$
for
$$
 b_n=\sum_{j<n}l_j(A+n-1-l_j)
    =\frac{h(h-1)(8h-1)}3=\frac8{81}n^3+O(n^2),\qquad h=n/3.  \tag{4}
$$

## 4. Cyclotomic order

Let $\omega$ be a primitive $m$-th root of unity. Substitute
$U=\omega\exp(t)$ over $\mathbb Q(\omega,X)$ in formal series.
There is a particular solution
$$
                 w_s^*=z^s\sum_{l\ge0} t^l P_l(s)
$$
where $P_l$ is polynomial of degree at most $l$ on each class
modulo $m$. After dividing the recurrence by $z^s$, the
operator at order zero is $g_s\mapsto g_s-\omega^s g_{s-1}/z$.
It preserves the finite-dimensional space of such sequences
at any degree. Its kernel is zero, since translation by $m$
in a kernel sequence multiplies by a constant of modulus
$|z|^{-m}\ne1$, impossible on a nonzero polynomial class.
Thus the operator is invertible. At order $l$, the terms
already known have degree at most $l$ on each class, since
a factor of order $r$ from $\exp(st)$ costs $r$ degrees.
This proves existence inductively. The remainder is
$w_s-w_s^*=H(t,X)U^{p_s}$ for a single scalar series, by
the recurrence.

Expand the determinant by complementary minors from these two
parts. A homogeneous minor of size $h$ has order at least
$\sum_{j=0}^{h-1}\lfloor j/m\rfloor$. Indeed
$p_{A+i+j}=p_{A+i}+p_j+(A+i)j$. After removing scalar, row,
and column factors, the entries are $\omega^{ij}\exp(tij)$.
At each order $r$, splitting by $j\bmod m$ gives at most
$m$ rank-one terms. A nonzero minor needs $h$ distinct terms.

For a particular minor of size $d$, remove the powers of $z$.
On each pair of residue classes modulo $m$ the coefficient at
order $l$ is a polynomial of total degree at most $l$ in $i,j$.
Expand it in row and column patterns $i^a$ and $j^b$, each
restricted to a single class. The coefficient connecting
the two patterns has order at least $a+b$. Cauchy–Binet
on both sides requires $d$ distinct row patterns and $d$
distinct column patterns. There are $m$ of each per degree,
giving order at least $2\sum_{j=0}^{d-1}\lfloor j/m\rfloor$.
All these expansions work modulo each power of $t$.

For $h+d=n$, the combined lower bound is at least the sum of
the cheapest $n$ terms among $m$ copies each of $0,1,2,\ldots$
and $0,2,4,\ldots$. There are $m(k+\lceil k/2\rceil)$ terms
below $k$. By summing the counts at or above each $k\ge1$,
the order is at least
$$
 a_m=\sum_{k\ge1}\big(n-m(k+\lceil k/2\rceil)\big)_+ ,
 \qquad x_+=\max(0,x).
$$
Since $t$ is a local parameter and all primitive roots give
this order, $G_n(U)=\prod_{m\ge1}\Phi_m(U)^{a_m}$ divides
$F_n$ in $\mathbb Q[U,X]$.

To sum its degree let $Z=\sum_{j\ge1}j^{-2}$. Summing
$\varphi(m)=\sum_{r\mid m}\mu(r)m/r$ gives
$$
 \sum_{m\le x}\varphi(m)=x^2/(2Z)+O(x\log(2x))\quad(x\ge1).
$$
Indeed $\sum_r\mu(r)/r^2=1/Z$ by multiplying the absolutely
convergent series and summing over divisors. Truncating at $x$
costs $O(1/x)$ in that sum. Thus for fixed $b\ge1$, integration
gives
$$
 \sum_{m\ge1}\varphi(m)(n-bm)_+=\frac{n^3}{6Z b^2}+o(n^3).
$$
The bound $\varphi(m)\le m$ gives $O(n^3/b^2)$ uniformly.
Summing over $b=k+\lceil k/2\rceil=2,3,5,6,\ldots$ therefore
gives $\deg G_n=Cn^3+o(n^3)$. The multiples of three supply
$1/54$.

## 5. Height and norm

Divide to get the polynomial
$$
 J_n(U,X)=\frac{F_n(U,X)}{U^{b_n}G_n(U)},\quad
 D_n=\deg_U J_n\le(7/18-8/81-C)n^3+o(n^3).
$$
It has $X$-degree at most $n$. The common coefficient denominator
is $\exp(O(n^2))$ by the entry estimates and monic division.
Before division the coefficient absolute sum is $\exp(O(n^2+n\log n))$.
After removing the monomial, expand $1/G_n$ at zero through
degree $O(n^3)$. There are $O(n^2\log n)$ cyclotomic factors
with multiplicity since $a_m\le n^2/m$ and $m\le n$ on their
support. By Möbius inversion each gives at most $2\sqrt n$
binomials $1-U^j$ or their reciprocals, up to sign, with
truncated absolute sum $O(n^3+1)$. Thus the additional logarithmic
cost is $O(n^{5/2}\log^2 n)$ and the final absolute sum is
$\exp(o(n^3))$.

Also $|G_n(q)|_v=Q^{Cn^3+o(n^3)}$. At a finite place monicity
and integrality give this with the exact degree. At the real
place each binomial contributes a bounded log correction to
$j\log Q$ and the total number of binomials is $o(n^3)$.
Consequently (3) gives
$$
            0<|J_n(q,\xi)|_v=Q^{-(1/3+8/81+C)n^3+o(n^3)}.     \tag{5}
$$

Suppose $\xi$ has degree $d$. Write $q=a/b$ in lowest terms
with $b>0$. Take a fixed positive integer $D$ making $D\xi$
integral over $\mathbb Z$, and a common positive coefficient
denominator $D'_n$ as above. Then
$$
             Y_n=D'_n D^n b^{D_n}J_n(q,\xi)
$$
is a nonzero algebraic integer. Every conjugate has ordinary
magnitude at most $H(q)^{D_n}\exp(o(n^3))$, since the conjugates
of $\xi$ are fixed. At a finite designated place, $|b|_v=1/Q$.
All other conjugates are integral there, so the integer norm
has $p$-adic magnitude bounded above by the magnitude in the
designated embedding. The ordinary magnitude of a nonzero
integer is at least the reciprocal of its $p$-adic magnitude.
Combining with (5) yields
$$
       (1/3+8/81+C)n^3+D_n\le d\lambda D_n+o(n^3).             \tag{6}
$$
At the real place $\log_Q b=\lambda-1$. Use (5) for the
designated conjugate and the ordinary bound for the other
$d-1$ conjugates. The norm has magnitude at least one,
giving (6) again. Since $d\lambda\ge1$, using the upper
bound on $D_n$ after subtracting it from both sides gives
$$
                13/18\le d\lambda(7/18-8/81-C).
$$
The last factor is positive since $C\le1/6$. For the strict
comparison, $Z\le\sum_{j=1}^6 j^{-2}+1/6<5/3$ and the
tail of $\sum_{j\ge0}(3j+2)^{-2}$ starting at $2$ exceeds its
integral $1/24$. Thus
$$
 C>\frac1{54}+\frac{1/4+1/25+1/24}{10}=\frac{2791}{54000},
 \qquad
 \Lambda>\frac{117000}{38627}>\frac{21\cdot4701}{11\cdot2966}>3.
$$

## 6. Parity application

The inverse branches $2x$ and $(2x-c)/3$ map $\mathbb Z_2$
onto the prescribed parity classes and halve distances.
Thus every infinite word specifies a unique start. Applying
the branches of $U$ in order gives an affine map of multiplier
$A=3^{o(U)}/2^{|U|}$ with rational fixed point $y$ of odd
denominator. Let the map for $V$ have multiplier $B$ and
carry $y$ to $y+\gamma$. We have $\gamma\ne0$, since a common
fixed point would have both infinite repetitions as its word.

The deviation from $y$ at stage $j$ obeys
$y_{j+1}=BA^{a+kj}y_j+\gamma$. Iterating backwards and using
contraction gives
$$
 y_0=-\gamma B^{-1}A^{-a}
       \sum_{j\ge0}(B^{-1}A^{-a})^j(A^k)^{-j(j+1)/2}.
$$
The terminal contribution vanishes because its coefficient
has order at two equal to the total length read. Thus the
start, even after inverting a finite prefix, is an invertible
rational affine image of $T_{A^k}(B^{-1}A^{-a})$.
At two, $\lambda=\max(1,o(U)\log_2(3)/|U|)$, giving the
conclusion. For $(110)^3 10$ there are seven ones in eleven
letters, and $3^{2966}<2^{4701}$ gives $3\lambda<\Lambda$.
The word $101$ already differs at the second bit.
