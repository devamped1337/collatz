---
name: theory/g0_cycles/L15375_multiplicative_rank_at_every_lag
desc: |
  At every nonzero lag the ratios of odd sites have large
  multiplicative rank. The bounds use the period, the peak
  numerator, and the common denominator. A coset of small
  rank can contain few adjacent pairs of ratios. This leaves
  cycles with large rank possible.
tags: []
sources: []
id: L15375
statement: |
  Rank means dimension of the rational span of prime valuation
  vectors of positive rationals. Let A be any coset of a
  rank-r subgroup of the positive rationals under multiplication.
  Logs are binary. For p>1 set L=ceil(log(2p)),
  F=L^(3/2) sqrt(log L). Take a primitive cyclic list of p
  positive integer gaps g_i with p<S=sum g_i<=2p. Write x_i
  for the unique cyclic rational solution of 2^g_i x_(i+1)=3x_i+1.
  Write x_i=X_i/Q in lowest terms with common positive Q.
  Set M=max |X_i|, H=floor(log M), Y=log Q,
  R=max(F,Y/log(H+2)). For any 0<l<p put z_i=x_(i+l)/x_i.
  Uniformly as p grows, with constants absolute unless indicated,
  (a) each of the counts of i with |x_i| in A and of i with
  both z_i,z_(i+1) in A is O(p(r+1)/R).
  (b) The rank of all z_i is >>max(R,sqrt(H)/log(H+2)).
  (c) For S<2p let J_t count cyclic sums of t consecutive
  gaps different from floor(tS/p). If
  sum_(1<=t<p) J_t - p(p-gcd(p,S))/2 <= B p^(67/50)
  for fixed B>0, the rank of the ratios at both ends
  of any set of at least delta p edges (i,i+1) is
  >>_(B,delta) p^(33/100)/log p for each fixed 0<delta<=1.
  (d) Take a path of p distinct positive odd integers with
  2^g_i x_(i+1)=3x_i+1 for positive integer gaps of sum <=Cp,
  C fixed. The site count of (a) is O_C(p(r+1)/F). For two
  such paths x_i,y_i with x_i!=y_i at each index, the same
  bound holds for the count of internal edges with both
  y_i/x_i and y_(i+1)/x_(i+1) in A.
  [map: odd returns of 3x+1, including signed rational cycles]
status: proved
tier: 0
depends_on: [L15373]
created: 2026-12-27T09:20:15Z
updated: 2026-12-27T09:20:15Z
---

# theory/g0_cycles/L15375_multiplicative_rank_at_every_lag

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15375_multiplicative_rank_at_every_lag/_proof|_proof]]: Pack repeated prime powers at their full exponents. On a
short interval, relations between changes of ratio give
vanishing two by two determinants. Binary valuations then
separate subset products. A window at the maximum gives a
bound even at small denominator.

[[theory/g0_cycles/L15375_multiplicative_rank_at_every_lag/evidence/_index|evidence/]]: Check lag ranks, ratio recovery, modular divisions, and binary
valuation order on two rows of odd returns.

***

**Compare the odd sites of one lap with a translate of that
lap. At every nonzero shift the ratios generate a group of
growing rank, even after discarding any fixed fraction less
than half of the ratios.**

## Statement

For a positive rational $u$ write $v(u)$ for its vector of
prime valuations. Rank means dimension over $\mathbb Q$ of
the span of these vectors. Fix any coset $\mathcal A=a\Gamma$
where $a>0$ is rational and $\Gamma$ is a subgroup of the
positive rationals under multiplication, of rank $r<\infty$.
Use binary logarithms except for $\ln$. Put
$$
 L=\lceil\log(2p)\rceil,\qquad F=L^{3/2}\sqrt{\log L}.
$$

Take a cyclic list of positive integer gaps $g_i$ of least
period $p>1$ with $p<S=\sum_{i=0}^{p-1}g_i\le2p$. The unique
cyclic rational solution of
$$
 2^{g_i}x_{i+1}=3x_i+1
$$
has one sign and a common positive denominator in lowest terms.
Use the notation
$$
 x_i=X_i/Q,\qquad M=\max_i |X_i|,\qquad H=\lfloor\log M\rfloor,
$$
$$
 Y=\log Q,\qquad R=\max\{F,Y/\log(H+2)\}.
$$
Choose any $0<l<p$ and write $z_i=x_{i+l}/x_i$. Count dates
modulo $p$. All bounds are uniform for sufficiently large $p$.

**(a) Sites and adjacent ratios.** With absolute constants,
$$
 \begin{aligned}
 \#\{i:|x_i|\in\mathcal A\}&\ll p(r+1)/R,\\
 \#\{i:z_i,z_{i+1}\in\mathcal A\}&\ll p(r+1)/R.
 \end{aligned}
$$

**(b) Whole lap.** With an absolute constant,
$$
 \operatorname{rank}\{z_i:0\le i<p\}
 \gg \max\{R,\sqrt H/\log(H+2)\}.
$$

**(c) Small excess.** Require $S<2p$. Let $J_t$ count starting
dates for which the sum of $t$ consecutive gaps differs from
$\lfloor tS/p\rfloor$. Suppose for some fixed $B>0$ that
$$
 \sum_{t=1}^{p-1}J_t-\frac{p(p-\gcd(p,S))}{2}
 \le Bp^{67/50}.
$$
For every set $I$ of at least $\delta p$ dates, $0<\delta\le1$
fixed, the rank of the ratios at the ends of those edges obeys
$$
 \operatorname{rank}\{z_j:j\in I\cup(I+1)\}
 \gg_{B,\delta} p^{33/100}/\log p.
$$

**(d) Finite paths.** Take $p$ distinct positive odd integers
$x_0,\ldots,x_{p-1}$ satisfying the same return equation at
$0\le i<p-1$ with positive integer gaps of sum at most $Cp$,
for fixed $C$. The site count in (a) is $O_C(p(r+1)/F)$.
For two such paths $(x_i),(y_i)$ with $x_i\ne y_i$ at each
date, the same bound holds for the second count in (a) with
$z_i=y_i/x_i$ and $0\le i<p-1$.

## What it says

For fixed $\delta>0$ and $|I|\ge\delta p$, the absolute values
$\{|x_i|:i\in I\}$ have rank $\gg_\delta R$. If
$|I|\ge(1/2+\delta)p$, the ratios $\{z_i:i\in I\}$ have rank
$\gg_\delta R$ as well. Indeed $I$ contains both ends of at
least $2\delta p$ edges. Apply (a) to the subgroup generated
by the selected values.

Delete all powers of any $o(R)$ primes from the absolute
numerators. The remaining cyclic list still has least period
$p$ for large $p$. In fact, at every nonzero shift the fraction
of adjacent pairs agreeing with their translates tends to zero
uniformly. Each agreement puts both ratios in the group
supported on the deleted primes.

## What it does not give

The peak term in (b) uses a particular window. The proof does
not give that term after deleting a fixed fraction of dates.
A single ratio can occupy alternate dates on finite paths.
Take $m\ge1$ and
$$
 t_j=8^{m-j+1}9^j-1,\qquad 0\le j\le m.
$$
Use $5t_j,7t_j$ on the two paths at date $2j$. For $j<m$
the intervening sites are $(15t_j+1)/2$ and $(21t_j+1)/4$.
Indeed $t_j\equiv-1\bmod64$ for $j<m$ and
$8t_{j+1}=9t_j+1$. This gives gaps $(1,2)$ and $(2,1)$.
Within each path the two date parities give different residues
modulo eight, and each subsequence increases. The paths differ
at corresponding dates, with ratio $7/5$ at every even date.
The singleton coset thus occupies $m+1$ of $2m+1$ dates.
This example makes no assertion about a closed integer lap.

## What was on file and what is new

[[theory/g0_cycles/unit_support/L14214_distinct_twists_from_nearby_rises/_index|L14214(2)]]
already implies site rank $\gg F$ on large positive integer
laps. Away from two and three each twist vector modulo two is
a sum of three site vectors by
[[theory/g0_cycles/unit_support/L14214_distinct_twists_from_nearby_rises/_proof|its identity (1)]].
A minor nonzero modulo two is nonzero over the rationals.
Here a count at full prime powers applies to arbitrary cosets
and to translated pairs. For a shift with small $\gcd(l,p)$
one can also subtract $\gcd(l,p)$ from the rank of all $|x_i|$
to bound the rank of the ratios. In the quotient by the lag
differences, each orbit of addition by $l$ contributes at most
one generator. Part (b) holds even for large common divisors.

[[theory/g0_cycles/unit_support/L7871_ratio_rank_two_cycle_exclusion/_index|L7871]]
bounds the rank of the factors $(3x_i+1)/(3x_i)$ on a nontrivial
positive integer lap from below by three.
[[theory/g2_divergence/L14110_simultaneous_ranks_of_odd_return_corrections/_index|L14110]]
uses shifted affine corrections and four-date ratios.
[[theory/g2_divergence/L14369_rational_valuation_rank_in_short_intervals/_index|L14369(2)]]
gives rank of order $H/\sqrt{\log H}$ for odd inputs on
a shortcut interval leading to a positive integer peak.
[[theory/g0_cycles/L15374_prime_support_at_a_peak/_index|L15374]]
bounds rank in one window of numerators. These estimates concern
different lists. In the two rows here, common prime factors can
cancel in every ratio. The proof uses the change in that ratio
across an edge.

**The search behind "new".** On 2026-12-26 the comparison
covered the ledger, related theory and research pages, and
library cards for multiplicative rank, ratio rank, lag ratios,
full valuations, prime support, and shifted quotients
$x_{i+l}/x_i$ and $x_{i+h}/x_i$. There was no external
literature search or assessment of priority.

## Standing

Proved at tier 0, recorded by Plasma AI. A supplied working
text gave the estimates with $F$, and bounds with $H^{1/3}$
and $Y^{1/3}$ using algebraic curves. Its anonymous reader
checked those arguments and gave the alternating example.
The models of the original writer and reader and their
independence from one another and from the card author are
unestablished. A separate Astra reader reconstructed the
valuation count and the curve proof and derived the short
packing argument. The Astra card author also derived the
packing argument, proved the two determinant estimates in
place of the curve argument, and derived the bounds with $Y$
and $\sqrt H$, the signed extension, and the consequence for
small excess. The earlier readings do not certify those
extensions. No independent verification record or formal
proof is filed.

**Dependency roles.** Only (c) uses
[[theory/g0_cycles/L15373_lag_excess_and_denominators/_index|L15373(b)]],
which gives a lower bound on $Y$. The other claims above
serve for comparison. Parts (a), (b), and (d) are self-contained.

## How to verify

Read the
[[theory/g0_cycles/L15375_multiplicative_rank_at_every_lag/_proof|valuation count and short-block argument]].
Run the
[[theory/g0_cycles/L15375_multiplicative_rank_at_every_lag/evidence/_index|finite checks]]
from the repository root.

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L15375_multiplicative_rank_at_every_lag/evidence/main.py
~~~

## Roadmap

For [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|cycle exclusion]]
one possible next step is a conflicting upper bound on the rank
at some nonzero lag of each large positive integer lap. The
bounds here allow large rank at every lag. The finite paths
show why counting isolated ratios instead of adjacent pairs
would require further use of closure.
