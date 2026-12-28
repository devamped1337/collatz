---
name: theory/g2_divergence/L16099_repetitions_with_local_permutations
desc: |
  The first repetition bound at 6.02 survives arbitrary local
  permutations on a fixed number of intervals with small positive
  total length fraction. Positive lower speed permits unrelated
  earlier copies. Both conclusions assume the Subspace Theorem.
tags: []
sources:
  - "Evertse and Ferretti, A further improvement of the Quantitative Subspace Theorem (2013), equation (1.1)"
id: L16099
statement: |
  Assume the rational Subspace Theorem at infinity, 2, and 3.
  Fix an integer J>=1. Use binary logs, theta=log 3 and the
  shortcut on signed numerators x_i over any odd Q>=1, halving
  evens and taking (3x_i+Q)/2 on odds. Compare two length-l
  departure parity words by permutations within at most J
  disjoint intervals of total length w, with corresponding
  numerators unequal at every departure. (a) Uniformly as l
  tends to infinity, for two such starts x,y over the same Q,
  log abs(x-y)+J log Q+(theta+1)w>=l-o(l). Replace theta+1 by
  theta when the terminal numerators also differ. (b) Let b(n)
  be the least later start of such a pair on one trajectory,
  allowing overlap and any l>=n with w<=eta l, infinity if
  none. Put C=301/50. There exist 0<eta,delta<1 and an integer
  M>=2 such that for all sufficiently large N, all Q<=N, and
  abs(x_0)<=Q*2^N, if the first floor((1+C)MN) inputs are
  distinct then some integer n in [N,MN/2] has b(n)>(C+delta)n.
  On each fixed orbit of distinct numerators, limsup b(n)/n
  is at least C+delta, and b(n)>cn has lower natural density
  at least (C+delta-c)/((C+delta)M) for 0<c<C+delta.
  (c) For fixed Q=1, positive x_0 and liminf (log x_t)/t>0,
  take any nonnegative e(l)=o(l). Let b(n) now be the least
  start of a length l>=n word covered except for at most e(l)
  letters by at most J+1 disjoint intervals, each matching a
  strictly earlier interval of the same length. With A and B
  the lower and upper limits of b(n)/n, beta=1/(theta-1), one
  has A>=beta. For B finite, A>beta and B>=A(A+1)/(A-beta).
  Thus B>8.723411. If the odd frequency tends to p with
  p theta>1, beta may be replaced by 1/(p theta-1). For every
  large N, b(n)>4n at some n among 4N,6N,10N,15N.
  [map: shortcut T on x_0/Q]
status: proved
tier: 0
depends_on: [L14546, L15470]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g2_divergence/L16099_repetitions_with_local_permutations

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L16099_repetitions_with_local_permutations/_proof|_proof]]: Use earliest and latest bases of a difference identity.
Restrict the comparisons to the marked widths and estimate
the space occupied by earliest representatives.

[[theory/g2_divergence/L16099_repetitions_with_local_permutations/evidence/_index|evidence/]]: Test the partial sums at block boundaries for signed
numerators, including common terminals. Check the
trimming argument on finite binary words.

***

**On a fixed trajectory of distinct numerators, at a positive
lower density of widths $n$ no two starts
through $\lfloor6.02n\rfloor$ match even after permutations
within a bounded number of intervals of small total length
fraction.**

## Statement

Assume the rational Subspace Theorem for the places
$\infty,2,3$. Fix an integer $J\ge1$. Use binary logs and put
$\theta=\log 3$. For odd $Q\ge1$ follow integer numerators
$x_t$ over denominator $Q$ by halving evens and taking
$(3x_t+Q)/2$ on odds. A word records the parity before each
step. Dates start at zero. Overlap is allowed.

A **permutation comparison** of length $l$ requires unequal
corresponding numerators at every departure. The words must
agree outside at most $J$ disjoint intervals of total length
$w$ and have equal numbers of ones within each corresponding
interval. The intervals may vary with the pair.

**(a) Separation.** For two such starts $x,y$ over the same
$Q$, uniformly as $l\to\infty$,
$$
 \log|x-y|+J\log Q+(\theta+1)w\ge l-o(l).
$$
If the terminal numerators also differ, replace $\theta+1$
by $\theta$. There is no separate bound on the starting heights.

**(b) No speed hypothesis.** Put $C=301/50=6.02$. On one orbit
let $b(n)$ be the least later start of a permutation comparison
of **any** length $l\ge n$ with $w\le\eta l$, taking infinity
if none exists. There are constants $0<\eta,\delta<1$ and an
integer $M\ge2$, depending only on $J$, with these properties.

* For every sufficiently large integer $N$, every $Q\le N$,
  and every $|x_0|\le Q2^N$, assume the first
  $\lfloor(1+C)MN\rfloor$ inputs are distinct. Some integer
  $n\in[N,MN/2]$ has $b(n)>(C+\delta)n$. In particular the
  length-$n$ words starting at $0$ through $\lfloor6.02n\rfloor$
  cannot be made equal in pairs by the allowed permutations.
* On each fixed orbit of distinct numerators,
  $\limsup b(n)/n\ge C+\delta$. For $0<c<C+\delta$ the set
  with $b(n)>cn$ has lower natural density at least
  $(C+\delta-c)/((C+\delta)M)$.

**(c) Positive lower speed.** Set $Q=1$, fix $x_0>0$, and
assume $\liminf (\log x_t)/t>0$. For any nonnegative
$e(l)=o(l)$ redefine $b(n)$ as the least start of a word
of any length $l\ge n$ covered except for at most $e(l)$
letters by at most $J+1$ disjoint intervals, each matching
an interval of the same length at a strictly earlier date.
The translations need not agree. Put
$$
 A=\liminf b(n)/n,\qquad B=\limsup b(n)/n,\qquad
 \beta=1/(\theta-1).
$$
Then $A\ge\beta$. If $B$ is finite,
$$
 A>\beta,\qquad B\ge\frac{A(A+1)}{A-\beta}.
$$
In particular $B>8.723411$. If the odd frequency tends to
$p$ with $p\theta>1$, we can also take $\beta=1/(p\theta-1)$.
For all sufficiently large integers $N$ one of
$n=4N,6N,10N,15N$ satisfies $b(n)>4n$.

## What it says

A comparison can be chosen afresh at each width. Taking the
minimum over longer widths handles cuts that split a permuted
interval. In (c) arbitrary substitutions in $J$ short blocks
are allowed, since the intervening stretches translate earlier
unchanged. Block insertions and deletions also fit when the
matched stretches all translate strictly earlier and the
omitted later positions meet the stated bound.

## What it does not give

The number of intervals is fixed. The proof gives no effective
values of $M,\eta,\delta$. Part (c) assumes positive lower
speed and gives no separation estimate for a pair with unequal
odd counts. No result excludes an escape.

## What was on file and what is new

L15100 treats exact repetitions on positive integer escapes
at oscillating speeds. L15470 gives the two-scale estimate
for exact repetitions on signed rational trajectories.
L14546 treats a schedule of exact matches at positive lower
speed. Here the separation estimate allows the two words
to differ on permuted intervals, and the coverage estimate
also accommodates several unrelated earlier translations.

## Standing

The comparison rules and cut argument come from working notes.
The card author (GPT-6) read the local permutation argument,
derived the separation and coverage estimates, and extended
the comparison to signed numerators with a fixed small length
fraction and to separate earlier translations. The checks
are author checks.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.** The assumed
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|finite-place Subspace Theorem, equation (1.1)]]
is held at statement level. Part (a) uses it over the rationals
in dimensions at least two with fixed forms. Parts (b) and
(c) use it through the repeated summands proposition T3 in
`paper/parts/p07_machinery/separation_lemmas.tex`.
[[theory/g2_divergence/L15470_two_scales_for_first_repetitions/_index|L15470]]
supplies the contradiction for the limiting profiles in
Sections 3–7 of its proof, including the rational box test.
[[theory/g2_divergence/L14546_schedule_of_first_repetitions/_index|L14546]]
supplies the single-step coverage calculation, the component
inequalities, and the numerical comparisons. The proof checks
the hypotheses for the modified comparisons.

## How to verify

Read the [proof](_proof.md), including the last cut at a
possible common terminal, the size of an attaining width,
and the order of the two mesh limits. Run the
[finite checks](evidence/_index.md) of the cut identities
and translated intervals. The rational exclusions in L15470
are inputs to (b).

## Roadmap

The comparison without a speed hypothesis still uses
preservation of the number of ones on each permuted interval.
Changing that count introduces a multiple of a state in the
difference equation.
