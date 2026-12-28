---
name: theory/models_computation/tao_power_rate/L15333_deciding_singleton_splits
desc: |
  For each list size a computable finite family decides whether a
  prescribed affine map can be isolated. The number of odd steps in
  a rational witness is bounded in terms of the size alone. The depth
  of an attaining prefix is at most linear in coefficient height.
tags: []
sources: []
id: L15333
statement: |
  On R=Z[1/3] let T(x)=(3^p x+p)/2 with p the parity of the
  reduced numerator. Put G={x->3^a x+b with a in Z, b in R},
  B={x in R reaching zero}. A witness for S contained in G is
  y in B with A(y) outside B for every A in S. For every m>=1
  one can compute the finite family of inclusion-minimal sets
  S of at most m neighbors having no witness. Some computable b_m
  bounds the number of odd departures of a witness whenever
  one exists for a set of at most m neighbors. Cost m can be
  necessary. Existence at any prescribed cost cap is decidable.
  For a finite list of distinct maps in G with designated Y and
  1 to m others X, put S={X composed with Y inverse}. The split
  isolating Y is attainable iff its L14563 fair weight is positive
  iff S has a witness. Write A(y)=(y-c)/3^d for each A in S.
  For integral h>=1 with |d|<=h, 3^h c integral and |c|<=3^h
  throughout, attainment implies attainment within C_m h low
  bits and weight at least 2^(-C_m h), for computable C_m.
  For fixed m>=2 and all sufficiently large h some attainable
  examples with m neighbors require more than h bits.
  For R_i(v)=3^floor(i/2) v+2-(i mod 2), i>=0, all singleton
  splits of every finite sublist are attainable. On rows 0 to 8
  there are 9327 attainable splits over all sublists out of 9330.
  Exactly {0,3,6} versus {1,2,4,5,8} and both extensions placing
  row 7 on either side fail. Of the 512 choices of the rows
  hitting zero at a common input in R, 508 occur. Counting on
  every sublist including the empty one gives 19677 of 19683.
  For the failed eight-row split the inputs avoiding all
  crossings are 0 and (4/3)^m times -3,-1,-2/3,-2/9 over
  integers m>=0. This is a countably infinite set.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L14563]
created: 2026-12-26T05:34:08Z
updated: 2026-12-26T06:14:10Z
---

# theory/models_computation/tao_power_rate/L15333_deciding_singleton_splits

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15333_deciding_singleton_splits/_proof|_proof]]: A test with a fixed number of odd steps leads to finite completion
from one known map. Directing parity disagreements bounds the count
gaps in a minimal obstruction. Balancing the other steps gives a
linear bound on the depth of an attaining prefix.

[[theory/models_computation/tao_power_rate/L15333_deciding_singleton_splits/evidence/_index|evidence/]]: Exercise the residual and completion rules, fixed costs and
depth bounds. Check the exact witnesses and exceptions for
the nine affine rows and all their sublists.

***

**A finite list of obstructions decides whether one prescribed
affine map can be isolated from all the others.**

## Statement

Use $R=\mathbb Z[1/3]$, $T(x)=(3^p x+p)/2$ at parity $p$ of the
reduced numerator, and
$$
 G=\{u\mapsto3^a u+b:a\in\mathbb Z,\ b\in R\},\qquad
 B=\{x\in R:T^t x=0\text{ for some }t\ge0\}.
$$
A witness for $S\subseteq G$ is $y\in B$ with $A(y)\notin B$ for
every $A\in S$. Its cost counts the odd departures of $y$.

For every $m\ge1$ the inclusion-minimal sets of at most $m$
neighbors without a witness form a **computable finite family**.
This includes the one-element set consisting of the identity.
For $|S|\le m$ a witness, if one exists, can be found at cost at
most a computable $b_m$. Cost $m$ can be necessary. Existence of
a witness below or at any given cost bound is decidable.

In a list of $n+1$ distinct maps in $G$ with $1\le n\le m$,
designate one map $Y$. For the other maps $X$ take
$$
 S=\{X\circ Y^{-1}:X\ne Y\}.
$$
The following are equivalent.

1. A finite prefix of low bits of the input leaves exactly two
   distinct remaining maps, one for $Y$ and one for all the others.
2. The split isolating $Y$ has positive fair weight in L14563.
3. There is a witness for $S$, equivalently $S$ contains none of
   the minimal obstructions.

Write $A(y)=(y-c)/3^d$ for each $A\in S$. Take any integer $h\ge1$
with $|d|\le h$, $3^h c\in\mathbb Z$, and $|c|\le3^h$ throughout.
In the affirmative case a prefix in (1) can be found within
$C_m h$ bits and the weight is at least $2^{-C_m h}$ for computable
$C_m$. For each $m\ge2$ and all sufficiently large $h$ there are
affirmative examples with $m$ neighbors requiring more than $h$ bits.

**Application to nine maps.** Put
$$
 R_i(v)=3^{\lfloor i/2\rfloor}v+2-(i\bmod2),\qquad i\ge0.
$$
On every finite sublist of at least two of these maps each
singleton split is attainable. On the first nine maps, numbered
from zero, the following counts hold.

| Lists | Test | Attained | Total |
|---|---|---|---|
| All nine maps | Unordered splits | 253 | 255 |
| All sublists | Unordered splits | 9327 | 9330 |
| All nine maps | Sets of rows reaching zero | 508 | 512 |
| All sublists | Sets of rows reaching zero | 19677 | 19683 |

The last two tests ask for a single input in $R$ for which
precisely the indicated rows reach zero. They include the empty
and full patterns, even on the empty list. The unique unattained
split on a proper sublist is
$$
 \{0,3,6\}\quad\text{against}\quad\{1,2,4,5,8\}.
$$
The inputs on which no two rows from opposite sides of this
eight-row split ever have equal remaining maps are precisely
$0$ and $(4/3)^m$ times each of $-3,-1,-2/3,-2/9$ for
$m\ge0$. In particular this set is infinite and countable.
Both full extensions by row 7 fail. The patterns absent from
the last two counts are exactly the two choices of a side of
each failed split on the indicated lists.

## What it says

The obstruction test uses only exact equality and inclusion of
normalized maps after a finite preparation depending on $m$. There
is no height cutoff on the input. The certificate in (3) always
places the designated map itself in the basin of zero.

## What it does not give

The cost bound counts odd steps and need not hold for the same
choice as the depth bound. No efficient construction of the finite
families at large sizes is asserted. A finite family can contain
cycles under the two parity steps. An obstruction need not force
a merger with the designated map on every infinite path. The
decision here concerns singleton splits and gives no assertion
about the fate of every positive integer.

## Comparison with other criteria

[[theory/models_computation/tao_power_rate/L14658_splits_cut_out_by_the_basin_of_zero/_index|L14658]]
characterizes a positive split of arbitrary sizes by a rational
input sending one side alone into $B$. Section 7 of the proof here
gives both choices of side, using at most one further odd departure
on the chosen side after an attaining prefix.
[[theory/models_computation/tao_power_rate/L14659_two_triples_with_a_split_of_weight_zero/_index|L14659]]
gives two obstructed triples and a countability condition. The
second triple illustrates the distinction between a finite
obstruction and crossing on every path. The argument here decides
both answers for a specified singleton and bounds the depth in
the affirmative case.

## Standing

Proved at tier 0, author-recorded. The completion argument and the
cost bound come from working notes by an Astra author. A second
Astra reader in a separate context checked that argument and gave
the deterministic gap and depth bounds. The card's author separately
derived the singleton proof, using one balancing rule for the two
gap arguments and merging the two lowest counts first. No independent
verification record is filed. A separate Astra calculation
classified the nine rows by prefix witnesses and by their orbits
at four exceptional arguments. Additional readers checked the
sublist restrictions and independently replayed the rational
and counted witnesses.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14563_a_measure_of_splits_on_the_affine_group/_index|L14563]]
at tier 0 supplies fair support, the conditional distance formula,
and the unit lower bound on distinct pair distances. These are
used as stated only for the weight assertions. The proof derives
the arithmetic and finite-prefix assertions directly.

## How to verify

In the [proof](_proof.md) check that completion forces a smaller
obstruction on the free entries alone. Check the two paths used to
bound the intercept and the independent balanced continuations
used to bound the gap. In the merger argument track the lowest
two counts and the possible loss on every other row.
The [[theory/models_computation/tao_power_rate/L15333_deciding_singleton_splits/evidence/_index|finite tests]]
exercise the residual formulas, cost test, completion, and depth
examples on specified inputs. Section 8 uses the retained prefix
and rational witnesses and the checked equalities and cycle edges.

## Roadmap

The decision and depth bounds are proved. The construction supplies
upper bounds on the odd cost. Deciding whether $m$ itself always
suffices would require controlling the positive predecessors in
the last step of Section 5.
