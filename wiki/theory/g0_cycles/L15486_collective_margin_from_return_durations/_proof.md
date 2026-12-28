---
name: theory/g0_cycles/L15486_collective_margin_from_return_durations/_proof
desc: |
  Count odd images using minimum return times under a
  lower bound at every intermediate return. A dyadic
  endpoint bound saves residue classes near the last
  admissible duration. Integrate the resulting counts.
created: 2026-12-26T08:37:50Z
updated: 2026-12-26T08:37:50Z
---

# theory/g0_cycles/L15486_collective_margin_from_return_durations/_proof

***

This proves the [collective margin bounds](_index.md).
It uses L13496 (a) above the grid and L14485 or (H71) to
apply a floor to all the nontrivial cycles. The
[finite calculation](evidence/_index.md) uses integers.

## 1. The sum to bound

Fix $f\in\{40,71\}$, write $D=2^f$, and let $Q$ consist of
the odd sites of positive shortcut cycles whose entire orbit
is above $D$. Every such cycle has an odd site since repeated
halving strictly decreases a positive even integer. With
$T(2v)=v$ and $T(2v+1)=3v+2$, the odd return
$$
 Sx=(3x+1)2^{-g(x)},\qquad g(x)=v_2(3x+1)
$$
takes $g(x)$ shortcut steps and permutes $Q$. Every member of
$Q$ is prime to three since it is the image of an odd return.

For each cycle $C$ of least period $n$ with $K$ odd sites,
multiply the ratios $T(x)/x$ over the cycle. With
$\theta=\log_2 3$ this gives
$$
 0<(n-K\theta)\ln2
   =\sum_{x\in C\cap Q}\ln\left(1+\frac1{3x}\right)
   \le\frac13\sum_{x\in C\cap Q}\frac1x
 \qquad(C\in\mathcal A_f).
$$
Here $\mathcal A_f$ denotes the family defining $Q$. Its
cycles are disjoint. Write $W(V)=\#(Q\cap[1,V])$.
Integrating each point's contribution, with nonnegative
terms, gives
$$
 \sum_{x\in Q}\frac1x=\int_D^\infty\frac{W(V)}{V^2}\,dV.
 \tag{1}
$$
By [[theory/g0_cycles/L13496_collective_cycle_margin/_index|L13496 (a)]],
$W(V)\le10V^{19/20}$ for $V\ge1$ since this bounds the count
even including the even sites and the other nontrivial
cycles. The integral from $2^{360}$ onward is at most
$200\cdot 2^{-18}$. This tail includes contributions from
sites below $2^{360}$ too.

## 2. Admissible residues

For integers $a,V$ with $f\le a<360$ and
$2^a<V\le2^{a+1}$ put $B=2^{a+1}/D$ and $c=1+2^{-20}$.
For $x\in Q$ with $x\le V$ let $H_i$ be the total duration
of the first $i$ odd returns. For $1\le i\le250$,
$$
 D<S^i x
 =\frac{3^i x}{2^{H_i}}
   \prod_{r=0}^{i-1}\left(1+\frac{1}{3 S^r x}\right)
 \le\frac{c3^i V}{2^{H_i}}.
$$
Indeed $t=250/(3D)$ satisfies $\exp(t)\le1/(1-t)<c$.
This remains true over several laps. Hence
$$
 H_i\le b_i=\lfloor\log_2(c3^i B)\rfloor.                 \tag{2}
$$

At depth $i$ retain only the class of the terminal site
modulo $3^{i+1}$. Work with units and begin with both
possible units modulo three at cost zero. From a class
$u\bmod 3^i$ at depth $i-1$ allow any last gap $g\ge1$.
It gives
$$
 y\equiv(3u+1)2^{-g}\pmod{3^{i+1}}.                      \tag{3}
$$
The cost increases by $g$. Require (2) at every depth,
apart from the explicit relaxation below. Each actual path
satisfies these modular tests. Keeping only the least cost
at any class suffices, because the next congruence sees
only the class and all tests on costs are upper bounds.

If $a-f<7$, use $d=10$ and compute the least costs exactly
with (2) through depth $d$. Otherwise use $d=14$ and omit
(2) through $d$. This relaxation permits a single starting
table for all these octaves, even those with very large $B$.
For either choice, impose (2) again for all $i>d$.

In the unrestricted table every minimum at depth $i$ is
at most $4i$. For a unit $y$, exactly two gaps among
$1,2,3,4$ give $2^g y\equiv1\bmod3$. The gaps differ by
two, so at most one gives $2^g y\equiv1\bmod9$. For the
other choice $(2^g y-1)/3$ gives a predecessor unit modulo
$3^i$. Induct from depth zero. Thus in computing an
unrestricted row one can stop at total cost $4i$.

The forward computation tries increasing $g$ from each $u$,
up to the allowed cost. It stops as soon as a class $y$
already has an equal or smaller cost. To see this, suppose
the earlier predecessors have supplied their exact combined
minima. A competing path to $y$ from them can extend its
last gap by any $k\ge0$ to reach $2^{-k}y$ at no higher
cost than extending the current path by $k$. This changes
only the last cost test, and whenever the current extension
passes it the competitor passes too. A collision with the
same predecessor is a repeat under multiplication by
$2^{-1}$ and can only revisit earlier classes. This proves
the stopping rule by induction over the predecessors.

## 3. Cumulative upper bounds

Take $F_d(t)$ equal to the number of terminal classes of
minimum cost at most $t$, with unavailable classes omitted.
For $i>d$ and integers $t\ge0$ set
$$
 F_i(t)=\min\left(2\cdot3^i,\,
      \sum_{r=0}^{\min(t,b_i)-1}F_{i-1}(r)\right).
 \tag{4}
$$
An empty sum is zero. This bounds the number at depth $i$
with minimum at most $t$. For each last gap $g$ the
predecessor has minimum at most $\min(t,b_i)-g$ and fixes
the terminal class by (3). Sum over positive $g$ and use
the total number of units to cap the sum. Each row is
constant after its final cost limit.

At terminal depth $d<j\le250$ let $c_h=F_j(h)-F_j(h-1)$
for $h\ge1$. These increments need not bound the count at
each exact cost. For nonnegative decreasing weights $m_h$
of finite support, the sum over available classes of the
weight at their minimum cost is bounded by
$$
 \sum_{h\ge1} F_j(h)(m_h-m_{h+1})=\sum_{h\ge1}c_h m_h.
$$
Indeed the first sum replaces the true cumulative counts
by upper bounds, and $F_j(0)=0$.

## 4. Two endpoint bounds

Set $q=3^j$. For the actual terminal point $y=S^j x$ let
$h$ be the minimum cost of its class. Then $h\le H_j$.
Combining the size estimate before (2) with the dyadic bound gives
$$
 y\le q\min\left(\frac{cV}{2^h},\left\lceil\frac V{2^h}\right\rceil\right)
       =Y_h.                                                 \tag{5}
$$

For the ceiling term put $r=H_j$ and write $x=A2^r+s$
with $0<s<2^r$, using oddness. After $i$ steps of $T$ with
$J_i$ odd departures the value has form
$$
 A2^{r-i}3^{J_i}+w_i,\qquad 0<w_i<2^{r-i}3^{J_i},
 \quad 0\le i\le r.
$$
At $i<r$ the factor $M=2^{r-i}3^{J_i}$ is even. The
parity is that of $w_i$. Halving preserves the strict
bound with $M/2$, and for an odd departure
$(3w_i+1)/2\le(3M-2)/2<3M/2$. At date $r$ this gives
$y/q<A+1=\lceil x/2^r\rceil\le\lceil V/2^h\rceil$.

Take an earlier grid point $D\le U<V$. All images are
distinct because $S^j$ permutes $Q$. Those at most $U$
cost at most $W(U)$. Other images in one class are odd
integers spaced by at least $2\cdot3^{j+1}=6q$ in
$(U,Y_h]$. Thus for
$$
 m_h=\max\left(0,\left\lceil\frac{Y_h-U}{6q}\right\rceil\right)
$$
we obtain
$$
 W(V)\le W(U)+\sum_{h\ge1}c_h m_h.                      \tag{6}
$$
The half-open interval gives the stated ceiling even if
its length is an exact multiple of $6q$. These weights
satisfy the conditions in Section 3 by (5).

Put
$$
 p=\lfloor\log_2(cVq/U)\rfloor,\qquad t=p-6.
$$
For the chosen rows $p\ge6$, and $p\le b_j$ by
$V/U\le B$. The weights vanish for $h>p$. Use (5) exactly
for $t<h\le p$. For $h\le t$, replace $Y_h$ by
$cVq/2^h>U$ and the ceiling by its argument plus one.
Writing $G(0)=0$ and $G(h)=2G(h-1)+c_h$, the resulting
upper bound for this early part of the sum in (6) is
$$
 \frac{cV}{6\cdot 2^t}G(t)
 +\left(1-\frac{U}{6q}\right)F_j(t).                    \tag{7}
$$
Here $G(t)=\sum_{h=1}^t2^{t-h}c_h$. Even when the second
coefficient in (7) is negative, this is an identity for
the sum of the enlarged charges against the increments
of the **same** row $F_j$. The program takes the floor
of (7) plus one.

## 5. Integral certificate

Start at $D$ with bound $w(D)=0$. In each interval
$(2^a,2^{a+1}]$, $f\le a<360$, include the 24 points
$$
 2^a+\lfloor k2^a/24\rfloor,\qquad 1\le k\le24,
$$
and each $6m3^i$ in the interval for $1\le m\le5$ and
$i\ge0$, all indices integral. Process distinct points
$V$ in increasing order.

Start with $w(V)=V$ and minimize it with each right side
of (6), using $w(U)$ and the upper bounds after (6). Try
$j=\lfloor\log_3 V\rfloor-i$ for $i=2,3,4,5$. These depths
are at least 20 since $3^{25}\le2^{40}$ and below 250 since
$2^{360}<3^{250}$. Thus also $p\ge6$ because $V>U$ and
$q\ge3^{20}$. At each $j$ take the candidate cuts
$$
 D,\quad 6mq\ (1\le m\le5),\quad
 \lfloor\lambda V\rfloor\quad
 \left(\lambda\in\left\{\tfrac23,\tfrac12,\tfrac25,
                              \tfrac13,\tfrac14,\tfrac16\right\}\right).
$$
Retain cuts $s$ with $D\le s<V$ and $20s\ge V$. For each
one take $U$ to be the largest grid point at most $s$.
These choices only select valid upper bounds, so induction
gives $W(V)\le w(V)$ at every grid point.

Let $R,V$ range over consecutive grid points, starting at
$R=D$. On $(R,V]$ the count is at most $w(V)$. The exact
integer check in [the program](evidence/main.py) gives
$$
 200\cdot2^{80-18}+
 \sum_{R,V}
   \left\lceil\frac{2^{80}w(V)(V-R)}{VR}\right\rceil
 =
 \begin{cases}
 502332605112959016387345 & f=40,\\
 131927568395074151495538 & f=71.
 \end{cases}
$$
This bounds (1) after division by $2^{80}$. Both values
are strictly below $2^{80}\cdot3(6931/10000)b_f$, with
$b_{40}=1/5$ and $b_{71}=21/400$. Since
$$
 \ln2>2\sum_{k=0}^3\frac{3^{-2k-1}}{2k+1}>\frac{6931}{10000}
$$
by the series for $2\operatorname{arctanh}(1/3)$, the
margin sums in Section 1 are below $b_f$.

## 6. All nontrivial cycles

The descent in
[[theory/g0_cycles/unit_support/L14485_twenty_odd_primes/_index|L14485]]
puts all nontrivial cycles above $2^{40}$, since the power
of two itself halves to one. The analogous statement under
(H71) holds with $2^{71}$. This hypothesis is the reported
coverage in
[[../library/barina_2025_improved_verification_limit/section_6|Section 6 and Table 10 of Barina]].
Compressing each ordinary odd step with the ensuing halving
preserves passage to one.

For either family each cycle has $0<n-K\theta<b_f<1$.
Hence $n=\lceil K\theta\rceil$. For $K\ge1$ the margin
$\lceil K\theta\rceil-K\theta$ is positive since no
positive power of three is a power of two. Summing over
cycles with this odd count and dividing by that margin
gives the claimed multiplicity bound.
