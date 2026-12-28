---
name: theory/g0_cycles/L15821_cost_of_periodic_pieces
desc: |
  Bound the edit cost of representing a path of distinct
  positive departures by a list of periodic pieces.
  Give a sharp starting height condition and remove
  that condition in the square root bound.
tags: []
sources: []
id: L15821
statement: |
  Use positive integer T(2v)=v,T(2v+1)=3v+2 and binary
  logs. Assume the finite-place rational Subspace Theorem.
  On A successive distinct departures let K count the odd
  sites and H=log(2 max x_i). Let A tend to infinity with
  log x_0<=(1-delta)A for fixed delta>0. Split the parity
  word into m nonempty intervals. On each use any finite
  substring of a binary sequence of period p_j>=1, in
  any phase. Let R=sum p_j and E be the cost of all
  alignments, one per insertion, deletion or substitution.
  Then R=o(A) implies (m+E)H/A tends to infinity.
  For every positive integer b=o(A), log x_0<A-b alone
  does not suffice even with m=2, E=0.
  Write u_i for the comparison period's fraction of ones
  on the interval assigned to i. Let B be the largest
  absolute interval sum of u_i-K/A. Put theta=log 3 and
  F=log x_0+max(0,theta K-A). For R=o(A) also
   (m+E)(log A+F+B+R+E)/A tends to infinity.
  Both conclusions hold without a starting height
  restriction if m+E tends to infinity. For any R and
  starting height, (F+B+R+E)/sqrt(A) tends to infinity.
  For common density one can omit B. On a least cycle
  lap no initial height hypothesis is needed. Use F=0
  in the bounds without H by L15339. In particular
  the least edit cost to any single substring of period
  at most C sqrt(A), divided by sqrt(A), tends to infinity
  for each fixed C>0 on such laps. [map: shortcut T]
status: proved
tier: 0
depends_on: [L15818, L15819, L15339]
created: 2026-12-27T00:43:37Z
updated: 2026-12-27T01:06:07Z
---

# theory/g0_cycles/L15821_cost_of_periodic_pieces

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15821_cost_of_periodic_pieces/_proof|_proof]]: Project the reference alignment onto two overlapping
pieces and apply the path comparison inside long
intervals. Use a window of short periods on the
remaining dates and bound the maximum height.

[[theory/g0_cycles/L15821_cost_of_periodic_pieces/evidence/_index|evidence/]]: Test the two projections of an alignment, discrepancy
at a change of period and examples with a high start.

***

**A long path of distinct integers cannot be approximated
by periodic words with small total period and few edits
unless it reaches a large height. Both the period and
the fraction of ones may change at each cut.**

## Statement

Assume the finite-place rational Subspace Theorem. Take
$T(2v)=v$, $T(2v+1)=3v+2$ on positive integers. Use
binary logs and $\theta=\log 3$. Let $A\to\infty$ and
read the parities of $A$ successive pairwise distinct
departures $x_0,\ldots,x_{A-1}$. Write $K$ for their
odd count and put
$$
           H=\log(2\max_{0\le i<A} x_i).
$$
Assume $\log x_0\le(1-\delta)A$ for some fixed
$\delta>0$.

Partition the word into $m$ nonempty intervals in order.
On interval $j$ use any binary periodic reference of
positive integral period $p_j$. Align the actual letters
to any finite substring of this reference in any phase,
paying one per substitution, insertion or deletion.
Write $e_j$ for this cost and set
$$
              R=\sum_j p_j,\qquad E=\sum_j e_j .
$$
The comparisons, including the lengths of the reference
substrings, may change with the data. Then
$$
       R=o(A)\quad\Longrightarrow\quad
                       (m+E)H/A\longrightarrow\infty.           \tag{1}
$$
The fixed proportional deficit at the start is sharp.
For any prescribed positive integral $b=o(A)$ there
are paths with $\log x_0<A-b$ on which (1) fails,
even with two pieces and no edits.

### Removing the maximum

Write $u_i$ for the fraction of ones in a full period
of the reference assigned to actual date $i$. Put
$$
 B=\max_{0\le l\le v\le A}
       \left|\sum_{l\le i<v}(u_i-K/A)\right|,
 \qquad F=\log x_0+(\theta K-A)^+ .
$$
Here $a^+=\max(0,a)$. If $R=o(A)$ then
$$
          (m+E)(\log A+F+B+R+E)/A\longrightarrow\infty.         \tag{2}
$$
If $m+E\to\infty$ then both (1) and (2) hold without
a starting height restriction. For arbitrary $m,E,R$
and any starting height,
$$
                        (F+B+R+E)/\sqrt A\longrightarrow\infty.
$$
If all references have the same fraction of ones then
$B$ can be omitted in these bounds.

### One least cycle lap

For a least lap of a positive integer cycle, take any
starting phase. Then (1) holds without a starting height
hypothesis. In (2) and its consequences put $F=0$.
For this step the elementary rotation bound of
[[theory/g1_tower/L15339_rank_in_arbitrary_plateau_windows/_index|L15339]] suffices.
In particular for every fixed $C>0$ the edit distance
from the lap to any substring of any periodic sequence
of period at most $C\sqrt A$, divided by $\sqrt A$,
tends to infinity uniformly. Its period need not divide
the lap length.

## What it says

The periods are charged once per piece, regardless of
the number of repetitions within that piece. A growing
list of periods is allowed. [[theory/g2_divergence/L13809_interruptions_of_periodic_parity/_index|L13809]] handles interruptions
of words with one common fraction of ones, including
bounds depending on which side of the growth threshold
this fraction lies. [[theory/g2_divergence/L14026_aligning_shortcut_parities/_index|L14026]] compares actual shortcut
paths with different states. A periodic comparison here
can be chosen after observing the data and can change
between pieces. Its own integer starting point need
not exist. Under the hypothesis of [[theory/models_computation/L15422_moving_subspace_scales/_index|L15422]],
[[theory/g0_cycles/L15424_parity_distance_and_block_edits/_index|L15424]] also treats edits and block replacements.
The total period budget here concerns a list of
periods and phases with no common upper bound
independent of the length.

## What it does not give

There is no power lower bound on the number of runs
of every cycle in (1). A large height, or a large $B$
in (2), can weaken the constraint. Nor does (1) exclude
a nontrivial cycle.

## Standing

Proved at tier 0. No independent verification is filed.

The statement and proof arose in joint work using GPT-6.3 Astra.
A separate reader using the same model examined the projection
argument, the short-period window and the height restrictions
independently of the writers and the card author. The card
author derived the argument here and is responsible for its
final form.

**Dependency roles.** [[theory/g0_cycles/L15818_matching_paths_with_a_choice_of_clock/_index|L15818]] bounds a fixed number of
matched parts of two different paths, allowing sublinear
changes of the intervening lengths. [[theory/g0_cycles/L15819_separate_references_for_marked_intervals/_index|L15819]] compares one
path to a fixed number of short periods. These use the
finite-place rational Subspace Theorem at fixed dimension.
Section 8 of the proof of [[theory/g1_tower/L15339_rank_in_arbitrary_plateau_windows/_index|L15339]] bounds the
logarithm form to control the least integer site in
(2) for cycles.
No numerical cycle exclusion is used.

## How to verify

Read the [proof](_proof.md). Check the two projections
of an edited reference, the choice of a window clear
of the longer periods, and the final possible return
near the end of a path. From the repository root run

```sh
uv run --no-sync python wiki/theory/g0_cycles/L15821_cost_of_periodic_pieces/evidence/main.py
```

The [evidence page](evidence/_index.md) describes the checks.

## Roadmap

No mathematical obligation remains for this statement.
