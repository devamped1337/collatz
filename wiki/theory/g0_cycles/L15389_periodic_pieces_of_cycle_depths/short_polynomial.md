---
name: theory/g0_cycles/L15389_periodic_pieces_of_cycle_depths/short_polynomial
desc: |
  A short polynomial can impose a separate equation at each
  row crossing a cut. A binomial at a nearby phase rules out
  an exact zero by bounding the reduced denominator from above.
tags: []
sources: []
created: 2026-12-27T09:20:15Z
updated: 2026-12-27T09:20:15Z
---

# theory/g0_cycles/L15389_periodic_pieces_of_cycle_depths/short_polynomial

***

We prove part (d) of
[[theory/g0_cycles/L15389_periodic_pieces_of_cycle_depths/_index|L15389]].
Use the notation of the
[[theory/g0_cycles/L15389_periodic_pieces_of_cycle_depths/_proof|main proof]],
including the normalized rows in Section 2. Fix $\beta,\eta>0$,
write $\alpha=\log 3$ with binary $\log$, and assume
$$
 R\le(\log p)^\beta,\qquad |s-\alpha|\le p^{-\eta}.
$$
All limits are uniform over laps, lifts and partitions
with these fixed parameters. In particular $g\le m\le R$,
$w\le R$ and $W\le R^2$
give $mWR=o(p)$. Thus (8) of the main proof gives
$$
 Y=\log Q\gg p/(mw).
 \tag{1}
$$
We use this lower bound to rule out an exact relation between
a few neighboring numerator values.

## 1. Equations at the cuts

Fix $0<\epsilon<1$ and put
$$
 T=\left\lfloor(1-\epsilon)p/m\right\rfloor,\qquad
 h=\lceil2w/\epsilon\rceil .
$$
For large $p$ we have $h<p'=p/g$. For each $0\le i<T$,
at most $m(h-1)$ phases $u\bmod p$ have a cut inside
$u-ia+[0,h-1]$, with integer points throughout. This includes
all mandatory cuts. By averaging, some $u$ has at most
$Tm(h-1)/p\le(1-\epsilon)h$ such rows. Fix this $u$.

We seek a nonzero integer polynomial
$G(z)=\sum_{j=0}^{h-1}b_jz^j$ such that
$$
 (G(E)B_i)(0)=0\qquad(0\le i<T),
$$
where $E$ shifts the column forward by one. For each $q\in D$
and each residue class modulo $q$, require the sum of the $b_j$
in that class to vanish. These $w$ equations handle all rows
lying in one piece. For each remaining row impose one equation
$$
 \sum_{j=0}^{h-1}b_jB(u-ia+j)=0.
$$
The factor $2^{-i\lambda}$ in $B_i$ does not affect vanishing.
Along this interval the floor in the exponent of $B$ takes at
most two consecutive values. Dividing the row by its smallest
entry gives integer coefficients at most $2^{H+1}$.

There are at most $w+(1-\epsilon)h\le(1-\epsilon/2)h$
equations. Put $U_0=h2^{H+1}$ and
$A=\lceil(2U_0)^{4/\epsilon}\rceil$. On trial vectors with
entries in $\{0,\ldots,A\}$ each equation has at most
$U_0 A+1\le2U_0 A$ possible values. Since
$$
 (2U_0 A)^{(1-\epsilon/2)h}
 \le A^{(1+\epsilon/4)(1-\epsilon/2)h}<A^h,
$$
two distinct vectors give identical values. Their difference
gives the required $G$ with
$$
 \log\|G\|_1=\log\sum_j|b_j|
 \le\log(h A)\ll_\epsilon R
$$
by $H+1\le R$.

## 2. A large numerator or an exact zero

The normalized row identity $V_{i+1}=3V_i+QB_i$ gives
$$
 (G(E)V_T)(0)=3^T(G(E)V_0)(0).
$$
Suppose $(G(E)V_0)(0)\ne0$. As in Section 3 of the main
proof its valuation is greater than $Ts-u/p'-1$, using
$h\le p'$ and the odd multiplier. Its absolute value is at
most $2^{H+1-u/p'}M\|G\|_1$. Since this value is dyadic,
$$
 \log M>Ts-H-2-\log\|G\|_1 .
$$
The estimate of Section 5 of the main proof gives
$\log M\le Y+O(R+\log(2p)+p^{13/80})$. Hence
$$
 Y\ge (1-\epsilon)sp/m-o(p/m).
 \tag{2}
$$
It remains to exclude an exact zero for all sufficiently
large $p$.

Suppose $(G(E)V_0)(0)=0$. By (1) we can assume $Q>1$.
Reduce dyadic rationals modulo $Q$, which is prime to six.
The two translations from Section 1 of the main proof give
$$
 V(z-a)\equiv3\cdot2^\lambda V(z),\qquad
 V(z+p)=2^{-g}V(z).
$$
Both multipliers are units. Choose integers $j,k_0$ with
$-ja+k_0p=1$. It follows that
$$
 V(z+1)\equiv tV(z),\qquad
 t=(3\cdot2^\lambda)^j2^{-gk_0}\pmod Q .
$$
Every $V(z)$ is a unit modulo $Q$ since each $X_i/Q$ is
reduced. Thus $t^{-a}=3\cdot2^\lambda$ and $t^p=2^{-g}$ modulo
$Q$. At the chosen phase $u$ our zero now gives
$$
 0=(G(E)V_0)(0)\equiv V(u)G(t)\pmod Q,
 \qquad G(t)\equiv0\pmod Q .
 \tag{3}
$$

## 3. A phase shift of intermediate size

Take $J=\lceil(R+\log(2p))^5\rceil$. For large $p$,
$J<p$. As in (3) of the main proof, two of the $J+1$
positions $ia\bmod p$ give
$$
 na=bp+r,\qquad 1\le n\le J,\qquad
 0<|r|\le p/(J+1).
$$
Dividing $n,b,r$ by $\gcd(n,b)$ if needed, we can take
$\gcd(n,b)=1$. Then
$$
 b'=bg-n\lambda=ns-r/p',\qquad
 \gcd(n,b')=\gcd(n,g)\le g .
$$
Since $|r|/p'\le g/(J+1)<1$ and $1<s<2$, we have
$n\le b'\le2n$.

We claim that
$$
 |r|>gh .
 \tag{4}
$$
For this we need $|n\alpha-b'|\ge p^{-o(1)}$
uniformly for $n\le J$. Bounded $n$ pose no problem since
$\alpha$ is irrational. For large $n$ choose a fixed
$0<\delta<1/4$ so small that $J^{65\delta/4}=o(\log p)$,
which is possible since $J$ is bounded by a fixed power of
$\log p$. Put $T_1=\lceil n^\delta\rceil$ and $z=3^n2^{-b'}$.
If $|\ln z|>1/T_1$, then
$|n\alpha-b'|>1/(T_1\ln2)$. Otherwise use
[[theory/g0_cycles/L15373_lag_excess_and_denominators/_proof|L15373, Section 2, (4)]]
with scale $T_1$, exponents $n,b'$, polynomial $z-1$ and
fixed $C>1/\delta+1$. Indeed $T_1^4\le n$ and
$2n\le T_1^C$ for large $n$. Thus
$$
 e|\ln z|\ge|z-1|>\exp(-T_1^{65/4}).
$$
In both cases
$\log^+(1/|n\alpha-b'|)\ll_\delta 1+n^{65\delta/4}=o(\log p)$
as an upper bound uniform in the indicated range. Now
$n|s-\alpha|\le Jp^{-\eta}=o(p^{-\eta/2})$, so
$$
 |r|=(p/g)|ns-b'|\ge p^{1-o(1)} .
$$
This proves (4) since $gh$ is at most a fixed power of
$\log p$ up to a constant depending on $\epsilon$.

## 4. Two polynomials modulo the full denominator

The identities for $t$ give
$t^{-r}=t^{-na+bp}\equiv3^n2^{-b'}\pmod Q$. Thus
$F(t)\equiv0\pmod Q$ for the integer polynomial
$$
 F(z)=
 \begin{cases}
  3^n z^r-2^{b'}, & r>0,\\
  2^{b'}z^{-r}-3^n, & r<0 .
 \end{cases}
$$
If a rational factor has positive degree $e_0$, the modulus of
its constant coefficient divided by that of its leading
coefficient is the common root modulus raised to $e_0$.
This positive rational has $|r|$th power
$(2^{b'}/3^n)^{e_0}$ or its reciprocal. Valuations at two and
three therefore give $|r|\mid e_0 b'$ and $|r|\mid e_0 n$.
In particular
$$
 e_0\ge\frac{|r|}{\gcd(|r|,n,b')}\ge |r|/g>h .
$$
Thus $F$ and $G$ are coprime over the rationals.

Let $d_G=\deg G$. Form the square coefficient matrix of
$z^jG$ for $0\le j<|r|$ and $z^jF$ for $0\le j<d_G$,
using ascending powers through degree $|r|+d_G-1$.
A rational linear dependence gives $G_1G+F_1F=0$ with
$\deg G_1<|r|$ and $\deg F_1<d_G$. Coprimality forces
$F\mid G_1$, then $G_1=F_1=0$. Thus the determinant is a
nonzero integer.
By (3) and $F(t)\equiv0$ the matrix kills the column
$(1,t,\ldots,t^{|r|+d_G-1})$ modulo $Q$. Multiplying by
the adjugate shows that $Q$ divides the determinant, including
all prime powers. Bounding its magnitude by the product of
the absolute row sums gives
$$
 \begin{aligned}
 Y &\le |r|\log\|G\|_1+d_G\log\|F\|_1\\
   &\ll_\epsilon pR/J+wJ=o(p/(mw)).
 \end{aligned}
$$
Indeed $mwR/J\le R^3/J=o(1)$, while $mw^2J$ grows at
most as a fixed power of $\log p$. This contradicts (1).

Consequently (2) holds for each fixed $0<\epsilon<1$ and
all sufficiently large $p$. Letting $\epsilon$ decrease to
zero proves
$$
 \liminf_{p\to\infty}\frac{mY}{sp}\ge1 .
$$
