---
name: theory/models_computation/tao_power_rate/L15338_component_tests_at_missed_sites/changes
desc: |
  Check that rounding an inverse endpoint leaves no
  isolated hole on the progression. This bounds changes
  of simultaneous presence for every finite list of
  arrows. Pool the exceptional paths over a dyadic
  interval to obtain the extra power for adjacent graphs.
tags: []
sources: []
created: 2026-12-26T06:49:01Z
updated: 2026-12-26T06:49:01Z
---

# theory/models_computation/tao_power_rate/L15338_component_tests_at_missed_sites/changes

***

Continue the [proof](_proof.md) of the [claim](_index.md).
Write $H_X(v)$ as in [[theory/models_computation/tao_power_rate/L15336_sharp_band_coverage_in_eighteen_returns/_index|L15336]] for the first return number
from a unit of $[X,3X/2)$ to $v$. This differs from the
shortcut peak $H(v)$.

## A lower endpoint cannot open an isolated gap

Let $X=3171+20736i$ with $i\ge8$. Suppose a unit $y<X$ reaches
$v=S^k y$ in $k\le18$ returns taking $r$ shortcut steps. Put
$\alpha=2^r/3^k$. Then
$$
 \alpha\le128/9,\quad \alpha v\ge X
 \quad\Longrightarrow\quad H_X(v)\le k.                    \tag{A}
$$
In particular a word satisfying $X\le\alpha v<3X/2$ at such a
slope suffices for a visit whenever its inverse source is a unit.
Indeed that source is at most $\alpha v$, and if it lies below
the band then (A) applies.

Here is the finite proof of (A). At any shortcut date $h$ from
$y$, write $w=T^h y$, $j=J_h(y)$ and $d=2^h w-3^j X$.
An even step leaves $d$ unchanged. An odd step sends $d$ to
$3d+2^h$. At the proposed last date $d\ge0$ and
$$
 2^{r-k}\le(128/9)(3/2)^{18}<2^{15}.
$$
Thus $h-j\le14$ at every earlier date as well. While this bound
holds, $d\le-2^{j+14}$ is preserved, since at an odd step
$3d+2^h\le-2^{j+15}$. This permits pruning at any such date.
Initially $d=y-X$, so only $y=X-2s$ for $1\le s<8192$ and
$3\nmid s$ need be tried. Here $X$ is odd and divisible by three.

Use the pair of progressions
$$
             (X,w)=(x+u n,b+c n),\qquad n\ge0
$$
with integer $n$, initially $x=3171+20736\cdot8$, $u=c=20736$,
$b=x-2s$. Maintain $2^h b=3^j x+d$, $2^h c=3^j u$.
If $c$ is odd split into $n=2m$ and $n=2m+1$. After this the
whole row has the same parity of $w$, so it advances affinely.
At an odd site $w$ we have completed exactly $j$ returns. Discard
the row if an inverse word of length at most $j$ certifies a
band visit there. Indeed that visit followed by the rest of the
original path reaches $v$ within $k$ returns.

For this positive certificate only, search parents
$((2^g b-1)/3,2^g c/3)$, keeping integral units for the first
coordinate. After fixing the parity, $c$ is divisible by
$2\cdot3^{j+1}$, by the displayed invariant and $3\mid u$.
All inverse increments are multiples of six through $j$ returns.
Each integral inverse parent is positive and odd, and its forward
gap is exact. A row $(b,c)$ certifies a source whenever
$$
              x\le b<3x/2,\qquad u\le c\le3u/2.
$$
The right inequality on increments allows equality. The source
then lies in the half-open band for every $n\ge0$. Any limit on
this search is safe because an unsuccessful search retains the row.

The accompanying program uses $1\le g<48$ of the admissible parity.
For a parent $p$ with $m-1$ inverse steps still allowed it stops
trying larger gaps when $2^m(p+1)>3^{m-1}(3x+2)$. This shortcut
is optional. It tests each remaining odd row for $d\ge0$ and
$9\cdot2^h\le128\cdot3^j$, raising an error if both hold. It
continues through return 18 whether or not the latter inequality
holds at an intermediate return. There are 47671 nodes including
the calls for parity splits, after pruning by $h-j$ and $d$.
At returns 0 through 11, respectively, the numbers of odd rows
retained after the source search are
$$
   5461,2024,1932,633,278,216,169,121,58,33,20,14 .
$$
None remains at return 12. No row fails the test. This proves (A).

## Applying the check

For a fixed unit tail $v$ the arrow is present exactly when $H_{X_i}(v)\le18$.
Use $2x/3<X_i\le x$ for the admissible indices of
a source $x$. Adjoin the half-line $X_i>(128v-5)/9$ by [[theory/models_computation/tao_power_rate/L15336_sharp_band_coverage_in_eighteen_returns/_index|L15336]].
On the real $X$-axis each such source contributes a half-open
interval $(2x/3,x]$ while the half-line is open on the left. For the remaining
indices the finite list of possible words is bounded by
$2^r v\le4^k x$, $x<64v/3$, hence $r\le2k+4$. Each source has
the form $x=\alpha v-B$ with $B\ge0$ a word constant.
Take two consecutive components of the resulting union of real
intervals. Sample at $X_i$ only after forming this union.
If their facing slopes differ, any nonempty gap between them has
length $\gg v$ for all large $v$, uniformly by finiteness.
If their slopes agree, write $y=\alpha v-B$ for the closed right
endpoint of the first component. By the guaranteed half-line we
may assume $\alpha\le128/9$ for large $v$. The next open left
endpoint is at most $\alpha v$, for both a source interval and
the guaranteed half-line. Every sampled point in the gap would
therefore have $y<X_i\le\alpha v$, impossible by (A) since the
source $y$ reaches $v$ in at most 18 returns. Equality at the
open left endpoint is included in this argument.

Consequently each run of sampled misses of a large tail $v$ has
length $\gg v$, apart from clipping at the boundary. The initial
gap has that length as all possible slopes are positive. The
finitely many $i<8$ are harmless. For a nonempty finite list of
arrows with largest tail $P$ sufficiently large, simultaneous
presence is impossible
before $aP$ and certain after $bP$ for absolute $0<a<b$, by the
graph height bound and [[theory/models_computation/tao_power_rate/L15336_sharp_band_coverage_in_eighteen_returns/_index|L15336]]. Within this range any tail with a
miss has $v\gg P$. Every interior component of the union of their
misses contains a run of length $\gg P$. At most two components
touch the boundaries. This gives an absolute bound on the number
of changes. Bounded $P$ contributes only a bounded initial range
before certain coverage. Thus the bound holds for every list, independent of the length and of $P$.

In particular each single-graph bit for a clearing unit changes
only a bounded number of times. The required list is its route
up to and around its eventual cycle, including the loop at one
when applicable. A nonclearing unit has constant bit one.

For example with nineteen arrows, the path from $5083$ to
one is drawn at $i=2$ and $4$, but its first arrow is missing
at $i=3$. Its actual shortcut peak is $19304$. The restriction
on $X$ in (A) also matters. At $X=100023$ the unit $100021$
reaches $7033$ by gaps five and two, with slope $128/9$ and
$128\cdot7033>9X$. The first band visit to $7033$ takes three
returns. See the [finite checks](evidence/_index.md).

## Other depths

In the [[theory/models_computation/tao_power_rate/L15336_sharp_band_coverage_in_eighteen_returns/_index|L15336]] table of depth-13 exceptions every step is divisible
by 256, and each initial cutoff before adding $0,1,2$ is 6 or 230
modulo 256. Here $X_i\equiv99\pmod{256}$. Thus for any fixed
number of arrows per source from 14 through 19 the same guaranteed
half-line holds. The proof of (A) bounds the required visit depth
by the actual word length, hence the bounded-change conclusion
also holds at each of these depths. The single-graph result needs
only the 18-return coverage from [[theory/models_computation/tao_power_rate/L15336_sharp_band_coverage_in_eighteen_returns/_index|L15336]] when drawing 19 arrows.

## Summability at a deterministic adjacent pair

Use the bounded-change result for the original graphs. Let $A_N$
be the fraction of selected bases that agree and give different bits
in $G_N,G_{N+1}$. Keep the ordinary shift set
fixed. The residue selections may vary with $N$. For all sufficiently small fixed
$p\ge0$,
$$
 \sum_{N\ge2}N^p A_N<\infty
 \quad\Longleftrightarrow\quad
 \sum_{z\ {\rm fertile,\ clearing}}\pi(z)H(z)^p<\infty .
$$
In particular $\sum_N A_N<\infty$ unconditionally. The unit increase
in the exponent of $N$ compared with a full window comes from the
uniform bound on the number of changes, including on exceptional
base rows.

Here is a more precise shell estimate. For each fertile head put
$q_N(z)=|u_N(z)-u_{N+1}(z)|$, and write $a_N=\sum_z\pi(z)q_N(z)$.
There is $e>0$ with
$$
 \sum_{R\le N<2R}|A_N-a_N|
 \le o(1)\sum_{R\le N<2R}a_N + O(R^{-e}).                 \tag{B}
$$
For the lower bound on $A_N$ use the disjoint strict arrivals
in (5) at all fertile $z\le N^\delta$ with $q_N(z)=1$. This
gives $(1-o(1))\sum_{z\le N^\delta}\pi(z)q_N(z)$ by the
uniform relative error. For an upper bound the selected bases
with base-row head $z$ alone have proportion at most
$(1+o(1))\pi(z)$ in this range, by the base-row upper bound in
the proof of (5). In particular no additive error is needed here,
since the restoration error is $o(Z/z)$ uniformly for
$z\le N^\delta$. If the route from the odd part of $T^t y_j$
to that head is drawn in both graphs, its bits agree with the
head's bits. This gives the matching upper bound outside the
exceptional bases. Summing the omitted head weights first over
$N$ costs $O(R^{-\delta\beta})$ on the shell, since each head
has only boundedly many changes and $z>R^\delta$.

It remains to bound the exceptional bases in aggregate. Put
$Y=4MR$ and $t_0=\lfloor(\log R)/4\rfloor$. All the possible
$y_j$ are at most $Y$. Pool those with $F(y_j)>R^\delta$ or
some $t_0\le r\le\tau(y_j)$ with $T^r y_j>Y2^{-r/8}$.
By [[theory/models_computation/tao_power_rate/L14115_discovery_in_two_blocks_and_polynomial_peaks/_index|L14115]], proof §1 (1) and (2), the pool has size $O(R^{1-c})$,
where $c=\min(\delta\beta,c_0/(4\ln 2))>2b$. Outside the pool
the head is reached after $t$ because $y_j>MR$ and
$MR2^{-t}>R^\delta$ on this shell for large $R$. All sites
from $t$ through the head then lie below $MR$ and the required
odd path is drawn in both graphs.

For each fixed pooled $j$ the date $t$ takes at most two values
on $[R,2R)$. For each value, the odd part of $T^t y_j$ is one
fixed unit. Its bit changes only a bounded number of times by
the single-graph theorem, irrespective of whether that base
is selected or synchronization holds. Thus $j$ contributes to
the numerators of $A_N$ at only $O(1)$ indices on this shell.
As $Z\gg R^{1-2b}$, the total exceptional cost is
$O(R^{2b-c})$. This proves (B) with $e=c-2b$.

For $p<e$ the additive errors weighted by $R^p$ sum over
dyadic $R$. On each sufficiently large shell absorb the
relative error by comparison, for example between half and
twice the main sum. There $N^p$ and $R^p$ are comparable.
Thus (B) gives equivalence of finiteness with
$\sum_N N^p a_N$. Sum this
nonnegative series over heads first. A nonclearing head never
changes. Each clearing head of sufficiently large peak $H$ changes
at least once by (1), at most a bounded number of times by the
single-graph theorem, always at $N\asymp H$. Bounded peaks cost
a bounded amount. This proves the stated equivalence.

The same proof of (B) applies to either direction of change kept
separately. It controls changes of the bits. A nonclearing head
contributes nothing to those changes even if its mass is positive.

## Graphs near the base index

Read each shifted row at its own date-$t$ odd part, irrespective
of agreement. We claim that with probability $1-O(N^{-c'})$ for
some $c'>0$ **every row** has constant bit as $i$ ranges over
the window within $\sqrt N$ of $j$. The bits need not coincide
between rows.

Indeed, use the exceptional set from the shell estimate with
$R=N$. For any one shift $h$, the map $j\mapsto j+h$ is
injective. Thus outside $O(N^{1-c+b})$ bases every row has
head at most $N^\delta$ and its path from the odd readout
to that head is drawn in every graph of the window. In the
original choice of $b$ decrease it if necessary so that
$3b<c$. After division by $Z$ the error saves a power.

Among the at most $N^\delta$ small heads there are altogether
$O(N^\delta)$ changes, by the single-graph result. A change
can lie within $\sqrt N$ of only $O(\sqrt N)$ integers $j$.
Even dropping every such base costs $O(N^{\delta+2b-1/2})$
of the sample, again a power saving. All remaining bases
satisfy the claim. In particular reading each shifted row
in its own $G_{j+h}$ instead of $G_j$ changes the bit vector
on at most a power-small fraction of the sample.
