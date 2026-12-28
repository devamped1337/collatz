---
name: theory/g0_cycles/L15562_counting_lengths_of_sparse_mixed_words
desc: |
  For a fixed mixed comparison word, the minimum sum of edit
  distance and logarithmic denominator divided by the square
  root of the period tends to infinity in natural density.
  At sufficiently large fixed thresholds the exceptional lengths
  have the order of the multiplication table count.
tags: []
sources:
  - "Kevin Ford, The distribution of integers with a divisor in a given interval, Annals of Mathematics 168 (2008), Corollary 2 and Theorems 2 and 3"
id: L15562
statement: |
  Use primitive binary departure words W of length n for
  shortcut T on rationals of odd denominator, either sign,
  with reduced positive cycle denominator b(W) as in L15561.
  Fix a mixed binary word B of length l. With natural logs,
  let M_B(n) minimize d_B(W)+ln b(W) over these W, where d_B
  is the least single-letter edit cost from a rotation to a
  nonnegative power of B. Put delta=1-(1+ln ln 2)/ln 2,
  R(X)=(ln X)^delta (ln ln X)^(3/2). Assume the inputs of
  L15561 and Ford (2008), Corollary 2 and Theorem 2. For
  every fixed C>0, uniformly for 2^10 X/(ln X)^10<=Z<=X/2
  as X tends to infinity, the number of integers n in
  (X-Z,X] with M_B(n)<=C sqrt n is O_(B,C)(Z/R(X)).
  In particular M_B(n)/sqrt n tends to infinity in natural
  density. The count is eventually zero for sufficiently
  small fixed C>0. For all sufficiently large fixed C depending
  on B the count is also >>_B Z/R(X), even restricted to
  multiples of A=l(2l+4). Under Ford Theorem 3 as well, for
  2X/ln(X/A)<=Z<=X/2 the same lower bound holds restricting
  to n=Am with m squarefree. [map: shortcut T]
status: proved
tier: 0
depends_on: [L15561, L15512]
created: 2026-12-26T12:08:24Z
updated: 2026-12-26T12:08:24Z
---

# theory/g0_cycles/L15562_counting_lengths_of_sparse_mixed_words

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15562_counting_lengths_of_sparse_mixed_words/_proof|_proof]]: Apply Ford's count with the upper divisor endpoint at
the square root of the original height. Enlarge the
intervals only in upper bounds when removing pairs with
a large common divisor.

[[theory/g0_cycles/L15562_counting_lengths_of_sparse_mixed_words/evidence/_index|evidence/]]: Compare direct factor enumeration with counts of multiples
in the scaled divisor windows. Test the exact discard sets
and the recovered pair of periods on each surviving product.

***

**The lengths where both costs are of square-root size have
density zero, with a matching count at large fixed thresholds.**

## Statement

Use primitive binary departure words $W$ of length $n$ for the
shortcut map on rationals of odd denominator, of either sign.
Use $T(x)=x/2$ for even numerator and $(3x+1)/2$ otherwise.
Let $b(W)$ be the positive reduced denominator on the cycle.
Fix any binary $B$ of length $\ell$ containing both letters.
Let $d_B(W)$ minimize the number of single-letter insertions,
deletions, and substitutions from any rotation of $W$ to any
$B^j$ with $j\ge0$. Write
$$
 \begin{aligned}
 M_B(n)&=\min_{\substack{|W|=n\\ W\ \mathrm{primitive}}}
                       \bigl(d_B(W)+\ln b(W)\bigr),\\
 \delta&=1-\frac{1+\ln\ln 2}{\ln 2},
 &R(X)&=(\ln X)^\delta(\ln\ln X)^{3/2}.
 \end{aligned}
$$
Assume the inputs of
[[theory/g0_cycles/L15561_lengths_from_comparable_divisors/_index|L15561]]
and Ford's Corollary 2 and Theorem 2 as specified below. For
every fixed $C>0$, uniformly as $X\to\infty$ with
$$
                \frac{2^{10}X}{(\ln X)^{10}}\le Z\le X/2,
$$
we have
$$
     \#\{X-Z<n\le X:M_B(n)\le C\sqrt n\}
                         \ll_{B,C}\frac{Z}{R(X)}.                \tag{1}
$$
Thus $M_B(n)/\sqrt n$ tends to infinity in natural density.
For sufficiently small fixed $C>0$ the count is eventually zero.

There is $C_B>0$ such that every fixed $C\ge C_B$ gives
the lower bound $\gg_B Z/R(X)$ as well, even counting only
multiples of $A=\ell(2\ell+4)$. Assuming Ford's Theorem 3
in addition, for
$$
                    2X/\ln(X/A)\le Z\le X/2                      \tag{2}
$$
the lower bound already holds on lengths $Am$ with $m$ squarefree.

## What it says

A single repeated pattern can give infinitely many lengths
with both costs small. Their frequency for a sufficiently large
fixed threshold is governed by the frequency of integers with
a divisor near their square root. The construction gives
different lengths, even if an integer has many factorizations.
The squarefree condition is imposed after dividing out $A$.

## What it does not give

There is no leading constant here, nor a determination of the
intermediate thresholds or the shortest possible interval.
Counting lengths does not count the number of words at each
length. The argument does not exclude a positive integer cycle
of unspecified parity pattern.

## What was on file and what is new

[[theory/g0_cycles/L15513_balanced_edits_and_small_denominators/_index|L15513]]
constructs mixed examples with comparable coprime periods.
The [[theory/g0_cycles/L15561_lengths_from_comparable_divisors/_index|length criterion]]
makes a divisor near the square root necessary for (1).
Allowing a bounded common factor in the two periods makes the
lower count possible in intervals shorter than (2).
[[theory/models_computation/tao_power_rate/L14497_zero_classes_for_cycle_divisors/_index|L14497]]
counts rotation classes with a common numerator divisor.
The divisor used here is a divisor of the least period itself.

**The search behind "new".** On 2026-12-26 I searched
the ledger, theory, research, and library for exceptional
lengths, multiplication tables, divisors in intervals,
$0.086071...$, $d_B(W)$, and sparse edits. I found the divisor
estimates below and no matching assertion about the number
of these periods. There was no outside literature search
or priority check.

## Standing

Author-recorded at tier 0. An Astra writer supplied the
length count and proof in a working text with the lower
endpoint $5^{10}X/(\ln X)^{10}$ and the squarefree range
starting at $3X/\ln X$. An Astra reader independent of the
writer and card author read the full text, checked the use of
the divisor estimates, and checked the change of endpoints. The Astra
card author read the whole text, derived the count, and
widened the ranges by changing the divisor windows and
enlarging intervals in the discard bound. The library result
pages were read at statement depth. No verification record
is filed.

**Dependency roles.** [[theory/g0_cycles/L15561_lengths_from_comparable_divisors/_index|L15561]]
gives necessity at $N=\sqrt n$ under its stated sparse edit
inputs and the elementary construction on two slots.
[[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/_index|L15512]]
gives the elementary estimate for small thresholds. For (1)
and the matching count,
[[../library/ford_2008_distribution_integers_divisor_given_interval/corollary_2|Ford's Corollary 2]]
gives the global divisor count in a fixed ratio interval,
and [[../library/ford_2008_distribution_integers_divisor_given_interval/theorem_2|Theorem 2]]
localizes it to the interval of lengths. The ratios are fixed
in terms of $B,C$ for the upper bound and $\sqrt A$ for the
lower bound. For (2) alone,
[[../library/ford_2008_distribution_integers_divisor_given_interval/theorem_3|Theorem 3]]
gives a squarefree count at the same ratio $\sqrt A$.
The library holds all three with claims checked. No separate
proof of the corollary is printed. The proofs of both
theorems were read for structure only.

## How to verify

In the [[theory/g0_cycles/L15562_counting_lengths_of_sparse_mixed_words/_proof|proof]],
check the upper endpoint of the divisor window at each
rescaling and the distinction between counting integers
and counting pairs. The
[[theory/g0_cycles/L15562_counting_lengths_of_sparse_mixed_words/evidence/_index|finite checks]]
test these set operations and the two divisors recovered
from each surviving factorization.

## Roadmap

A sharper threshold would require constants for the edit cost
and the denominator of the best word at each length, beyond the
comparison up to fixed factors in L15561.
