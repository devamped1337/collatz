---
name: theory/g2_divergence/L15352_mechanical_gap_minors/_proof
desc: |
  Sort the fractional parts to reduce a minor to nested rows.
  Compare two interval sums for the converse. A repeated gap
  factor separates two states or puts one on a cycle.
tags: []
sources: []
created: 2026-12-26T05:03:22Z
updated: 2026-12-26T05:03:22Z
---

# theory/g2_divergence/L15352_mechanical_gap_minors/_proof

***

For [[theory/g2_divergence/L15352_mechanical_gap_minors/_index|L15352]]
we use only integer arithmetic and elementary properties of floors.
All indices start at zero unless stated otherwise.

## The assignment cost

For gaps $g_0,\ldots,g_{N-1}$ put
$E_j=\sum_{i<j}(g_i-1)$ and $h_j=2^{E_j}$.
Let $I,J$ be sets of $n\ge1$ nonnegative indices with
$\max I+\max J\le N$. Write
$$
 T=\min_{\pi:I\to J\ \mathrm{bijective}}\sum_{i\in I} E_{i+\pi(i)}.
$$
Suppose $E_j=(a-1)j+b\lfloor j\alpha+\rho\rfloor$ as on the
card. For the ceiling convention, choose $\epsilon>0$ so
small that $\lfloor j\alpha+\rho-\epsilon\rfloor=
\lceil j\alpha+\rho\rceil-1$ at all $0\le j\le N$.
Subtract the initial floor. This is the floor convention
with phase $\{\rho-\epsilon\}$.

From row $i$ of $(h_{i+j})$ factor out
$2^{(a-1)i+b\lfloor i\alpha+\rho\rfloor}$. From column $j$
factor out $2^{(a-1)j+b\lfloor j\alpha\rfloor}$. The product
of all these factors occurs in every assignment. Sort each side
in increasing order of its fractional parts. The remaining
entry is $B=2^b$ when $\{i\alpha+\rho\}+\{j\alpha\}\ge1$,
and 1 otherwise.

The final runs of $B$ in the rows have nondecreasing lengths.
Equal lengths give equal rows. Lengths 0 and $n$ together give
proportional rows. In every other case the lengths are
$0,\ldots,n-1$ or $1,\ldots,n$. Subtract each preceding row
starting at the bottom. The differences are singletons $B-1$
in distinct columns. The unoccupied column contributes 1 or
$B$, respectively, from the first row. In the first case the
reverse permutation uses only ones. In the second the last row
forces a $B$ and the one-based column list
$n-1,n-2,\ldots,1,n$ uses just one. Order one has the same
conclusion directly. The minimum cost therefore includes
exactly the remaining factor 1 or $B$. Restoring the powers,
every nonzero determinant has absolute value
$$
                         2^T(2^b-1)^{n-1}.
$$

## The finite converse

Use rows $0,w$ and columns $s,t$ with $w>0$, $s<t$ and
$t+w\le N$. The two terms in the determinant are powers of
two whose exponents differ up to sign by
$$
 d=(E_{t+w}-E_t)-(E_{s+w}-E_s).
$$
The determinant vanishes if $d=0$. Otherwise its odd part
is $2^{|d|}-1$. Thus odd part one whenever nonzero requires
that equal-length factors have sums differing by at most one.
Subtracting 1 from each gap preserves this property.

Assume that property and use the increments of $E$. The
empty word admits the floor formula trivially. For nonempty
words consider all pairs of nonempty factors of lengths
$u,v$ and respective sums $S,R$. We have
$$
                    (S-1)/u < (R+1)/v .
$$
Otherwise choose a violation minimizing $u+v$. Equal lengths
are impossible. If $u>v$, remove the first $v$ letters of the
first factor. Their sum is at most $R+1$, so the shorter
pair still violates the inequality. If $v>u$, remove the
first $u$ letters of the second factor. Their sum is at least
$S-1$, again preserving the violation.

Take a nonnegative $\gamma$ strictly between the maximum
lower bound and minimum upper bound, possible since all
upper bounds are positive. The $E_i-i\gamma$ have range
strictly less than one. Their maximum $\rho$ lies in $[0,1)$
since $E_0=0$. Thus $E_i=\lfloor i\gamma+\rho\rfloor$.
Take $a=1+\lfloor\gamma\rfloor$, $b=1$ and
$\alpha=\{\gamma\}$. The determinant formula proves the
reverse implication for all orders.

Such a prefix has at most $m+1$ different length-$m$ factors.
For fixed slope, their cumulative counts are obtained by
varying the phase in $[0,1)$. Each of the $m$ noninitial
floors has at most one interior jump. All are right continuous.
This count is the balanced-word bound of L13558(b).

## Matching exact gaps

Use the fixed odd denominator $d>0$ throughout, without
reducing individual states. If $g_i=v_2(qX_i+cd)$ is finite,
then $2^{g_i}X_{i+1}=qX_i+cd$ gives an odd $X_{i+1}$.
Matching $t$ gaps of sum $B$ beginning at $i<j$ give
$$
                 q^t(X_j-X_i)=2^B(X_{j+t}-X_{i+t}).
$$
This holds even for overlapping copies, by subtraction at
each step. Both terminal numerators are odd. Hence distinct
states give $|X_j-X_i|\ge2^{B+1}$.

For sharpness fix any $q$ and period length $k\ge1$. Put
$c=1$, $W=1^{k-1}2$, $A=k+1$ and
$$
 P=(q^k-2^k)/(q-2),\qquad D=q^k-2^A=(q-2)P-2^k .
$$
Composing the prescribed steps gives $(q^k x+P)/2^A$.
The fixed point $-P/D$ realizes the repeated word. Indeed
the inverse of gap $w$ sends any odd rational $y$ with odd
denominator to $(2^w y-1)/q$ and enforces precisely this gap.
Following the same $r$ copies as the fixed point is equivalent
to congruence to it modulo $2^{rA+1}$. The inverse steps
multiply differences by $2^{rA}/q^{rk}$ and the terminal
values must be odd. Conversely, a perturbation divisible by
$2^{rA+1}$ gives an even perturbation of the terminal state,
so the same inverse steps apply.

Choose an integer $r\ge2$ large enough that $M=2^{rA+1}>2|D|P$.
For $D>0$, coprimality of $D$ and $P$ gives an odd
$0<d\le 2D$ with $dP\equiv M\bmod D$. For $D<0$ we have
$q=3,k=1,D=-1,P=1$, so take $d=M+1$.
Then $X_0=(M-dP)/D$ is positive odd and coprime to $d$.
The congruence with the fixed point holds with exact
valuation $rA+1$. The next gap cannot also match since
it would require at least one more bit. At $i=0,j=k$ the
two copies of $(r-1)k$ gaps have $B=(r-1)A$ and
$2^A(X_k-X_0)=M$, giving equality.

On a nonrepeating orbit put $C=|X_0|+|cd|/(q-2)$.
Iteration of $|X_{i+1}|\le(q|X_i|+|cd|)/2$ gives
$|X_i|\le C(q/2)^i$. Since $B\ge t$,
$$
 2^{t+1}\le |X_j-X_i|\le2C(q/2)^j,\qquad
                  1+t/j\le\log_2 q+(\log_2 C)/j.             \tag{1}
$$

## Ordinary positive starts

Take $q=3,c=d=1$ and $X_0=x>1$ odd. Suppose the first
$2m+1$ gaps pass the two-row test. By the converse two of
the $m+2$ length-$m$ factors agree, at $i<j\le m+1$.
Positivity and $X_{s+1}+1\le3(X_s+1)/2$ give
$$
 |X_j-X_i|<\max(X_i,X_j)+1\le(x+1)(3/2)^{m+1}
                                      \le2^{m+1}
$$
by the stated hypothesis. Therefore $X_i=X_j$.

Write $k=j-i$. The least odd return period $K$ from $i$
divides $k$. At least $k+m\ge2k-1$ gaps from $i$ lie in
the tested prefix. They contain each cyclic factor of
length below $K$ at every phase. Full laps add a fixed sum,
so cyclic factors are balanced at every length.

If all gaps are at least 2, strict descent above 1 leaves
only the cycle at 1. Its first entrance from above 1 has
$3y+1=2^g$ for odd $y>1$. Here $g$ is even and at least 4.
The tested prefix also contains a following gap 2, which is
impossible by balance. All gaps 1 give strict growth. Thus a
remaining cycle would use both 1 and 2 and no other gaps.

We give the exchange argument of L8151. Write $p$ for the
number of twos in a lap. Cyclic counts over any length $u$
are floors or ceilings of $up/K$ by balance and averaging.
Rotate to maximize the cumulative count minus its linear
trend at the starting phase. Every following prefix count
is then $\lfloor up/K\rfloor$. We have $\gcd(p,K)=1$.
Otherwise the gaps would repeat with a shorter period, and
the affine map over that period, being strictly increasing,
cannot have a periodic point of period greater than one.

The rotations give all phases $j/K$. Changing phase 0 to
$1/K$ increases exactly one interior prefix count, swapping
two adjacent unequal gaps. Rotate both lists to put the swap
first. A list $w$ in either rotation has
$$
 (2^{K+p}-3^K)X=\sum_{s=0}^{K-1}3^{K-1-s}2^{\sum_{h<s}w_h}
$$
at its starting state $X$. The right sides differ in absolute
value by $2\cdot3^{K-2}$. Their positive common divisor
$2^{K+p}-3^K$ is prime to six and must be 1. But
$2^{K+p}=3^K+1$ is impossible modulo eight for $K\ge2$
and $p\ge1$. This proves the witness.

## Application to Sturmian gaps

Consider an irrational $0<\alpha<1$, any phase $\rho$,
and gaps obtained by replacing the two values of
$$
 \lfloor(i+1)\alpha+\rho\rfloor-\lfloor i\alpha+\rho\rfloor
$$
by distinct positive integers. Ceilings work as well.
This word is not eventually periodic since the frequency
of symbol 1 before replacement is irrational. We show
directly that it cannot occur as a tail on the odd rational
map above with $q=3$ or $5$. Restart at the beginning of that
tail. The orbit cannot repeat. For $q=3$, at most $m+1$
length-$m$ factors are available by the phase cut argument.
A repeat at $i<j\le m+1$ violates (1) for large $m$.

For $q=5$ the following elementary argument finds longer
matches relative to their delay. We give the details since
the preceding pigeonhole bound alone is insufficient.
Put $c_0=45/34$ and $R=77/25$. Direct multiplication gives
$$
 5^{34}<2^{79},\qquad c_0(1+c_0)<R,\qquad (c_0-1)R<1 .
$$
Thus if a substring of length $t$ at $i$ recurs at $j>i$,
then $t\le c_0 j+O(1)$ by (1). The constant depends only
on the fixed orbit.

### Two consecutive shifts

Start with $(u,p)=(1,0)$ and $(v,r)=(\lfloor1/\alpha\rfloor,1)$.
Write $u\alpha-p=\sigma a$, $v\alpha-r=-\sigma b$ with
$\sigma=\pm1$ and $a>b>0$. At each stage replace this pair by
$$
                (v,r),\quad (u,p)+\lfloor a/b\rfloor(v,r).
$$
This replaces $a,b$ by $b,a-\lfloor a/b\rfloor b$ and reverses
the sign. Irrationality keeps the remainder nonzero, the
determinant stays $\pm1$, and the shifts grow unboundedly.
In particular $av+bu=1$ and we may take $u<v$ and
$a+b<1/2$ throughout the remaining stages.

For positive $h$ call $\sigma(h\alpha-l)$ a displacement,
with $l$ any integer. We need three spacing facts.
$$
\begin{array}{c|c}
\text{displacement in}&\text{necessary lower bound}\\ \hline
(0,a+b)&h\ge u\\
(-a-b,0)&h\ge v\\
(-b,a)&h\ge u+v
\end{array}                                                   \tag{2}
$$
Indeed write $(h,l)=A(u,p)+B(v,r)$ in the integer basis.
The displacement is $Aa-Bb$. Coefficients of strictly
opposite signs give magnitude at least $a+b$. Otherwise
$h>0$ forces $A,B\ge0$. A positive displacement requires
$A>0$, a negative one $B>0$, and the last interval requires
both positive.

### First visits to the two arcs

On the circle orient the phase as $y_i=\sigma(i\alpha+\rho)$
modulo one. In this orientation the shift $u$ moves it by $a$,
and $v$ by $-b$. The difference
$\lfloor(i+u)\alpha+\rho\rfloor-\lfloor i\alpha+\rho\rfloor$
equals $p$ except on the arc $I_u$ from $-a$ to 0.
The corresponding difference at shift $v$ equals $r$ except
on $I_v$ from 0 to $b$. For floors and $\sigma=1$ the arcs
are $[-a,0)$ and $[0,b)$. For ceilings reverse the endpoint
choices. Reversing $\sigma$ also reverses the endpoint
choices. Consequently the two arcs always follow the same
half-open convention, and reorienting at the next stage
leaves the exceptional dates for the shared shift unchanged.

Let $t_u,t_v$ be the first visit indices starting at zero.
Visits to each arc recur infinitely often. Otherwise the
corresponding floor or ceiling difference would be constant
eventually and the letters would then be periodic by subtraction.
Before the first visit at shift $u$, consecutive differences
give at least $t_u-1$ matching letters at starts $0,u$, so
$$
                         t_u\le c_0 u+O(1).
$$
If $H$ is the gap from $t_u$ to the next visit to $I_u$,
the same subtraction between visits gives at least $H-2$
matching letters at starts $t_u+1,t_u+1+u$. The displacement
between the visits lies in $(-a,a)$, so (2) gives $H\ge v$.
We obtain
$$
        v\le H\le c_0(u+t_u)+O(1)\le c_0(1+c_0)u+O(1).
$$
Thus $v/u<R$ eventually. Since the recurrence adds a positive
multiple of $u$ to the preceding denominator, also
$v/u>1+1/R>c_0$ eventually.

A visit to $I_v$ before $t_u$ would require
$t_u-t_v\ge v$ by (2), since the displacement to $I_u$
is strictly between $-a-b$ and 0. This contradicts the last
ratio bound for large $u$. The arcs are disjoint. The opposite
order gives $t_v-t_u\ge u$. Now $y_{t_v-u}$ belongs to the
translate $I_v-a$ inside $I_u$, since $b<a$. If it were
a later visit than $t_u$, then $t_v\ge u+v$. This violates
$t_v\le c_0v+O(1)$ since $(c_0-1)R<1$. We conclude that
$$
                           t_v=t_u+u.                           \tag{3}
$$

At $t_u$ the phase therefore lies in the arc from $-a$ to
$b-a$ with the same endpoint convention as $I_u$.
The next visit to $I_u$ has displacement strictly between
$-b$ and $a$. Thus $H\ge u+v$ by (2), and now $v/u<R-1$
eventually. A multiplier of at least two in the denominator
recurrence would give $v/u>2+1/R>R-1$. Hence every late
successive pair is followed by $(v,u+v)$ in the denominator
sequence. By (3) the difference $t_u-v$ is then constant
throughout the tail. This contradicts $t_u\le c_0u+O(1)$
and $v/u>1+1/R>c_0$, proving the exclusion.
