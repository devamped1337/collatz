---
name: theory/g0_cycles/L15572_repeated_factors_after_unit_displacements
desc: |
  A balanced ceiling word can have a freely rearranged block
  of logarithmic length and one in fifty of its other odd
  positions moved forward by one. Repeated factors force a
  growing denominator. Clusters and residue classes permit a
  block of square root length.
tags: []
sources: []
id: L15572
statement: |
  Use binary logs and L14703(2) with its published inputs.
  Let p>1 and p<S<2p be integers, s=S/p, u=p/gcd(p,S),
  L=log(2p). Take a primitive cyclic list of p positive integer
  gaps with prefix sums A_0=0 through A_p=S. Let Q be the reduced
  denominator of (sum_(0<=j<p) 3^(p-1-j) 2^A_j) / (2^S-3^p).
  For an integer 1<=B<p and E a subset of {B+1,...,p-1} require
  A_j=ceil(js)+1_E(j) for B<=j<=p. Let W be the span of A_j-js
  for 0<=j<=B. For an integer 1<=k<p-B put N=p-B-k.
  (a) A repeated k-gap list at two starts in [B,p-k) gives
  log Q > floor(ks)-W-(31/6)log u-56. A repeat occurs if for
  some integer 0<=r<=k+1 one has (r+1)N-(k+1)|E| >
  (k+1) sum_(j=0..r) (r+1-j) binom(k+1,j).
  (b) As p tends to infinity, if B<=9.7L, s<=8/5 and
  |E|<=p/50, there is a repeat at k=floor(7L) for all
  sufficiently large p and log Q >= (16/75)L-O(1).
  (c) For B=floor(sqrt(p)) and s tending to log 3, log Q is
  bounded below by a positive constant times B eventually
  under either of these conditions.
  (i) E consists of at most mu B disjoint translates of sets
  from a family of at most F shapes of diameter o(B). The shapes
  may vary with p. F>=1 is a fixed integer, mu>=0 is fixed and
  2-mu t>F t^2 at t=1-1/log 3. For F=1 this includes mu=5.04995.
  If the successor of every translate's maximum lies outside E,
  it suffices that 2-mu t>F(log 3-1)t^2, allowing mu=5.2 for F=1.
  (ii) E is a union of translates of one shape of diameter
  o(B), possibly varying with p, with least elements in one
  residue class modulo floor(B/m) for an integer 1<=m<=16.
  (d) For the totals of (c), every nonnegative integer target
  o(p) for |E| is attainable eventually with a primitive list
  in (i) using at most B separated intervals of at most two
  consecutive lengths. For any integer length l>=1, l=o(B),
  one can instead realize floor(5.2B) separated intervals of
  length l, or at least ((log 3-1)m+o(1))B such intervals in
  (ii) for a suitable class. Separated intervals have at least
  one unused index between consecutive intervals.
  [map: shortcut T on rationals with odd denominator]
status: proved
tier: 0
depends_on: [L14703]
created: 2026-12-26T19:40:52Z
updated: 2026-12-27T02:19:17Z
---

# theory/g0_cycles/L15572_repeated_factors_after_unit_displacements

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15572_repeated_factors_after_unit_displacements/_proof|_proof]]: A list of k gaps sees k+1 possible displacements. Count
their incidences or bound the mean cost of their patterns.
Repeated lists agree on a long binary factor even when the
initial block has large discrepancy.

[[theory/g0_cycles/L15572_repeated_factors_after_unit_displacements/evidence/_index|evidence/]]: Check the repeat criterion on all small admissible words,
recover the signed rational laps and test the constants for
the logarithmic block, translates and residue classes.

***

**Even with a freely rearranged initial block, moving up to
$p/50$ of the other odd positions forward by one forces a
growing denominator when the block has at most
$9.7\log_2(2p)$ gaps and the mean gap is at most $8/5$.**

## Statement

Write $\log=\log_2$. Let $p>1$ and $p<S<2p$ be integers and set
$$
 s=S/p,\qquad u=p/\gcd(p,S),\qquad L=\log(2p).
$$
Take a primitive cyclic list of $p$ positive integer gaps
$g_0,\ldots,g_{p-1}$ of sum $S$. This means no smaller positive
shift preserves the list. Write $A_j=\sum_{i<j}g_i$ for
$0\le j\le p$. The associated binary word of length $S$ has
ones at $A_0,\ldots,A_{p-1}$. Let $Q$ be the positive reduced
denominator of its rational starting value
$$
             \frac{\sum_{j=0}^{p-1}3^{p-1-j}2^{A_j}}{2^S-3^p}.
$$
Both signs are allowed.

For an integer $1\le B<p$ and a set $E\subseteq\{B+1,\ldots,p-1\}$
require
$$
           A_j=\lceil js\rceil+\mathbf 1_E(j)
           \qquad (B\le j\le p).
$$
The first $B$ gaps are arbitrary with their prescribed sum.
Write $W$ for the maximum minus the minimum of $A_j-js$ over
$0\le j\le B$. A repeat at length $k$ means two distinct
integer starts $i$ in $[B,p-k)$ have the same ordered list
$(g_i,\ldots,g_{i+k-1})$.

**(a) Finite test.** Let $1\le k<p-B$ be an integer and
$N=p-B-k$. A repeat implies
$$
             \log Q>\lfloor ks\rfloor-W-\tfrac{31}{6}\log u-56.    \tag{1}
$$
There is a repeat whenever some integer $0\le r\le k+1$ satisfies
$$
 (r+1)N-(k+1)|E|>
 (k+1)\sum_{j=0}^r(r+1-j)\binom{k+1}{j}.                          \tag{2}
$$

**(b) Logarithmic block.** For all sufficiently large $p$, if
$$
             B\le9.7L,\qquad s\le8/5,\qquad |E|\le p/50,
$$
there is a repeat at $k=\lfloor7L\rfloor$ and
$$
                         \log Q\ge\tfrac{16}{75}L-O(1).            \tag{3}
$$

**(c) Square root block.** Let $B=\lfloor\sqrt p\rfloor$ and
$s\to\log 3$ as $p\to\infty$. Then $\log Q\gg B$ in either
of the following cases.

1. The set $E$ is the disjoint union of at most $\mu B$ translates
   of integer sets drawn from at most $F$ shapes. Here $F\ge1$ is
   a fixed integer and $\mu\ge0$ is fixed. The shapes may depend
   on $p$ and their maximum diameter is $o(B)$. Require
   $2-\mu t>Ft^2$ at $t=1-1/\log 3$. For $F=1$ this allows
   $\mu=5.04995$. If each translate ends at an index whose
   successor lies outside $E$, it suffices that
   $2-\mu t>F(\log 3-1)t^2$. For $F=1$ this allows $\mu=5.2$.
   The implied constant may depend on $F,\mu$.
2. The set $E$ is a union of translates of one integer shape of
   diameter $o(B)$, possibly varying with $p$. The least elements
   of the translates lie in a single residue class modulo
   $\lfloor B/m\rfloor$ for some integer $1\le m\le16$.

**(d) Attainable counts.** Under the assumptions on $p,S,B$ in
(c), call intervals of indices separated if at least one unused
index lies between consecutive intervals. For any nonnegative
integer target $J=o(p)$ we can eventually realize $|E|=J$
in (c1) with at most $B$ separated intervals of at most two
consecutive lengths. Alternatively, for any given integer
length $\ell\ge1$ with $\ell=o(B)$, we can realize

- $\lfloor5.2B\rfloor$ separated intervals of length $\ell$ in
  (c1), or
- at least $((\log 3-1)m+o(1))B$ such intervals in (c2) for a
  suitable class at any allowed $m$.

All these constructions give primitive lists with positive gaps.

## What it says

There is no coprimality assumption on $p$ and $S$.
In (b) one may choose any set of the stated size that keeps the
positions strictly ordered and the list primitive. In (c1) the
count is of translates. For instance, separated triples allow
$3\lfloor5.2B\rfloor$ displacements. In (c2) a singleton shape
gives arbitrary admissible displacements in one residue class.
Replacing it by a longer interval gives a comb of clusters.
The supply in (d) counts intervals, each giving $\ell$
displacements. The average over classes guarantees one good
class and gives no such guarantee for a prescribed class.

## What it does not give

The two square root cases impose structure on the displaced
positions. They do not cover arbitrary sets of the same size.
A displacement that would make a gap zero is inadmissible.
The bounds give no claim of optimality for the block length or
the allowed proportion of displacements.

## What was on file and what is new

[[theory/g0_cycles/L13575_repeat_discrepancy_denominator_floor/_index|L13575(1) converts a binary repeat and a discrepancy bound into a denominator bound]].
Its clause (3b) and
[[theory/g0_cycles/L14703_denominator_floor_quadratic_height/_index|L14703(3) treat ordered unit displacements at coprime totals]].
They start from floor positions instead of ceilings. At
coprime totals the two base lists differ by a rotation. Start
the floor list at $i$ with $iS\equiv-1\pmod p$, so the relative
positions are $\lfloor js+(p-1)/p\rfloor=\lceil js\rceil$.
At a positive density of displacements their repeat guarantee
can have bounded length. Here we count all the displacements
visible in one factor and allow a block with no displacement
restriction. This gives a logarithmic repeat in (b) and longer
ones for the two configurations in (c).

[[theory/g0_cycles/L15013_sums_of_consecutive_gaps/_index|L15013 counts deviations of gap sums at a chosen lag]].
The test here only needs two equal lists, wherever they occur
outside the first block.
[[theory/g0_cycles/L15356_gcd_at_fixed_residue_support/_index|L15356 bounds cancellation at fixed polynomial support]]
for positive returns with coprime totals. Here the number of
displacements can grow and no support bound is needed.
[[theory/g0_cycles/L15485_all_period_odd_spread_above_three/_index|L15485 bounds the denominator of a positive cycle of small odd spread]].
Its hypothesis bounds the ratio of the largest to the smallest
odd site by $3.11212$. Here the restrictions apply to the gap
list and allow both signs.

**The search behind "new".** On 2026-12-26 the search covered
the ledger, cycle theory cards and cycle research pages for
unit displacements, clusters, staircase discrepancy, balanced
words and uses of L14703. No external literature search was made.

## Standing

Proved, tier 0, recorded by Plasma AI. A supplied argument
covered the weighted window count, the two structured families
and a logarithmic block with a smaller allowance. A source
reader using Gemini Neon (XHigh) reported reviewing that text
independently of its writers. The reader was separate from the
card author.

The card author reconstructed the counts, restricted
the comparison of cluster thresholds to the displayed inequalities
and derived (3) by choosing the repeat length independently of
the block. A further supplied argument treated separated intervals
and combs of intervals. Its briefs assign Gemini Neon (XHigh)
to the derivation and GPT-6.3 Astra (xhigh) to a separate source
review. That review concerned the interval argument through
$m=14$. Extending to shapes uses the same counts. Counting only
possible final positions gives the bounds
$5.2$ and $16$. The exact target construction uses two lengths.
No independent verification record is filed.

**Dependency roles.**
[[theory/g0_cycles/L14703_denominator_floor_quadratic_height/_index|L14703(2) supplies the denominator bound at the reduced mean gap]],
including its published prime and continued fraction inputs.
The other links are comparisons.

## How to verify

In the [[theory/g0_cycles/L15572_repeated_factors_after_unit_displacements/_proof|proof]],
check the two boundary offsets in a list of $k$ gaps, the
weighted count in (2) and the average number of displacements
in (b). For (c) check which ends are visible in the base gaps
and count the offsets just beyond the window as well. The
[[theory/g0_cycles/L15572_repeated_factors_after_unit_displacements/evidence/_index|finite checks]]
test both signs, the repeat criterion and the numerical bounds.
From the repository root run

```sh
uv run --no-sync python wiki/theory/g0_cycles/L15572_repeated_factors_after_unit_displacements/evidence/main.py
```

## Roadmap

For [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|exclusion of extra positive cycles]],
one would need to force these patterns or another source of
sufficiently long repeats. It remains open here whether (c)
holds for arbitrary admissible sets of $15B$ displacements.
