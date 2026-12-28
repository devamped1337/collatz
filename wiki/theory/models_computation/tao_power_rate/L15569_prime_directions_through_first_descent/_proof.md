---
name: theory/models_computation/tao_power_rate/L15569_prime_directions_through_first_descent/_proof
desc: |
  Transfer estimates at strict records to whole paths.
  Count large primes shared with a later site by combining
  the affine intercept with a bound on each possible input
  interval. Order the resulting prime directions by date.
tags: []
sources: []
created: 2026-12-26T19:01:37Z
updated: 2026-12-26T19:01:37Z
---

# theory/models_computation/tao_power_rate/L15569_prime_directions_through_first_descent/_proof

***

We prove the [claim](_index.md). The only orbit estimate
we import is the upper count of strict visits in [[theory/models_computation/tao_power_rate/L15327_strict_first_visits_for_every_offset/_index|L15327]](b)
at offset one. Write $\log=\log_2$, and use $\ln$ for the
natural logarithm. Work with $R$ sufficiently large for the
fixed $0<\epsilon<1$. Constants may depend on $\epsilon$.

## 1. A short interval after each record

A record is a time $s$ with $x_i>2^{(s-i)/16}x_s$
for every $i<s$, including $s=0$. For each $y\le X$
the count of starts through $X$ having $y$ as a record
is $O(X/y)$. Indeed this is (6.1) of the proof of
[[theory/models_computation/tao_power_rate/L15327_strict_first_visits_for_every_offset/_index|L15327]] with $Q=1$ and $L_y=1$.

For a dyadic $Y$ with $R/2<Y\le X$ put
$$
        u=\log Y,\qquad A=A(Y)=\lfloor2^{-16}\sqrt{\epsilon u\log u}\rfloor.
$$
We test all records $y=x_s\ge R$ in $[Y,2Y)$.
If $B_Y$ integers in this interval fail some test, their
cost is $O(X B_Y/Y)$ starts. For any fixed $c>0$,
$$
        \sum_{Y>R/2}2^{-c A(Y)}
         \ll_c \exp(-c'\sqrt{\log R\log\log R})                 \tag{1}
$$
for some $c'>0$, with the sum over dyadic $Y$. Use half
of the exponent at $R/2$ and sum the rest as a convergent
series in $u$. We may also discard the at most $R$ starts
below $R$ since $R\le\sqrt X$.

The first test requires $T^A y<2^{-A/16}y$. Its failures
number $O(Y2^{-c_0 A})$ for some absolute $c_0>0$.
In fact the first $A$ parities are fair independent bits
over $[Y,2Y)$. Each word through length $i$ corresponds
to one class modulo $2^i$, since increasing the input by
$2^i$ preserves those bits and increases the next site
by an odd number. The interval is a union of complete
periods. With $j\le0.55A$ odd departures the multiplier
is $3^j/2^A\le 2^{-A/8}$, and the additive correction
is at most $(3/2)^A$ by iteration. The test follows for
large $Y$. The other counts have exponentially small
probability, for instance by the exponential moment
bound $\cosh(t/2)^A\le\exp(At^2/8)$ for the centered
sum and any sufficiently small fixed $t>0$.

On success for all records above the threshold, either
entry occurs or the next record follows in at most $A$
steps, by taking a new minimum of $2^{i/16}x_i$.
All record times above the threshold are at most
$16\log(X/R)$, so entry occurs. Also a record below
the threshold occurs by $16\log X$ since its site is
positive. This proves the time assertion.

## 2. Bounds from any date through entry

At any date $i$ through entry use its most recent record
$s$ with $y=x_s\ge R$, taking the preceding record if
entry itself is a record. Then $0\le i-s\le A$. Write
$v=x_i$. All later records before entry are smaller than
$y$, so their corresponding values of $A$ are at most
the present one. In particular
$$
          2^{-A}Y\le v\le 2^{A+1}Y .
$$
For $i\le t\le j$ through entry, take the preceding
records for $t$ and $j$ by the same rule. Their sites
decay by at least the factor $2^{-(s_j-s_t)/16}$ with the
difference of record dates. Each step changes a site by
a factor between $1/2$ and $2$. Since $s_j-s_t\ge j-t-A$,
$$
                  x_j/x_t\le 2^{3A}2^{-(j-t)/16}.               \tag{2}
$$
For $h=j-i$ and $J$ odd departures use the affine identity
$$
        2^h w=3^J v+C,\qquad w=x_j,\qquad V=2^h3^{-J}.
$$
Here $0\le C\le3^h-2^h$, by comparison to the all-odd
word. The slope on any subinterval is at most the
corresponding ratio of sites by nonnegativity of the
additive term. In particular $1/V\le2^{3A-h/16}$.
The term $C/2^h$ is a sum of half the slopes on suffixes
following odd departures. By (2), summing a geometric
series gives $C/2^h\le2^{4A}$ for large $R$.

We also need a *relative* bound when a later site is
small. In any range $[Z,2Z)$ there are at most $17$
records, since two record times there differ by at most
$16$. Up to entry each such record above the threshold
accounts for at most $A(Z)+1$ sites, all at least
$2^{-A(Z)} Z$. Thus
$$
      \sum_{i\le t<j}\frac1{x_t}
       \le 17\sum_{Z>R/2}\frac{(A(Z)+1)2^{A(Z)}}Z=o(1)
$$
uniformly, summing over dyadic $Z$. Hence
$$
 \frac{Vw}v=\prod_{\substack{i\le t<j\\x_t\ {\rm odd}}}
                (1+1/(3x_t))\le 2.
$$
Together these estimates give
$$
    |v-Vw|\le V2^{4A},\quad V\ge2^{h/16-3A},\quad
    1\le w\le 2^{2A}Y/V.                                       \tag{3}
$$
In particular $h\le32u$ for large $Y$. All estimates
include the case $h=0$ with $C=0$.

## 3. A large prime with exponent one

Use $P=2^{1024A}$ at the current scale. If $R\ge X^{1/4}$
use instead $P=2^{4096 A(R)}$ at every scale. In either
case, since $R<2Y$ and in the latter case $Y\le R^4$,
$$
       1024A\le\log P\le8192A,\qquad H=2^{A(R)}\le2^{2A}.
$$
In particular $P\ge H^{256}$. All sites through entry
are at least $R/2$, so the forms in the claim are positive.

For each $1\le a\le H$, $|b|\le H$ and $v$ in the
range of Section 2, put $M=av+b\le Y2^{4A}=U$.
For this fixed form different $v$ give different $M$.
At most $O(U/P)$ positive integers through $U$ are
divisible by the square of any prime $p>P$, by summing
$U/k^2$ for integers $k>P$.

To bound the portion contributed by small primes, put
$\delta=(\log u)/(32768 A)$. For large $u$ we have
$0<\delta<1/2$, $P^\delta\le u^{1/4}$ and
$\delta u\ge 2^{17}A/\epsilon$ by the choice of $A$. For $D=\epsilon u/8$,
the number of integers through $U$ divisible by any
$m>2^D$ composed of primes at most $P$ is at most
$$
      U 2^{-\delta D}\prod_{p\le P}(1-p^{-1+\delta})^{-1}
             \le U2^{-\delta D}\exp(O(u^{1/4}\ln u)).
$$
For the first estimate count multiples by $U/m$ and use
$1/m\le 2^{-\delta D}m^{-1+\delta}$. For the second,
the natural log of
the product is at most $O(P^\delta\sum_{p\le P}1/p)$.
For completeness use $s=1+1/\ln P$. Then
$$
       \sum_{p\le P}1/p
       \le e\sum_{p\le P}p^{-s}
       \le e\ln\left(\sum_{n\ge1}n^{-s}\right)
       \le e\ln(1+\ln P)
$$
by multiplying geometric series and integral comparison.
Since $u^{1/4}\ln u=o(A)$ the count is at most $Y2^{-1000A}$
for large $Y$.

There are at most $3H^2$ forms. For each $v$ the record
$y$ at distance $k=i-s\le A$ has at most $2^k$ choices
by tracing inverse steps. Summing over the forms and $k$
therefore excludes $O(Y2^{-900A})$ possible $y$ in the
interval. Outside this set every such form has a prime
divisor above $P$ and every such divisor occurs exactly once.
Indeed the part supported on primes at most $P$ has binary
log at most $D\le(\epsilon/4)\log M$ since $M\ge Y2^{-A}-H$.
Thus the product of the distinct prime divisors above $P$
has log at least $(1-\epsilon/4)\log M$.

## 4. Excluding repeated large primes

Fix $a,b$ as above, a second permitted pair $c,d$,
and $h,J$. Suppose $p>P$ divides both $av+b$ and
$cw+d$. Then
$$
                p\mid a(cC+2^h d)-3^J bc .                     \tag{4}
$$
A zero on the right is equivalent to proportionality of
the two formal affine functions. Indeed we can use the
site at date $i$ as the formal variable since its prefix
branch has nonzero slope. Suppose the forms are not
proportional. The right side has absolute value at most
$3H^2 3^h$. Hence
$$
     \log p\le 4A+2+h\log 3,\qquad
     \log V\ge h/16-3A\ge (\log p)/32 .                        \tag{5}
$$
For the last inequality use $\log 3<8/5$,
$\log p>1024A$ and $A$ large.

Although $C$ depends on the intervening word, we need
not list any words. By (3), $cw+d$ is a positive multiple
of $p$ at most $Y2^{5A}/V$. Thus there are at most
$Y2^{5A}/(Vp)$ choices of $w$, including when the bound
is below one. For each of them $v$ is in one class modulo
$p$ and in the interval $|v-Vw|\le V2^{4A}$. It has at
most $1+2^{4A+1}V/p$ choices. By (5), the number of
possible $v$ for these two forms and $h,J$ is at most
$$
  Y2^{5A}\sum_{k>P}(k^{-1-1/32}+2^{4A+1}k^{-2})
                \ll Y2^{5A}(P^{-1/32}+2^{4A}/P).
$$
We summed over all integers $k>P$. The cost of the
choices of forms is at most $9H^4$, that of $h,J$ is
$O(u^2)$ and that of tracing back to $y$ at most
$2^{A+1}$. Since $\log u=o(A)$ and $P\ge2^{1024A}$,
this excludes $O(Y2^{-16A})$ possible $y$.

Apply the record count and (1) to the three tests.
At a good start, choose for each value any of the
primes furnished by Section 3. Section 4 excludes it
from every other class at the same or any later date.
When the prime threshold $P$ is common to all scales,
apply Section 4 also with the earlier date first to
obtain the two-sided assertion.

## 5. All degrees at once

Let $S$ be the primes at most $H$. Proportional formal
functions have ratio given by their slopes, hence by a
ratio of coefficients $a,c$ times powers of two and
three. This is a positive rational supported on $S$.
Keep one representative of each class, in increasing
order of its date with ties broken arbitrarily. Use
its chosen prime to index a row of valuations of all
representatives. The rows give a square integral matrix
with ones on the diagonal and zeros above it. Its primes
are distinct. Its inverse is integral, by determinant one.

For a product of arbitrary integer powers, collect
exponents by class. Modulo rationals supported on $S$,
this does not change the product. If that product is a
$d$-th power modulo this subgroup, its valuation vector
at the chosen primes is zero modulo $d$. Inverting the
matrix gives zero class sums modulo $d$, which conversely
suffice. The same argument over the integers gives the
claim without $d$-th powers. In particular no bound on
the number of factors or on the exponents is needed.

For two sites $v,w$ at a positive gap, proportionality
requires $C=0$, so every intervening departure is even.
Two odd sites therefore give different classes. For
$v+1,w+1$, proportionality is equivalent to
$C+2^h=3^J$. Starting formally at $-1$, the variable
$x+1$ begins at zero, is multiplied by $3/2$ on odd
letters and changes to $((x+1)+1)/2$ on even letters.
It ends at zero exactly for an all-odd word. A site
$v$ and a later $w+1$ cannot be proportional since
$C+2^h>0$. For $v+1$ and $w$ the requirement is
$C=3^J$. If $J=0$ this fails since $C=0$, and otherwise
$C$ is nonzero modulo three by the last odd letter.
These alternatives give exactly the parity blocks for
the marks in the statement.

## 6. Sizes after taking powers

Use one representative $M_j$ per class, and let $L_j$
be the product of its prime divisors above its own
threshold $P$ from Section 3. The $L_j$ are squarefree
and pairwise coprime. Indeed a common prime would exceed
the threshold of the earlier representative, contrary to
Section 4. Any occurrence in the smaller prime portion
of some other representative will be accounted for below.

Let $\|k\|_d$ denote distance to $d\mathbb Z$, using
absolute value for $d=\infty$. For the product of $L_j^{e_j}$
the weighted sum over $p>H$ of $\|v_p\|_d$ times $\log p$
is exactly $\sum_j\|e_j\|_d\log L_j$. Multiplication by
the remaining factors $(M_j/L_j)^{e_j}$ changes the sum
by at most $\sum_j\|e_j\|_d\log(M_j/L_j)$ by the triangle
inequality. This gives the lower bound of (1), with
$1-\epsilon/2$ in place of $1-\epsilon$. The upper bound
follows directly from the triangle inequality.

## 7. Three independent lists

With $N$ consecutive dates, the $2N$ forms $x_i,x_i+1$
give $N+1$ different classes. At each transition one
class persists and the other is new by Section 5.
Connecting the two classes at each date gives a tree,
bipartite by the two types of mark. For the product
of powers of the ratios $(x_i+1)/x_i$, each class
exponent is the signed sum of incident edge exponents.
If these sums vanish, the edge at any leaf has exponent
zero. Delete it and repeat, also modulo any $d\ge2$.
This proves independence for the list of ratios.
For $x_i(x_i+1)$ the sums are unsigned, and the same
leaf argument works.

Finally the forms $2x_i+b$ for odd $b$ are pairwise
nonproportional for different choices of $(i,b)$.
At a positive gap the equation for proportionality
would give $2C+2^h d=3^J b$ for odd $b,d$, impossible
by parity. At the same date it forces $b=d$. Thus the
entire third list has the claimed independence.
