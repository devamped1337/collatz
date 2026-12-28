---
name: theory/models_computation/tao_power_rate/L15768_three_blocks_of_binary_digits/_proof
desc: |
  An isolated interior group fills a row modulo a power
  of two. Compress the gaps at budget five and check
  the remaining translated inputs by lifting through
  a fixed prefix.
created: 2026-12-27T09:59:25Z
updated: 2026-12-27T09:59:25Z
---

# theory/models_computation/tao_power_rate/L15768_three_blocks_of_binary_digits/_proof

***

We prove the [[theory/models_computation/tao_power_rate/L15768_three_blocks_of_binary_digits/_index|binary support and product bounds]].

## 1. The support test

Suppose $K_n(R)\le B$ for a nonnegative integer $B$,
with minimizing cut $q$. Row zero gives at most $B$
ones. Take
$$
 h=B+3,\quad M=2^{h-2},\quad W=3M+h,\quad
 H=\max(M^2,(B+4)W).
$$
If $J<M$ the first interval covers the display. Otherwise
sort the one positions together with $0,q,n$, and group
adjacent entries with gap at most $W$ transitively.
Each group has diameter at most $(B+2)W$.

Suppose a group contains none of $0,q,n$. At its least
position $p$, write $R=2^p v+r$ with $v$ odd and
$0\le r<2^{p-W}$. For $0\le j<M$ we have $a^j<2^{3M}$,
so the lower part cannot carry to $p$. Positions
$[p,p+h)$ give the low $h$ bits of $a^j v$. They are
inside the display and outside both removed intervals
because the distances to all three distinguished points
exceed $W$.

The order of $a$ modulo $2^h$ is $M$. Indeed,
$v_2(a^2-1)=3$ and each subsequent squaring adds one
to the valuation, with $a$ of order two modulo eight.
The $M$ residues of $a^jv$ occupy just two odd classes
modulo eight, hence fill all lifts of those classes.
One sets all bits from position three through $h-1$,
so together with the units bit has at least $h-2>B$
ones. This contradicts the cost. Every group therefore
contains a distinguished point. The two end groups fit
in the end intervals, and any remaining group fits an
interval starting at its first position. This proves (2).

Conversely, split the support disjointly among the three
intervals in (2). After multiplying by $a^j$, the first
and middle summands each have at most $H+1$ visible
positions above their own removed interval, since
$a^j<2^{l_j+1}$. The last has at most $H$ positions
inside the display. Each of two binary additions can
bring at most one carry into each of the at most two
visible intervals. Within an interval the number of
ones in a sum is at most the two input counts plus the
incoming carry. Thus $K_n(R)\le3H+6$ even with overlaps.

The half-circle event reads bit $i$, with probability
at most $(K_n+2l_J)/n$. At most $k(K_n+2l_J)$ positions
per row have a one among the $k$ bits ending at that
position, padding negative indices by zero. At all
others the circle reading is at most $2^{-k}$. First
let $n$ grow and then $k$ grow. This proves (a). Weak
convergence alone would miss the orientation. For
$R=2^n-1$ the displayed digits are those of $-a^j$,
all ones above $l_j$, so the circle limit is again zero
but the half-circle frequency tends to one.

## 2. The three intervals at length 1024

Write $J_q(u)$ for the odd count before date $q$.
Identical branches up to that date give
$$
        T^q(u+2^q v)=T^q u+3^{J_q(u)}v.                         \tag{5}
$$
Consequently the first $q$ departures depend, as to
parity, only on the residue modulo $2^q$.

Allow all nine top digits and charge nine odd departures.
The input modulo $2^{1015}$ is
$u+2^q v\bmod 2^{1015}$ with $0\le u,v<512$ and
$0\le q\le1015$ by (2), assigning overlapping bits
only once. A higher cut needs only $v=0$. Group all
$(u,q)$ by $(x,j)=(T^q u,J_q(u))$. By (5) the count
through 1015 is
$$
                 j+J_{1015-q}(x+3^jv).
$$
Within each group the smallest $q$ maximizes this
quantity for every $v$, since the continuation starts
at the same value.

The [finite calculation](evidence/_index.md) gives 5373
pairs and upper bound 571 over all $5373\cdot512$
continuations. The input $71+295\cdot2^{58}$ attains
571 before the top nine dates. The program uses (5)
on twelve bits at a time, with the exact alternating
tail from a certified entry into $\{1,2\}$. It can
stop any test as soon as charging every remaining
date as odd still gives at most 571. Thus 580 bounds
the full count. Each $m_i$ in (3) is at least three,
and $10^{580}<3^{580}2^{1008}$.

## 3. All displays of cost at most five

There are at most five ones. Outside (2) with $H=9$
there must be two ones in $[9,n-9)$ at distance at
least nine. For $k$ ones at $p_1<\cdots<p_k$ encode
the support by
$$
       (p_1,p_2-p_1,\ldots,p_k-p_{k-1},n-p_k).
$$
Cap all entries except the last at nine and the last
at ten. The interior pair remains interior and separated
in the shorter display. Each distance of at least nine
to the left or between the two positions remains at
least nine. A distance of at least ten to the right
remains at least ten, since any capped internal gap is
followed by at least the final unit.

Keep rows zero through five regardless of the shortened
length. After a one at position $p$ a longer internal
gap deletes columns starting at $p+9$ up to the next
one, excluding that one. The lower part is less than
$2^{p+1}$ and all row powers are at most $243<2^8$.
Thus the deleted columns are zero in every row and
the upper part shifts intact. At the ends clipping
deletes only initial zeros or zeros from $p_k+10$
onwards. Map a cut to the number of retained positions
strictly before it. This nondecreasing map contracts
distances, so every retained bit covered by a removed
interval stays covered by the corresponding interval
from the mapped cut. The six rows still admit one
common cut with cost at most five.

The finite calculation tests every capped list with
first gap in $[0,9]$, internal gaps in $[1,9]$, and
last gap in $[1,10]$, keeping only those outside (2).
The counts at $k=2,3,4,5$ are $1,143,7948,222686$.
The only lists passing all six rows are
$$
 (9,5,1,3,10),\qquad (9,4,1,2,2,10),\qquad (9,4,2,1,2,10).
$$
No internal gap reached the cap. Restoring the ends
therefore gives $R=2^i v$ with $i\ge9$ and
$v=609,689,721$ respectively. The first 1015 steps
from those odd parts have $513,512,506$ odd departures.
After the initial $i$ halvings no more steps than that
are needed. This proves (b).

## 4. The conditional implication

For any positive start $x$ congruent to $R$ modulo
$2^n$, (5) shows that the state at time $i$ agrees
with $T^i R$ modulo $2^{n-i}$. If the trajectory
avoids one, its odd state is at least the adjusted
$m_i$ even when the residue is one. Multiplying the
step ratios gives
$$
                       P_n(R)\ge 2^n T^n(x)/x.
$$
A positive orbit missing one has a least site $x$.
Restart there. Every prefix then gives $P_n\ge2^n$,
while $R=x\bmod 2^n$ has bounded binary length, hence
bounded cost by (a). This contradicts the proposed
unbounded limsup. The finite lower bound follows from
(b). The strict inequality matters because equality
is included among the competitors.

## 5. A comparison with logarithmic stopping time

For every $h\ge4$ put $k=2^h$ and start at $2^k+1$.
Assign $8k$ successive odd steps. At each such $x$
send it to the least odd $y\ge T(x)$ congruent to
$T(x)$ modulo three and to $3+(h\bmod 8)$ modulo 17.
Then $0\le y-T(x)<102$. Each path increases and all
sites are units modulo three. Seeds are two modulo 17,
so no assigned output is a seed. Different tags are
disjoint. Iterating the upper bound on a step gives
$$
 x_i\le(3/2)^{8k}(2^k+206)<2^{10k}\qquad (0\le i\le8k),
$$
using $2^k+206<2^{k+1}$ and $3^8<2^{13}$.
Repeated tags have $k$ separated by a factor at least
256, so even the final outputs meet no other path.

Halve evens, keep $1\mapsto2$, and send $3,5,7,9$
to eight. At every remaining odd input choose the
unique $c\in\{3,9\}$ making $3x+c$ divisible by four.
This defines a map with odd offsets in $[-11,203]$.
At an unassigned odd $x\ge11$ the next odd site is
a multiple of three at most $(3x+9)/4<x$. No such
multiple enters an assigned path. This contraction
is uniform for $x\ge19$. The number of odd steps
through hitting one is therefore $O(\log(x+1))$
outside the paths after the first unassigned odd step.
The intervening halvings satisfy the same bound by
telescoping logs with bounded growth at odd steps.
On a path at most $8k$ steps precede the unassigned
exit, whose log size is at most $10k$, while
$k\le\log x$ at any starting site on it. Initial
halvings also cost at most $\log x$.

For every large $n$ choose $2k\le n<4k$ with $k$
a power of two. From $2^k+1$ the first $n$ steps
are all odd, so (4) gives $P\ge3^n$. The input fits
(2) with $H=1$. Small lengths also have all-odd
paths by taking a longer assignment. This proves
bounded cost in (4) and completes (c).
