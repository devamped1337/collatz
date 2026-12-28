---
name: theory/g2_divergence/L15352_mechanical_gap_minors
desc: |
  An assignment minimum gives every nonzero Hankel minor of the
  powers of two from mechanical gaps. Two rows detect failure of
  balance within an explicit logarithmic prefix from every ordinary
  odd start above one. The test does not imply descent.
tags: []
sources: []
id: L15352
statement: |
  For a finite word of N positive integer gaps g_i put E_0=0,
  E_j=sum_(i<j)(g_i-1) and h_j=2^E_j. Use any n>=1 distinct
  nonnegative row indices I and any n distinct nonnegative column
  indices J with max I+max J<=N. Let T be the minimum sum of
  E_(i+pi(i)) over bijections pi from I to J. If
  E_j=(a-1)j+b floor(j alpha+rho), with integers a,b>=1 and
  0<=alpha,rho<1, every nonzero determinant of (h_(i+j)) on I,J
  has absolute value 2^T (2^b-1)^(n-1). The same holds replacing
  floor(j alpha+rho) by ceil(j alpha+rho)-ceil(rho).
  All nonzero two-by-two minors have odd part one iff equal-length
  factors have sums differing by at most one, equivalently iff
  this finite word admits the floor formula with b=1. Then all
  nonzero minors have odd part one.
  For X_0/d with X_0,d odd integers and d>0, take odd integers
  q>=3 and c. Put g_i=v2(q X_i+c d), 2^g_i X_(i+1)=q X_i+c d, only at nonzero
  updates. Matching t>=1 gaps of sum B at i<j give X_i=X_j or
  |X_j-X_i|>=2^(B+1), sharp with varying starts. On an infinite
  nonrepeating orbit 1+t/j<=log2 q+log2(|X_0|+|c d|/(q-2))/j.
  For q=3, c=d=1, X_0=x>1 odd and any integer m>=1 with
  4^(m+1)>=3^(m+1)(x+1), some two-by-two minor through N=2m+1
  has odd part at least 3.
  [map: odd returns of qx+c]
status: proved
tier: 0
depends_on: []
created: 2026-12-26T05:03:22Z
updated: 2026-12-26T05:03:22Z
---

# theory/g2_divergence/L15352_mechanical_gap_minors

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L15352_mechanical_gap_minors/_proof|_proof]]: Sort the fractional parts to reduce a minor to nested rows.
Compare two interval sums for the converse. A repeated gap
factor separates two states or puts one on a cycle.

[[theory/g2_divergence/L15352_mechanical_gap_minors/evidence/_index|evidence/]]: Exact minors on rational grids, a finite slope test, rotation
spacings, and the first failure of balance on ordinary odd starts.

***

**A single pair of rows detects a failure of balance.**

## Statement

Each gap counts all halvings through the next odd site. The
coefficient $h_j$ records the power of two left after removing
one halving per gap. For a finite word, test every square minor
whose largest coefficient index lies in $0,\ldots,N$. Define
the odd part of a nonzero integer $D$ as $|D|/2^{v_2(D)}$.

On a mechanical word with gaps $a,a+b$, every nonsingular
minor of order $n$ has odd part $(2^b-1)^{n-1}$. Its valuation
is the cheapest assignment in the exponent matrix. In the
unit-spacing case the converse needs only rows $0,w$ with
arbitrary $w>0$ and any two admissible columns.

## What it says

In the ordinary case $3x+1$ every odd integer $x>1$ fails this
unit-spacing test within $2m+1$ gaps as soon as
$(4/3)^{m+1}\ge x+1$. A long balanced prefix has two equal
factors. The corresponding states must be far apart or coincide.
The first option contradicts the height bound and the second
would give a balanced cycle or an impossible entry into it.

The proof also gives an elementary application of the repeat
bound to irrational mechanical gap words for $q=3,5$, including
arbitrary intercepts and either boundary convention.

## What it does not give

The witness need not indicate a fall below $x$. There is no
bound here on the odd parts of high order minors in general.
The converse supplies parameters separately on each finite
prefix. For example, $-5/3$ under $3x+1$ gives gaps
$2,1,1,\ldots$ by reaching $-1$ at the first odd return.
Every prefix is balanced. A single mechanical coding on
$\{1,2\}$ would need slope zero by the limiting proportion
of twos, so the gap 2 could never occur.

## What was on file and what is new

[[theory/g1_tower/L13558_balanced_plateau_floor_every_length/_index|L13558(b)]]
gives the early repeat of a balanced binary word.
[[theory/models_computation/unit_return_trace/L8151_mechanical_word_denominator/_index|L8151]]
gives the cyclic exchange divisor, including the exclusion used
here. L11671 extends the divisor argument to two blocks.
L13623 prices repeats after a delay for expanding block pairs.
[[theory/g2_divergence/z/L346_balanced_word_kill/_index|L346]]
uses first disagreements and return times for balanced shortcut
parities. Here the rotation is on consecutive odd-return gaps.
For the multiplier five the argument also uses the relative
order of first visits for two successive shifts.

For the ordinary positive rational map, the superlinear
complexity in L13796 already excludes a Sturmian gap tail.
The number field result in the working text *The hexadecimal
itinerary cannot lift to a number field* covers both multipliers
and signed rational starts. Use modulus 2 with branches $(1,0)$
and $(q,c)$. With largest gap $l$, a binary factor of length $m$
is determined by an offset below $l$ and $m$ gaps. Hence linear
gap complexity would give linear parity complexity. The alternate
proof below requires no such result. For comparison,
[[theory/g2_divergence/L15351_partition_cost_of_algebraic_parity_words/_index|L15351(c)]]
applies to the expanded word at any odd multiplier at least
three by the same factor count.

L11892 bounds a lattice for differences of rotation digits.
L14368 studies the rank of powers of three at shortcut times.
Here the powers of two are sampled at odd returns. The point
is the exact determinant formula, its finite converse, and
the effective witness combining balance and the repeat bound.

**The search behind "new".** On 2026-12-26 the search covered
the ledger, theory, research, library cards, the paper on factor
complexity and cycles, and the number field argument for the
return map.
Terms included Hankel, Sturmian, mechanical, balanced, and
Christoffel. No separate literature survey was made.

## Standing

Proved, tier 0, recorded by Plasma AI. An Astra working note
supplied the determinant law, the finite converse, the repeat
bound, and a witness with a larger cutoff. A report attributed
to Fable examined those arguments. Its independence is unverified.
The card author read both texts, derived
the proofs here, tightened the cutoff using positivity, and
supplied the elementary rotation argument for the multiplier
five. The latter argument and the tighter bound are outside
that report. A second Astra reader checked the proof, including
both additions. No independent verification tier is claimed.

**Dependency roles.** The proof derives the repeat and cycle
facts directly. The comparisons above are for context only.
No external theorem or finite computation is required.

## How to verify

Read [[theory/g2_divergence/L15352_mechanical_gap_minors/_proof|the determinant, repeat, and cycle arguments]].
From the repository root run

```sh
uv run --no-sync python wiki/theory/g2_divergence/L15352_mechanical_gap_minors/evidence/main.py
```

## Roadmap

The finite test is complete. Excluding escape would require
information about unbalanced gap words as well.
