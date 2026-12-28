---
name: theory/models_computation/tao_power_rate/L16120_one_sided_correction_gaps/_proof
desc: |
  Extract a bounded site from a path with substantial correction.
  Compare dyadic spacings at successive levels and count distinct
  small numerators. An inverse limit gives the right-gap test.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16120_one_sided_correction_gaps/_proof

***

Use the [statement's conventions](_index.md). Only existence
of the special minimizing pairs and existence of some gap
use other claims.

## 1. Corrections and levels

On a nonrepeating trajectory the reciprocal sum over sites
above $Y$ tends to zero uniformly as $Y$ grows. Indeed in
$[2^b,2^{b+1})$ the words of $b$ initial parities are all
distinct. Changing a start by $2^a$ keeps the first $a$
parities and changes the site at $a$ by the odd number
$3^{J_a}$, where
$J_a$ counts the odd departures. This gives the bijection
inductively. Words with more than $3b/5$ ones number
$O(2^b e^{-c b})$ by the binomial tail. The others give
images at date $b$ at most $3\cdot3^{3b/5}$, by iterating
the affine branches. These images are distinct along a
nonrepeating trajectory, and $3^{3/5}<2$. Sum the two
bounds times $2^{-b}$ over the octaves. This proves the
tail estimate and $0<q(x)<1$.

Label each odd site by $(j,h)$ increasing by $(1,g)$ at
each odd return, with both labels zero at the reference.
For any site use an odd meeting with the reference path.
Continuing the meeting leaves both differences unchanged,
and nonrepetition forces any two meetings to agree after
continuation. Write $i=j(m)$. Cancelling tails gives
$$
 q(Uy)=q(y)(1+1/(3y)),\qquad
 \frac{q(y)}{q(m)}=3^{i-j(y)}2^{h(y)-h(m)}\frac ym.            \tag{3}
$$
Consequently two distinct units in the component have
distinct values, by the valuations at three and two.

## 2. Accumulation from the left

Every unit $w$ has arbitrarily large unit predecessors
$(2^g w-1)/3$. One can take $2^g w\equiv4\bmod9$, since
two generates the six units modulo nine. Their corrections
increase to $q(w)$ as $g$ increases. Values on levels tending
to positive infinity tend to one uniformly. Indeed the
future then avoids every fixed finite set of odd sites,
so apply the tail estimate. All levels are occupied by
following returns and taking unit predecessors. It follows
that $\overline{D_i}$ contains $F_i$, including one.

Conversely take a sequence of distinct unit values in
$F_i$ converging to $b<1$. Pass to a subsequence on one
fixed level $j\ge i$, possible by the uniform limit just
proved. Each trajectory must hit a bounded odd site,
since otherwise the reciprocal tail would make its
correction close to one. Pass to a common such site $v$.
Each source reaches it in exactly $j(v)-j$ returns.

Read the finitely many inverse gaps from $v$ toward the
source. On successive subsequences fix each gap or make
it tend to infinity. The latter must happen at least once
since all sources differ. Let $w$ be the last fixed site
before the first such gap in inverse order. The next site
tends to infinity, and so do all remaining inverse sites,
since a bounded number of forward returns on bounded
inputs have bounded output. Their finitely many correction
factors tend to one. Thus $b=q(w)$ at a level strictly
above $j$, and the approaching values are strictly below
$b$. This proves the closure and derivative assertions,
and excludes any right approach to a value below one in
a fixed $F_i$. Distinctness and the uniform limit at high
levels give the intersection assertion. In particular
$F_i$ is compact and its minimum occurs in $D_i$, since
a unit predecessor lowers the value at every higher level.

## 3. The base spacing and adjusted meetings

By Section 2 take $0<c_m\le1$ with $r(y)\ge c_m$ for
$r(y)>0$ on levels at least $i$. For $k=i-j(y)$ write
$e=h(y)-h(m)$. By (3),
$$
 r(y)=3^k2^e y-m,\qquad r(Uy)=r(y)+3^{k-1}2^e.                 \tag{4}
$$
For $k\ge0$ and $0<r(y)<1$, necessarily $e<0$, and
$r(y)$ is a positive multiple of $2^e$. Thus
$r(Uy)\le(1+3^{k-1})r(y)$. If $m,Um$ minimize on their
levels, then all later unit levels have $r\ge r(Um)=1/3$
by the predecessor comparison. At level $i$ use (4)
with $k=0$ to get $r\ge1/4$ whenever positive.
[[theory/models_computation/tao_power_rate/L13888_paired_unit_criterion/_index|L13888]]
gives infinitely many unimprovable pairs $m,Um$ in this
component, with $Um=12n+1$ and $m=16n+1$ or $64n+5$ as
specified there. Unimprovable here means minimizing on
the unit level. Two units of the same level have a common
odd endpoint after the same number of returns. Initial
halvings align the different shortcut times, and (3)
makes the smaller adjusted start precisely the one with
smaller $q$. This establishes the asserted special case.

At an adjusted meeting continue to a common odd endpoint.
Writing $v$ for the odd part of $w$, cancellation shows
$j(v)=i+k$ and $q(v)/q(m)=w/(3^k m)$, since initial
halvings do not change the accumulated correction.
For $3\nmid w$ the comparison with $q(Um)$ now excludes
the indicated interval for minimizing pairs. For
$w=3^k m$ we have $q(w)=q(m)$. Since $Uw$ is a unit at
level $i+k+1$, its value tends to one if such meetings
occur for unbounded $k$, whereas by (3) it tends to
$q(m)<1$.

For a single such meeting put $z_l=4^{k+1-l}3^l m+1$
for $1\le l\le k$. These are units with $Uz_l=z_{l+1}$
for $l<k$ and $Uz_k=Uw$, by direct substitution.
Thus $z_1$ has level $i+1$. The first $k-1$ gaps from
$z_1$ are two and the last is $g(w)+2$, giving
$h(z_1)=h(m)-2k$ since $h(w)=h(m)$. Formula (3) gives
$r(z_1)=1/(3\cdot4^k)$. This also excludes these meetings
for minimizing pairs.

## 4. Gain over the product of one-step bounds

Suppose $j(y)=i-K$, $K\ge1$. Write $y_K=y$,
$y_{k-1}=Uy_k$, $r_k=r(y_k)>0$, and set
$$
 \rho_k=\min(1,r_k),\qquad
 A_k=(1+3^{k-1})\rho_k/\rho_{k-1}\quad(1\le k\le K).
$$
Then $A_k\ge1$ by (4) and $\rho_0\ge c_m$. If $r_k\ge1$
we have $A_k=1+3^{k-1}$. The other indices, with
$r_k<1$, form a final interval. At each such index set
$D_k=2^{h(m)-h(y_k)}r_k$, a positive integer. Now (4)
gives
$$
 A_k\ge\frac{1+3^{k-1}}{1+3^{k-1}/D_k}
      \ge\tfrac12\min(D_k,3^{k-1}),\qquad
 2^{g(y_{k+1})}D_k=3^k+D_{k+1}                                 \tag{5}
$$
where the equality uses $k<K$.

Consider a block $M\le k\le R\le3M/2$ with $M$ large.
Among indices $k<R$ in the final interval satisfying
$D_{k+1}\le3^{M/4}$, the $D_k$ are distinct. In fact a
repetition at $k<l$ gives by (5)
$$
 \left|2^{g(y_{l+1})-g(y_{k+1})}-3^{l-k}\right|
 \le 3^{M/4}(1+3^{l-k})3^{-k}<1 .
$$
The exponent on two is positive since
$3^l>3^k+3^{M/4}$. The two integers cannot agree.

For these distinct indices the sum of the positive parts
of $\ln M-\ln A_k$ is at most
$\sum_{d=1}^{2M}\ln(2M/d)=O(M)$ by (5). Indices outside
the final interval have no deficit. For every remaining
$k<R$ in that interval, $D_{k+1}>3^{M/4}$. Thus (5)
gives $A_{k+1}\ge M^2$, so the surplus above $\ln M$
at $k+1$ covers the entire possible deficit at $k$.
These successors are distinct. Index $R$ alone can cost
at most $\ln M$. Hence
$$
 \sum_{k=M}^R\ln A_k\ge\sum_{k=M}^R\ln k-O(M).
$$
Partition downward starting at $R=K$, each time taking
$M=\lceil2R/3\rceil$ and the next endpoint $M-1$.
The sum of the $M$ is $O(K)$, and the bounded initial
indices cost only a constant. Multiplying proves (1)
at exact depth $K$. For smaller depths use that both
$1/\prod_{s<K}(1+3^s)$ and
$K!e^{-CK}/\prod_{s<K}(1+3^s)$ are nonincreasing in
$K\ge0$.

## 5. A real inverse series

For any inverse path as in (2), substitution and (3) give
$$
 \sum_{a=1}^n3^{a-1}2^{-G_a}
 =z_0-3^n2^{-G_n}z_n
 =z_0(1-q(z_n)/q(z_0)).
$$
Also $3^l2^{-H_l(m)}m=z_0q(m)/q(z_0)$. Partial sums
increase strictly, so equality (2) gives an approach from
above.

Conversely suppose unit values decrease to $q(m)$ from
above. By Section 2 their levels tend to minus infinity.
As there, take a subsequence hitting a common bounded odd
site. Extend the paths forward to a common $z_0=U^l m$
with $l\ge1$. Their lengths in returns to $z_0$ tend to
infinity. Suppose the inverse path through $z_a$ has been
fixed on a subsequence. Then $q(z_a)>q(m)$, so the
correction on the segments up to, but excluding, $z_a$
is bounded away from one along a tail. The uniform
reciprocal bound forces a bounded unit strictly before
$z_a$. Take a subsequence with this unit fixed. Its path
to $z_a$ is unique, so this fixes the next predecessor.

The decreasing $q(z_a)$ have limit at least $q(m)$. A
strictly larger limit would allow one common bound for
the forced units at every stage. They must have levels
strictly below $j(z_0)-a$, impossible in a fixed finite
set. This proves (2).

Finally, [[theory/models_computation/tao_power_rate/L13827_product_of_meeting_ratios/_proof|L13827, the ordinary left endpoints]] shows that the closed
logarithmic unit range is null and that every complementary
gap within its hull starts at an attained unit value.
The hull has positive length by (3). At the left endpoint
of any gap, (2) is therefore impossible.
