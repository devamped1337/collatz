---
name: theory/g0_cycles/L15532_convexity_near_odd_spread_four/_proof
desc: |
  A congruence prevents a negative difference from turning
  positive. Separation of the exceptional ranks handles zero.
  Increasing gaps then let short records of mark differences
  determine the starting rank.
tags: []
sources: []
created: 2026-12-26T11:34:20Z
updated: 2026-12-26T11:34:20Z
---

# theory/g0_cycles/L15532_convexity_near_odd_spread_four/_proof

***

Use the notation of [L15532](_index.md). The only imported estimate
is the two-sided bound of
[[theory/g0_cycles/L14700_two_sided_log_bound/_index|L14700]].
Write $\log=\log_2$ and $\theta=\log 3$. We use
$$
 \|q\theta\|\gg q^{-\tau}\qquad(q=1,2,\ldots),\qquad 1<\tau<b,       \tag{1}
$$
where $\|\cdot\|$ denotes distance to the nearest integer. Take
$\tau=79/19$ by part (a) of that bound. For $b=5$, part (b)
with $\tau=25/6$ suffices.

## 1. The rotation and its error

For large $P$ we have $R<5$. Thus $M$ tends to infinity since the
$P$ sites are distinct in $[M,5M]$. Multiplying $2^{e(x)}Sx=3x+1$
around the cycle gives
$$
 \eta=A-P\theta=\sum_x\log(1+1/(3x))\asymp P/M.                    \tag{2}
$$
By (1), $\eta\ge\|P\theta\|\gg P^{-\tau}$, so $M\ll P^{1+\tau}$.

We also need $\eta$ to tend to zero faster than any inverse
power of $\log P$. Follow the shortcut map, halving at even
sites and taking $(3x+1)/2$ at odd sites. The shortcut image of
an odd site is at most $(15M+1)/2\le8M$. Every string of halvings
ends at an odd site, so all shortcut sites lie in $[M,8M]$.
Take $d=\lfloor\log M\rfloor$ shortcut steps from each odd site.
If $t$ steps start at odd sites, the logarithm of the final to
initial ratio is
$$
 t\theta-d+O(d/M)=O(1).
$$
Each parity word determines the initial residue modulo $2^d$.
Indeed, $2^d$ times the endpoint is $3^t$ times the start plus
a constant depending only on the word. Each residue accounts
for $O(1)$ starts. For the binary entropy
$H_2(p)=-p\log p-(1-p)\log(1-p)$,
$$
 \binom dt\le 2^{d H_2(t/d)}
$$
by the binomial theorem with probabilities $t/d$ and $1-t/d$.
There are $O(1)$ possible $t$, and $H_2(1/\theta)<1$ since
$1/\theta>1/2$. Hence $P\ll M^\sigma$ for a fixed $\sigma<1$
and $\eta=O(P^{-\delta})$ for some $\delta>0$.

The ordered lifts $Y(j)=a(j)x$ in $[4M,8M)$ are distinct by
their odd parts. Here $0\le j<P$, each mark $a(j)$ is $1,2$
or $4$, and $Y(0)=4M$. The numbers $3Y(j)+a(j)$ strictly
increase. They cannot decrease since the lifts are integers
and the marks differ by at most three. Equality would give
the same odd successor at two sites. They lie in $(12M,24M)$,
since a lift $8M-1$ would have mark one.

The numerator $3Y(j)+a(j)=a(j)2^{e(x)}Sx$ is a power of
two times the successor. To put it in $[4M,8M)$, divide by
four at values at least $16M$ and by two below $16M$. The first
group of outputs lies below $6M$ and the second above $6M$. Each group
preserves the input order. If there are $s$ divisions by four,
the successor rank is $j'=(j+s)\bmod P$ and the division
exponent is
$$
 f(j)=1+\lfloor(j+s)/P\rfloor.
$$
Since $f(j)=e(x)+\log a(j)-\log a(j')$, summation gives
$P+s=A$. Transitivity gives $\gcd(s,P)=\gcd(A,P)=1$.
Put $\gamma=s/P=\theta-1+\eta/P$.

Extend $a$ and $Y$ by doubling on translation by $P$. Then
$2Y(j+s)=3Y(j)+a(j)$ holds at every integer index. Thus for
a base rank $0\le j<P$ and every integer offset $r$,
$$
 2^{f(j)}Y(j'+r)=3Y(j+r)+a(j+r).                                \tag{3}
$$
The exponent is that of the base rank even if an offset crosses
the end of the list. We use integrality only with $r\ge0$.

The periodic function $\log(Y(j)/(4M))-j/P$ starts at zero and
changes by $\log(1+1/(3x))-\eta/P$ along a rotation step. On
any initial segment of the orbit from rank zero of length at
most $P$, the partial sums of the two terms being subtracted
are both in $[0,\eta]$. Consequently
$$
 \left|\log\frac{Y(j)}{4M}-\frac jP\right|\le\eta.               \tag{4}
$$

## 2. Exceptional ranks and zeros

Put $H=\lfloor P/(\log P)^b\rfloor$. Call a base rank $j$
exceptional if $j+H\ge P$ or if there is a mark one between
$j$ and $\min(j+H,P-1)$ inclusive. All other ranks are ordinary.
A mark one requires $Y(j)\le RM$, so (4) puts its phase $j/P$
at most $\log(R/4)+\eta\ll(\log P)^{-b}$. Thus the exceptional
phases lie in one arc about zero of length $O((\log P)^{-b})$.

Set $n=\lceil\log_3(32M)\rceil=O(\log P)$. Two exceptional
visits separated by $q$ rotation steps with $1\le q\le n$
would give
$$
 \|q\theta\|\le\|q\gamma\|+q\eta/P\ll(\log P)^{-b},
$$
contradicting (1) since $b>\tau$. In particular all $n$
immediate predecessors of an exceptional visit are ordinary.

Fix integers $0<h<k\le H$ and write
$$
 D_j=Y(j+k)-2Y(j+h)+Y(j),\qquad B_j=a(j+k)-2a(j+h)+a(j).
$$
Subtracting in (3) gives
$$
                 2^{f(j)}D_{j'}=3D_j+B_j.                       \tag{5}
$$
At an ordinary $j$, $B_j\in\{-4,-2,0,2,4\}$. If $D_{j'}=0$
then $3\mid B_j$, so $B_j=D_j=0$. All three marks agree, since
an arithmetic progression in $\{2,4\}$ is constant. If a zero
has $n$ ordinary predecessors, the gap $Y(j+h)-Y(j)$ evolves
at each of those steps by multiplication by $3/2^{f(j)}$.
The terminal gap is therefore divisible by $3^n$, yet it is
positive and less than $16M$.

It follows that no exceptional rank is a zero. Every zero is
among the first $n$ forward translates of the exceptional ranks.
These translates cover $O(P(\log P)^{1-b})$ ranks in total.
The covering set works simultaneously for all $h,k$ in range.

## 3. Propagation of the sign

Suppose first that $D_j<0$ at a base rank. If $j+k<P$ and
$B_j\le4$, the right hand side of (5) is at most one and
even. The only larger $B_j$ is six, with marks $4,1,4$ in
order. In this case $D_j$ is even, so $3D_j+B_j\le0$.

If $j+k\ge P$, the entries of the triple before $P$ are near
the end of the list and have mark two or four by (4). Those
at or beyond $P$ have doubled marks in $\{2,4,8\}$. Hence $D_j$
is even and $B_j\le4-2\cdot2+8=8$. We have $f(j)=2$ since
$j\ge P-H$ and $s/P\to\theta-1>1/2$. The right hand side of
(5) is at most two and divisible by four. Again $D_{j'}\le0$.

If $D_j=0$ the rank is ordinary. The endpoint marks agree
because their lifts sum to a multiple of four and mark two
means residue two modulo four. A positive $B_j$ would now
require marks $4,2,4$. The endpoints are both four modulo
eight, whereas twice the middle lift is four modulo eight.
This rules out equality. Thus $D_j\le0$ implies $D_{j'}\le0$.

The rotation is transitive, so either every $D_j$ is positive
or every $D_j$ is nonpositive. With $\lambda=2^{1/P}$,
periodicity of $\lambda^{-j}Y(j)$ gives
$$
 \sum_{j=0}^{P-1}\lambda^{-j}D_j
   =(1+\lambda^k-2\lambda^h)\sum_{j=0}^{P-1}\lambda^{-j}Y(j).
$$
The left side has magnitude at least $(P-o(P))/2$ by the
zero count and integrality. The last sum is at most $8MP$.
This proves the uniform separation and selects the sign.
Translation by whole laps scales the differences by positive
factors, so the conclusion holds on all of $\mathbb Z$. For
$h=1$, $k=2$ the sign is positive since $(\lambda-1)^2>0$.

## 4. Recovering the starting rank

The gaps $E_j=Y(j+1)-Y(j)$ strictly increase, with $E_P=2E_0$
and $\sum_{j=0}^{P-1} E_j=4M$. Thus $2M/P<E_j<8M/P$ throughout
the base lap. Take
$$
 L=\lceil\log P\rceil,\qquad t=\lceil\log_3(16LM/P)\rceil.
$$
We have $L\le H$, $t\to\infty$, and $t=O(\log P)$. Discard
ranks with any exceptional visit among the first $t$ rotation
dates, counting the initial date. This loses at most
$O(tP/(\log P)^b)=o(P)$ ranks.

Choose $J$ uniformly among the remaining ranks. Independently
of $J$, draw two uniform offsets $U,V$ with replacement from
$\{0,\ldots,L-1\}$. With $J_i=(J+is)\bmod P$, record
$$
 F_i=f(J_i),\qquad Z_i=a(J_i+U)-a(J_i+V)\qquad(0\le i<t).
$$
Write $F,Z$ for the two lists. For $1\le r\le t$,
$$
 \sum_{i<r} F_i=r+\lfloor(J+rs)/P\rfloor.
$$
Each floor jumps at most once as $J$ runs along the base
lap, so $F$ has at most $t+1$ possibilities.

Given $F$ and **both values** of the offsets with $U\ne V$,
$Z$ determines $J$. Indeed, two equal records imply that
the initial differences $Y(J+U)-Y(J+V)$ agree modulo
$2^{\sum F_i}$ by iterating (3), subtracting, and cancelling
$3^t$. The terminal lifts are integral even if the terminal
rank is exceptional. The modulus exceeds $3^t/2\ge8LM/P$ by
the floor formula and $1+\gamma>\theta$. The initial
differences have fixed sign and magnitude below $8LM/P$, so
they agree exactly. For fixed distinct offsets this difference
is strictly monotone in $J$ by the increase of the gaps.

Write $\mathcal H$ for entropy in bits. When $U=V$, the record
$Z$ is constant. Otherwise the preceding recovery and independence
of the offsets from $(J,F)$ give
$$
 \begin{aligned}
 \mathcal H(Z\mid F)
   &\ge\mathcal H(Z\mid F,U,V)=(1-1/L)\mathcal H(J\mid F)\\
   &\ge (1-1/L)\big(\log(P-o(P))-\log(t+1)\big)\\
   &\ge\log P-\log\log P-O(1).
 \end{aligned}                                                   \tag{6}
$$

## 5. Entropy of the differences

If $F_i=1$ and $i+1<t$, group dates $i$ and $i+1$ as a pair.
These pairs are disjoint since $\gamma>1/2$. If a column
has mark four on the first date, its next lift is
$(3\cdot4x+4)/2$ for odd $x$, divisible by four. The next date
is ordinary and so its mark must also be four. Thus a column
has at most three possible letters on a pair, namely
$(2,2),(2,4),(4,4)$, and two on a single date.

Condition first on $J$. At each such block the two letters
sampled by $U,V$ are independent with the same distribution.
For an alphabet of size $q$ their collision probability is
at least $1/q$ by Cauchy–Schwarz. Averaging over $J$ given
$F$ preserves this bound. The corresponding block of $Z$
has probability at least $1/q$ at zero and at most $q(q-1)$
other possible values. Its entropy is at most
$(2-1/q)\log q$. Indeed at fixed mass at zero, equalize the
other masses, then move towards uniformity as far as permitted.
This gives mass $1/q$ at zero and $1/q^2$ at each other value.

By the floor formula $\sum F_i=t\theta+O(1)$ uniformly, using
$t\eta/P=O(1)$. Thus there are $(2-\theta)t+O(1)$ pairs and
$(2\theta-3)t+O(1)$ singles. Conditional subadditivity gives
$$
 \mathcal H(Z\mid F)\le Ct+O(1),\qquad
 C=(2-\theta)\frac{5\theta}{3}+(2\theta-3)\frac32 .
$$
No independence across dates is assumed. Since
$\theta t=\log M-\log P+\log\log P+O(1)$, (6) yields
$$
      M\gg (P/\log P)^{1+\rho},\qquad \rho=\theta/C.             \tag{7}
$$
For the numerical bounds on $1+\rho$ take $x=2,3$ and
$u=(x-1)/(x+1)$. Expansion and a geometric tail give
$$
 0<\ln x-2\sum_{i=0}^{15}\frac{u^{2i+1}}{2i+1}
      \le\frac{2u^{33}}{33(1-u^2)}.
$$
Substituting these rational intervals first into $\theta$ and
then into the positive factors of $C$ gives
$2.172958<1+\rho<2.172959$, as checked in the
[evidence](evidence/_index.md).

## 6. Equal differences in a short arc

Fix an arc $j,\ldots,j+W$, with $1\le W=o(P)$. Move $j$ to
the base lap by translating the arc by whole laps, scaling the
target difference accordingly. Uniformly over $0\le i\le W$,
(4) gives
$$
           Y(j+i)=4M\lambda^{j+i}+O(P),
$$
since $M\eta=O(P)$ and $\lambda^{j+i}$ is bounded. This also
covers an arc across the seam.

Reverse the pairs if necessary so the target difference is
positive. A given length can occur only once, since the sum
of any fixed number of consecutive gaps increases strictly
with the starting rank. If there are representations, let
$h,\ell$ be their largest and smallest lengths. The first
possible interval of length $h$ gives at most the difference
on the last possible interval of length $\ell$. Dividing
by $4M\lambda^j$ yields
$$
 \lambda^h-1\le\lambda^{W-\ell}(\lambda^\ell-1)+O(P/M).
$$
Subtract $\lambda^\ell-1$ and use the mean value theorem to get
$$
 \begin{aligned}
 (h-\ell)\frac{\ln2}{P}
  &\le (\lambda^{W-\ell}-1)(\lambda^\ell-1)+O(P/M)\\
  &\le (\ln2)^2(1+O(W/P))\frac{\ell(W-\ell)}{P^2}+O(P/M).
 \end{aligned}
$$
There are at most $1+h-\ell$ lengths and $\ell(W-\ell)\le W^2/4$.
This proves the multiplicity bound. By (7), $P^2/M=o(1)$,
so for $W\le c\sqrt P$ with fixed $c<2/\sqrt{\ln2}$ the
bound is strictly below two for large $P$. An equality of sums
from different unordered pairs, including repeated summands,
would give two different representations of a nonzero
difference by moving one term on each side.

## 7. The possible periods

By (2) and (7) the reduced fraction $A/P$ satisfies
$$
   0<A/P-\theta\asymp 1/M\ll (\log P/P)^{1+\rho}=o(P^{-2}).
$$
For distinct such periods $P<P'$ the two upper approximations
are distinct and their distance is at least $1/(PP')$. Both
errors are $O((\log P/P)^{1+\rho})$. This proves
$P'\gg P^\rho/(\log P)^{1+\rho}$. Eventually $\log P'$ exceeds
$\log P$ by a factor bounded away from one, so there are
$O(\log\log X)$ distinct periods through $X$.

For completeness, take consecutive simple continued fraction
convergents $p/q,p'/q'$ of $\theta$ with $q\le P<q'$. Their
columns form an integer basis, since the recurrence adding
the preceding column to a partial quotient times the current
one reverses the determinant sign, starting from the two unit
vectors. Their errors $p-q\theta,p'-q'\theta$ have opposite
signs, since inserting the remaining tail gives
$$
           \theta=\frac{p'+v p}{q'+v q},\qquad 0<v<1.
$$
Here $v$ is the reciprocal of the complete quotient after
$p'/q'$, and $\theta$ is irrational since $2$ and $3$ have
no common positive power.

If $A/P\ne p/q$, both coefficients of $(A,P)$ in this basis
must be nonzero and of opposite signs by $0<P<q'$. Hence
$|A-P\theta|\ge |p-q\theta|$. This contradicts
$$
  1\le |Aq-Pp|\le(q+P)|A-P\theta|=o(1).
$$
Thus $A/P=p/q$ and $P=q$. The tail formula now gives
$|A/P-\theta|=1/(P(q'+vP))$, so $q'\asymp M/P$ by (2)
and (7). As $q'/P\to\infty$, the next partial quotient is
of order $q'/P\asymp M/P^2$ by the same recurrence.
