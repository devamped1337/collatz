---
name: theory/models_computation/tao_power_rate/L15336_sharp_band_coverage_in_eighteen_returns/_proof
desc: |
  Enumerate inverse paths by duration and subtract their
  cutoff intervals on each residue progression. Six intervals
  widen at twelve returns. From thirteen through seventeen the
  remaining intervals have width three and disjoint cutoffs.
tags: []
sources: []
created: 2026-12-26T05:32:13Z
updated: 2026-12-26T05:32:13Z
---

# theory/models_computation/tao_power_rate/L15336_sharp_band_coverage_in_eighteen_returns/_proof

***

Use the [statement's notation](_index.md). The proof reduces the
infinite range of integer cutoffs to a finite enumeration of
inverse paths. The [program](evidence/main.py) checks the
enumeration, the orders of the endpoints on whole progressions
and the arithmetic below.

## Cutoffs from one inverse path

A unit source $x$ belongs to the band at precisely the integer
cutoffs
$$
 \lfloor 2x/3\rfloor+1\le X<x+1.
$$
Starting at an odd unit $y$, try the parents $(2^g y-1)/3$
for $g\ge1$. The condition of integrality picks the positive
even exponents for $y\equiv1\pmod3$, the odd ones otherwise.
The first integral parent is positive and each subsequent one
is four times the previous one plus one. Discard multiples
of three as sources and as intermediate sites. Every retained
parent is odd and has exactly the stated gap, since its image
is odd.

Consider first the strip
$$
 \left\lfloor\frac{128y-5}{9}\right\rfloor+1\le X<1024y+1.
$$
It has $y<X$. A word of $k$ gaps of sum $h$ arriving at $y$
from $x$ has $2^h y\le4^k x$ by $3z+1\le4z$ at every departure.
Here $x<1536y$, so $h\le2k+10$. Once $X<40y$ the bound
$x<60y$ gives $h\le2k+5$.

For $y=y_0+pq$ with $q\ge0$ integral and $p=2\cdot3^{k+1}$,
a legal word at $y_0$ remains legal at every $y$ and conversely.
In fact every ancestor up to depth $k$ shifts by a multiple
of six. The source of a word shifts by $dq$ for
$d=2^h p/3^k$. Thus each word supplies a cutoff interval
whose endpoints have increments $2d/3,d$ in $q$. For an
individual small target the same formulas use $p=d=0$.

## Exact enumeration in the strip

Use all unit targets below 29 individually. The other targets
begin with the unit representatives in $[29,47)$ at step 18,
the modulus $2\cdot3^2$ for the first return. Each row begins
with the whole strip. At stage $k$, enumerate every legal
$k$-gap word within the duration bound and subtract its cutoff
interval. Here are details of the two finite operations.

* Represent an endpoint $aq+b$ by the pair $(a,b)$. Sort the
  endpoints by these pairs. The check verifies that the second
  coordinates are nondecreasing in the sorted order. Hence the
  same order works for every $q\ge0$, allowing ties. Put weight
  $+1$ on the retained set from the preceding stage and subtract
  one for each source interval. Keeping precisely the intervals
  of weight one leaves exactly the cutoffs still missing the
  target. Equal endpoints can bound empty intervals.
* For each surviving progression, substitute $q=3q'+i$ for
  $i=0,1,2$. An endpoint becomes $(3a,b+ia)$ and the target
  becomes $y_0+pi+3pq'$. This is the modulus required by the
  next stage. Keep individual targets separate.

The first ten stages use $h\le2k+10$. At stage ten every
remaining right endpoint is at most $40y$, checked at its first
point and on its increment. The upper endpoint is excluded.
Thus $h\le2k+5$ suffices at every later stage. From stage 12
on no individual small target remains and each surviving
progression has exactly one interval
$$
 y=y_0+pq,\quad 0<y_0<p,\quad
 sq+u\le X<tq+v,\qquad 0<u<v,\quad 0<s\le t.
$$
The numbers of such rows at stages 12 through 18 are respectively
$24,12,14,7,7,2,0$.

## Targets below the strip

For $X>1024y$ take the first positive gap giving a unit
$z=(2^g y-1)/3$ with $z\ge X/1024$. Eligibility means
$2^g y\equiv4,7\pmod9$. The powers of two run through the
six units modulo nine and the eligible exponents differ
cyclically by two and four. If $g\le4$ then $z<16y/3$.
Otherwise a previous eligible parent $z'<X/1024$ gives
$z\le16z'+5$. Both estimates imply $z<X/40$ since $X>1024$.
The strip enumeration reaches $z$ by ten returns and $y$
by eleven. Thus the rows remaining from stage 12 describe
the whole problem.

## The change from linear loss to one possible miss

At stage 12 each row contributes
$X(1/s-1/t)+O(1)$ targets, by counting the integers
$(X-v)/t<q\le(X-u)/s$ with $q\ge0$. Six rows have $s<t$.
The sum of $1/s-1/t$ over all 24 rows is exactly
$6487/990677827584$.

The next table gives the full calculation for stages 13 to 17.
In each row put
$$
 y=a+9565938q,\qquad X=b+dq+j,\qquad
 j=0,1,2,\quad q\ge0
$$
with $j,q$ integers. At stage 13 use every row and every $q$.
For $k=14,15,16,17$ keep precisely the indicated residues of
$q$ modulo $3^{k-13}$. A star permits every residue and a
blank permits none. The table records $H_X(y)>k$ within
$9X>128y-5$.

| $a$ | $b$ | $d$ | 14 | 15 | 16 | 17 |
|---|---|---|---|---|---|---|
| 1241233 | 31383270 | 241864704 | | | | |
| 1807333 | 68544774 | 362797056 | | | | |
| 2467573 | 55457766 | 214990848 | | | | |
| 3655463 | 61616358 | 161243136 | $*$ | 5 | | |
| 4429879 | 112004838 | 241864704 | 2 | | | |
| 5138971 | 153995238 | 286654464 | $*$ | 3 | 3,12,21 | 21 |
| 5494973 | 82331622 | 143327232 | $*$ | 2 | 2,11,20 | 2 |
| 5656219 | 127121382 | 214990848 | 0 | 0,3,6 | 18 | |
| 7618525 | 192626406 | 241864704 | | | | |
| 8397635 | 159244038 | 181398528 | | | | |
| 8844865 | 198784998 | 214990848 | | | | |
| 9002185 | 303481062 | 322486272 | $*$ | 4 | | |

Indeed, substituting each allowed residue and the indicated
step into the table gives exactly the corresponding set of
rows in the enumeration. In every row $s=t$, $v=u+3$,
$0<u<v\le s$, and $9u\ge128y_0$, $9s\ge128p$.
Thus the three cutoffs form complete residue classes modulo
$s$ from $X=1$ onward, each with $128y\le9X$.
Expanding each such class modulo their common multiple
$23219011584$ produces no duplicate residues at any one
stage. The five sizes are $3789,1581,261,93,9$, proving
the periodic count and the bound of one. At 17 the last
two rows after lifting give exactly the two families in the
statement, and at 18 neither survives. For the example,
direct iteration of $546029461$ gives $24626849$ at return 18.

## Sharp margins

For $12\le k\le17$ the test $BX>Ay-C$ in the statement implies
$9X>128y-5$, by comparing the two linear lower bounds at $y=1$
and their slopes. On each residual row the checker verifies
$$
 Ap\ge Bt,\qquad Ay_0-B(v-1)\ge C.
$$
Consequently even the last missing cutoff in the interval
satisfies $BX\le Ay-C$. At each depth at least one row
has equality in both comparisons, giving infinitely many
counterexamples at equality with $y/X$ tending to $B/A$
from above.

At depth 18 use $y=223+2\cdot3^{19}q$ and $9X=128y-5$.
Here $y<X<40y$. For every word with $k\le18$ and
$h\le2k+5$, the enumerated source at the first point lies
below $X$ or at least $3X/2$, and the corresponding weak
inequality on increments keeps it on the same side. This
proves the sharpness at 18. Finally the direct check takes
all 528 starts at $X=3171$ to one within 78 returns without
visiting 223. Since $S1=1$, none will ever visit 223.
