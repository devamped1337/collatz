---
name: theory/g0_cycles/L15374_prime_support_at_a_peak/_proof
desc: |
  Compare products of scaled numerators at a common rational point.
  A large absolute value or a large reduced denominator forces
  the same initial moments. Binary interpolation then separates
  the multiplicities on every subset of the window.
tags: []
sources: []
created: 2026-12-27T09:20:15Z
updated: 2026-12-27T09:20:15Z
---

# theory/g0_cycles/L15374_prime_support_at_a_peak/_proof

***

For [[theory/g0_cycles/L15374_prime_support_at_a_peak/_index|L15374]]
we use the
[[theory/g2_divergence/L14369_rational_valuation_rank_in_short_intervals/_proof|interpolation test of L14369, Section 1]].
We verify its hypotheses on any selected columns. Both product
tests use the unscaled integer offsets, even when the common
point has a large denominator.

## Windows on paths and cycles

Write $Y=\log Q$. Suppose first that $|X_n|\ge2^H$ is maximal
in the window and $Y\le H/2$. Then $|x_n|\ge2^{H/2}$. Since
$|x_{i+1}|+1\le2(|x_i|+1)$, we have
$$
 |x_i|+1\ge2^{i-n}(|x_n|+1)\ge2^{H/2-n}.
$$
Thus $|x_i|\ge1$ throughout for large $H$. Putting
$A_i=\sum_{j<i}g_j$ and $D=A_n$, we get
$$
 2^D=\frac{|x_0|}{|x_n|}\prod_{i<n}|3+1/x_i|\le4^n.
$$
This proves (1). For example, for every large integer $s$ the path
$$
 x_j=2^{s+1-j}3^j-1\qquad(0\le j\le s)
$$
has unit gaps and increases to $2\cdot3^s-1$. Its last $n+1$
sites fit the assertion since $H=\lfloor\log x_s\rfloor=O(s)$
and $n=o(H)$.

Now extend the list of $p$ gaps periodically. For each origin $i$
write $A_{i,j}=\sum_{t=0}^{j-1}g_{i+t}$. Iterating the recurrence
around the lap, the only possible values are
$$
 d=2^S-3^p,\qquad
 N_i=\sum_{j=0}^{p-1}3^{p-1-j}2^{A_{i,j}},\qquad
 x_i=N_i/d .
$$
Here $d$ is prime to six. The sums satisfy
$2^{g_i}N_{i+1}=3N_i+d$, so these values do close the lap and
$\gcd(N_i,d)$ is constant. Each $N_i$ is positive, odd by its
first term, and prime to three by its last. Reduction gives one
sign and a common denominator $Q$ with
$\gcd(X_i,6Q)=1$. The return determines its gap since
$v_2(3X_i+Q)=g_i$. A repeated label within the lap would repeat
the entire forward list of gaps, contrary to primitivity.

Consequently $p\le M\le p3^p2^{2p}$ and
$\lfloor\log p\rfloor\le H\le5p$. As $p$ grows, $H$ tends
to infinity and $n<p$. The preceding peak argument applies
when $Y\le H/2$. Otherwise the denominator satisfies the size
test everywhere. The mean of the sums of $n$ consecutive gaps
over cyclic origins is $nS/p\le2n$, giving a window as claimed.

Every additional positive integer cycle has odd sites above
one. On a least lap the gaps are primitive since a repeated gap
block would give the same rational return after rotation by its
length. Multiplication gives $3^p<2^S<4^p$, so this is within
the stated range.

## Products with prescribed multiplicities

On a window satisfying (1), keep the notation $A_i,D$ starting
at the left end. Define
$$
 \begin{aligned}
 u_i&=\sum_{j=i}^{n-1}3^{n-1-j}2^{A_j},\\
 U&=2^D X_n,\\
 Z_i&=3^{n-i}2^{A_i}X_i=U-Q u_i.
 \end{aligned}                                                  \tag{4}
$$
The last equality follows by iterating from $i$ to $n$. We have
$u_n=0$ and $0\le u_i\le T=2^{4n}$, since
$2^D3^n\le2^{4n}$. For $i<j$ the first summand in $u_i-u_j$
alone has least valuation at two. Thus
$$
                         v_2(u_i-u_j)=A_i.                      \tag{5}
$$
The exponents $A_i$ increase strictly, including after restriction
to any subset in date order.

Fix a nonempty subset $I$ of $m$ dates. Take
$$
                L=3K,\qquad B=(H+2)^{9a}.
$$
For fixed $a$ and large $H$ we have
$$
 \begin{aligned}
 B&<2^{L(L+1)/2},\\
 2mB T^{L+1}&<2^{H/2}.
 \end{aligned}                                                  \tag{6}
$$
Indeed $L^2/2\ge9a\log(H+2)$. For the second inequality use
$\log(2mB)=O_a(\log H)$ and
$$
 4n(L+1)\le\frac{3H}{8}+\frac{H}{8K}.
$$

Take two multiplicity vectors $v,w\in\{0,\ldots,B\}^I$ of the
same total degree $b$ with
$$
                    \prod_{i\in I}Z_i^{v_i}
                   =\prod_{i\in I}Z_i^{w_i}.                    \tag{7}
$$
Write $c_i=v_i-w_i$. We show that
$$
                    M_k=\sum_{i\in I} c_i u_i^k=0
                    \quad(0\le k\le L),                         \tag{8}
$$
using $u_i^0=1$. We already have $M_0=0$. Set $z=U/Q$.
Dividing (7) by $Q^b$ gives equality of the products of
$z-u_i$ with the two sets of multiplicities.

**Large absolute value.** If $|x_n|\ge2^{H/2}$ then
$|z|\ge2^{H/2}>2T$. Taking logs of absolute values cancels the
common term $b\ln |z|$. Expanding $\ln(1-u_i/z)$ gives
$$
                     \sum_{k\ge1}\frac{M_k}{kz^k}=0.
$$
For the first nonzero moment at $k\le L$, multiply by $kz^k$.
The tail gives
$$
 1\le |M_k|
 \le mB\sum_{h\ge1}T^{k+h}|z|^{-h}
 \le\frac{2mB T^{k+1}}{|z|}<1
$$
by integrality and (6). This proves (8) for either sign of $z$.

**Large denominator.** If $Q\ge2^{H/2}$, the reduced denominator
of $z$ is $Q$ since $Q$ is odd and $X_n/Q$ is reduced. Put
$$
 P_v(t)=\prod_{i\in I}(1-u_i t)^{v_i}
$$
and define $P_w$ likewise. In formal power series over $\mathbb Q$,
$$
             \ln(P_v/P_w)=-\sum_{k\ge1}M_k t^k/k .
$$
If the first nonzero moment occurs at $k\le L$, exponentiating
and multiplying by $P_w$ shows that $P_v-P_w$ starts with
$-M_k t^k/k$, since $P_w(0)=1$. This forces $k\le b$. The integer
polynomial
$$
           Z^b\big(P_v(1/Z)-P_w(1/Z)\big)
$$
has leading coefficient $-M_k/k$ and vanishes at $z$ by (7).
Clearing the denominator and reducing modulo $Q$ shows that
$Q$ divides this nonzero integer. But
$$
                |M_k/k|\le mB T^k<2^{H/2}\le Q
$$
by (6). Thus (8) follows in this case too.

By (5), (6), and (8) the interpolation test gives $v=w$.
Indeed, for a first nonzero $c_i$ it tests (8) against the
polynomial with roots at the next $L$ selected offsets, or all
remaining offsets if fewer. In the latter case this isolates
$c_i$. With $L$ roots the value at $u_i$ has valuation $LA_i$,
while at each later selected nonroot the valuation is at least
$LA_i+L(L+1)/2$ by the strict increase in (5). This would force
$2^{L(L+1)/2}$ to divide $c_i$, contrary to (6).

## Counting products on the selected columns

The factors in (4) multiplying $X_i$ involve only two and three.
Thus the valuation matrix for $|Z_i|$ at primes above three
has rank $r=r(I)$. Choose $r$ of those prime rows forming a
basis. For each $v$ record its total degree and the valuations
of its product in (7) on these rows and at two and three. The
remaining rows are rational combinations of the chosen basis
rows. All $Z_i$ have one sign, so the degree fixes the product
sign. The record therefore determines the product by unique
factorization and then $v$ by the preceding argument.

Since $|Z_i|<2^{H+1+4n}\le2^{2H}$, each recorded integer takes
at most $1+2mBH$ values. For large $H$, $2m\le H+2$, so
$$
 \begin{aligned}
 1+2mBH&\le1+(H+2)^{9a+2}\\
        &\le(B+1)^{1+2/(9a)}.
 \end{aligned}
$$
Counting all records gives
$$
             (B+1)^m\le(B+1)^{(1+2/(9a))(r+3)}.
$$
This proves (2), including the trivial empty subset case.

## Prime divisors

Each deleted row lowers rank by at most one. Applying (2) on
the whole window leaves $w\gg_a n$ distinct primes after any
$o(n)$ deletions. Their product is at least $w!$, whose last
half gives $\log R\gg w\log w$. For the largest prime, use
$\pi(t)\ll t/\log t$ for $t\ge2$. Indeed the primes in
$(2^{j-1},2^j]$ divide $\binom{2^j}{2^{j-1}}\le2^{2^j}$,
so there are at most $2^j/(j-1)$ for $j\ge2$. Up to
$2^b$ count the first $\lfloor b/2\rfloor$ bins trivially
and sum the geometric bound on the rest, obtaining $O(2^b/b)$.
Hence $w\le\pi(P)$ implies $P\gg w\log w$. These estimates
give (3).

A set of primes of product at most $2^{CH}$ has size
$O_C(H/\log H)$ by the same factorial estimate. Primes at
most $CH$ satisfy this count by the bound on $\pi$. On the
subset supported on either set of primes the rank is at most
the number of those primes. Applying (2) to that subset proves
both exceptional counts.
