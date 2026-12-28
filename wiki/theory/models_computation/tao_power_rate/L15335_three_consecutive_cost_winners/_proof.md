---
name: theory/models_computation/tao_power_rate/L15335_three_consecutive_cost_winners/_proof
desc: |
  Compare adjacent depths, attain permanent winners by bounding
  first meetings, and count two consecutive descents. A fourth
  return rules out two patterns that would weaken the count.
tags: []
sources: []
created: 2026-12-26T05:34:01Z
updated: 2026-12-26T05:34:01Z
---

# theory/models_computation/tao_power_rate/L15335_three_consecutive_cost_winners/_proof

***

We prove the [[theory/models_computation/tao_power_rate/L15335_three_consecutive_cost_winners/_index|three-winner criterion]]
by elementary comparisons. We include the attainment argument to
cover repeated visits and both types of component.

## Comparing two depths

A unit parent of $z$ with gap $b$ is $(2^bz-1)/3$, where
$b\ge1$ and $2^bz\equiv4,7\pmod9$. For $z\equiv1,2,4,5,7,8$
modulo nine the least gaps are $2,1,2,3,4,1$, respectively.

Start with $z_0(y)=y$. Given $z=z_{i-1}(y)$ of duration $h$,
prepend its least-gap parent, of gap $b$. For any unit $x$
at depth $i$ to $y$ at least as good as this parent put
$\ell=H_i(x)-h$. Comparison with the parent gives the lower
bound below. Comparison of $Sx$ with $z$ gives the upper bound.
$$
 2^{\ell-b}\le 2^\ell z-3x\le1,\qquad i-h\le\ell\le b.       \tag{1}
$$
Each such integer $\ell$ allows only $x=\lfloor 2^\ell z/3\rfloor$.
Testing the unit condition, target, and duration gives a finite
search. Equality of costs forces equal durations and sources by
oddness, so the optimum exists uniquely.

Take $x=z_i(y)$. If $\ell\ge0$, integrality forces equality on
the right of (1) and parity excludes zero. Then $Sx=z$ and
$\ell=g(x)=b$. Conversely $Sx=z$ gives this positive increment.
Call this a direct step. A negative increment is a switch and
gives $z>6x$. A direct gap of three or four requires
$x\equiv1\pmod3$. Otherwise $x\equiv5\pmod8$ and $(x-1)/4$
is a unit parent of $z$ with gap two smaller.

Thus the two duration differences in the statement select exactly
two direct steps of the stated gaps. Their middle $q$ is one
modulo three by the incoming gap and one modulo four by the
outgoing gap. Since $y>1$ excludes $q=1$, we have
$$
 q=12u+1,\qquad p=
 \begin{cases}
  16u+1 & u\equiv0,1\pmod3,\\
  64u+5 & u\equiv2\pmod3
 \end{cases}
 \qquad (u\ge1).                                             \tag{2}
$$
Here $p$ is the least-gap unit parent of $q$. Both steps decrease
strictly since their sources exceed one and their gaps are at least
two. For fixed $q$ the only possible terminal is $S^{d-1}q$.
Appending a common suffix divides competing costs by the same
power of two. Every strict loss persists, and $S1=1$. With (2)
this proves nesting for both tests, including the distinctness
condition.

## A finite bound even with distinctness

For $d\ge2$ put $v_i=1+2\cdot4^i3^{d-i}$ for $0\le i\le d$.
At $y=v_0$ the consecutive winners are $v_i$ for $0\le i<d$,
followed by $4v_d+1$. Indeed $v_i$ is the gap-two parent of
$v_{i-1}$. It is a unit until $v_d$, which is divisible by three,
so the last least legal gap is four. Inductively (1) precludes
a switch at each $1\le i\le d$. The shorter duration is $2(i-1)$,
so $\ell=-t$ would give $1\le t\le i-2$ and
$$
 0<v_{i-1}-3\cdot2^t x\le2^t.
$$
The middle expression is one modulo $2^t$, hence equals one,
forcing $x=2^{2i-1-t}3^{d-i}$ even. This proves the list.
From $q=v_{d-1}$ the path decreases strictly to $v_0$.
The next site $2+3^{d+1}$ lies above $v_1$ and below $v_2$,
so is distinct from all those sites, also when $d=2$.
Consequently scanning (2) through $1+6\cdot4^{d-1}$ suffices
for both minima.

## Permanent winners

Every positive orbit reaches a unit. An orbit with no repetition
leaves each finite set, and a repetition yields a periodic tail.
In a component missing one take a two-sided reference $Sr_j=r_{j+1}$,
periodic on the cycle if present. Otherwise the parent rule
extends any unit path backwards. A unit $x$ has level $j$ when
$S^a x=r_{j+a}$ for some $a\ge0$. Every unit in the component
has such a level by meeting. Continuing meetings proves that two
units on one level meet at equal depth and conversely. Levels
are unique on escape and unique modulo the least $S$-period
$r$ on a cycle. In the latter case keep every lift.

For attainment we use a uniform tail bound. On any finite segment
of distinct odd departures the sum of reciprocals of departures
above $Y$ tends to zero uniformly as $Y\to\infty$. In the shell
$[2^m,2^{m+1})$ omit the last $m$ departures of the segment.
The remaining $A$ shell starts have distinct images after $m$
shortcuts. An equality would repeat the next odd site at or after
those images within the segment. Their parity words are also
distinct. With $s$ odd dates $i_1<\cdots<i_s$ among $0,\ldots,m-1$,
$$
 2^mT^m x=3^sx+\sum_{a=1}^s 3^{s-a}2^{i_a}.
$$
This fixes $x$ modulo $2^m$ and gives $T^m x<3\cdot3^s$.
Summing square roots of the distinct positive images gives
$\tfrac23 A^{3/2}\le\sqrt3(1+\sqrt3)^m$. Thus $(A+m)2^{-m}$
is summable over shells since $(1+\sqrt3)^2<8$.

Fix $v=r_j$. A unit $x$ beating $v$ at equal depth already
beats $v$ at their first such meeting, say at depth $a>0$.
Multiplying the return equations gives
$$
 P_a(x)>P_a(v),\qquad
 P_a(x)=\frac{2^{H_a(x)}S^a x}{3^a x}
       =\prod_{i<a}\left(1+\frac1{3S^ix}\right).
$$
The departures from $x$ before that meeting are distinct. Even
on a cycle, earlier entry would give an earlier meeting by
injectivity on the cycle since $v$ is on it. The tail bound
makes $P_a(x)$ uniformly bounded on these segments. On a cycle
$P_a(v)$ grows without bound, so $a$ is bounded. On escape
$P_a(v)\ge1+1/(3v)$, so $x$ must visit a fixed finite set
before meeting. Each such visited site has a unique level,
fixing its visit date relative to $j$ and hence its remaining
time to meet the reference. Again $a$ is bounded for fixed $v$.

Take $D$ bounding all these first meetings, or zero if none.
Then $w_j=z_D(S^D v)$ wins permanently. Any loss would persist to
a depth beyond $D$, making the rival a strict improvement on $v$
that already met $v$ by $D$ and beat $w_j$ there. Uniqueness on
the level follows by equal-depth meeting. Thus the $w_j$ are
precisely the permanent winners in the component.

## Counting levels

Put $t_0=0$, $t_{j+1}-t_j=g(r_j)$, and
$k_j=t_{j+a}-H_a(w_j)$ at any meeting with the reference.
Continuing the meeting leaves this unchanged. For consecutive
levels choose a common later reference terminal, even across
a period boundary. Their winners are the two exact-depth
winners there at consecutive depths. Thus (1) applies with
$x=w_j$, $z=w_{j+1}$, $\ell=k_{j+1}-k_j$. In particular
$$
                 w_j/w_{j+1}<2^\ell/3.                       \tag{3}
$$
Mark $j$ if its incoming step is direct even and its outgoing
step is direct of gap at least two. Then $q=w_j$ is the middle
of the required triple. Conversely a permanent triple with these
gaps gives a mark since an actual return advances one level.

Let $\delta_j$ be $0,1/2,5/2$ for a direct even, direct odd,
or switched arrival, respectively. Write $e_j$ for the mark
indicator. Then
$$
 \ell+\delta_{j+1}-\delta_j\le 3/2+(5/2)e_j.                 \tag{4}
$$
A switch gives at most $-1+5/2$. After a direct odd arrival
$w_j\equiv2\pmod3$, so direct gaps are at most two. After a
switch even a four fits. After a direct even arrival the sole
unmarked direct gap is one. Marked gaps two, three, and four
give $2,7/2,4$, respectively.

On a cycle of $r$ returns and $s$ shortcuts, $w_{j+r}=w_j$,
$k_{j+r}=k_j+s$ even if a winner is off the cycle. Multiplication
around the actual cycle gives $2^s>3^r$. Summing (4) over a
lap gives $5M\ge2s-3r>0$ for its number $M$ of marks. Distinct
levels modulo $r$ have distinct middle values. On escape
all $w_j$ are distinct. With $\theta=\log_2 3$, (3) and (4)
on $[-n,0)$ give
$$
 5M>(2\theta-3)n+2\log_2(w_{-n}/w_0)-5.
$$
This gives the backward lower frequency at any fixed origin.

## Counting middle values on escape

Multiply $w_j$ by $1,2/3,1/6$ according to the same three
arrivals to obtain $V_j$. By (3) the ratio $V_j/V_{j+1}$ is
strictly below the entry for the outgoing step in this table.
A blank is impossible by the residue rule.
$$
\begin{array}{c|ccccc}
 \text{arrival}&1&2&3&4&\text{switch}\\ \hline
 \text{even}&1&4/3&4&16/3&1\\
 \text{odd}&2/3&8/9&&&2/3\\
 \text{switch}&1/6&2/9&2/3&8/9&1/6
\end{array}
$$
Only marks can decrease $V$, and there $V_j=w_j$. Since
$V_j\to\infty$ towards negative levels, the first backward
crossing of $X>V_0$ gives a marked $q$ in $[X,16X/3)$.

For the longer interval bound consider direct gaps $a,4,4$
from $x$, where $a$ is even. Write $Sx=12u+1$ and $S^3x=z$.
Then $64z=27u+7$. If $3\nmid u$, the unit $u$ has gaps
$1,2,1$ leading to $(27u+23)/16=4z+1$. Indeed the latter
identity gives $9u+5\equiv8\pmod{16}$, so $u\equiv3\pmod4$
and the first two gaps are exact. The output after the third
is odd. Now $S(4z+1)=Sz$ with two extra shortcuts. Thus
$$
 S^4u=S^4x,\quad H_4(x)-H_4(u)=a+2,\quad
 2^{a+2}u=x-(2^a-1)/3<x.
$$
This contradicts permanence at the fourth return. Therefore
$3\mid u$, $a=2$, and $x=16u+1\equiv1\pmod3$ by (2).

Set $R=9/8$, $K=128/27$. For $M$ marks in $[a,b)$, $a<b$,
$$
                    V_a/V_b<R^2 K^M.                         \tag{5}
$$
Indeed the table allows a factor one per unmarked step and $K$
per mark except for marked fours, costing $KR$. Group consecutive
marked fours into runs. Each has length at most two by the
preceding exclusion. Its preceding step is direct even. For a
single four this step is either unmarked with bound at most
$1/R$, or a marked two with bound $4/3\le K/R$. For two fours
the preceding step must be a two from a source one modulo three.
It is either marked with $4/3\le K/R^2$ or follows a switch
with $2/9\le1/R^2$. Distinct runs use distinct preceding steps.
Only a run at the left boundary can lack its preceding step,
costing at most $R^2$. This proves (5).

For $Y>X>V_0$ take the first backward crossing $V_a\ge Y$
from zero and then the least $b>a$ with $V_b<X$. Every mark
strictly between has $q\in[X,Y)$. At most one of the $M$ marks
is lost, at $a$. Thus for the number $N$ of distinct such
middles in the component,
$$
              Y/X<V_a/V_b<R^2K^{N+1}=6K^N.
$$

## The two limits

A fixed middle passing at every depth gives three permanent
winners by nesting and (2). The terminal condition excludes
the whole component of one. Conversely each mark passes at
every depth. Distinctness at all depths further excludes every
periodic tail, including one reached later by the winners.
Our counts supply a mark in each required component. Bounded
nondecreasing integer minima stabilize and hence give a fixed
survivor, while a survivor bounds every minimum. This proves
both equivalences. Without escape, each fixed bounded band
eventually loses every candidate by finiteness. With escape,
the crossing in every sufficiently large band supplies a
permanent survivor there.
