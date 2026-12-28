---
name: theory/g0_cycles/L15582_cancellation_of_prime_powers_at_a_lag/_proof
desc: |
  A small polynomial through two sites also vanishes at the
  correction pairs with large common divisors. Interpolation
  at three bounds their number unless the pairs lie on one
  line. A line cannot account for adjacent matches.
tags: []
sources: []
created: 2026-12-27T09:20:15Z
updated: 2026-12-27T09:20:15Z
---

# theory/g0_cycles/L15582_cancellation_of_prime_powers_at_a_lag/_proof

***

This proves the
[[theory/g0_cycles/L15582_cancellation_of_prime_powers_at_a_lag/_index|bounds of L15582]].
Sections 1 to 5 use elementary arguments. Section 6 assumes the
classical abc inequality stated there. All estimates refer to the
least odd period. Dates of a lap are read modulo that period.

## 1. Arithmetic of a lap and statements

All logs are binary. We use $\ll$ and $O$ for inequalities up to
absolute constants unless a dependence is indicated. A lag is always
nonzero modulo the least odd period. A rational height in bits is
the log of the larger absolute entry in a coprime
numerator-denominator pair.

For a primitive cyclic word of positive gaps $a_i$ of length $p>1$,
put
$$
 A_i(j)=\sum_{0\le t<j}a_{i+t},\quad S=A_0(p),\quad
 C_i(j)=\sum_{0\le t<j}3^{j-1-t}2^{A_i(t)},\quad
 N_i=C_i(p),\qquad D=2^S-3^p.
$$
The sum at zero length is zero. Assume $D>0$ for a positive return.
Iteration gives $2^{A_i(j)}x_{i+j}=3^jx_i+C_i(j)$. Thus the unique
possible unit-offset labels are $x_i=N_i/D$. Shifting the sum gives
$$
 2^{a_i}N_{i+1}=3N_i+D,\qquad
 G=\gcd(N_i,D),\quad Q=D/G,\quad X_i=N_i/G,\qquad
 2^{a_i}X_{i+1}=3X_i+Q.                                      \tag{1}
$$
Here $G$ is independent of $i$ since $(6,D)=1$. Each $N_i$ is a unit
at 2 and 3 by its first and last terms. Each $X_i$ is coprime to
$Q$. Oddness gives the exact gap by binary valuation, so equality of
two labels would repeat the word. A positive integer lap has $Q=1$,
omits 1, and has $p<S<2p$ by multiplication of the steps. A
one-point positive integer lap requires $2^a=3+1/x$, hence $x=1$. A
repeated lap reduces to its least period.

For any prime $q$, write $\nu_q$ for the exponent, extended by
subtraction to nonzero rationals. At every cut
$$
 \log Q=\sum_{q\mid D}(\nu_q(D)-\nu_q(N_i))_+\log q.
$$
For a lag $l$, set
$$
 Y_i=X_{i+l},\quad z_i=Y_i/X_i=u_i/v_i\ \text{in lowest terms},\quad
 r_i=\log\max(u_i,v_i),\quad g_i=\log\gcd(X_i,Y_i).
$$
Then
$$
 \begin{split}
 g_i&=\sum_q\big(\min(\nu_q(N_i),\nu_q(N_{i+l}))-\min(\nu_q(N_i),\nu_q(D))\big)\log q,\\
 \sum_q |\nu_q(z_i)|\log q&=\log X_i+\log Y_i-2g_i,\qquad
 g_i+r_i=\log\max(X_i,Y_i).                                  \tag{2}
 \end{split}
$$
All sums over primes are finite by unique factorization. These are
product formulas over the rationals. They separate the common
cancellation with the closing modulus from the prime powers
subsequently shared by the states. In particular the $p$ rotated
tests at one power of a prime of $D$ give just one condition on $G$.

**Theorem 1 (cancellation over the lap).** On a positive integer
lap write
$$
 t_i=\log x_i,\quad T=\sum_i t_i,\quad A=T/p,\qquad
 E=\sum_i t_i^{4/5}(\log(2t_i))^{1/5}.
$$
Uniformly in $l$ and real $K\ge1$,
$$
 \begin{split}
 \sum_i\min(g_i,g_{i+1})+\sum_i\min(g_i,r_i)&\ll E,\\
 \sum_{r_i>K}g_i&\ll E+T/K,\\
 \sum_i g_i&\le T/2+O(E).                                    \tag{3}
 \end{split}
$$
Here $E\le p A^{4/5}(\log(2A))^{1/5}=o(T)$ as $p\to\infty$. In
particular every shift has at least $T-O(E)$ bits of absolute
changes in valuations, summed with multiplicity over the dates.

The following refinement restricts the ratios of small height. Put
$m=\min x_i$, $\lambda=S-p\log 3$, and $k=p/\gcd(p,l)$. We have
$0<\lambda\ll m^{-1/64}$. If $2^{2K+4}\lambda<1$, at most one
positive reduced odd-over-odd ratio of height at most $K$ occurs at
that lag. If $2^{kK+3}k\lambda<1$, none occurs. Thus $k=o(\log m)$
gives $\sum_i g_i=o(T)$ along growing periods. For arbitrary
$K\ge1$, all but $O(K4^K)$ lags satisfy $\sum_i g_i\ll E+T/K$.

**Corollary 1.1 (the only possible exceptional pair).** Put
$\alpha=\log 3$. Except for at most one unordered pair $\{l,p-l\}$,
$$
 \frac1T\sum_i g_i\le\frac{1+\alpha}{6}
                   +O\left(\frac ET+\frac1{\log m}\right).
$$
Any exception has, after orientation, exact matches $5x_{i+l}=7x_i$.
If a sequence of shifts has cancellation tending to half the total
height, the matches two dates apart and their images cover $1-o(1)$
of the height. The gaps on these two sets are respectively 1 and 2.
Section 4 quantifies the remaining gap contribution.

For a positive integer $n$ write
$\operatorname{rad}(n)=\prod_{q\mid n}q$. Define for a set of dates
$I$
$$
 L_l(I)=\operatorname{lcm}_{i\in I}v_i,\qquad
 R_l(I)=\operatorname{rad}\left(\prod_{i\in I}v_i\right).
$$
These use just the primes where the valuation drops in going from
$X_i$ to $X_{i+l}$.

**Theorem 2 (prime support).** For every primitive positive rational
lap with $S\le2p$, put $H=\log \max_i X_i$. At every lag, for all
sufficiently large $H$, an interval $I$ of at most $\sqrt H$
consecutive odd dates satisfies
$$
 \log L_l(I)\gg H^{3/2},\qquad
 \log R_l(I)\gg H^{3/2}.                                      \tag{4}
$$
The second conclusion assumes abc as in Section 6. Under abc the
full-lap log radical of the sites on an integer cycle is
$\gg H^{3/2}$. Even after removing the primes of $D$ the right side
for the log radical in (4) loses at most
$\log\operatorname{rad}(D)\le 2p$. This gives the same order away
from $D$ if $p=o(H^{3/2})$. There is no such size assumption in (4)
itself.

The first theorem and the prime-power assertion of the second have
self-contained elementary proofs. The rational scope of (4) matters.
The maximum numerator is at least $Q$ by
$2^S=\prod_i(3+Q/X_i)$. Thus the conditional bound also
applies if the denominator causes the growth of $H$.

## 2. A finite two-path theorem

We allow $b=3$ or 5 and any nonzero odd integer $c$ coprime to $b$.
Consider two finite lists of positive odd integers satisfying
$$
 2^{a_i}X_{i+1}=bX_i+c,\qquad 2^{a'_i}Y_{i+1}=bY_i+c
$$
with positive gaps and all sites coprime to $c$. Assume $X_i\ne Y_i$
at corresponding dates. Use $g_i,r_i,z_i$ as above. Give the edge
from $i$ to $i+1$ length $w_i=6+a_i+a'_i$, and let $w(i,j)$ be the
sum of lengths from $i$ to $j>i$. Write $A_i(j-i),C_i(j-i)$ as in
Section 1 with multiplier $b$, and use primes on letters for the
second row. Then
$$
 2^{A_i(j-i)}X_j=b^{j-i}X_i+c C_i(j-i),\quad
 \gcd(X_i,X_j)\mid C_i(j-i).                                   \tag{5}
$$
The second claim uses coprimality with $c$. Both corrections are
positive, odd and prime to $b$. Each correction and $b^{j-i}$ are at
most $2^{w(i,j)}$, by bounding the former by
$(j-i)b^{j-i}2^{A_i(j-i)}$ or its primed version.

**Lemma 3 (finite alternative).** Index the paths by $0,\ldots,n$.
Let $d\ge2,L\ge d^2,B\ge1$ be integers satisfying
$$
 \max(X_0,Y_0,|c|)\le 2^L,\qquad w(0,n)\le B\le L/d^2.
$$
Take $w(0,0)=0$, $e=\lceil\log(2d)\rceil$ and $J=\{j:g_j>12L/d\}$.
Call dates in $J$ heavy. At least one of the following holds.

* $|J|\le80d^{3/2}\sqrt{Be}$.
* All ratios on $J$ are identical. For any $i<j$ in $J$,
$$
 A_i(j-i)=A'_i(j-i),\qquad z_i=z_j=C'_i(j-i)/C_i(j-i),
 \qquad r_i\le w(i,j).                                        \tag{6}
$$
In this case $J$ has no neighboring dates.

### A polynomial at the actual pair

Put $P_*=(X_0,Y_0,c)$ and
$$
 P_j=(C_0(j),C'_0(j),-b^j).
$$
Use homogeneous coordinates, so a line is given by a nonzero linear
form. There is a nonzero integer homogeneous polynomial $F$ of
degree $d$, coefficients of modulus at most $2^s$,
$s=\lceil 8L/d\rceil$, with $F(P_*)=0$. Indeed take all coefficient
lists from 0 to $2^s$ on the $N=(d+1)(d+2)/2$ monomials. The values
lie in an integer interval of length at most $2N2^{s+dL}$. Since
$(N-1)s>2+\log N+dL$ by $N-1\ge d^2/2,\ \log N\le2d$, two lists
agree in value. Subtract them.

Modulo $\gcd(X_j,Y_j)$, equation (5) gives
$$
                 cP_j\equiv-b^jP_* .
$$
Thus this entire common divisor divides $F(P_j)$. But
$$
  |F(P_j)|\le N2^{s+dB}<2^{12L/d}
$$
by $L\ge d^2$. Hence $F(P_j)=0$ for every $j\in J$. This one
comparison uses all primes and all multiplicities of the gcd.

### When a line occurs

In the chart with coordinates $(C_0(j)/b^j,C'_0(j)/b^j)$ both
coordinates strictly increase. Both coordinates of the actual point
$(-X_0/c,-Y_0/c)$ differ from the corresponding coordinates of every
node by (5). The line through two nodes has an integral equation
with coefficients at most $2^{2B+1}$ in modulus by the two-by-two
minors. If that line contains the actual point, its value at any
heavy node is divisible by the corresponding gcd and at most
$6\cdot2^{3B}<2^{12L/d}$ in modulus. Thus all heavy nodes lie on it.

If a line contains at least $d$ heavy nodes, it does contain the
actual point. Take $d$ such nodes. The line evaluated at $P_*$ is
divisible by all their gcds, since the gcd at date $j$ is prime to
$b^j$ by the incoming step when $j>0$, and $b^0=1$. Their lcm has
log at least
$$
              d\cdot 12L/d-\binom d2 B>11L .
$$
Indeed lcm log is at least the sum of logs less the sum of pairwise
log gcds, by sorting the exponents at each prime. Equation (5)
bounds every pairwise loss by $B$. The linear form at $P_*$ has
modulus at most $6\cdot2^{2B+L}<2^{11L}$. It must vanish. This lcm
argument is needed even when a line is a component of $F$.

The slope to the actual point from node $i$ is
$2^{A'_0(i)-A_0(i)} z_i$, by (5). The slope from $i$ to $j$ is
$2^{A'_0(i)-A_0(i)} C'_i(j-i)/C_i(j-i)$, by splitting both sums at
$i$. Equality of the slopes to the actual point at the two dates
first gives equality of the intervening gap sums by oddness.
Equating to the chord slope gives (6). Consecutive nodes would give
ratio 1. This proves the second alternative whenever a line contains
$d$ heavy nodes.

### Interpolation at the multiplier prime

Assume henceforth that each line contains fewer than $d$ heavy
nodes. For $j\ge1$ set $s_j=C'_0(j)/C_0(j)$, a unit at $b$.
Congruence of rationals with unit denominators has its usual meaning
after cross multiplication. If three or more indices in a
subinterval of cost at most $t/2$ have the same $s_j\bmod b^t$,
their nodes are collinear. Indeed for $i<j$ among them,
$$
 \frac{C'_0(j)-b^{j-i}C'_0(i)}{C_0(j)-b^{j-i}C_0(i)}
 =2^{A'_0(i)-A_0(i)}\frac{C'_i(j-i)}{C_i(j-i)}
 \equiv s_i\pmod {b^t}.
$$
The denominator on the left is a unit. From one fixed earliest $i$,
discard the common power of 2. The remaining fractions have cross
differences of modulus at most $2^t<b^t$, forcing equality. With the
trivial cases of one or two points included, every such residue
class of heavy nodes in a cost interval of length $R\ge1$ has size
at most
$$
 (d-1)(1+2R/t),\quad\text{and at most }d-1\text{ if }t=2R.     \tag{7}
$$
For the first bound partition into half-open cells of length $t/2$,
including the last endpoint in its own cell if necessary. For $d=2$
two heavy nodes are already impossible.

Decompose the polynomial as
$$
 F(U,V,W)=\sum_{a=0}^d W^{d-a}F_a(U,V),
 \qquad f_a(Z)=F_a(1,Z),
$$
where $F_a$ is homogeneous of degree $a$. Omit zero forms. Let $m_a$
be the minimum $b$ -valuation of the nonzero coefficients of $f_a$.
The lower envelope of the lines $m_a+(d-a)j$ on the entire real axis
has at most $d$ changes of slope, since the successive slopes
strictly decrease. At a date at distance greater than $K_0$ from all
changes there is a unique minimizing index $a$, and every other line
is higher by more than $K_0$. Indeed the intersection of that other
line with the winning line is outside the interior of its winning
interval, and the slopes differ by at least one. With a single line
the assertion about other lines is empty.

Take an integer $R\ge1$ and $K_0=16Re$. Call dates within distance
$K_0$ of a change exceptional, and include date zero among the
exceptions. At every remaining heavy date the equation $F(P_j)=0$
gives
$$
                 \nu_b\big(b^{-m_a}f_a(s_j)\big)\ge K_0,           \tag{8}
$$
using $\nu_b(0)=+\infty$. The factor $C_0(j)^a$ is a unit. In any
cost interval of length $R$, all remaining heavy dates have the same
winning index, since the time span is at most $R$.

Such an interval contains at most $d^2$ remaining heavy dates.
Otherwise sort them lexicographically by the first $2R$ digits of
$s_j$ at $b$, **least significant first**, breaking ties
arbitrarily. Keep the entries at positions $1,1+d,\ldots,1+d^2$.
Each class modulo $b^t$, $1\le t\le2R$, is an interval in this
order. By (7) at most $2+2R/t$ kept entries are in one class, and at
most one for $t=2R$. At a fixed kept entry the largest valuation of
a difference to another is at most $2R$. The $h$ -th largest for
$2\le h\le d$ is at most $2R/(h-1)$, by applying the class bound
when this valuation is positive. Thus the sum of the valuations in
each Lagrange interpolation denominator is at most
$$
                 2R+2R(1+\log d)<K_0.
$$
The harmonic sum bound follows by integration. Interpolate
$b^{-m_a}f_a$, of degree at most $d$, at the $d+1$ kept entries.
Each term is its value at one entry times the product of $Z-s_j$
over the others, divided by the product of differences. This formula
follows by evaluation at all entries. By (8) all coefficients of
every term are divisible by $b$ in the rationals with unit
denominator, contradicting the defining minimum $m_a$.

There are at most $1+d(2K_0+1)$ exceptional dates, and the other
heavy dates number at most $d^2(1+B/R)$. Choose
$R=\lfloor\sqrt{Bd/e}\rfloor$, at least half the expression inside
the floor since $e\le d$. For $B\ge d$ substitution gives at most
$80 d^{3/2}\sqrt{Be}$ in total. For $B<d$ even $B+1$ meets the
bound. This completes Lemma 3.

The sorting step accounts for clusters of slopes of multiplicity as
large as $d-1$. A mere count of roots modulo a prime power, without
this step or an equivalent argument, could charge a high
multiplicity to every residue separately.

## 3. Summing the local alternatives

Here $b=3,c=1$. Let $h_i=\max(t_i,t_{i+l})$ and give the circle of
dates the lengths $w_i=6+a_i+a_{i+l}$. The circumference is $6p+2S$.
The increments of $t_i$ are $\log(3+1/x_i)-a_i$, so
$|h_{i+1}-h_i|\le w_i$. For dyadic integers $L\ge2$ consider the
band $L/2<h_i\le L$. Put
$$
                   n_L=\#\{i:h_i>L/16\}.
$$
We first prove
$$
                   \sum_{h_i>L/4} w_i\ll n_L.                     \tag{9}
$$
Indeed put $P_i=t_i+t_{i+l}$, $U_i=(P_i-L/8)_+$. Then
$w_i\le10+P_i-P_{i+1}$. On an edge with $h_i>L/4$, the positive part
of $P_i-P_{i+1}$ is at most twice the positive part of $U_i-U_{i+1}$
since $P_i>L/4$. Total decreases of $U$ equal total increases. Every
increase is at most 4 and ends at $h_{i+1}>L/16$. This proves (9).

Fix $d\ge2$, $d^2\le L$ and put $B=\lfloor L/d^2\rfloor$. Divide the
circumference, cut at date zero, into half-open bins of width $B$,
with the last possibly shorter. The number containing a band date is
$O(n_L/B)$. To see this, pick a band date in each occupied bin and
follow it for length $B$, allowing passage over the cut. Every
traversed length has initial edge height greater than $L/4$ by the
increment bound, even for a partially traversed edge. The arcs have
bounded overlap, since an interval of length $B$ meets at most a
bounded number of bins including at the cut. For a nonempty band,
$B\le L/4<\max h_i\le5p$ by $X_i\le N_i\le p3^p2^{2p}$, so there is
no second wrap. Now apply (9).

In an occupied bin take the list from the first band date to the
last date of the bin, including intermediate dates outside the band.
The initial height is at most $L$, as required in Lemma 3. Consider
any one of the quantities
$$
 b_i^{(1)}=\min(g_i,g_{i+1}),\quad b_i^{(2)}=\min(g_i,r_i),
 \quad b_i^{(3)}=g_i\,\mathbf1_{r_i>K}.
$$
For the first, a value above $12L/d$ requires consecutive heavy
nodes, except possibly at the last date. For the second, in the line
alternative two or more heavy nodes have $r_i\le B<12L/d$, leaving
at most a singleton. For the third, heavy dates of ratio height
above $K$ in that alternative are separated by cost greater than
$K$, hence number at most $1+B/K$. Thus, writing $b_i^*$ for the
chosen quantity and $\epsilon=1$ for the third or 0 otherwise, the
count in the band above $12L/d$ is
$$
 \ll n_L\left(d^{5/2}\sqrt{\frac{\log(2L)}L}
                           +\frac{\epsilon}K\right).             \tag{10}
$$
We used $B\ge L/(2d^2)$ and absorbed a singleton in the first
alternative's bound.

Each quantity is at most $L$ in its band. Sum (10) for dyadic $d$
from 2 through the largest power of two at most
$(L/\log(2L))^{1/5}$, multiplying each count by $24L/d$. Values
below the last threshold cost at most $12Ln_L/d_{\rm last}$. The
geometric sums bound the total in the band by
$$
        O\big(n_L L^{4/5}(\log(2L))^{1/5}+\epsilon n_L L/K\big).
$$
Bounded $L$ are covered by the trivial estimate. Sum over dyadic
$L$, reversing summation since each date contributes to $n_L$ only
at $L<16h_i$. Both sums are bounded by constant multiples of their
final terms for each date. Each increasing function of $h_i$ here is
bounded by its sum on the two individual heights. This proves the
first two lines of (3).

Since $\max(g_i,g_{i+1})\le t_i+2$, summing the maximum plus minimum
proves the last line of (3). Hölder's inequality with exponents
$5/4,5$, followed by concavity of log, gives the claimed bound on
$E$. At least half the distinct positive odd sites are at least $p$,
so $A\ge(\log p)/2$. Formula (2) gives the assertion about absolute
changes.

For fixed $i$, there are at most $4^K$ dates $i+l$ with $r_i\le K$,
by counting reduced pairs and using distinctness. Their total weight
$g_i$ over lags is at most $4^K t_i$. Consequently at most $K4^K$
lags receive more than $T/K$ from these small ratios. Together with
(3) this proves the exceptional-lag claim.

## 4. The real place and low ratios

Take representatives $1\le l<p$. To quantify the real constraint we
give a short uniform estimate on the set of states in a cycle. On
all positive integers let $T_0$ halve even inputs and send an odd
$n$ to $(3n+1)/2$. Expanding the odd lap into its $S$ shortcut steps
gives a simple cycle. Indeed an earlier repeat would make its
subsequent odd dates repeat, so every power of $T_0$ is injective on
this cycle.

Among integers in $[2^j,2^{j+1})$ each departure parity string of
length $j$ occurs once. An equal parity step multiplies a difference
by 1 or 3 and divides by 2. Thus a difference of valuation $v<j$
produces its first mismatch at time $v$, proving the count. If there
are $u$ odd steps then
$$
 T_0^j(n)\le 3^u n/2^j+(3/2)^j.
$$
This follows by summing the additive halves with later multipliers
at most $3/2$. For $u\le3j/5$ the number of possible cycle starts in
the interval is therefore at most $2\cdot 3^{3j/5}+(3/2)^j$ by
injectivity. The remaining strings number at most
$(5/2)^j(3/2)^{-3j/5}$ by summing $(3/2)^u$. All three exponential
bases are below $2^{63/64}$, as follows by raising to power 320.
Summing by dyadic intervals gives
$$
 0<\lambda=\sum_i\log(1+1/(3x_i))\ll\sum_i 1/x_i\ll m^{-1/64}.    \tag{11}
$$
In particular $m\to\infty$ along growing periods, since finitely
many possible minima give only finitely many deterministic cycles.

Let $\|\cdot\|$ denote distance to the nearest integer. Iterating
the logarithmic step over $l$ dates gives
$$
        \|\log z_i-lS/p\|\le\lambda,                           \tag{12}
$$
since the partial correction and $l\lambda/p$ both lie in
$[0,\lambda]$. For a positive odd-over-odd rational $z\ne1$ of
height at most $R$, $\|\log z\|\ge 2^{-R-1}$. Invert to make
$z\ge1$, then compare its numerator to the denominator multiplied by
the nearest power of two in logarithmic distance. These unequal
integers differ by at least one and are at most $2^{R+1}$.
Integration of the derivative of the binary log proves the claim.

Two different ratios of height at most $K$ would have quotient of
height at most $2K$ violating this separation under the first
smallness condition of Theorem 1. For the second apply it to
$z_i^k$, since $klS/p$ is integral and $z_i\ne1$. When
$k=o(\log m)$, taking $K=(\log m)/(256k)$ gives $K\to\infty$ and the
second condition by (11). This proves Theorem 1.

### Relations among different lags

One can test a collection of exact matches at once. Suppose $c_j$ is
a ratio occurring at lag $l_j$, of bit height $R_j$. The dates can
be unrelated. For integers $n_j$, set $N=\sum_j |n_j|$ and
$U=\sum_j |n_j|R_j$. Then
$$
 p\mid S\sum_j n_j l_j,\qquad 2^{U+1}N\lambda<1
 \quad\Longrightarrow\quad
       \sum_j n_j\nu_q(c_j)=0\quad\text{for every prime }q.
$$
Indeed the product $\prod_j c_j^{n_j}$ has height at most $U$. Its
log is within $N\lambda$ of an integer by (12), so separation forces
the product to be 1. In particular the small-order exclusion in
Theorem 1 applies even with $k$ replaced by $p/\gcd(p,lS)$, the
order after multiplication by $S$. This includes tied totals without
taking an inverse modulo $p$.

### Proof of Corollary 1.1

Give date $i$ mass $t_i/T$, writing $\mu$ for this probability.
Shifting a set by one changes its mass by $O(p/T)$, since the sum of
the absolute increments of $t_i$ is at most $4p$. We may assume $m$
sufficiently large, absorbing bounded minima in the constant. Set
$K=\lfloor(\log m)/512\rfloor$. By (11) and (12), each lag has at
most one ratio of height at most $K$. If there is none, (3)
suffices. Otherwise orient the pair of lags so this ratio is $c>1$,
as reversing inverts the ratios and preserves total cancellation. A
self-opposite lag cannot have such a ratio by uniqueness and
distinctness. Write
$$
   B=\{i:z_i=c\},\qquad J=\{i:i,i+2\in B\},\quad
   \rho=\mu(B),\quad \sigma=\mu(J).
$$
Then
$$
 \frac1T\sum_i g_i\le \rho+O(E/T+1/\log m),\qquad
             \sigma\ge3\rho-1-O(p/T).                            \tag{20}
$$

The first inequality uses (3) outside $B$ and $g_i\le t_i$ on $B$.
For the second inequality, if two matches are one or two steps
apart, their intervening gap sums must agree. Indeed the quotient of
the products of the factors $3+1/x$ on the two tracks is a power of
two strictly between $1/2$ and 2, even over two steps. Equality of
totals then forces the ratio to be the quotient of the corrections
by (5). Adjacent matches would give 1. Thus $B$ and $B-1$ are
disjoint. Their complement has mass $1-2\rho+O(p/T)$ and contains
$(B\setminus J)+1$, which proves (20).

If $J$ is nonempty, at every $i\in J$ we have
$$
      c=\frac{3+2^b}{3+2^a},\qquad a=a_i,\quad b=a_{i+l}>a.
$$
Here $b$ denotes a gap only in this argument. These two gaps are
fixed since $a=\nu_2(c-1)$ and then $c$ determines $b$. In
particular $J$ and $J+l$ are disjoint, and $\mu(J+l)\ge\mu(J)$
because $t_{i+l}=t_i+\log c$ on $J$.

Use also the probability $\eta_i=(t_i+t_{i+1})/(2T)$. Its mass on
any set differs from $\mu$ by $O(p/T)$. The telescoping sum of
$t_{i+1}^2-t_i^2$ gives
$$
 \sum_i\eta_i a_i=\sum_i\eta_i\log(3+1/x_i)=\alpha+O(1/m).
$$
Consequently
$$
 (a+b-2)\big(\sigma-O(p/T)\big)\le \sum_i\eta_i(a_i-1)
                                     =\alpha-1+O(1/m).           \tag{21}
$$
The subtracted error here is inside the parentheses, so does not
presume a bound on the two gaps. For $a+b\ge4$ this gives
$\rho\le(1+\alpha)/6+O(p/T+1/m)$ by (20). Empty $J$ gives the
stronger bound $1/3+O(p/T)$.

Only $(a,b)=(1,2)$, or $c=7/5$, remains. Across all such oriented
lags the sets $J$ are pairwise disjoint, since $x_{i+l}=7x_i/5$
specifies the other date uniquely. The images $J+l$ are likewise
pairwise disjoint, and every source has gap 1 while every image has
gap 2. Thus the sum of $\sigma$ over these lags is at most $1/2$. At
most one has $\sigma>1/4$. All others have $\rho\le5/12+O(p/T)$,
which suffices because $\alpha>3/2$. This proves the corollary.

When cancellation tends to half, (20) gives $\sigma\to1/2$. The
complement of $J\cup(J+l)$ has vanishing mass for both measures, yet
contributes $\alpha-3/2+o(1)$ to $\sum_i\eta_i(a_i-1)$. In
particular this contribution persists after restricting that
complement to gaps above any fixed cutoff. This is a necessary
concentration of large gaps in the potential equality case.

### Sharpness for finite paths

Consider two paths as in Lemma 3 with $b=3,c=1$, $n$ edges,
cost at most $Cn$ and maximum logarithmic height $H$ over
both paths. Assume $T_X=\sum_{i=0}^n\log X_i\gg nH$ and let
$n,H$ both tend to infinity. Then
$$
 \sum_{i=0}^n g_i\le (1/2+o(1))T_X.
$$
Indeed fix $d$ and put $L=\lceil H\rceil$. Use bins in the
cost coordinate of width $B=\min(\lfloor L/d^2\rfloor,\lceil Cn\rceil)$.
Within each bin Lemma 3 limits adjacent pairs of heavy
dates to $O_d(1+\sqrt B)$, since its line alternative
forbids them. Including the edges between bins yields
$O_d((1+n/B)(1+\sqrt B))=o_d(n)$ such pairs. The sum of
adjacent minima is at most $12nL/d+o_d(nH)$. The sum of
adjacent maxima is at most $T_X+2n$ by the growth of the
first path. Adding both sums and the two end terms, which
together cost at most $2H$, counts each $g_i$ twice.
Take the upper limit for fixed $d$ and then let $d$ grow.

The factor one half is attained even with bounded gaps.
For $0\le j\le n$ put $s_j=8^{n-j+1}9^j-1$. At even dates set
$(X_{2j},Y_{2j})=(5s_j,7s_j)$. At intervening odd dates use
$((15s_j+1)/2,(21s_j+1)/4)$. Since $s_j\equiv-1\pmod8$ and
$8s_{j+1}=9s_j+1$, the gap pairs are $(1,2)$ then $(2,1)$. The even
gcds equal $s_j$, the odd gcds divide $7(15s_j+1)-5(21s_j+1)=2$ and
hence equal 1. Each paired odd-date log height differs from
$\log s_j$ by a bounded amount. The unpaired endpoint costs $O(n)$,
while the total log height is of order $n^2$. The fraction of
first-row log height shared tends to $1/2$. This example does not
prove sharpness for shifts on one integer lap.

## 5. Short intervals and arbitrary moduli

We return to (1), including $Q>1$ and $S\le2p$. The following choice
of interval will serve for both parts of (4). Take
$n=\lfloor\sqrt H/1024\rfloor$. We claim that at every lag there are
$n$ consecutive dates of internal first-track cost
$\sum(6+a_i)\le100n$ with
$$
                        \log X_i\ge H/2                           \tag{13}
$$
throughout, and with $\log v_i\ge H/16$ on at least $n/2-1$ of them.
Recall $H\le5p$, $Q\le2^H$. When $\log Q\ge3H/4$, average the sum of
the costs of the $n$ edges **entering** the dates. Its mean is
$n(6+2S/p)\le10n$. On a choice at or below that mean,
$X_i\ge Q2^{-a_{i-1}}$ proves (13) for sufficiently large $H$.

Otherwise look at the last $m_0=\lfloor H/8\rfloor$ dates ending at
a maximum. They fit in the lap. On the first track
$X_{i+1}+Q\le(3/2)(X_i+Q)$, so throughout this interval
$X_i\ge 2^{H-m_0}-Q$, which proves (13). In particular
$\log X_i\ge 7H/8-1$ there.

The first-track gaps here sum to at most $2m_0$ by multiplication,
since $X_i\ge Q$ and the interval ends at the maximum. For the
second track charge a gap only if both endpoints are at least $Q$.
Set $U_i=\log\max(Y_i,Q)$. Its upward steps are at most one bit,
since $Y_{i+1}\le2\max(Y_i,Q)$. Total decreases are at most $H+m_0$.
At a charged edge the gap is at most $2+U_i-U_{i+1}$, so the charged
gaps sum to at most $H+3m_0$.

Partition into groups of $2n$ dates and discard the remainder. Some
full group has internal cost at most $100n$ counting the constant 6,
the first-track gaps and only charged second gaps. Indeed the total
is at most $11m_0+H$ and the number of groups is at least $m_0/(3n)$
for large $H$. If the first half has all $Y_i\ge Q$, take that half,
with full internal cost at most $100n$. Otherwise take the second
half. There $Y_i\le 2^{2n}Q$ by growth from the small site.
Consequently $\log v_i=\log X_i-g_i\ge 7H/8-1-3H/4-2n\ge H/16$, as
required.

In either of the cases giving full internal cost at most $100n$,
apply Lemma 3 with $d=128,L=\lceil H\rceil,B=100n$, admissible for
large $H$. The first alternative gives $O(\sqrt n)$ heavy dates, the
second at most $\lceil n/2\rceil$. All other dates have
$\log v_i\ge H/2-12L/d\ge H/16$. This proves the claim.

On this interval $I$, every pairwise log gcd of the $v_i$ is at most
$100n$, by (5) using just the first-track gaps and the constant 6.
Therefore
$$
 \log L_l(I)\ge\sum_{i\in I}\log v_i-100n\binom n2
 \ge (n/2-1)H/16-50n^3\gg H^{3/2}.                              \tag{14}
$$
This proves the prime-power part of (4).

**Proposition 4 (finite modulus).** For any positive integer $R$, on
every lap of (1) with $S\le2p$,
$$
 \sum_i\log\gcd(X_i,R)\ll p(1+(\log R)^{2/3}).                   \tag{15}
$$
On the circle cut at zero in first-track lengths $6+a_i$, take bins
of width $w=\lceil(1+\log R)^{1/3}\rceil$. In each bin the lcm of
the gcds divides $R$, every pairwise log gcd is at most $w$, and
there are at most $w+1$ sites. Thus the sum in that bin is at most
$\log R+w\binom{w+1}2$. There are at most $1+8p/w$ bins. For $w>p$
use $H\le5p$ directly. This proves (15).

For example take $R=D$. On a positive integer lap,
$$
 \sum_i\log\frac{v_i}{\gcd(v_i,D)}
 \ \ge\ T/2-O(E+p^{5/3}).                                     \tag{16}
$$
Indeed $\sum\log v_i=T-\sum g_i$. Formula (16) removes exactly the
powers present in the closing modulus. Under abc, Section 6 allows removal of
all powers on its prime support.

## 6. From powers to distinct primes

Only the assertions about radicals assume the following inequality.
The assertion about the least common multiple in (4) follows from
(14).

**Hypothesis (abc over the integers).** For every $\epsilon>0$ there
is $C_\epsilon$ such that if positive coprime integers $a,b$ have
sum $c$, then
$$
 \log c\le(1+\epsilon)\log\operatorname{rad}(abc)+C_\epsilon.
$$
We treat this inequality as a hypothesis. Only fixed positive values
of the exponent are needed, with no effective constants.

**Lemma 5 (fixed strings).** Fix a finite list of positive gaps
covering $k$ successive odd sites, with $k-1$ internal gaps. In (1),
allowing arbitrary $Q$, put $h=\log\max(X_0,Q)$ at the beginning of
this list. Then
$$
     \sum_{j<k}\big(\log X_j-\log\operatorname{rad}(X_j)\big)
                     \le 3h+O_{\rm list}(1).                    \tag{17}
$$

Here are details of the reduction to three marks. All indices in
(17) start at zero. On the affine line take the $k$ distinct
rational points $\alpha_j=-C_0(j)/3^j$, including 0. Distinctness
follows by splitting the sums. There is a polynomial $f$ over the
rationals of degree $s\ge1$ sending these points and all its finite
critical points to $\{0,1\}$. First use a rational affine map
sending the list inside $[0,1]$, and add 0 and 1 to the image list.
For a remaining interior rational $a/(a+b)$ with positive integers
$a,b$, compose on the left with
$$
       Z^a(1-Z)^b\big/\big((a/(a+b))^a(b/(a+b))^b\big).
$$
It maps the interval into itself, sends both endpoints to 0 and the
specified point to 1. Its finite critical values belong to $\{0,1\}$
by differentiation. Composition preserves that property and strictly
reduces the number of interior images. This proves existence.

Clear denominators so $f(X/Y)=F(X,Y)/(c_0 Y^s)$, with $F$ integral
homogeneous, $F(1,0)\ne0$, $c_0>0$ integral. Put $B_0=c_0Y^s$. At
$(X,Y)=(X_0,Q)$ the gcd of $F,B_0$ divides $c_0 |F(1,0)|^s$, since
$\gcd(F,Y)\mid F(1,0)$. Also the log of the maximum of the two
moduli is $sh+O_f(1)$, by compactness after normalizing to maximum
coordinate one and absence of a common zero there. If either $F$ or
$B_0-F$ vanishes, $X_0/Q$ belongs to a fixed finite set and (17)
follows by increasing the constant. Otherwise divide out the gcd and
take absolute values of the three terms of the sum $F+(B_0-F)=B_0$,
with the largest as the sum. Applying abc with $\epsilon=1/(2s)$
yields
$$
  \log\operatorname{rad}(|F(B_0-F)B_0|)\ge(s-1)h-O_f(1).
$$

The distinct finite roots of $f(1-f)$ number $s+1$. Indeed its
degree is $2s$, and the excess multiplicities are exactly the $s-1$
zeros of $f'$ with multiplicity, since all finite critical values
are 0 or 1. Take the product of the distinct irreducible factors of
$F\cdot(B_0-F)$ over the rationals, clearing contents. It has degree
$s+1$ and includes the $k$ linear factors $3^j X+C_0(j)Y$, up to
constant multiples. This factorization follows equally by taking the
squarefree part in one variable and homogenizing, since neither
factor vanishes at infinity. After fixed contents, every prime of
the product is a prime of one of these linear values or of the
remaining form of degree $s+1-k$. At the actual pair the linear
values are $2^{A_0(j)}X_j$. The remaining form costs at most
$(s+1-k)h+O_f(1)$ bits and $B_0$ contributes at most $h+O_f(1)$
distinct-prime bits. Subtraction gives
$\sum_{j<k}\log\operatorname{rad}(X_j)\ge(k-3)h-O_{\rm list}(1)$.
Since each $\log X_j\le h+O_{\rm list}(1)$ by (5), this proves (17).

**Completing (4).** In any interval of $n\to\infty$ dates with
first-track cost at most $100n$, the sum of the left summands of
(17) is $o(nH)$ as $H\to\infty$. Fix $k$, divide into $k$ -blocks,
and discard blocks with an internal gap larger than $k^2$. This
discards at most $100n/k$ dates plus a remainder of fewer than $k$.
Apply (17) to all retained blocks, a finite collection of possible
lists for fixed $k$. Divide by $nH$, let $n,H$ tend to infinity,
then let $k$ tend to infinity. The upper limit is at most $103/k$
for each fixed $k$. The same argument works on the whole lap.

For divisors the loss $\log u-\log\operatorname{rad}(u)$ is monotone
under divisibility, prime by prime. Replace each $v_i$ in the first
inequality of (14) by $\operatorname{rad}(v_i)$. The sum loses
$o(nH)$ and the pairwise losses do not increase. Thus
$\log R_l(I)\gg H^{3/2}$ on the very same interval, proving Theorem
2.

### A cycle-wide deletion bound

On integer laps we can replace the whole-lap $o(pH)$ by $o(T)$,
including when the maximum dominates the typical height. First,
$$
                  \sum_i a_i t_i\ll T.                          \tag{18}
$$
Indeed $a_i\le2+t_i-t_{i+1}$ and
$t_i(t_i-t_{i+1})_+\le(t_i^2-t_{i+1}^2)_+$. The total decreases in
the squares equal the total increases, bounded by $4T$ since
$t_{i+1}-t_i\le2$.

Fix $k\ge3$, cut immediately after each gap exceeding $k^2$, and
partition each resulting string into full $k$ -blocks with a
remainder at the **beginning**. If there is no cut, use all cyclic
starts and average (17) directly, counting each site $k$ times.
Otherwise, the sum of heights on the remainders is at most
$$
 \sum_{a_j>k^2} k(t_j+2k)\ll T/k
$$
by (18) and $t_j\ge a_j-2$. The sum of the starting heights of full
blocks is at most $T/k+O(p)$. Indeed the difference between a
starting height and its block mean is at most the sum of the
absolute increments in that block, and total variation is at most
$4p$. All internal gaps on full blocks are bounded by $k^2$. Thus
(17) gives total loss $O(T/k)+O_k(p)$. Since $p=o(T)$, we obtain
$$
                  \sum_i\log\operatorname{rad}(X_i)=T-o(T).
$$
In particular for any positive integer $R$ and every lag, uniformly,
$$
 \sum_i\sum_{\substack{q\mid v_i,\ q\ \mathrm{prime}\\q\nmid R}}\log q
 \ \ge\ T/2-o(T)-O\big(p(1+(\log\operatorname{rad}(R))^{2/3})\big).
 \tag{19}
$$
Use (3), the divisor loss inequality and (15) with
$\operatorname{rad}(R)$ as modulus. When $p/\gcd(p,lS)=o(\log m)$,
the factor $1/2$ can be replaced by 1. In particular all primes of
$D$ may be deleted with a negligible loss when
$\log\operatorname{rad}(D)=o(A^{3/2})$. Each prime in (19) counts
once per date where its valuation drops. In contrast (4) counts it
just once on the entire interval.
