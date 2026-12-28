---
name: theory/models_computation/tao_power_rate/L15976_four_level_winners_and_switches/_proof
desc: |
  Two functions on seventeen states count selected levels
  and control the jump between marks. A common family of
  gap-two winners keeps the finite searches nonempty.
tags: []
sources: []
created: 2026-12-27T07:43:02Z
updated: 2026-12-27T07:43:02Z
---

# theory/models_computation/tao_power_rate/L15976_four_level_winners_and_switches/_proof

***

We prove [[theory/models_computation/tao_power_rate/L15976_four_level_winners_and_switches/_index|L15976]].

## 1. Local rules

Use the [[theory/models_computation/tao_power_rate/L15335_three_consecutive_cost_winners/_proof|proof of L15335]].
Its attainment argument gives the permanent winners on the
reference levels. Every finite run of these winners can be
compared at one later terminal. Continuing a meeting adds
the same duration to both sides, so $\ell_j$ is well defined.

For successive winners $w,w'$ and increment $\ell$, the
adjacent-depth inequality there gives
$$
 0<2^\ell w'-3w\le1,\qquad
 w/w'<2^\ell/3.                                               \tag{1}
$$
This also holds for successive inverse winners read in order
of decreasing depth at a finite terminal. A nonnegative
increment must be the least unit parent gap $b\in\{1,2,3,4\}$
of $w'$, with $w=P(w')$. A gap three or four requires
$w\equiv1\pmod3$, while an odd gap leaves $w'\equiv2\pmod3$.
For a switch $\ell=-v<0$, (1) gives
$$
 w'=3\cdot2^v w+a,\qquad 0<a<2^v,\qquad a\text{ odd},\quad 3\nmid a.
$$
Strictness at the upper endpoint follows from oddness.

Round $-5$ to $-4$ and every increment at most $-6$ to $-6$.
A switch may always be allowed as the next symbol for an
upper estimate. Use the following possibilities for a next
positive symbol, keeping a superset where convenient.

| Previous symbol | Next positive symbols |
|---|---|
| $-6,2,4$ | $1,2,3,4$ |
| $-4,-3$ | $1,2,3$ |
| $-2$ | $3,4$ |
| $-1$ | $1$ |
| $1,3$ | $1,2$ |

For $v=1,2$ only $a=1$ is legal, giving respectively
$w'\equiv3\pmod4$ and $w'\equiv5\pmod8$.
For $v=3,4,5$ a direct four requires $w'\equiv5\pmod{32}$
and $a\equiv1\pmod3$. Reducing modulo $2^v$ forces $a=5$,
a contradiction. After $(-3,2)$ the only arrival is
$24w+1$ since the gap two requires $a\equiv1\pmod8$.
Its image $18w+1$ is three modulo four, so a following
positive symbol must be one.

By the fourth-return comparison in L15335, for three direct
gaps $a,4,4$ with even $a$, the second source $12u+1$
has $3\mid u$ and $a=2$. In particular forbid $444$.
This rule uses permanence through the next return.

## 2. Counting and locating the marks

At level $j$ take the pair of preceding rounded symbols
if listed in the table, otherwise the last symbol. Use
$D,B$ as follows.

| State | $D$ | $B$ |
|---|---:|---:|
| $-6$ | 0 | $32768/243$ |
| $-4$ | 4 | $8192/243$ |
| $-3$ | 6 | $128/27$ |
| $(-3,2)$ | 7 | $4/3$ |
| $-2$ | 8 | $256/27$ |
| $(-2,4)$ | 13 | $16/9$ |
| $-1$ | 10 | $8/9$ |
| $1$ | 14 | $4/3$ |
| $12$ | 15 | 1 |
| $2$ | 5 | $2048/81$ |
| $22$ | 15 | 1 |
| $24$ | 10 | $128/27$ |
| $3$ | 13 | $16/9$ |
| $32$ | 14 | $4/3$ |
| $4$ | 5 | $2048/81$ |
| $42$ | 14 | $4/3$ |
| $44$ | 10 | $128/27$ |

For a rounded symbol $c$ taking state $s$ to $t$, write
$e$ for the mark indicator at the departure and $K=2048/81$.
Then
$$
 2c-3\le D(t)-D(s)+10e,\qquad
 \frac{2^c B(t)}3\le
 \begin{cases}
 B(s)&e=0,\\
 K&e=1.
 \end{cases}                                                  \tag{2}
$$
Also $B(s)\ge1$ at marks. These are finite substitutions.
For each row append each of $-6,-4,-3,-2,-1,1,2,3,4$
allowed by Section 1, deleting $444$ and $(-3,2,c)$
with $c>1$. Take the longest listed suffix for $t$.
Use $e=1$ precisely when the row and appended symbol
form a listed triple. Every marked or forbidden triple
has its first pair in the table. The maximum of
$2c-3+D(s)-D(t)$ is zero without a mark and ten with
one. The respective maxima of $2^cB(t)/(3B(s))$ without
a mark and $2^cB(t)/3$ with one are one and $K$.
The [[theory/models_computation/tao_power_rate/L15976_four_level_winners_and_switches/evidence/_index|finite checks]]
give this calculation using integer and rational arithmetic.
Rounding only increases the left sides of (2).

On a cycle the increments sum over a least lap to its
duration $s$ even if the winners are off the cycle,
by continuing all meetings through that lap. Multiplying
the cycle equations gives $2^s>3^r$. Thus summing (2)
gives $10M\ge2s-3r>0$ for the mark count $M$.
On escape, (1) and (2) on $[-n,0)$ give
$$
 10M>(2\log_2 3-3)n+2\log_2(w_{-n}/w_0)-15.
$$
Since $w_{-n}\ge1$, this gives the lower frequency.

For the location bound let $V_j=w_j/B(s)$ using the
state at $j$. An unmarked departure has $V_j<V_{j+1}$
by (1) and (2). At a mark $V_j\le w_j<K V_{j+1}$.
On escape all levels have different winners, so $V_j$
tends to infinity backwards. For $X>V_0$ the first
backward crossing $V_j\ge X>V_{j+1}$ must therefore
be a mark with $X\le w_j<KX$.

## 3. Recovering the four sources

Every mark ends with two direct steps, so the L15335
middle is $q\equiv1\pmod{12}$ and $p=P(q)$.
For direct triples the first two gaps are those of
$P(p)$ and $p$ in that order. Using the least eligible
parent gap gives

| $q\bmod27$ | 1 | 4 | 7 | 10 | 13 | 16 | 19 | 22 | 25 |
|---|---|---|---|---|---|---|---|---|---|
| First two gaps | 22 | 32 | 24 | 22 | 12 | 24 | 42 | 12 | 44 |

For $244$, Section 1 forces $p=12u+1$ with $3\mid u$,
so $4q=9u+1$ gives $q\equiv7\pmod{27}$. In the switched
cases $p=12x+1$, again $4q=9x+1$, now with $x$ a unit.
This gives $q\equiv16,25\pmod{27}$. In these two classes
the formula for $x$ always gives a positive odd unit.
The mark list therefore gives precisely the stated filter.
For each of the nine residues there are eight choices
modulo 32 congruent to one modulo four. Of these, four,
two and one have gaps two, three and four respectively,
by solving $3q+1\equiv2^g\pmod{2^{g+1}}$.
This gives $4\cdot7+4\cdot3+1=41$ classes modulo 864.

The switch cannot be discarded merely by looking at
finite winners. At terminal 1153 the consecutive sources
and durations from depth seven down to zero are
$$
 (8635,14),(103621,16),(19429,12),(3643,8),
 (43717,10),(8197,6),(1537,2),(1153,0).
$$
The finite recurrence below verifies the two occurrences
of $(-2,4,4)$. This example does not require switches on
any infinite component.

## 4. The finite tests

Membership in the table is independent of depth. For fixed
$q$ a strict loss by $x(q)$ persists at every greater depth
by appending the same suffix. Thus nesting follows from
L15335. Every marked middle belongs to all the required
tests, including the extra test by permanence and the
distinctness test on escape. Conversely each restricted
intersection is contained in its original intersection.
The L15335 criteria and Section 2 give the claimed
equivalences, since bounded minima of nested nonempty
integer sets force a common member.

For nonemptiness use $v_i=1+2\cdot4^i3^{d+2-i}$ for
$0\le i\le d+1$. At target $v_0$, $v_i$ wins at depth
$i$ with duration $2i$. Indeed it is the least-gap unit
parent of $v_{i-1}$. Inductively a switch $-t$ would
require $1\le t\le i-2$ by the minimum duration $i$,
and $0<v_{i-1}-3\cdot2^t x<2^t$. The difference must
be one by reduction modulo $2^t$, forcing $x$ even.
Thus $q=v_{d-1}=1+54\cdot4^{d-1}$ has direct pattern
$222$ with $x(q)=v_{d+1}$. The $v_i$ strictly increase
and $Sv_0=2+3^{d+3}$ lies strictly between $v_1$ and
$v_2$. This proves distinctness and gives a finite search
bound for every version.

For the reported minima scan $q=13,25,\ldots$ through the
cap in steps of twelve. Keep the least unresolved depth,
initially two. Advance it at the current $q$ while the test
passes. At the first failure discard $q$ by nesting. For
each trial the only possible terminal is $S^{d-1}q$.
Reject one as terminal. To construct $z_i$ from
$z=z_{i-1}$ of duration $h$, start with $P(z)$ and gap
$b$. Every better candidate by (1) must have increment
$-t$, $1\le t\le h-i$, and source
$\lfloor z/(3\cdot2^t)\rfloor$. Check the unit, endpoint
and duration exactly. Among valid candidates minimize
the normalized cost, equivalently maximize
$2^b(z-3\cdot2^t x)$ against the parent score one.
Indeed the scaled cost is $3\cdot2^{b+t}x$ against
$2^b z-1$. A rejected shallower depth can also discard
the candidate for any remaining depth. The
[[theory/models_computation/tao_power_rate/L15976_four_level_winners_and_switches/evidence/_index|full scan]]
records the minima and checks distinctness at every
record. The first restricted failure through the cap
is at 162 and the first original failure at 174.
