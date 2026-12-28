---
name: theory/g0_cycles/L15880_repeated_differences_on_separate_odd_paths
desc: |
  Four separate odd paths in (M,4M) lose and recover an
  equality of two lift sums. Over ceil(log_3(100M)) steps
  the sharp exponent for the number of disjoint pairs with
  a common difference record is 4-theta-3/theta, where
  theta=log_2 3. The paths need not lie on one cycle.
tags: []
sources: []
id: L15880
statement: |
  Put theta=log_2 3, f_i=floor((i+1)theta)-floor(i theta).
  Take paths of x -> (3x+1)/2^(v_2(3x+1)) on odd integers
  M<x<4M with lifts Y_i=a_i x_i, marks a_i in {1,2,4},
  and 2^(f_i) Y_(i+1)=3Y_i+a_i. Require all odd sites
  distinct across paths and dates. Fix epsilon>0. In four
  columns require increasing lifts at every date and
  |log_2(Y_0/(4M))|<epsilon with only column 1 below
  4M and the rest strictly above at zero. At dates
  -4,-3,-2,-1,0,1 require mark rows 4444,4224,4244,
  2242,1242,4444 respectively. The signed lift sum
  (+,-,-,+) is 2,2,1 at -2,-1,0 and zero elsewhere.
  (a) For every integer K>=5 and all sufficiently large
  integers M there are such columns on [-K,K] with all
  other marks four. (b) Put n=ceil(log_3(100M)),
  s=4-theta-3/theta. For each fixed 0<sigma<s and all
  sufficiently large integers M there are more than M^sigma
  ordered path pairs of each of two types on [-4,n+1],
  jointly disjoint as above. Taking any pair of type one
  as columns 1,2 and any of type two as 3,4 meets the four
  column requirements. Marks on [1,n+1] are in {2,4}.
  Across all pairs, right minus left gives the same positive
  lift difference at each date 1 through n+1 and the same
  nonzero vector of mark differences on [1,n]. This uses
  L14700(b) on its stated inputs. (c) Even on [1,n+1] alone,
  with the same clocks, band, and marks in {2,4}, at most
  O(M^s) jointly disjoint pairs can share such a record.
  [map: odd Syracuse]
status: proved
tier: 0
depends_on: [L14700]
created: 2026-12-27T02:31:30Z
updated: 2026-12-27T02:31:30Z
---

# theory/g0_cycles/L15880_repeated_differences_on_separate_odd_paths

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15880_repeated_differences_on_separate_odd_paths/_proof|_proof]]: Prescribe the terminal residue to realize odd paths.
Two sets of binary choices control the common difference
and the individual starts. A two-sided logarithm estimate
bounds the loss from coincidences at different dates.

[[theory/g0_cycles/L15880_repeated_differences_on_separate_odd_paths/evidence/_index|evidence/]]: Exact odd paths at five radii, congruences for both pair
types, digit changes through terminal date 200, and a
rational enclosure of the exponent.

***

**A single mark one can restore an equality of two lift sums.
More than $M^{1/2}$ disjoint pairs can then share a difference
record of length $\lceil\log_3(100M)\rceil$.**

## Statement

Put $\theta=\log_2 3$, $f_i=\lfloor(i+1)\theta\rfloor-
\lfloor i\theta\rfloor$. A path on an integer interval has
positive odd sites $M<x_i<4M$, marks $a_i\in\{1,2,4\}$, and
lifts $Y_i=a_ix_i$. At each step require
$$
 x_{i+1}=\frac{3x_i+1}{2^{v_2(3x_i+1)}},\qquad
 2^{f_i}Y_{i+1}=3Y_i+a_i .
$$
The $f_i$ are the common clocks. All odd sites must be distinct,
including across different paths at different dates.

Fix $\epsilon>0$. In four columns require
$Y_{i,1}<Y_{i,2}<Y_{i,3}<Y_{i,4}$ at every date, with
$$
 \left|\log_2\frac{Y_{0,j}}{4M}\right|<\epsilon\quad(1\le j\le4),
 \qquad Y_{0,1}<4M<Y_{0,2}.
$$
Write $D_i=Y_{i,1}-Y_{i,2}-Y_{i,3}+Y_{i,4}$ and let $b_i$
be the same sum of marks. Require the rows below and $D_i=0$
at every other date.

| $i$ | $(a_{i,1},a_{i,2},a_{i,3},a_{i,4})$ | $D_i$ | $b_i$ |
| ---: | --- | ---: | ---: |
| $-4$ | $4,4,4,4$ | 0 | 0 |
| $-3$ | $4,2,2,4$ | 0 | 4 |
| $-2$ | $4,2,4,4$ | 2 | 2 |
| $-1$ | $2,2,4,2$ | 2 | $-2$ |
| 0 | $1,2,4,2$ | 1 | $-3$ |
| 1 | $4,4,4,4$ | 0 | 0 |

**(a) Fixed window.** For every integer $K\ge5$ and all
sufficiently large integers $M$ there are four such paths on
$[-K,K]$ with all marks outside the table equal to four.

**(b) Growing window.** Put
$$
 n=\lceil\log_3(100M)\rceil,\qquad T=n+1,\qquad
 s=4-\theta-3/\theta .
$$
Use L14700(b) as stated under Standing. For each fixed
$0<\sigma<s$ and every sufficiently large integer $M$ there
are more than $M^\sigma$ ordered pairs of paths of each of two
types on $[-4,T]$. All paths together have distinct odd sites.
Any pair of the first type as columns 1 and 2 and any pair of
the second as 3 and 4 meet the four-column requirements.
The marks belong to $\{2,4\}$ on $[1,T]$.

Taking right minus left within each pair gives the same record
across both types. The lift difference $d_i$ is positive for
$1\le i\le T$ and may depend on $i$. The vector of mark
differences $(a_{i,\mathrm R}-a_{i,\mathrm L})_{1\le i\le n}$
is nonzero.

**(c) Optimal exponent.** On $[1,T]$ alone, with the same
clocks, band, and marks in $\{2,4\}$, at most $O(M^s)$ jointly
disjoint ordered pairs can share such a record.

## What it says

The identity $2^{f_i}D_{i+1}=3D_i+b_i$ forces $D_i=0$
when $D_{i+1}=0$ and the four marks are two or four. Indeed
the only multiple of three among $0,\pm2,\pm4$ is zero.
At date zero $b_0=-3$ makes $D_0=1$ possible. The table
realizes this exception between two intervals of equality.
Maximize the smaller of the two type counts in (b). Its
logarithm to base $M$ tends to $s$, where
$0.522248<s<0.522249$. In particular these local requirements
alone cannot give a subpower bound.

## What it does not give

The paths are separate. There is no prescribed rank spacing,
common cycle, global convexity, or relation of $M$ to a period.
The band constrains $x_i$. The synchronized lifts need not all
lie in $[4M,8M)$, even on the long record. The width at zero
is fixed before $M$ grows. The proof gives no uniform estimate
for shrinking widths or lower bound by a constant times $M^s$.

## What was on file and what is new

[[theory/g0_cycles/L15439_odd_cycle_stays_up_to_four/endpoint|The endpoint example of L15439]]
uses two triples at ratio $27/8$.
[[theory/g0_cycles/L15532_convexity_near_odd_spread_four/_index|L15532(b)]]
bounds multiplicity for ordered ranks on one cycle.
[[theory/g0_cycles/L15564_odd_spread_and_repeated_differences/_index|L15564(c)]]
forces repeated differences on one cycle under a height bound.
Its [[theory/g0_cycles/L15564_odd_spread_and_repeated_differences/_proof|word construction in Section 3]]
cuts a rank interval to normalize all lifts together. Here
we realize repeated records and the return to equality on
separate paths with extended lifts.

The endpoint bound in
[[theory/g2_divergence/L13503_fourfold_band_endpoint_count/_index|L13503(a)]]
under its Subspace Theorem input uses $\lceil0.7\log_2 X\rceil$
steps. At $X=4M$ this eventually exceeds even the $n+5$ steps
of (b), since $1/\theta<0.7$.

**The search behind "new".** On 2026-12-27 I searched the
ledger, theory indexes, research pages, library cards, paper
parts, and pending work for repeated differences, difference
records, odd paths, and the exponent $0.522248...$. This
comparison is internal. I made no outside literature search.

## Standing

Proved at tier 0. The two constructions and the counting
argument come from a working text by a GPT-6 research writer.
A separate GPT-6 reader independent of that writer and the
card author examined both constructions, the Fourier argument,
the collision estimates, and the upper count in the source.
The GPT-6 card author read the full working argument, derived
the [proof](_proof.md), and checked finite examples. No
independent verification record is filed.

**Dependency roles.** The tier 0
[[theory/g0_cycles/L14700_two_sided_log_bound/_index|L14700(b)]]
gives $|a\ln2-q\ln3|>2^{-53}q^{-25/6}$ at every integer $a$
and integer $q\ge1$. Only (b) uses it, to bound losses from
coincidences at different dates. We take the estimate as
stated, including its prime bound, continued fraction results,
and finite computations through L13505. Those inputs were
not rederived here. The other claims above are comparisons.

## How to verify

In the [proof](_proof.md) check the valuations at both ends
of the table and the order of choices in Section 4. In Section
3 the gap bound must stay fixed. In Section 5 check that
one column recovers every private choice. Run the
[finite checks](evidence/_index.md) for exact paths, digit
residues, and the exponent.

## Roadmap

A subpower multiplicity bound for shifts on one cycle would
need information beyond the local requirements here.
