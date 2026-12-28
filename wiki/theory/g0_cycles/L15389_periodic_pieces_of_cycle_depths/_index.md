---
name: theory/g0_cycles/L15389_periodic_pieces_of_cycle_depths
desc: |
  Order the integer parts of cycle displacements by a lift
  of the fractional residues. On integer laps the periods of
  consecutive pieces sum to at least a constant times the
  fourth root of the odd count. On rational laps short periods
  can force a large denominator even with many disagreements
  at every lag.
tags: []
sources: []
id: L15389
statement: |
  Use binary log. Let positive integer gaps g_i have period
  p>1, possibly imprimitive. Put A_0=0, A_(i+1)=A_i+g_i,
  p<S=A_p<2p and s=S/p. Use the unique p-periodic solution
  x_i=X_i/Q of 2^g_i x_(i+1)=3x_i+1 in lowest terms, Q>0.
  Set M=max |X_i|, Y=log Q, g=gcd(p,S), p'=p/g, S'=S/g.
  Choose any origin minimizing A_i-is and rebase A_0=0.
  Choose any integer a coprime to p with a=S' mod p'.
  Put u_i=(-ia mod p) in [0,p), c(u_i)=floor(A_i-is),
  H=max c. Partition c(0),...,c(p-1) into m nonempty
  consecutive pieces with cuts at all multiples of p'.
  Give piece j any positive integer period q_j. Set
  D={q_j}, k=card(D), w=sum_(q in D) q, R=sum_j q_j,
  W=sum_j max(w,q_j max D), L=ceil(log M)+H+k+5 and
  L_0=ceil(max(0,log(M/Q)))+H+k+5.
  (a) p<=4mLW. Also p<=mLw or p<=4mL_0 W.
  (b) mWR>>p or Y>>p/(mw). Thus R+Y>>p/(mW) and
  R+Y>>p^(1/4). If Q=1 then mWR>>p and R>>p^(1/4).
  (c) For every sufficiently large prime p and each of
  S=floor(p log 3), ceil(p log 3), some such list has
  least period p, gaps in {1,2}, H=1, m=O(log p/log log p),
  R=O((log p)^2/log log p), Y>>p log log p/log p.
  At every 0<l<p and every integer b, at least p/100 dates
  i mod p have A_(i+l)-A_i!=b. The number of unordered
  pairs of dates in one lap with |(A_i-is)-(A_j-js)|>=1
  is of order p^2. Constants in (b),(c) are absolute.
  (d) For fixed beta,eta>0, along any sequence as in (a)
  with p tending to infinity, R<=(log p)^beta and
  |s-log 3|<=p^(-eta), liminf mY/(sp)>=1. Both signs
  of 2^S-3^p are allowed.
  [map: odd returns of 3x+1 on rationals of odd denominator]
status: proved
tier: 0
depends_on: [L15373]
created: 2026-12-27T09:20:15Z
updated: 2026-12-27T09:20:15Z
---

# theory/g0_cycles/L15389_periodic_pieces_of_cycle_depths

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15389_periodic_pieces_of_cycle_depths/_proof|_proof]]: A short return of the phase allows periodic extensions of the
depth rows. A common recurrence extends their numerator data.
The resulting path must follow the original lap, but the two
paths would accumulate different numbers of halvings.

[[theory/g0_cycles/L15389_periodic_pieces_of_cycle_depths/evidence/_index|evidence/]]: Test signed lifts, the cost of selecting phases, and recurrence
extension across a seam. Compare every lag of two prime masks
with the overlap of their exponent sets.

[[theory/g0_cycles/L15389_periodic_pieces_of_cycle_depths/short_polynomial|short_polynomial]]: A short polynomial can impose a separate equation at each
row crossing a cut. A binomial at a nearby phase rules out
an exact zero by bounding the reduced denominator from above.

***

**On integer laps the periods of the pieces sum to at least
a constant times the fourth root of the odd count. Different
pieces may have unrelated periods.**

## Statement

Use binary $\log$ and write $\log^+ x=\max(0,\log x)$.
Take positive integer gaps $g_i$ of period $p>1$. Write
$A_0=0$, $A_{i+1}=A_i+g_i$, $S=A_p$, $s=S/p$, and assume
$p<S<2p$. We allow repetitions of a shorter lap. The unique
$p$-periodic rational solution
$$
 2^{g_i}x_{i+1}=3x_i+1,\qquad x_i=X_i/Q
$$
has a common reduced denominator $Q>0$. This is the odd return
map on rationals of odd denominator, with parity read from the
numerator. Both signs of $2^S-3^p$ are allowed. Put
$$
 M=\max_i |X_i|,\qquad Y=\log Q,\qquad
 g=\gcd(p,S),\quad p'=p/g,\quad S'=S/g .
$$

Rotate to any minimum of $A_i-is$ and start the cumulative
sums there at zero. Choose any integer $a$ prime to $p$ with
$a\equiv S'\bmod p'$. Such a lift always exists. Set
$$
 u_i=(-ia\bmod p),\qquad h_i=A_i-is,\qquad
 c(u_i)=\lfloor h_i\rfloor .
$$
The labels $u_i$ run once through $0,\ldots,p-1$, with
$h_i=c(u_i)+(u_i\bmod p')/p'$. Take least nonnegative
residues. Put $H=\max c$.

Partition the list $c(0),\ldots,c(p-1)$ into $m$ nonempty
consecutive pieces. Require a cut at every multiple of $p'$,
including the ends. For each piece choose a positive integer
period $q_j$, meaning that the piece is the restriction of a
periodic sequence of period $q_j$. Put
$$
 \begin{aligned}
 D&=\{q_1,\ldots,q_m\},\qquad k=|D|,\\
 w&=\sum_{q\in D}q,\qquad R=\sum_{j=1}^m q_j,\\
 W&=\sum_{j=1}^m\max(w,q_j\max D),\\
 L&=\lceil\log M\rceil+H+k+5,\\
 L_0&=\lceil\log^+(M/Q)\rceil+H+k+5 .
 \end{aligned}
$$
Thus $w$ counts each period once and $R$ counts it once per
piece. In particular $W\le wR\le R^2$.

**(a) Finite bounds.** Every choice above satisfies
$$
 p\le4mLW .
$$
In addition,
$$
 p\le mLw\qquad\text{or}\qquad p\le4mL_0W .
$$

**(b) Reduced denominator.** For every such choice,
$$
 mWR\gg p\qquad\text{or}\qquad Y\gg\frac{p}{mw}.
$$
In particular
$$
 R+Y\gg\frac{p}{mW},\qquad R+Y\gg p^{1/4}.
$$
For an integer lap $Q=1$, so $mWR\gg p$ and $R\gg p^{1/4}$.

**(c) Depth one.** For every sufficiently large prime $p$,
take either $S=\lfloor p\log3\rfloor$ or $S=\lceil p\log3\rceil$.
There is a list of least period $p$ with gaps in $\{1,2\}$,
$H=1$ and a partition as above satisfying
$$
 m\ll\frac{\log p}{\log\log p},\quad
 R\ll\frac{(\log p)^2}{\log\log p},\quad
 Y\gg\frac{p\log\log p}{\log p}.
$$
For every $0<\ell<p$ and every integer $b$,
$$
 \#\{i\bmod p:A_{i+\ell}-A_i\ne b\}\ge p/100 .
$$
The lag excess of
[[theory/g0_cycles/L15373_lag_excess_and_denominators/_index|L15373]]
here equals
$$
 D_{\rm ex}=\#\{0\le i<j<p:|h_i-h_j|\ge1\}\asymp p^2
$$
since the fractional parts are distinct. The implied constants
in (b) and (c) are absolute.

**(d) Period sums bounded by a power of the logarithm.**
Fix $\beta,\eta>0$. Along any sequence as in (a) with
$p\to\infty$ and
$$
 R\le(\log p)^\beta,\qquad |s-\log3|\le p^{-\eta},
$$
we have
$$
 \liminf_{p\to\infty}\frac{mY}{sp}\ge1 .
$$
This holds for both signs of $2^S-3^p$, without requiring
coprime totals.

## What it says

When $g=1$, the list is in increasing order of fractional
part. When $g>1$, the lift arranges it in $g$ successive
intervals, each in increasing order of fractional part.
A time step subtracts $a$ modulo $p$ throughout this order.
An arbitrary permutation of the ties need not have this property.

The proof uses a recurrence of order $w$. It checks the order
of two consecutive rows over a common period of just their
two chosen pieces. The example in (c) uses distinct prime
periods whose product exceeds $p$. There $mWR=o(p)$, so
(b) already forces a large denominator. Part (d) gives the
stronger bound in (c) by imposing separate equations on rows
that cross a cut. When $m=1$ under the hypotheses of (d),
$Y/(sp)\to1$ since $Q\le|2^S-3^p|$ and $s\to\log3$.

## What it does not give

The bound permits integer cycles with large sums of periods.
The example gives signed rational laps. It gives no optimality
claim for the exponent $1/4$ or the denominator bound.

## What was on file and what is new

[[theory/g0_cycles/L2657_unbounded_near_run_controls/_index|L2657]]
already gives a family with $R=3$ and an exact denominator.
With $p=K$, $S=A$ and $t=A-K$ in its notation, subtract the
minimum one from the exponent set. The depths at residues
zero through $t-2$ alternate between zero and one. The rest
are zero. Thus two pieces of periods two and one suffice,
even though the number of depth changes grows linearly.

For coprime totals and $2^S>3^p$,
[[theory/g0_cycles/L15356_gcd_at_fixed_residue_support/_index|L15356]]
counts one plus the changes of depth in linear residue order.
When this count stays bounded, it gives
$\log Q/\log(2^S-3^p)\to1$ without the slope restriction of
(d). Here even a single periodic piece may have many changes.

[[theory/g0_cycles/L15013_sums_of_consecutive_gaps/_index|L15013(ii)]]
bounds the denominator at an individual lag on primitive lists.
For example, suppose there is a common period $q$ of all pieces
with $mq<p$. Then $q<p'$ since $m\ge g$. Choose $0<\ell<p$
with $\ell a\equiv q\bmod p$. Except at the first $q$
positions of each piece, $u_{i+\ell}=u_i-q$ stays in the same
piece. There $h_i-h_{i+\ell}=q/p'$, so the gap sum is
$\lfloor\ell s\rfloor$. Hence at most $mq$ dates disagree.
In (c) every lag has a positive fraction of disagreements.
The logarithmic lower bound of L15013(ii) then gives no
positive estimate for $Y$ for large $p$.

The estimate here applies separately to each list and uses
the individual piece periods even when their least common
multiple is large. The total excess in (c) also lies above
the small-excess range of L15373(b).

**The search behind "new".** The repository search on 2026-12-26
covered the ledger, theory, research, library and paper for
depth profiles, residue order, periodic pieces, ordered cuts,
folded polynomials and lag sums. No separate literature search
was made.

## Standing

Proved at tier 0, recorded by Plasma AI. Astra readers developed
and checked the argument for coprime totals. The coordinating
author proposed the valuation argument closing the extended
rows and the lift for arbitrary totals. A separate Astra reader
checked the lift and sharpened the phase count. Another Astra
reader derived the reduction modulo $Q$ from one vanishing
interval. The proof writer combined these arguments and bounded
the required interval lengths by the adjacent periods. A further
Astra reader gave the construction with prime periods, which the
proof writer checked. An Astra reader derived the short
polynomial and binomial argument for (d). The proof writer
rederived it. Two other readers checked the derivation,
including the divisibility over a composite denominator.
A separate reader prepared the finite evidence. No independent
verification record or formal proof is filed.

**Dependency roles.** The finite inequalities are elementary.
For (b) the proof uses
[[theory/g0_cycles/L15373_lag_excess_and_denominators/_proof|L15373, Section 2, (4)]]
to separate $2^S$ and $3^p$. Part (d) uses the same estimate
at shorter exponents. The pair identity in L15373 identifies
the excess in (c). The other claim links are comparisons.

## How to verify

Read the [[theory/g0_cycles/L15389_periodic_pieces_of_cycle_depths/_proof|proof]].
Equations (6) and (7) give (a), and equation (8) gives (b).
The [[theory/g0_cycles/L15389_periodic_pieces_of_cycle_depths/short_polynomial|short polynomial argument]]
uses (b) to prove (d). Section 6 of the main proof then
gives (c). The
[[theory/g0_cycles/L15389_periodic_pieces_of_cycle_depths/evidence/_index|finite checks]]
cover the lifted recurrence, the phase count, extension across
a boundary, reduction modulo $Q$ and the prime examples. The
asymptotic estimates require the proof. From the repository
root run

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L15389_periodic_pieces_of_cycle_depths/evidence/main.py
~~~

## Roadmap

For [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|exclusion of other positive cycles]],
one still needs to handle integer laps on which every admissible
partition has $mWR\gg p$.
