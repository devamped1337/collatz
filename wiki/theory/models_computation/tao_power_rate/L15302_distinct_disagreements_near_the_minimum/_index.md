---
name: theory/models_computation/tao_power_rate/L15302_distinct_disagreements_near_the_minimum
desc: |
  In a forward closed set of odd integers avoiding one, each
  member through 1.01364 times the minimum m forces a distinct
  disagreement at an odd neighbor below 1.9244m. Disjoint paths
  also bound the cost of failures of closure. The sharp cutoff
  applies only to descent by the two specified moves.
tags: []
sources: []
id: L15302
statement: |
  Use Sx = odd part of 3x+1 on positive odds, R=1.01364,
  I=[m,Rm]. For every integer m>=10^6, from each odd y in I
  one can simultaneously go below m using at most 17 moves
  x -> Sx and at most four moves x -> x-2, the latter only
  for x=5 mod 6 with (3y+1)/2<=x<=(243y-5)/128. All departure
  sites are distinct within and across these paths. They are
  at most 2187y/512 and, after the first, above Rm.
  For any nonempty set F of positive odds of minimum m>=10^6,
  put D={x in F: x=5 mod 6, x-2 outside F}, E={x in F: Sx
  outside F}. There is an injection from F intersect I to
  D union E with the image x of y either in D in the stated
  subtraction range or in E with x<=2187y/512. This applies
  to every nonempty F avoiding 1 with S(F) contained in F,
  where E is empty. Then the sum of x^(-8/7) on D through
  1.9244m exceeds .48 times that on F through Rm.
  For every positive integer H there are arbitrarily large
  positive odd y from which no path of at most H moves reaches
  below y using S and subtraction by two at x=5 mod 6 with
  128x<243y-5, even without the lower cutoff.
  [map: positive odd returns S and specified subtractions]
status: proved
tier: 0
depends_on: [L15300]
created: 2026-12-25T05:55:03Z
updated: 2026-12-25T05:55:10Z
---

# theory/models_computation/tao_power_rate/L15302_distinct_disagreements_near_the_minimum

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15302_distinct_disagreements_near_the_minimum/_proof|_proof]]: Replay a binary partition on affine numerators, separate
all odd departure sites by range or congruence, and keep
both branches at each permitted strict subtraction.

[[theory/models_computation/tao_power_rate/L15302_distinct_disagreements_near_the_minimum/evidence/_index|evidence/]]: Check the 43 binary classes, all 64 odd departure formulas,
and every strict subtraction choice through 54 shortcuts.

***

**Every odd start in a short interval admits a path below
the interval, and no two paths need to depart from the same
odd site.** This gives a separate disagreement for each
member near the minimum of a set closed under odd returns.

## Statement

On positive odd integers let $Sx$ be the odd part of $3x+1$.
Take any integer $m\ge10^6$, $R=1.01364$, and $I=[m,Rm]$.
For each odd $y\in I$ one can go below $m$ by at most 17
moves $x\mapsto Sx$ and at most four moves $x\mapsto x-2$.
The latter are allowed only at
$$
 x\equiv5\pmod6,\qquad
 \frac{3y+1}{2}\le x\le\frac{243y-5}{128}.                     \tag{1}
$$
The paths can be chosen simultaneously so that all departure
sites are distinct, within and across paths. Each is at most
$2187y/512$, and every departure after the first is above $Rm$.
Final sites may coincide.

For any nonempty set $F$ of positive odds with minimum $m\ge10^6$,
put
$$
 D=\{x\in F:x\equiv5\pmod6,\ x-2\notin F\},\qquad
 E=\{x\in F:Sx\notin F\}.
$$
There is an injection from $F\cap I$ into $D\cup E$ taking each
$y$ to a site $x$ in $D$ satisfying (1) or a site $x$ in $E$
with $x\le2187y/512$.

This applies in particular to any nonempty $F$ avoiding one
with $S(F)\subseteq F$. Then $E$ is empty, and
$$
 \sum_{\substack{x\in D\\x\le1.9244m}}x^{-8/7}
    >.48\sum_{y\in F\cap I} y^{-8/7}.                           \tag{2}
$$

**Limit of the two moves.** For every positive integer $H$
there are arbitrarily large odd starts $y$ such that no path
of at most $H$ moves reaches below $y$ using $S$ and
subtraction by two at $x\equiv5\bmod6$ with $128x<243y-5$.
Here the lower cutoff on subtraction is dropped.

## What it says

The single start $m$ already gives a disagreement at most
$(243m-5)/128$ when $F$ is forward closed. For $F$ equal to
all odd starts missing one, each paired $x-2$ reaches one.
For a general forward closed set, $x-2$ need only lie outside
that set. If closure fails, each failed forward step can
account for at most one of the starts in the injection.

## What it does not give

The obstruction concerns a uniform bound on the number of
moves for varying positive starts. It does not give a miss,
prove optimality of the disagreement range on actual misses,
or bound the weight of $F$ outside $I$.

## What was on file and what is new

L14366 compares directed changes at consecutive starts on a
progression. L14417 treats visit deadlines for neighboring starts,
including fixed shifts. The proof of L14509 compares reciprocal
sums over neighboring odd sites using two increments. Here the
comparison is local at the least member and keeps the two
orientations separate. The disjointness covers ordinary odd
departures as well as the tested neighbors.

**The search behind "new".** The ledger, theory, research,
and library pages were searched on 2026-12-25 for directed
changes, odd neighbors, neighboring odd sites, oriented
disagreement, $6k+3$ paired with $6k+5$, $243y-5$, and
$1.01364$. The search did not locate this local injection.
No outside literature search was made.

## Standing

Proved at tier 0. The [proof](_proof.md) uses the six
subtraction formulas and the strict cutoff example from the
working notes on disagreements. It derives disjointness for
all odd departure sites, including sources of failed forward
steps, by checking 64 affine formulas. The two moves are
counted separately.

**Dependency roles.** Only the application without a minimum
size hypothesis uses
[[theory/models_computation/tao_power_rate/L15300_signed_odd_residue_weights/_index|the finite descent check of L15300]]
to exclude positive odd minima through one million other than
one. The paths and the obstruction use no other claim.

## How to verify

Replay the [two finite certificates](evidence/_index.md).
Check the last halving run when passing from shortcuts to $S$.
For injectivity check the intervals for unequal slopes and the
integer congruence for equal slopes. In the obstruction verify
that the common site at date 54 can be made odd before
counting moves of $S$.

## Roadmap

For the set of all odd misses a reverse bound of at most $.48$
in (2) would exclude a least miss. An estimate only for pairs
far above the minimum leaves that comparison undecided.
