---
name: theory/g0_cycles/L16209_christoffel_words_in_both_orientations
desc: |
  Subbarao classifies integer returns built from Christoffel
  words with slopes on one side of log base three of two. Each
  block may be reversed. An elementary proof gives a larger
  lower bound for the rational denominator.
tags: []
sources: []
id: L16209
statement: |
  Let T(2n)=n, T(2n+1)=3n+2 on integers. Concatenate one or more
  binary blocks with prefix counts floor(jk/l) or ceil(jk/l)
  for 0<=j<=l, gcd(l,k)=1, 0<=k<=l, l>=1. Each block chooses
  one rule. All slopes k/l are below log_3 2 or all above it.
  With m ones in the product w, q is the reduced denominator of
  sum_(w_i=1) 2^i 3^(ones after i)/(2^|w|-3^m), indexing from 0.
  An integer T-return with departure parities w exists iff w is
  a positive power of one of 0,1,01,10,011,110. With at least two
  distinct slopes, L=max l and r=floor((L-1)/2), q>=max(5,C 2^(r/2)/L)
  for C=1, or C=2 for all floor blocks and C=sqrt(2) for all ceiling
  blocks. This excludes returns for any rotation, also for -T(-x).
  [map: signed shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-28T02:49:54Z
updated: 2026-12-28T02:49:54Z
---

# theory/g0_cycles/L16209_christoffel_words_in_both_orientations

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L16209_christoffel_words_in_both_orientations/_proof|_proof]]: A weak contraction fixes the extreme slope. Two orientations
leave room for only two consecutive weak blocks. At one slope
the positions of corresponding ones differ by at most two.

[[theory/g0_cycles/L16209_christoffel_words_in_both_orientations/evidence/_index|evidence/]]: Check the length cutoff, all 18,929 starts in the signed
graph, the parity laps, and the numbers reaching each cycle
before leaving the interval.

***

**The orientation may change at any boundary, even if every
slope is the same.**

## Statement

Let $T(2n)=n$ and $T(2n+1)=3n+2$ on the integers. A block with
coprime parameters $0\le k\le l$, $l\ge1$, has $l$ letters and
$k$ ones. In a lower block, the first $j$ letters have
$\lfloor jk/l\rfloor$ ones. In an upper block use ceilings.

Form a nonempty product $w$ of such blocks with slopes $k/l$
all below $\log_3 2$ or all above it. At the indicated cut an
integer returns after $|w|$ steps with parity word $w$ exactly
when $w$ is a positive power of one of
$$
                   0,\quad 1,\quad 01,\quad 10,\quad 011,\quad 110 .
$$
With $m$ ones, write $q$ for the reduced denominator of
$$
            \frac{\sum_{i:w_i=1}2^i 3^{\#\{j>i:w_j=1\}}}
                 {2^{|w|}-3^m},
$$
numbering from zero. For at least two distinct slopes, put
$L=\max l$ and $r=\lfloor(L-1)/2\rfloor$. Then
$$
 q\ge\max\{5,C\,2^{r/2}/L\},\qquad
 C=\begin{cases}
 2&\text{all lower},\\
 \sqrt2&\text{all upper},\\
 1&\text{otherwise}.
 \end{cases}
$$
In this case no rotation can give an integral return, even over
several laps, for either $T$ or its reflection $x\mapsto-T(-x)$.

## What it says

The product of the lower block $01011$ with its upper reversal
contains $1111$. A bound for counts in a factor with at most
one end rounding up therefore need not hold. The proof compares
the entries to three blocks instead.

## What it does not give

The slopes must be on one side. The word $01$ as two singleton
blocks returns at $2$ but has slopes zero and one. Allowing
arbitrary cuts within blocks is also a different question.

## What was on file and what is new

The [[theory/g0_cycles/L14154_denominator_of_mixed_farey_blocks/_index|Farey pair bound]]
uses both parent denominators. The
[[theory/g0_cycles/L15019_mixed_christoffel_words/_index|common-orientation argument]]
allows more slopes. Muralidhara Subbarao's
[[../library/subbarao_2026_collatz_companion/theorem_5_5|Theorem 5.5]]
classifies the integer words with arbitrary orientations.
His [[../library/subbarao_2026_collatz_companion/theorem_5_3|Theorem 5.3]]
gives $C=1/\sqrt7$ for a common orientation. Here the integer
proof avoids lower bounds for logarithms, and the elementary
denominator estimates use the grid of all positions of ones.

## Standing

Proved, tier 0. The proof derives the height bounds, the
single-slope comparison, and the small-cycle exclusion. The
[[../library/subbarao_2026_collatz_companion/proposition_5_4|finite signed graph]]
is recomputed. These source statements were checked against the
print by independent mathematical readers. A separate reader
(GPT-6) checked the derivation and recomputed the graph. No formalization or external logarithm
estimate is assumed.

## How to verify

Check the two directions of contraction and the count of
distinct entries before applying the grid bound. Run the
[[theory/g0_cycles/L16209_christoffel_words_in_both_orientations/evidence/_index|finite check]]
for the signed graph. For a single slope compare corresponding
ones in consecutive blocks.

## Roadmap

The classification is complete for this class. The
[[problems/collatz/no_nontrivial_cycles/claims/2026_12_27_subbarao|source record]]
describes its scope for the cycle problem.
