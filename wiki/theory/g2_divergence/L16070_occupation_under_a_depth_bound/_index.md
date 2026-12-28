---
name: theory/g2_divergence/L16070_occupation_under_a_depth_bound
desc: |
  Counting parity words by both odd count and longest odd
  run bounds visits up to V by 2160 V^0.359194 at depth two.
  Four word lengths per dyadic interval give reciprocal
  and period bounds under explicit size assumptions.
tags: []
sources: []
id: L16070
statement: |
  Use T(2u)=u, T(2u+1)=3u+2 on positive integers, binary
  logs, theta=log_3 2. Let S omit 1, T(S) be contained in S,
  T be injective on S, and v_2(x+1)<=B on S for an integer B>=2.
  Put A(V)=#{x in S:x<=V}. For y>=1, r>0 satisfying
  sum_(i=0..B) y^i/r^(i+1)<=1, c=max(1,((1+y)/r)^B)
  and b>=g=log r-theta log y, one has g>0 and for all V>0
  A(V)<=2c sqrt(y) V^b/(1-(2/3)^b).
  In particular A(V)<=C V^b for (B,b,C)=(2,0.359194,2160),
  (3,0.728755,53), (4,0.845671,24), (5,0.895637,17).
  The minimum h_B of g equals the supremum of entropy divided
  by mean length over laws on 1^i 0^a, 1<=i<=B, a>=1, of
  finite mean length with mean i at least theta times mean
  length. It is below binary entropy H_2(theta).
  Sum_(x in S) x^(-s) converges for s>h_B.
  For B=2 and x>2^F throughout S the sum R of 1/x over S and the
  thresholds (t_0,k_0) below satisfy
  F=68: R<1.05*10^(-13), (t_0,k_0)=(18340740190704,11571718688839).
  F=71: R<2.8*10^(-14), (t_0,k_0)=(267731211425355,168919587247987).
  Every cycle in S has least period >=t_0 with >=k_0 odd sites.
  From the minimum of any divergent orbit in S, any t>=1 with
  k odd departures and 3^k<2^t has t>=t_0 and k>=k_0.
  From any start x in S with divergent orbit the sequence
  2^t T^t(x)/3^(number of odd departures before t) has limit
  in the closed interval from x to x exp(R/3). [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g2_divergence/L16070_occupation_under_a_depth_bound

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L16070_occupation_under_a_depth_bound/_proof|_proof]]: Count the parity words that can stay above a given fraction
of the cutoff. Use a short recurrence for their weights, and
choose the word length separately on each dyadic interval
to bound reciprocal sums.

[[theory/g2_divergence/L16070_occupation_under_a_depth_bound/evidence/_index|evidence/]]: Check the four exponent witnesses, the reciprocal sums
with a geometric tail, and the two integer bases for the
dip bounds. Compare short words with actual trajectories.

***

**If a divergent orbit never has three odd sites in a row,
it visits at most $2160 V^{0.359194}$ sites up to $V$.**

## Statement

Use $T(2u)=u$, $T(2u+1)=3u+2$ on positive integers, binary
logarithms, and $\theta=\log_3 2$. Let $S$ be a set of
positive integers omitting 1 with $T(S)\subseteq S$ and
$T$ injective on $S$. Suppose $v_2(x+1)\le B$ for each
$x\in S$, with $B\ge2$ integral. Write
$A(V)=\#\{x\in S:x\le V\}$.

For $y\ge1$ and $r>0$ with $\sum_{i=0}^B y^i/r^{i+1}\le1$,
set $c=\max\{1,((1+y)/r)^B\}$ and $g=\log r-\theta\log y$.
Then $g>0$ and for $b\ge g$ and all $V>0$,
$$
 A(V)\le\frac{2c\sqrt y}{1-(2/3)^b}\,V^b .
$$
In particular $A(V)\le CV^b$ for the rows
$$
\begin{array}{c|c|r}
 B&b&C\\\hline
 2&0.359194&2160\\
 3&0.728755&53\\
 4&0.845671&24\\
 5&0.895637&17
\end{array}
$$

The minimum $h_B$ of $g$ over these pairs has the formula
$$
 h_B=\sup_p\frac{H(p)}{\mathbb E_p(i+a)}<H_2(\theta).
$$
Here $H$ is entropy in bits, $H_2$ is binary entropy, and $p$
ranges over probability laws on the blocks $1^i0^a$ with
$1\le i\le B$, $a\ge1$, finite mean length, and
$\mathbb E_p i\ge\theta\mathbb E_p(i+a)$. For every $s>h_B$,
$\sum_{x\in S}x^{-s}$ converges.

At $B=2$, suppose $x>2^F$ throughout $S$. Put
$R=\sum_{x\in S}1/x$. The following are strict upper bounds
on $R$ and lower bounds on the total and odd counts $t,k$
specified below.
$$
\begin{array}{c|c|r|r}
 F & R\text{ below} & t_0 & k_0\\\hline
 68 & 1.05\cdot10^{-13} &18340740190704&11571718688839\\
 71 & 2.8\cdot10^{-14} &267731211425355&168919587247987
\end{array}
$$
For a cycle in $S$ take $t$ to be its least period and $k$
its number of odd sites. For a divergent orbit in $S$, start
at its least element and take any $t\ge1$ with $k$ odd
departures and $3^k<2^t$. In both cases $t\ge t_0$ and
$k\ge k_0$. From any $x\in S$ with a divergent orbit,
writing $k_t$ for its odd departures before date $t$, the
limit of $2^t T^t(x)/3^{k_t}$ lies in $[x,x\exp(R/3)]$.

## What it says

The sites of a divergent orbit are distinct, since a
repetition would force eventual periodicity. The hypotheses
also allow a union of pairwise disjoint divergent paths and
cycles omitting 1. They count each site once. In any window
of $L+1$ distinct sites the maximum is at least
$((L+1)/C)^{1/b}$ for each applicable row. An eventual
depth bound gives the same estimates for the tail.

## What it does not give

Bounding depths only at selected dates does not ensure a
bound on all odd runs. The entropy maximum concerns block
laws. There is no assertion that an integer orbit attains
this exponent or that a divergent orbit has a multiplier
below one at any date after its minimum.

## What was on file and what is new

[[theory/g2_divergence/L980_divergent_occupation_exponent/_index|L980]]
uses the odd count alone and gets $H_2(\theta)$.
[[theory/g2_divergence/L13596_sharp_bounded_depth_wait_and_reciprocal_mass/_index|L13596 (b)]]
counts bounded runs in dyadic intervals without a lower
threshold on the odd count. Here a common iterate gives
both restrictions.
[[theory/g2_divergence/L15440_weighted_projections_of_parity_windows/_index|L15440]]
already gives an exponent below $0.905947$ without a depth
cap, subject to its inputs, with ineffective constants.
The displayed exponents for $2\le B\le5$ are below $0.905947$.

For $B=2$ the blocks are those in
[[theory/wall/wallk/L563_mirror_calculus_package/_index|L563 (f)]],
which bounds the entropy ratio by $0.3592$.
[[theory/g2_divergence/L4918_formal_pd_future_minimum_countertapes/_proof|The bounded-run calculation in L4918]]
uses blocks ending in one zero and also finds the critical
rate. The contribution here is the effective occupation
bound including the restriction to ordinary sites.

[[theory/g0_cycles/L15502_cycles_and_escaping_components/_index|L15502]]
bounds the reciprocal sum without a depth restriction,
using a different size input. The two size assumptions
here apply only to the sites counted. For the connection
with finite verification, compare
[[theory/g2_divergence/b1/L9_bad_set_structure/_index|the shortcut bridge and floor in L9]]
and the reported coverage in
[[../library/barina_2020_convergence_verification/historical_verification_scope|Barina, Section 5, below the first cutoff]]
and
[[../library/barina_2025_improved_verification_limit/section_6|Barina, Section 6, below the second cutoff]].
If the reported range reaches 1, then so does its power-of-two
endpoint by halving. Forward closure and omission of 1 then
give the corresponding size assumption.

**The search behind "new".** The comparison covers the ledger,
divergence claims and research, the bounded-depth research on
checkpoint returns, and library cards, using bounded depth,
occupation, $0.35919$, and the two odd-count thresholds.
It is a comparison with these results only. No outside
priority search was made.

## Standing

Author-recorded at tier 0. A Fable 5.2 writer supplied the
weighted recurrence, the occupation argument, and a
reciprocal estimate in a working text. A separate Fable 5.2
reader checked that version, including the size assumptions.
The reader was distinct from the card author. Independence
from the writer in the verification sense is unconfirmed.
An Opus 5.5 working text also gave the exponent and the
block interpretation at depth two. The card author (GPT-6)
derived the argument for injective sets, the entropy formula
for all $B$, the four-length bound, and the resulting dip
bounds. The earlier reading does not cover these extensions.
No independent verification record is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
This focused reading confers no tier.

**Dependency roles.** The proof includes the parity count,
affine estimate, and all numerical reductions. L980 and
the entropy and occupation results above are comparisons.
Both library records have claims checked, with no rerun of
the reported computations here. No convergence computation
is used to prove either implication from a size bound.

## How to verify

Check the division by $V$ and the number of representatives
per class in the [proof](_proof.md). In the
[finite checks](evidence/_index.md), verify that lengths
are chosen for whole intervals, that the tail uses a common
majorant, and that the two integer bases have the stated signs.

## Roadmap

The bounds leave room for divergent orbits at depth two.
To rule them out one would need to restrict which long
words can occur together on a single positive integer orbit.
