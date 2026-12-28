---
name: theory/g0_cycles/L15416_cycle_gaps_across_denominators/_proof
desc: |
  Recur on the absolute value of a periodic site and sum
  reciprocal contributions. Long positive runs pay through
  their first site. The other cycles have many low visits.
created: 2026-12-26T08:11:36Z
updated: 2026-12-26T08:11:36Z
---

# theory/g0_cycles/L15416_cycle_gaps_across_denominators/_proof

***

We prove [[theory/g0_cycles/L15416_cycle_gaps_across_denominators/_index|L15416]] using the
[[theory/g0_cycles/L15415_multipliers_in_rational_intervals/_index|interval counts of L15415]]. Its part (a)
suffices for the elementary bound. Treat W and H separately
for the weighted bound.

## Sign and denominator

A nonzero cycle has an odd step, since a string of divisions
by two fixes only zero. No step can increase the denominator,
and an odd step would remove a factor of three if there were
one. Hence the denominator is constant and prime to six.
A cycle has one sign since positive points stay positive and
zero is fixed. A minimum of $|x|$ cannot occur at an even site.
On a negative cycle an odd site must satisfy $3x+1<0$. At
the minimum magnitude $\mu$ this gives
$(3\mu-1)/2\ge\mu$, so $\mu\ge1$.

Multiplying the step ratios around the least lap gives
$$
 \Delta=\sum_{\substack{x\in C\\x\ {\rm odd}}}
 \left|\ln\left(1+\frac1{3x}\right)\right|.
 \tag{1}
$$
The correction factors are positive. Their logarithms all
have the same sign. In particular, on a positive cycle with
$\Delta\le2$ the minimum is at least $1/(3(e^2-1))$.

## Counting sites

Work first in one shell $D\le b<2D$, $D\ge1$.
Write $\eta=10^{-9}$ as in L15415. Choose a fixed $A\ge1$
so large that $1/(A\ln2)<\eta/4$. Consider the union of
negative cycles, cycles with minimum greater than $A$, and
cycles with $\Delta\le2$. Let $F(X)$ count all their sites of
absolute value at most $X$, without imposing the period or
lower gap cutoffs. All these sites have absolute value at
least $c_0=1/(3(e^2-1))$.

For $X\ge1$ put $M=D^2X$, $m=\log_2 M$. We claim
$F(X)\ll H_D(X)$, with the following separate choices of
horizon $l$ and bound.
$$
 \begin{array}{c|cc}
 &l&H_D(X)\\ \hline
 \text{(a)}&\lceil2.01m\rceil&
 D^{2.95}X^{0.85}+D^{1.5}X^{0.95}\\
 \text{(b)}&\lceil1.31m\rceil&D^{2\sigma}X^\tau
 \end{array}
$$

Write $L_i=3^{J_i}/2^i$ for the multiplier in $i$ steps
from $x$, where $J_i$ counts odd departures. For large $m$,
except on cycles of period below an absolute constant $n_0$,
$$
 |T^i x|\le |x| L_i M^{\eta/2}\qquad(0\le i\le l).
 \tag{2}
$$
Indeed the corrections on a negative cycle are at most one.
For positive sites above $A$ the sum of their base-two log
corrections is at most $l/(3A\ln2)$ as long as they stay
above $A$. Here $l\le3m$ for large $m$. On a positive cycle
of gap at most two, full laps and one partial lap give the
bound $2(1+l/n)/\ln2$. Choose $n_0$ large enough to make
$6/(n_0\ln2)<\eta/4$, then take $m$ sufficiently large.
Cycles with $n<n_0$ contribute a bounded number of sites in
total. Each binary word of length $n$ and weight $k$ specifies an
affine map with slope $3^k/2^n\ne1$, so has at most one
fixed point.

Count sites satisfying $L_i\ge M^{-\eta}$ throughout by
applying L15415 on $[0,X]$ and $[-X,0]$. For (a) use its
large interval estimate if $X\ge M^{0.84}$. Otherwise
$X<D^{10.5}$, whence
$$
 M^{0.95}=D^{1.9}X^{0.95}\le D^{2.95}X^{0.85}.
$$
For (b) use the full-range bound there under the chosen
hypothesis. In both cases the horizon includes all the dates
that the corresponding estimate needs.

Every remaining site covered by (2) has some image of magnitude
at most $Y=XM^{-\eta/2}$ by date $l$. At a fixed date the
iterate is injective on all periodic points. Indeed equal
images become equal starts by continuing to a common multiple
of the periods. The images stay in the same family and shell.
Including the bounded periods in the first term gives
$$
 F(X)\le C H_D(X)+(l+1)F(Y).
$$
The second term vanishes for $Y<c_0$. Otherwise replace $Y$
by $X'=\max(1,Y)\le Y/c_0$. For large $M$ we have $X'\le X/2$
and
$$
 (l+1)\frac{H_D(X')}{H_D(X)}
 \le(l+1)(c_0^{-1}M^{-\eta/2})^{0.85}\le\tfrac12 .
$$
This uses that every exponent of $X$ is at least $0.85$.
Iteration at fixed $D$ proves the claim by a geometric sum.
Bounded $M$ costs $O(1+M)$ sites by spacing.

## Counting cycles by their gaps

For each cycle in our union meeting $|x|\le1/r$, choose one
such site. Disjointness bounds their number by $F(1/r)$.
On all remaining cycles of the union, $|x|>1/r\ge1$.
The derivative bound for $\ln(1+u)$ on $[-1/3,1/3]$ gives
$|\ln(1+1/(3x))|\le1/(2|x|)$. Thus by (1), each such cycle
with $\Delta\ge r$ contributes at least one to the sum of
$1/(2r|x|)$ over these sites. The count is bounded by
$$
 \sum_{j\ge0}2^{-j} F(2^{j+1}/r)\ll H_D(1/r)
$$
since all the exponents of $X$ in $H_D$ are strictly below one.
All terms are nonnegative, so there is no finiteness assumption.

## Positive cycles with a low visit

Every cycle outside this union has a site at most $A$ and is
positive. For (a) charge one such site per cycle at total cost
$O(D^2)$ by spacing, absorbed by $H_D(1/r)$.

For (b) put $M_A=2AD^2$ and $l_A=\lceil1.31\log_2 M_A\rceil$.
If a cycle has a run of at least $l_A+1$ consecutive sites above
$A$, select the first site $x$ of such a maximal run. Its
predecessor is at most $A$, so $x\le(3A+1)/2\le2A$.
Through date $l_A$ we have $T^i x/x>1/2$ and the correction
product is at most $M_A^{\eta/2}$ for large $M_A$. Thus
$L_i>M_A^{-\eta/2}/2\ge M_A^{-\eta}$. L15415 on $[0,2A]$
counts $O(D^{2\sigma})$ possible selected sites. For bounded
$M_A$ use spacing.

On every remaining cycle, each low site followed by its run
of high sites accounts for at most $l_A+1$ dates, including
runs across the end of the lap. There are at least $n/(l_A+1)$
low sites. The sites within each least lap and across different
cycles are distinct. Spacing gives $O(D^2)$ low sites in total,
hence $O(D^2\ln(2D)/R)$ such cycles of period at least $R$.

For (b) multiply each shell bound by $D^{-s}$ and sum over
dyadic $D\le B$. Both $2\sigma-s$ and $2-s$ are positive.
The low-visit term is unnecessary on the stated subfamily.
In (a) sum the two positive powers of $D$ directly. This proves
both estimates.
