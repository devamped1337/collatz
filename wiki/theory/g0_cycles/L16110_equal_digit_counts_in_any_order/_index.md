---
name: theory/g0_cycles/L16110_equal_digit_counts_in_any_order
desc: |
  Sample a positive odd path in any order of size, with the
  same local binary counts, ends, and residues at every sample.
  Two consecutive laps can match all padded counts to the lap
  width without a repeated integer.
tags: []
sources: []
id: L16110
statement: |
  For positive odd x put e(x)=v_2(3x+1), U(x)=(3x+1)/2^e(x).
  Fix integers b,m,R,k>=1 and epsilon>0. At width w>=1 the
  record of a positive integer n consists of bit length, the
  first and last w bits, n mod m, v_2(3n+1), and overlapping
  binary word counts through width w by starting position mod b
  (units at zero), ordinary including zero words and padded on
  both sides with zeros excluding zero words.
  (1) Fix p>=2 and any permutation pi of 0,...,p-1. For any w
  there are arbitrarily high pairwise distinct consecutive U
  sites with max/min < 2+epsilon and exponents in {1,2}, with
  dates 0=t_0<...<t_(p-1) divisible by k in the prescribed
  size order x_(t_i)<x_(t_j) iff pi(i)<pi(j). At offsets
  0<=h<R the records at t_i+h agree across i, also for each
  of any fixed finite list of affine probes a x+d with integral
  a>0 and d. Along a sequence with maximum X one may take
  w>=log_2 log_2 log_2 X-O(1) and match padded counts through
  width at least a positive constant times log_2 log_2 X.
  Thus no strictly monotone real rank along all sufficiently
  high U^k edges can depend just on these R records, an
  arbitrary finite symbol, and the current size with uniformly
  boundedly many intervals of monotonicity at fixed other data.
  (2) For infinitely many upper convergents A/q of log_2 3
  with preceding denominator q', such high distinct narrow
  paths have x_q<x_0 and the same q exponents of sum A on
  two successive laps. At dates i,i+q for 0<=i<q they match
  bit lengths, residues, low q bits, and padded counts through
  width q. The first R pairs can also match full records at any
  widths u_q>=1 with R 2^u_q=o(q'). [map: positive odd U]
status: proved
tier: 0
depends_on: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g0_cycles/L16110_equal_digit_counts_in_any_order

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L16110_equal_digit_counts_in_any_order/_proof|_proof]]: Control each multiplier by a signed difference, realize the
corrections by a positive circulation, and arrange the sampled
dates using rational approximations to the rotation.

[[theory/g0_cycles/L16110_equal_digit_counts_in_any_order/evidence/_index|evidence/]]: Test cut identities at unrelated and nested multipliers,
realize complementary fields, and check genuine odd paths
in all six orders of three samples.

***

**A single high odd path can realize any prescribed order of
sample sizes while all samples and their next several sites
have identical binary counts at the corresponding dates.**

## Statement

Write $e(x)=v_2(3x+1)$ and $U(x)=(3x+1)/2^{e(x)}$ on
positive odd integers. Fix $b,m,R,k\ge1$ integral and
$\epsilon>0$. Use binary logarithms and read bits from low
to high, with the units position zero. For a positive integer
$n$ of length at least $w$, its width-$w$ record gives

- the length, leading and trailing $w$ bits, $n\bmod m$,
  and $v_2(3n+1)$,
- overlapping word counts for each length $1$ through $w$
  and each starting position modulo $b$, both inside the
  numeral and with zeros appended infinitely in both directions.
  In the padded counts omit all-zero words.

**Arbitrary order.** Fix $p\ge2$, a permutation $\pi$ of
$0,\ldots,p-1$, and finitely many probes $ax+d$ with integers
$a>0$ and $d$, including $x$ itself. For every $w\ge1$ there
are finite paths $x_{i+1}=U(x_i)$ with arbitrarily large
minimum, all sites distinct, $e(x_i)\in\{1,2\}$, and
$\max x_i/\min x_i<2+\epsilon$. They contain dates
$0=t_0<\cdots<t_{p-1}$ divisible by $k$ with
$$
 x_{t_i}<x_{t_j}\quad\Longleftrightarrow\quad \pi(i)<\pi(j).
$$
For each probe and each $0\le h<R$, the records of
$a x_{t_i+h}+d$ agree across all $i$. Along a sequence
of these paths with maximum $X\to\infty$, one can take
$w\ge\log\log\log X-O(1)$ and simultaneously match the
padded counts up to a width $\gg\log\log X$. The constants
may depend on the fixed data.

Consequently a real rank cannot be strictly monotone on all
sufficiently high $U^k$ edges if it reads just these $R$
records at a fixed width for the probes, an arbitrary symbol in
a fixed finite set, and the current integer size, with a uniform
bound on the number of intervals of monotonicity in size at fixed
other data. Here monotonicity may be weak in either direction
on each interval. Strict monotonicity along the edges must have
one direction throughout.

**Two laps.** For infinitely many upper convergents $A/q$ of
$\theta=\log 3$, with previous denominator $q'$, there are
arbitrarily high paths with the same distinctness, spread, and
exponent restrictions on which $x_q<x_0$ and
$$
 e(x_{i+q})=e(x_i)\quad(0\le i<q),\qquad
 \sum_{i=0}^{q-1}e(x_i)=A,\qquad 0<A-q\theta<1/q.
$$
Each pair $x_i,x_{i+q}$ for $0\le i<q$ agrees in length,
residue modulo $m$, trailing $q$ bits, and all padded counts
through width $q$. For any sequence of positive widths $u_q$
with $R2^{u_q}=o(q')$, the first $R$ such pairs also agree
in the full width-$u_q$ record. This part uses just the identity
probe and has no prescribed sample order.

## What it says

The counts can be used by an arbitrary function. Even a bounded
number of changes of monotonicity in the explicit size variable
does not allow strict descent. A repeated schedule can also
conceal the difference of the underlying labels across an
entire lap.

## What it does not give

These paths have no repeated site. In the second part the equal
exponents imply $x_q\equiv x_0\bmod 2^{A+1}$ by reversing a lap
from an odd endpoint. Thus $x_0>2^{A+1}$. The construction does
not test cycles restricted to lower heights. It gives no
classification of weakly monotone ranks.

## What was on file and what is new

[[theory/g0_cycles/L2182_finite_window_monotonicity/_index|L2182]]
classifies weak monotonicity for additive window scores with
a length term and finite-image error.
[[theory/g2_divergence/L958_finite_binary_profile_rank_obstruction/_index|L958]]
rules out certain ranks based on transition counts for a
restricted shortcut rule. Here the common data include several
successive observations and fixed affine images. The sample
order supplies a separate obstruction to dependence on size.

**The search behind "new".** The comparison covers the ledger
for binary profiles, finite-window scores, digit collisions,
and repeated counts, including the fixed examples in
[[theory/spine_potential/paid_excursion/L9009_digit_rank_potential_collisions/_index|L9009]].
No outside priority is claimed.

## Standing

Proved, tier 0. The card author (GPT-6) read the working argument
on repeated word counts and rederived the lattice calculation,
the positive realization, the schedules, and the bounds for
affine probes. No independent verification record is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.** The proof derives the needed counting,
arithmetic, and approximation facts directly.

## How to verify

In the [proof](_proof.md) check the isolated multiplier in
Section 1, the queue at both ends in Section 2, the admissible
phase intervals, and the carry bound in Section 5.
The [[theory/g0_cycles/L16110_equal_digit_counts_in_any_order/evidence/_index|finite checks]]
test the threshold calculation and literal odd paths.

## Roadmap

The obstruction is complete at the stated widths. It leaves
open how much position information can be recovered at a
specified bound on the initial height.
