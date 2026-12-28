---
name: theory/models_computation/tao_power_rate/L16111_lag_two_on_integer_paths/_proof
desc: |
  Locate zero tails by a crossing argument. Between common
  ones count both signs exactly and charge negative products
  to the phase drift. Use distinct-site occupation to remove
  the drift allowance on paths without repeats.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16111_lag_two_on_integer_paths/_proof

***

We prove [[theory/models_computation/tao_power_rate/L16111_lag_two_on_integer_paths/_index|L16111]] using elementary bit counts
and the distinct-site bound of
[[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|L14150]].
Write $\theta=\log_2 3$, $c=2-\theta$. The odd part $u_i$ of
$R^i(y)$ evolves by taking the odd part of $3u_i+1$. These
are exactly the successive odd sites of the shortcut path.
The growth ratio of the lift is $3+1/u_i$, so each bit is
zero or one. Two consecutive ones would give a two-step
ratio below eight, impossible.

## 1. Arrival and zero tails

For a current lift value $Y$ of binary length $d$, consider
the first $j\ge1$ with $R^j(Y)\ge3^j 2^d$. The preceding value
$z$ must be divisible by $2^d$. Otherwise the positive gap
$3^{j-1}2^d-z$ is at least $2^{v_2(z)}$, so the next step
cannot cross. Writing $z=k2^d$ gives $1\le k<3^{j-1}$ and
$3k+2^{v_2(k)}\ge3^j$. Checking these integers for $j\le5$
gives exactly
$$
 (j,k,R(k))=(3,8,32),\ (5,64,256),\ (5,80,256).
$$
Three initial zeros force a crossing by step three, since
$R^3(Y)\ge2^{d+5}$. Hence the lift reaches a power of two
within two steps. Five bits with at most one one give
$R^5(Y)\ge 2^{d+8}$ and arrival within five steps.

Conversely if a power is reached after $l\le2$ steps the
floor increment through those steps is $2l$. Indeed the
ending logarithm is an integer, the growth is at least $3^l$,
and $\lceil l\theta\rceil=2l$. At a power the lift quadruples
forever. Thus a row with arrival $h$ first has three consecutive
zeros at $\tau=\max(0,h-2)$ and vanishes from there. If $h$
is infinite take $\tau=\infty$. In particular, a one at date
$i$ requires $h\ge i+3$.

Call a word live if it has no adjacent ones, at least one one
in each triple, and at least two in every five consecutive bits.
Every segment strictly before $\tau$ is live by the preceding
tests. Also the eight bits starting at $j$ are live if $h\ge j+9$,
since the last triple starts at $j+5$ and the last five
at $j+3$.

## 2. Six observations

For clarity, the complete finite calculation uses the following
eight-bit live words, listed in increasing order.
$$
\begin{gathered}
 00101001,\ 00101010,\ 01001010,\ 01010010,\ 01010100,\ 01010101,\\
 10010100,\ 10010101,\ 10100101,\ 10101001,\ 10101010.
\end{gathered}
$$
Generate by starting empty and appending either bit unless
a suffix of length two, three, or five violates a live condition.
Against zero their six absolute products in that order are
$$
\begin{gathered}
 001000,\ 001010,\ 000010,\ 010000,\ 010100,\ 010101,\\
 000100,\ 000101,\ 100001,\ 101000,\ 101010.
\end{gathered}
$$
All pass and are distinct. For two live words, the only
product strings without adjacent ones are $000000,000001,100000$.
To reproduce this exhaust the displayed list in both coordinates.
For each pair form its bitwise exclusive-or $v$, take
$v_i v_{i+2}$ for $i=0,\ldots,5$, and keep a string only
if every consecutive pair sums to at most one.
All retained strings fail.

Thus $s\le j+2$ and $t\ge j+9$ suffice for a mark and for
reconstruction. A mark requires $s\le j+8$. It also requires
a product of magnitude one at some $i\ge j+1$, hence a one
at $i+2$ on some row and $t\ge j+6$. This proves (1). Relative
to $[s,t)$ at most eight early dates can be added and at most
eight final dates lost, including after restriction to any
finite interval. The starts $(1,71)$ and $(27,129)$ both
give the five signed products $(1,0,0,0,0)$ at zero. Their
first eight bits by iteration are respectively
$(00000000,10100101)$ and $(01001010,10101001)$, with
arrivals $(0,37)$ and $(41,44)$.

## 3. Separating positive products

Write $P,M$ for the counts of positive and negative products,
so $S=P-M$, $U=P+M$. Positive products occur exactly for
$101$ against $000$ or $010$ in either order, counted by
$P_0$ and $P_1$. Negatives occur for $100$ against $001$.

A negative at $i$ followed by any later negative forces
two $P_1$ products at $i+2,i+3$ before the next negative.
To see this, order the rows as $100,001$. Their middle bits
are zero. A next negative at distance two would need the
first row to have a one at $i+4$ after three zeros. At
distance three it would require $001001$ in the second
row, and at distance four the first row would need a one
at $i+4$ or the string $1001001$. Each is impossible,
since $00100$ forces arrival by the end of five departures
and cannot have a later one. Thus the next negative is
at least five dates away. Both rows then have a one at or
after $i+5$ and are live through $i+5$. Their continuations
are forced to be $100101,001010$. This proves the two
charges without overlap, so $P_1\ge2M-2$.

Between the two zero-tail starts $\tau$ one row vanishes and
the other is live. Intersect this half-open interval with
the given interval, obtaining length $l$ with $|l-G|\le2$,
since each clipped endpoint moves left by at most two.
The $P_0$ terms are exactly the copies of $101$ wholly in
this segment. Indeed $000$ begins no earlier than the
vanishing row's $\tau$ and the final one is strictly before
the other $\tau$.

In the live segment let $p=P_0$ count gaps of length two
between consecutive ones, and $q$ count gaps of length three.
There are no other gaps and two threes cannot be consecutive,
since they give $00100$. If there is a one, at most two zeros
precede the first and at most two follow the last, so
$l\le5+2p+3q$. For $q\le p$ this suffices. If $q=p+1$,
the first and last gaps are threes, and two initial or two
final zeros would give $00100$. Hence $l\le3+2p+3q=5p+6$.
Without a one $l\le2$. Thus $(G-8)/5\le P_0\le G+2$.
Combining with the charges proves the first part of (2).

## 4. Between common ones

Let $F=32768$, $r=2-\log_2(3+1/F)$, and
$\varepsilon=c-r$. Call a row high on an interval if all
its odd parts there are at least $F$. At its dates put
$$
 t_i=\{\log_2 R^i(y)\},\qquad e_i=\log_2(1+1/(3u_i)).
$$
Then $0<e_i\le\varepsilon$ and
$$
 t_{i+1}=t_i-c+e_i+b_i(y),\qquad b_i(y)=1
 \quad\Longleftrightarrow\quad t_i<c-e_i.
$$
The inequalities $547/1318<r<c<5/12$ follow from
$98305^{1318}<2^{17\cdot1318-547}$ and $3^{12}>2^{19}$.
They imply $6\varepsilon<5c-2$, $3r-1>245/1000$, and
$485/1000<\beta<1/2$. Summing the recurrence gives more
than $r l-1$ ones in $l$ high bits. This supplies the triple
and five-place conditions, so high rows are live.

Suppose both rows are high. Call a common one a contact.
The difference is zero at a contact and its neighbors, so
no product crosses one. A five-place window counts for $C$
exactly when it has no contact. Between successive contacts
at $0,L$ in local coordinates, lengths two and three make
no contribution to $P,M,C,D$, and length four is impossible
since both rows would have a one at two.

Take $L\ge5$. In the interior put $w_i=a_i+b_i\in\{0,1\}$
and $H=\sum_{i=1}^{L-1} w_i$. We have $w_1=w_{L-1}=0$
and $w_2=w_{L-2}=1$. For example two zeros at two would force
a contact at three. In each row a triple has sum one plus
the product of its outside bits. Summing over the $L-3$
interior triples in each row gives $P=3H-2L+4$.
Two empty positions at distance two would force a contact
between them. Thus $w_iw_{i+2}=w_i+w_{i+2}-1$, giving
$U=2H-L+1$. In particular
$$
 M=L-3-H,\qquad P+3M=L-5=C.                                    \tag{4}
$$
These are identities for counts over a gap. On a boundary
segment of length $l$ free of contacts the same sums lose
only bounded end terms, giving $M=l-H+O(1)$ and
$P+3M=C+O(1)$ with $C=l+O(1)$. There are at most two such
segments, including the case of no contacts.

## 5. Bounding the negative count and the difference

Write $\delta=1-2c$, $\delta_r=1-2r$, and $v=5c-2$.
For a complete gap with $L\ge5$ we show
$$
 M\le\delta_r C,\qquad M\le\delta C+E,                          \tag{5}
$$
where $E$ is the sum of all corrections $e_i$ on both rows
over $0\le i<L$. It suffices to consider $M>0$. A negative
at $i$ with rows $100,001$ forces mismatched ones successively
in the second and first rows at $i-1,i+3$, in the first
and second at $i-2,i+4$, and in the second and first at
$i-3,i+5$. Use the triple condition first, then the five-bit
condition twice. At each step adjacency prevents a contact,
so these positions are interior and the next test still fits.
Thus $L\ge10$.

Use row superscripts and write $E^a(j,k)$ for a sum of
corrections in row $a$ over $j\le i<k$. Since five is not
a contact, in some row, say $a$,
$$
 t_0^a<v-E^a(0,5).
$$
Otherwise in both rows $t_5=t_0-v+E(0,5)$ would belong to
$[0,c-e_5)$ by $6\varepsilon<v$. Also $t_0^b<c-e_0^b$.
Since $L-5$ is not a contact, some row $h$ satisfies
$$
 t_L^h\ge c-v+E^h(L-4,L).
$$
Indeed a smaller value puts $t_L+v-E(L-5,L)$ in
$[0,c-e_{L-5})$. The other final phase is nonnegative.
Let $A,B$ be the two counts of ones on $[0,L)$. Then
$M=L-1-A-B$ by (4). Summing the recurrences gives
$$
 \begin{aligned}
 M&=\delta L-1+\sum_{h=a,b}(t_0^h-t_L^h)+E\\
 &\le\delta(L-5)+E-E^a(0,5)-e_0^b-E^h(L-4,L),
 \end{aligned}
$$
using $1-2v=5\delta$ and the chosen final row $h$.
Ten different corrections are subtracted. At most
$2(L-5)\varepsilon$ remains, proving (5).

For either $r$ as defined or $r=c$, take $\beta,\kappa$
from the statement at that $r$. By (4),
$$
 S-\beta U=(4-2\beta)(\delta_r C-M),\qquad
 \delta_r C-M=A+B-2rL+2(5r-2).
$$
At $r=c$ allow a loss $O(E)$ in the estimates below, and
at the smaller $r$ no loss. For $k=|A-B|=0$ use (5).
Otherwise each row count is at least $rL-c$, up to the
stated loss, by the recurrence at a contact. Thus the second
expression is at least $k-2c\ge(1-2c)k$ up to that loss.
Since $(4-2\beta)(1-2c)>1/2>(1-\beta)\kappa$, this gives
(3) on the gap. For a boundary segment the analogous expression
is $A+B-2rl+O(1)$, at least $|A-B|-O(1)$ up to the same
correction loss. Summing and using the triangle inequality
gives (3). Also by (4) and (5) with the smaller $r$,
$U\le C+O(1)$ and $S\ge(1-4\delta_r)C-O(1)$, with
$1-4\delta_r>245/1000$.

If one row is high and the other identically zero, use the
triple identity in the high row. With $A$ ones in length $l$,
$S=U=3A-l+O(1)$, $C=l+O(1)$, and $|D|=A$. Now
$A\ge rl-O(1)$ up to the stated correction loss. Hence
$S\ge\kappa A-O(1)$ at that cost, giving (3), and
$S\ge(3r-1)C-O(1)$ at the smaller $r$. Two zero rows
contribute nothing.

## 6. From high intervals to all pairs

Each positive odd $u<F$ reaches one within 113 odd steps.
The full finite calculation needed here is to start at
$1,3,\ldots,32767$, repeat $u\gets3u+1$ followed by division
by two until odd, 113 times, and check that every result
equals one. The [[theory/models_computation/tao_power_rate/L16111_lag_two_on_integer_paths/evidence/_index|integer check]]
performs this loop in both modes. Cut each row at the first
odd part below $F$ in the interval. Discard at most 113
dates in that row until arrival. From then on the row
vanishes. The number of cuts, lost sites, and crossing windows
is absolutely bounded. Add the estimates on the remaining
pieces and apply the triangle inequality for $D$.

For the strengthened version, on any piece of distinct odd
parts the intervening shortcut segment is distinct. A repeated
site would repeat its next odd site, allowing zero waiting
time and ending the segment on an odd site. By L14150 the
number of sites up to $X$ is at most $10X^{1-\eta}$ with
fixed $\eta>0$. Summing their reciprocals over dyadic bands
gives an absolute bound. Thus the corrections, each at most
$1/(3u_i\ln 2)$, have bounded sum on the high pieces and
the total loss at $r=c$ is $O(1)$.

To see sharpness take the first $n$ dates of the two starts
$$
 y=2^{2n}-1,\qquad z=2^{n+1}\lfloor2^{n-1}\sqrt2\rfloor-1.
$$
Their odd sites through date $n$ are $3^i(y+1)/2^i-1$ and
the analogous values for $z$, since both starts are $-1$
modulo $2^{n+1}$. Each row increases and its corrections
sum to $o(1)$. The phase separation modulo one tends uniformly
to $1/2$, since $z/y\to\sqrt2$. Thus no contacts occur for
large $n$. By the boundary estimate in Section 4,
$M=(1-2c)n+O(1)$ and $P+3M=n+O(1)$. Hence $U$ grows
linearly and $S/U\to(8c-3)/(4c-1)$. Replacing $z$ by
$2^{2n}$ gives a zero row, and $S/|D|\to(3c-1)/c$ with
$|D|$ growing linearly. These are actual adjacent starts in
the second example.

## 7. Determining the missing row

Equation (1) proves the eventual-mark criterion. If one start
arrives and the other misses, the latter bits $w_i$ are
recovered on a tail. There $|p_i|=w_i+w_{i+1}+w_{i+2}-1$
by the triple rule. If the other row repeats an odd site it
enters a cycle, and one lap of $K$ odd steps multiplies the
lift by $2^n$, where $n$ is the sum of its halving exponents,
the shortcut period. Thus the bit frequency is $2-n/K$.
Otherwise the odd sites are distinct and escape every finite
set. The correction bound of Section 6 shows that for this
start $v$ the limit $A=\lim_i\log_2(R^i(v)/3^i)$ is finite,
and its bit frequency is $2-\theta$. This gives the two
means of $|p_i|$.

Finally $\limsup_i(L_i(v)-i\theta)=A$. The upper bound is
immediate. For any $\epsilon>0$ the fractional parts of
$i\theta+A$ enter $(\epsilon,2\epsilon)$ infinitely often
for small $\epsilon$, since $\theta$ is irrational. Indeed
pigeonholing multiples produces an arbitrarily small nonzero
step modulo one in either direction, whose successive multiples
from any starting point meet the interval. The logarithmic
error tends to zero, giving the lower bound. For a fixed
decoded date $j$, the tail therefore gives the fractional
part of $A$ as that of
$$
 \limsup_{i\to\infty}
 \left(2(i-j)-\sum_{l=j}^{i-1}w_l-i\theta\right),
$$
since the omitted $L_j(v)$ is integral.
