---
name: theory/models_computation/tao_power_rate/L15344_label_records_and_direct_returns/_proof
desc: |
  Two integer potentials count switches and failed common
  comparisons. A shifted phase remainder handles every interval.
  A cutoff argument uses the upper growth rate alone.
tags: []
sources: []
created: 2026-12-26T03:18:01Z
updated: 2026-12-26T05:02:01Z
---

# theory/models_computation/tao_power_rate/L15344_label_records_and_direct_returns/_proof

***

Proof of [[theory/models_computation/tao_power_rate/L15344_label_records_and_direct_returns/_index|the direct return and winner bounds]].
All logarithms are binary.

## 1. Endpoints and labels

Use the notation of the statement. In the finite comparison
use the attainment and uniqueness in [[theory/models_computation/tao_power_rate/L15341_shortest_paths_and_normalized_cost/_proof|L15341]].
On escape levels are well defined since no orbit repeats.
Every level has a unit. In fact a unit $u$ has a unit parent
$(2^g u-1)/3$ with $g\le4$, by trying the first integral gap
and that gap plus two. The latter replaces a parent $z$ by
$4z+1$. Odd nonunits have no parents.

Write $U(x)=2^h x/3^j$ at level $j$. By the level construction
and attainment in [[theory/models_computation/tao_power_rate/L13828_adjacent_inverse_maxima/_proof|L13828]], on escape $B_j$ exists,
increases to a finite positive $P$, and every actual unit
path has the same limiting phase $P$. An odd nonunit enters
the units in one step. All labels at each level are bounded
above by $U(x)<P$ and $x\ge1$. In particular the maxima exist.
A maximum forwards with gain at least one, so
$K_{j+1}\ge K_j+1$. Every nonunit $x$ has the substitute
$4x+1$ with the same image and label two lower. It follows
that $K_j\le K_j^+\le K_j+2$.

A cheaper nonunit $x$ of label $k_j+a$ must satisfy
$$
 0<w_j-2^a x\le 2^{a-2}.
$$
Indeed use the substitute. The difference is a positive
multiple of $2^{\min(a,0)}$, so $a\ge2$. This leaves finitely
many such labels and starts, proving attainment also over all
odds, with $k_j^+\ge k_j$. Oddness separates distinct costs.
A level winner remains a winner at each of its own forward
targets, since any competitor to that depth already lies
on the level. Two units on a level meet at equal depth.

For an actual site define its scaled remainder
$$
 C(x)=3^j2^{-h}(P-U(x)).
$$
It satisfies $3C(x)=1+2^{g(x)}C(Sx)$ on real edges.
It is at least one, by going back from $C(y)=1$ or by
summing the forward increments on escape, bounded below at
this scale by $\sum_{i\ge0}2^i/3^{i+1}=1$. Put
$$
 R_j=3^j(P-B_j),\qquad Z_j=2^{-k_j}R_j=C(w_j).
$$
On comparison with a unit of label $K_j$,
$$
 R_j\ge2^{K_j},\qquad Z_j\ge 2^{p_j}+1\quad(p_j>0).          \tag{3}
$$
The latter uses the positive integer $2^{p_j}x-w_j$.

## 2. A transition and a shifted remainder

Suppress the index and use primes at the next level. Put
$\ell=k'-k$ and $c=2^\ell w'-3w$. The minimum at the next
level costs at most the forward image of $w$, and a unit
parent of $w'$ costs at least the present minimum. Thus
$$
 0<c\le1,\qquad 3Z=c+2^\ell Z',\qquad R'/R=3-c/Z.            \tag{4}
$$
For $\ell\ge0$, integrality gives $c=1$ and oddness gives
$\ell=g(w)\ge1$, a direct return. Conversely a direct return
has this change of label. The first gap from a minimum must
be the least unit gap to its image. A smaller gap decreases
the cost of the parent by the formula for that parent.
Thus $g(w)\le4$, and $g(w)\ge3$ requires $w\equiv1\bmod3$,
since $(w-1)/4$ would otherwise be a unit parent.
A switch has $\ell=-v<0$ and
$$
 w'=3\cdot2^v w+a,\quad c=a/2^v,\quad
 0<a<2^v,\quad a\ \text{odd},\quad 3\nmid a .
$$
It cannot enter the finite terminal.

Set $F=R-2^k/3$, between $2R/3$ and $R$. On a direct edge
$F'-2F=2^{k'}(Z'-1)/3\ge0$. On a switch
$F'-3F=2^{k'}(2^v-a-1/3)>0$. Multiplication gives
$$
 \frac{P-B_t}{P-B_i}\ge (2/3)^{D([i,t))}
       \frac{1-1/(3Z_i)}{1-1/(3Z_t)}.
$$
At the finite terminal $Z_t=1$. For sharpness take
$x=2^{n+1}u-1$ with $u$ a positive multiple of three and
use $y=S^nx$. The first $n$ gaps are one. At each depth the
all-ones path maximizes the offset
$y-3^d x2^{-H_d(x)}$ (using its own start), by expanding
backwards and minimizing each partial sum of reverse gaps.
All transitions are direct and all $Z$ equal one.

## 3. Charging switches in short blocks

Represent each edge by $\ell$ from (4) and read words in
increasing order of level. We first record constraints that
permit a single list of thresholds for all blocks.

### Restrictions on words

An odd direct gap leaves residue two modulo three, so cannot
precede a four. At switch sizes $v=1,2$ the numerator $a$ is
one. At size three it is one or seven, since five would leave
a winner $5\bmod8$ of residue two modulo three. The first gap
there would be at least three. The allowed arrivals $24w+1$
and $24w+7$ have actual gaps two and one, respectively.
At size four the numerator is at
most 13. A following direct four would require $5\bmod16$,
excluded by the same argument. At size one the next actual
gap is one since $6w+1\equiv3\bmod4$.

A four starts at $5\bmod32$, two fours at $197\bmod512$,
by $9w+19=256z$ for their endpoint $z$. Both require residue
one modulo three. Thus $(-5,4)$ is impossible. At sizes
$6,7,8$ two following fours would require numerator $5,69,197$
respectively, all outside the required residue. At $(-7,4)$
the numerator is at most 37 by testing $5\bmod32$ through 127.
At $(-11,4,4)$ it is at most 709 by testing $197\bmod512$
through 2047.

Three direct fours from $x$ to $z$ give $27x=4096z-313$.
If a further return is available, then
$$
 x'=(x-5)/64=(64z-7)/27
$$
is an odd positive integer, since $27$ is odd and
$27(x-5)=64(64z-7)$. It is a unit by $x\equiv1\bmod3$.
The gaps $1,2,1$ take it through $(32z+1)/9,(8z+1)/3$
to $4z+1$. It then reaches $Sz$, saving six shortcuts
overall and satisfying $64x'<x$. This contradicts minimality.
Three fours can thus only end at a finite terminal. There
$Z$ at their start is $4409/27<256$ by (4), excluding a
preceding switch of size at least seven, since a switch
gives $Z'=2^v(3Z-c)>2^{v+1}$. At $y=187$ the winners at
depths zero through four are $187,997,5317,28357,2363$,
so the terminal exception is genuine.

A unit winner $w=16t+3$ is impossible with at least two
returns remaining. Put $u=8t+1$. Then $g(u)=2,\ g(w)=1$ and
$Sw=4Su+1$. The sites $u,w,4u+1$ meet in two returns,
with durations $H,H+1,H+2$ respectively. Both rivals
cost less and at least one is a unit. Three successive
switches of size one would reach this residue. If only
one step remained it would be a direct one. A switch of
size one followed immediately by a terminal one would give
$h_2=0$, impossible. Thus there are at most two successive
switches of size one.

For the word $A=(-1,-2,4,4)$ write $x$ for the input
and $z$ for the output. Here
$$
 x\equiv31\bmod64,\quad z=(81x+17)/32,\quad
 S^4x=81(x+1)/16-1=2z+3.
$$
Indeed the two fours start at $72x+13\equiv197\bmod512$.
The actual four gaps from $x$ are ones, so $2z+3$ lies
one label below $z$. A third four would end at the
terminal $y$, but $3(2z+3)+1=32y+8$ would give
$S^5x=4y+1$. Thus $A$ cannot take another four.

### Parsing

First set aside any initial fours. At each block take
zero to two initial $-1$ edges, then one edge other than
$-1,4$, then all immediately following fours. After initial
$-1$ edges the middle edge can only be one or a switch.
Only a middle $2,-2$ or a switch of size at least six can
take fours. Allow one four at sizes six to eight, two at
sizes nine and above, and up to two for $2,-2$. Three
require a bare $2$ or $-2$ followed by the three terminal
fours.

If the resulting block is a solitary $-3$ of numerator
seven, include the next edge and its following fours.
The arrival $24x+7$ has gap one and is $7\bmod8$.
The next edge cannot be $-2$, as justified below. Thus
append $1,-1$ or a switch of size at least three with the
same four limits. Then restart the rule. No switch enters
a terminal, so the finite list parses completely. A cut
during a list can be handled by parsing only up to the
cut, with a possible unfinished suffix of one or two $-1$
edges or the special $-3$. At its arrival $Z\ge5$, by
(4) with $c=1/2$ or $7/8$, respectively.

### Four lower bounds

Write $L$ for a lower bound on $Z$ at the block start.
Use one unless specified in the following table.

| Block | $L$ |
|---|---:|
| Starts with $-2$ | $13/9$ |
| $(-1,-2,4)$ | $275/243$ |
| $(-1,-2,4,4)$ | $2731/2187$ |
| $(-1,-1,-2,4,4)$ | $17/3$ |

A switch $-2$ from $x$ gives $12x+1$, which cannot be
$21\bmod32$ as it has a further step and the gap would be
at least five. Thus $x\not\equiv7\bmod8$. One of the first
two actual gaps from $x$ is at least two, giving
$Z\ge1+(2/3)^2$ by the recursion for $C$. This proves the
exclusion used in parsing.

For $(-1,-2,4)$ the output $(27x+5)/2$ is not terminal,
since (4) with terminal one would force $Z=7/27$ at entry.
Thus $x\not\equiv-1\bmod64$, since otherwise the output
would be $-11\bmod32$ with gap at least five. Some actual
gap among the first five is at least two. If fewer steps
are available and all gaps are one, every suffix is optimal
by the offset argument of Section 2, ruling out the initial
switch. Thus $Z\ge1+(2/3)^5$. For the final row $36x+7$
must be $59\bmod128$ since $12(36x+7)+1$ precedes two fours.
Hence $x\equiv5\bmod32$ and its actual first gap is four.

For $A$ use the rival $2z+3$ above, so the output is not
terminal and $2Z_{\rm out}=3+C(2z+3)$. If $z\equiv1\bmod4$
the rival has gap at least three, giving $Z_{\rm out}\ge3$.
Otherwise $g(z)=1$, $g(2z+3)=2$ and their images are
$Sz,Sz+2$ with equal labels. These distinct images have
different first gaps. Even in a finite tree at least two
returns must remain after the images, since a meeting in
one would require equal final labels. By the two-return
comparison above, $z\not\equiv3\bmod16$. For $z\equiv7\bmod8$
the gap of $Sz+2$ is at least two. In the remaining class
$z\equiv11\bmod16$ the site $Sz+2\equiv3\bmod8$ has first
gap one and next gap at least two. Thus $C(Sz+2)\ge13/9$,
so
$$
 Z_{\rm out}\ge(5+2\cdot13/9)/3=71/27,\qquad
 Z_{\rm in}=(17+32Z_{\rm out})/81\ge2731/2187.
$$

### Thresholds

Use the 66 integers of `evidence/assets/thresholds.txt`
divided by 100 as $T(0),\ldots,T(65)$. Continue by
$T(i+26)=32T(i)$ for $i\ge40$. They are nondecreasing,
$T(0)=1<T(1)$ and $T(40)>6$. Put
$$
 r=\max\{i:T(i)\le Z\},\qquad J=4k+r.
$$
For a block with charge $Q$ as in the statement put
$D_*=4\sum(\ell-1)-Q$. We claim
$$
 J_{\rm out}-J_{\rm in}\ge4\,(\text{block length})+Q.        \tag{5}
$$

Compose $z\mapsto(c_{\max}+2^\ell z)/3$ backwards through
the block, obtaining $Z_{\rm in}\le y_*+m_*Z_{\rm out}$.
Use $c_{\max}=1$ for direct returns and sizes at least five,
with $1/2,1/4,7/8,13/16$ for smaller sizes. Use $1/8$ for
a solitary $-3$, $37/128$ for the switch in suffix $(-7,4)$
and $709/2048$ for that in $(-11,4,4)$.

For every $i\ge0$ with $j=i-D_*>0$ the
[[theory/models_computation/tao_power_rate/L15344_label_records_and_direct_returns/evidence/_index|finite checks]]
give
$$
 \max(T(i),L)\ge y_*+m_*T(j).
$$
Taking $i=r_{\rm in}$ proves $r_{\rm out}\ge j$,
automatic for $j\le0$. This is (5). For a terminal triple
only $D_*\ge0$ and $T(D_*+1)>y_*+m_*$ are needed.

The checker uses 150 ordinary blocks plus the two terminal
blocks. It tests $i\le65+\max(D_*,0)$. From
$40+\max(D_*,0)$ both indices scale by 32 on adding 26,
and $T(i)>L$. This preserves the inequality since $y_*>0$.
At switch sizes $v\ge12$ the required $j$ is at least
$4v+q(v)-20\ge43$. Increasing $v$ by five adds 26 to $j$,
divides $m_*$ by 32 and cannot increase $y_*$. Thus testing
through size 16 suffices.

### Initial fours and deficits

Let $i$ be the initial level, $d$ the number of initial fours,
$p=K_i-k_i$ and $p^+=K_i^+-k_i$. Put $V(z)=(1+16z)/3$.
At the end of the initial fours,
$$
 r_{i+d}\ge \max(5p,5p^+-2)-12d .
$$
If an odd maximum does not cost less than $w_i$, one may
omit the subtraction of two. In particular this is possible
for $p^+\le1$ by Section 1.

Here are the comparisons. At $d=3$ the fixed value
$4409/27$ forces $p,p^+\le7$ by (3) and the substitute
bound in Section 1, so the required ranks are nonpositive.
For $d=0,1,2$ write $a=p$ or $p^+$. Consider positive
indices only. For a maximum costing more than $w_i$,
(3) gives $Z_i\ge2^a+1$ also for that odd maximum.
If $d>0$ and $5a>12d$, then $a\ge2$ and
$2^a x-w_i\equiv3\bmod4$ for the maximizing site $x$,
improving the one to three. Check $V^d(T(5a-12d))$
against these lower bounds.

For a cheaper maximum $a=p^+\ge2$ we have instead
$Z_i\ge2^a-b$ where $b=w_i-2^a x$ is positive odd and
at most $2^{a-2}$. Check $V^d(T(5a-2-12d))$ against
$3\cdot2^{a-2}+\mathbf1_{a\ge3}$. Through $a=14$ the only
exceptions are $d=2$, $a=6,7$. There $b\equiv197\bmod64$
and $b\le32$ force $b=5$. The left sides are $11803/225$
and $22171/225$, below 59 and 123 respectively.
For $15\le a\le40$ check $V^d(T(5a-12d))\le3\cdot2^{a-2}$.
Adding 26 to $a$ scales the threshold by $2^{25}$ and
the right side by $2^{26}$, which suffices since $V^d$
has nonnegative constant term. This proves the initial bound.

The initial label increases by $4d$, so the potential
at that date is at least $4k_i+4d+\max(5p,5p^+-2)$.
At the terminal $J_n=0$. Summing (5) gives the stated
finite switch bounds. For the bare bound on the all-odd
budget, use $p^+\ge2$ in the corrected bound, and for
$p^+\le1$ use the version without the subtraction of two.

## 4. Strict records

At a record $t$ one has $k_t=K_t$. Indeed a maximum-label
unit is shortest to each of its forward targets. The
shortest durations to such a target, at depths $d$ and
$d-i$, have difference at most $K_{t+i}-K_t<10i/7$
for $1\le i\le d$. By [[theory/models_computation/tao_power_rate/L15341_shortest_paths_and_normalized_cost/_index|L15341]] this unit also
minimizes cost. On escape choose a target after meeting the
level minimum. The terminal case needs no comparison.

Expanding (4) gives at a record
$$
 Z_t\le \frac13+\sum_{i\ge1}
       \frac{2^{\lfloor(10i-1)/7\rfloor}}{3^{i+1}}
      =\frac{8185}{3489}.
$$
Use $B_j\to P$ on escape. In the finite case extend labels
numerically by gains one and take $c=1$ after the terminal,
reproducing $Z_n=1$ and preserving the bound. Summing the series in groups
of seven gives the displayed fraction. Thus $r_t\le6$.
The unfinished suffix in Section 3 cannot occur since its
arrival has $Z\ge5$. For any $i\le t$ set $d=t-i$ and
$u=K_t-K_i-d$. By (5) and the initial bound of Section 3,
$$
 5s([i,t))+p_i\le Q([i,t))+p_i\le4u+6.
$$

For consecutive records $i,t$ the value $10t-7K_t$ is the
least value after $i$. Otherwise the last minimum between
$i$ and $t$ before $t$ would give another record. The
one-step gain is at most three, so $1\le3d-7u\le3$.
For $u\ge2$ the switch bound gives $s\le u$ by integrality.
For $u=0,1$ respectively $d=1,3$. Now
$d+u=k_t-k_i\le4d-5s$ gives the result.

## 5. Arbitrary future cutoffs

On escape (4) and (3) give
$$
 \limsup_{j\to\infty}(\log R_j)/j=\Lambda.
$$
For $\Lambda<\theta$ use
$R_j\le\sum_{i\ge0}2^{K_{j+i}}/3^{i+1}$ and a geometric
bound at any slope strictly between $\Lambda$ and $\theta$.
For $\Lambda=\theta$ use $R_j\le P3^j$.
By [[theory/models_computation/tao_power_rate/L15101_direct_steps_of_minimizing_paths/_proof|L15101, equations (5) and (7)]],
$$
 1\le\limsup k_j/j=\Lambda\le\theta,\qquad
 k_t-k_i\le(5/2)(t-i)+5\quad(i<t).
$$
The scaling of the switch thresholds gives
$$
 J=4k+(26/5)\log Z+O(1)=4\log R+(6/5)\log Z+O(1).
$$
Summing (5) from a fixed origin to any cutoff loses at most
a constant. Indeed any unfinished suffix has at most two
edges of bounded size, with bounded change in $\log Z$ by
(4). Along a subsequence with $k_j/j\to\Lambda$ we have
$\log Z_j=o(j)$, proving the upper limit bound for $D/n$
since $Q\ge5s$.

For the lower limit translate the origin to zero and put
$W_j=\log R_j-j$, with $\limsup W_j/j=\beta<b$. At each
$j$ with $Z_j\le M$, summing to $j$ gives
$$
 (5/4)s([0,j))\le W_j+O_M(1).                               \tag{6}
$$
Choose $M$ large and $\gamma$ so that
$\beta<\gamma<a=\log(3-1/M)-1$. Dates with $Z\le M$
recur, since otherwise $W$ eventually grows at rate at least
$a$ by (4). For a large cutoff $n$ with $Z_n>M$ let $i<n<t$
be the surrounding dates with $Z\le M$, nearest on either
side. Put $l=n-i$, $r=t-n$, $s_1=s([i,n))$. Except possibly
at $i$, the increments of $W$ from $i$ to $t$ are at least
$a$. Since $W_t\le\gamma t$ eventually,
$$
 \gamma n+O_M(1)\ge W_i+a l+(a-\gamma)r .
$$
To estimate the gain in $k$ on $[i,n)$ group each run of
switches into triples from the left. Each triple loses at
least four labels since three size ones are excluded. The
final one or two switches have average loss at least $4/3$
if the last has size at least two. If the last has size one,
the next direct gap is one, saving three against the cap of
four. Only a run at the right boundary can lack this saving.
Thus $k_n-k_i\le4l-(16/3)s_1+O(1)$.

At both ends $i,t$ the difference $\log R-k$ is bounded.
Apply (4) and the missing suffix bound above to get
$$
 (1+a)(l+r)-O_M(1)\le k_t-k_i
       \le4l-(16/3)s_1+(5/2)r+O(1).
$$
Thus $r\ge[(16/3)s_1-(3-a)l]_+/(3/2-a)-O_M(1)$, where
$[x]_+=\max(x,0)$. If $s_1>0$, minimize the resulting
piecewise linear lower bound for $(a l+(a-\gamma)r)/s_1$
apart from the bounded error. The minimum on $l/s_1\ge1$
is at one or at $(16/3)/(3-a)$. These give
$$
 a+(a-\gamma)\frac{7/3+a}{3/2-a},\qquad \frac{16a}{3(3-a)}.
$$
Together with (6) this bounds $\gamma n+O_M(1)$ below by
the smallest of these two prices and $5/4$, times the full
switch count. This holds also for $s_1=0$ and for cutoffs
in (6). Divide by $n$, let $n\to\infty$, then let
$\gamma\downarrow\beta$ and $M\to\infty$. The second price
tends to more than $5/4$ since $b>7/12$ by $3^{12}>2^{19}$.
This proves (2).

## 6. A common winner in both domains

A failure means a level not counted by $G$. On a failure
there is a different odd $x$ of label $k+a$ for some
$a\ge0$. This includes a cheaper nonunit by Section 1.
Then
$$
 Z=2^a C(x)+2^a x-w\ge u=2^a(x+1)-w\ge3.                    \tag{7}
$$
Indeed $u$ is odd. For worse cost use the positive
difference $2^a x-w$, at least two when $a=0$. For cheaper
cost use Section 1. For $a\ge3$ the same reasoning gives
$u\ge 3\cdot2^{a-2}+1$. If the current edge is direct
of gap one and $u=3$, then $2^a(x+1)=w+3\equiv2\bmod4$.
Thus $a=0$, $x=w+2\equiv1\bmod4$, and $C(x)\ge5/3$.
So a failed direct one always has $Z\ge11/3$.

Use the ten integers
$$
 (A_0,\ldots,A_9)=(12,14,18,23,42,60,84,116,164,228),
 \qquad A_{i+2}=2A_i\quad(i\ge8).
$$
Put $r=\max\{i\ge0:A_i\le12Z\}$, $I=2k+r$.
Then $I\ge2K$ by (3) and $A_{2p}\le12(2^p+1)$ for
$p>0$. For $p^+=K^+-k\ge2$, Section 1 gives
$Z\ge3\cdot2^{p^+-2}$, and $A_{2p^+-1}\le9\cdot2^{p^+}$
by checking two through five and doubling. For $p^+=1$ use
$Z\ge3$ by the cost difference. Thus $I\ge2K^+-1$ as well.
Also $I=2\log R+O(1)$.

Let $f$ be one for failure, zero otherwise. For
$j=i+2+f-2\ell>0$ check
$$
 3\max(A_i,36f,44f\,\mathbf{1}_{\ell=1})
      \ge12c_{\max}+2^\ell A_j.
$$
Use $c_{\max}=1$ for direct gaps one to four, and also for
switches of size at least three. For sizes $v=1,2$ use
$1-2^{-v}$. It suffices to test $v=1,2,3$ and $0\le i\le15$,
a total of 196 comparisons. From $v=3$ we have $j\ge8$
so the last term is unchanged on increasing $v$. From $i=14$
both indices are at least eight and the largest term on the
left is $A_i$, so the two-step doubling applies.
At $i=r$ this proves $r'\ge j$ by (4) and (7), again
automatic for $j\le0$. Therefore $I'-I\ge2+f$.

Summing to a finite terminal where $I=0$ gives
$3n-G\le\min(2m_n,2m_n^++1)$. On escape take upper limits of
$(I_n-I_0)/n$ using Section 5 to get $\liminf G/n\ge3-2\Lambda$.

## 7. Allowing a fixed error

Since $k^+\ge k$, success means $K^+-k\le d$.
At a tolerance failure use (7) with an odd maximum, so
$a\ge d+1\ge3$, $Z\ge u\ge7$ and $u\equiv-w\bmod16$.
In every case $Z'\ge3$. This follows from (4) on a switch
or a direct gap at most two. At gap three we have
$u\equiv3\bmod16$, so $u\ge19$. At gap four we have
$u\equiv11\bmod16$, so $u\ge27$ unless $u=11$.
In fact $u=11$ always requires $a=3$ and $w=8x-3$.
Then $3w+1=8(3x-1)$, so the gap cap forces $x\equiv1\bmod4$.
Thus $C(x)\ge5/3$ and $Z=8C(x)+3\ge49/3$, as needed.

For $d\ge3$, (7) gives $Z\ge3\cdot2^{d-1}+1$ at failures.
Use $R'/R\ge2^{\rho_d}$ there and $R'/R\ge2$ at successes.

For $d=2$ put $s_*=35/12$. Use a factor $s_*$ for $Z\ge12$
and a factor two at successes with $Z<12$. At a remaining
level, (7) with an odd maximum gives $a=3$ and $u=7,9$.
Group consecutive factors from the left as follows.

* For a switch of size one, $R'/R\ge3-1/14>s_*$.
  For larger switches (4) gives $Z'\ge80$, so two factors
  give at least $(20/7)(3-1/80)>s_*^2$.
* For a direct return with $u=7$, $w=8x+1$ gives gap two
  and $w'=6x+1\equiv3\bmod4$. Now $5\le Z'<35/4$.
  A failure of the tolerance there would force $u'=7$,
  impossible modulo four. Using (4) twice gives product
  at least $(20/7)(3-1/5)=8>2s_*$.
* For $u=9$ the actual path from $w=8x-1$ starts with
  two ones. Over three levels the increase in minimum phase
  is at most the increase on this actual path. Thus
  $R_{j+3}/R_j\ge27-(9+6+4)/Z_j\ge224/9>s_*^3$.

A switch cannot enter the terminal. A last direct return
would give $Z\le17/3<7$. With only two returns left the
last case would have $Z=1$. Thus the groups fit to a finite
terminal. At an arbitrary cutoff at most two ungrouped
levels cost a factor $(s_*/2)^2$ in the bound.

For a finite list with a failure, the last failure has a
following departure, necessarily a success. Its $Z$ is at
least three, giving a factor at least $8/3$. This supplies
a bonus factor $4/3$ relative to the two assigned to a
success. If this success belongs to a group charged at $s_*$
per site, use $s_*/2>4/3$ instead. In the $u=7$ pair use
$8>(4/3)2s_*$. Hence, using $R_0\ge(3/4)2^{K_0^+}$
from Section 1 and $R_n=1$,
$$
 (4/3)2^{\rho_d n-(\rho_d-1)N_d}\le R_n/R_0\le(4/3)2^{m_n^+}.
$$
With no failure the desired bound follows from $m_n^+\ge n$.
On escape use the bounded cutoff loss and the logarithmic
rate in Section 5. This completes the proof.
