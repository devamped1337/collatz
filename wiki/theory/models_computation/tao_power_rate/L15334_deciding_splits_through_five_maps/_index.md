---
name: theory/models_computation/tao_power_rate/L15334_deciding_splits_through_five_maps
desc: |
  A list of at most five affine maps admits a decision
  procedure for every proposed split. At every finite list
  size a short continuation test certifies positive limiting
  mass in the law of partitions, with exponential decay of
  survival when the limiting mass vanishes.
tags: []
sources: []
id: L15334
statement: |
  Use T(x)=(3^e x+e)/2 on the 2-adic integers with e=x mod 2.
  Let G consist of u->3^a u+b with a in Z and b in Z[1/3].
  In a finite list of distinct maps in G, fix a partition of the
  labels into two nonempty parts. On a prefix u=r+2^t v the
  remaining maps are v->T^t(alpha_i(r))+3^(a_i+J_i)v with J_i
  the number of odd departures before t. The split is attainable
  if at some finite prefix, possibly empty, the equality classes
  of these maps are exactly its two parts. A crossing is equality
  of remaining maps from different parts.
  (a) For each s>=2 there is a computable N(s) such that for
  every list of size 2 through s a split is attainable iff some
  finite prefix admits no crossing on any continuation of length
  at most N(s), including length zero.
  (b) For lists of size 2 through 5 there is an algorithm deciding
  attainability of any given split, equivalently positivity of
  its fair weight in L14563, and returning a realizing prefix
  in the affirmative case.
  (c) For the same N(s) and any list of at most s maps in G,
  let Q be a partition into j>=3 nonempty blocks, and let a
  crossing mean a merger across blocks. On fair bits write
  pi_n for the partition by equality of remaining maps at
  date n, and D_n for no crossing by n. Put p=j(j-1)/2.
  The quantities n^(p/2) Pr(pi_n=Q) and n^(p/2) Pr(D_n)
  have a common finite limit C(Q), equal to c_j Lambda(Q)
  of L14676 for nonnegative exponents and integer intercepts.
  C(Q)>0 iff some prefix admits no crossing on any continuation
  of length at most N(s), including length zero. Equivalently,
  for each order of the blocks and integer d>=1 some prefix
  attains exactly Q in that count order with consecutive gaps
  at least d. If C(Q)=0, from every uncrossed prefix the
  chance of avoiding a crossing for n further bits is at most
  (1-2^(-N(s)))^floor(n/N(s)).
  On lists of at most five maps an algorithm decides whether
  C(Q)>0 and returns a passing prefix on a positive answer.
  (d) On every finite subset S of G give each partition Q into
  j>=2 blocks mass M_S(Q), its L14563 weight if j=2 and C(Q)
  otherwise. For each j these are exactly the masses of the
  specified j-block restrictions of a unique right-invariant
  sigma-finite measure on j-block partitions of G. Positivity
  passes to every restriction and coarsening with at least
  two blocks. For the set of inputs with no crossing ever,
  positive mass gives Hausdorff dimension one even if eventual
  equality to Q is required. Zero mass gives dimension at most
  log_2(2^N-1)/N<1 for N=N(s), s>=|S|.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L14181, L14552, L14563, L14676]
created: 2026-12-26T06:14:10Z
updated: 2026-12-27T03:30:54Z
---

# theory/models_computation/tao_power_rate/L15334_deciding_splits_through_five_maps

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15334_deciding_splits_through_five_maps/_proof|_proof]]: Search normalized states and discard certain obstructions. For
termination, a long branch of a failed split would have only
three pairs left to monitor. A finite calculation and a parity
argument exclude such a branch.

[[theory/models_computation/tao_power_rate/L15334_deciding_splits_through_five_maps/evidence/_index|evidence/]]: Build the projection tables for three monitored pairs using
integer arithmetic. Check 38 pairs of specified parameters,
203 candidates for the third, and all surviving matchings.
For partitions also treat a triangle and a separate pair.

[[theory/models_computation/tao_power_rate/L15334_deciding_splits_through_five_maps/five_partitions|five_partitions]]: Deciding the opening test for any partition of at most
five rows. For a triangle and a separate pair, a finite
calculation keeps the two actual choices on the triangle
and allows either matching with the pair.

[[theory/models_computation/tao_power_rate/L15334_deciding_splits_through_five_maps/forcing_horizon|forcing_horizon]]: For each arity an effective bound on the next possible mixed
merger at every uncrossed prefix of a failed split. The proof
uses finite parity words and permits arbitrary rational group
intercepts.

[[theory/models_computation/tao_power_rate/L15334_deciding_splits_through_five_maps/partition_measures|partition_measures]]: For each number of blocks the finite masses extend to one
measure on partitions of the affine group. Full Hausdorff
dimension of the uncrossed inputs detects positive mass.

[[theory/models_computation/tao_power_rate/L15334_deciding_splits_through_five_maps/partition_support|partition_support]]: A finite prefix certifies positive mass in the partition law
at any arity. In the zero case the probability of avoiding
a crossing decays exponentially. The scaled probability limit
extends to the affine group.

***

**Given two to five affine maps and a proposed split, one can
decide whether a finite string of low bits gives that split.**

## Statement

On $\mathbb Z_2$ use $T(x)=(3^e x+e)/2$ with $e=x\bmod2$.
Let $\alpha_i(u)=3^{a_i}u+b_i$ be distinct maps with
$a_i\in\mathbb Z$ and $b_i\in\mathbb Z[1/3]$. Give the rows
two colors, using both. A prefix $u=r+2^t v$, $0\le r<2^t$,
leaves the maps
$$
             v\longmapsto T^t(\alpha_i(r))+3^{a_i+J_i}v ,
$$
where $J_i$ counts odd departures of row $i$ before date $t$.
A crossing is equality of two such maps of different colors.
The split is attainable if at some $t\ge0$ the equality
classes are precisely the two colors.

* **(a)** For every integer $s\ge2$ there is a computable
  $N(s)$ valid for all lists of size two through $s$. A split
  is attainable if and only if there exists a finite prefix
  at which **no** continuation of length at most $N(s)$,
  including the empty one, gives a crossing.
* **(b)** For lists of size two through five an algorithm
  decides attainability of each prescribed split, equivalently
  whether its fair weight in L14563 is positive. A positive
  answer can include a realizing prefix.

* **(c)** For lists of at most $s$ maps, let $Q$ have $j\ge3$
  nonempty blocks and call any merger across blocks a crossing.
  On fair bits write $\pi_n$ for the partition at date $n$ and
  $D_n$ for the event of no crossing by that date. With
  $p=\binom j2$, both $n^{p/2}\Pr(\pi_n=Q)$ and
  $n^{p/2}\Pr(D_n)$ tend to the same finite $C(Q)$.
  For nonnegative exponents and integer intercepts this is
  $c_j\Lambda(Q)$ of L14676. It is positive exactly when a
  prefix passes the test in (a) with these blocks. Equivalently,
  for every order of the blocks and integer $d\ge1$, some prefix
  attains exactly $Q$ in that count order with consecutive gaps
  at least $d$. If $C(Q)=0$, the chance of surviving $n$ more
  bits from any uncrossed prefix is at most
  $(1-2^{-N(s)})^{\lfloor n/N(s)\rfloor}$. For lists of at
  most five maps one can decide whether $C(Q)>0$ and in the
  positive case obtain a prefix passing the test.

* **(d)** For a finite $S\subset G$ and a partition $Q$ of $S$
  into $j\ge2$ blocks put $M_S(Q)$ equal to the split weight of
  L14563 for $j=2$ and $C(Q)$ otherwise. For each $j$ there is
  a unique right-invariant sigma-finite measure on partitions
  of $G$ into $j$ nonempty blocks assigning this mass to each
  event specified by such a restriction. Use the sigma algebra
  generated by finite restrictions. Positive mass passes to any
  restriction followed by any coarsening with at least two blocks.
  In the $2$-adic metric the set of inputs with no crossing ever
  has Hausdorff dimension one for positive mass, even on requiring
  $\pi_n=Q$ eventually. At zero mass its dimension is at most
  $N^{-1}\log_2(2^N-1)<1$ for $N=N(s)$, $s\ge |S|$.

For two blocks,
[[theory/models_computation/tao_power_rate/L15796_hausdorff_measure_of_a_split/_index|L15796(a)]]
gives the full split weight as a Hausdorff measure, with
cost $2^{-n}\sqrt{n\ln\ln n}$ at binary depth $n$.

## What it says

For a failed split every uncrossed prefix has *some* crossing
continuation of bounded length. For a split through five rows, along a hypothetical infinite
branch without repetitions or smaller obstructions, eventually
at most three mixed pairs can have short merger times. The
same bit must work for all of them.

For example, put $H(x)=3x+2$ and take $x,z$ against
$H(x),H(z)$ where $z=27x+26+2^r$ and $r\ge2$. While
$z-27x-26$ is divisible by four, a common even step leaves
two pairs that force a crossing on the next bit. A common
odd step preserves the two $H$ relations and
multiplies the displacement $z-27x-26$ by $3/2$. Thus avoiding
a crossing indefinitely requires at least $r-1$ initial common
odd steps. For all sufficiently large $r$ this split is attainable
but no earlier prefix passes (a). With zero displacement every
step would have to be odd. The search detects this last case
directly.

## What it does not give

The bound in (a) gives no deadline for a crossing on a specified
input. It also gives no deadline for finding the prefix in (a).
The termination argument in (b) is for lists of at most five.
It gives no practical estimate for the running time and no
classification of all inputs that avoid a crossing forever.

With at least three blocks a partition can occur and still
have zero limiting mass. The three rows $x,3x+1,9x+4$ start
apart, but one pair merges on either first bit. Part (c) gives
a finite certificate of positivity. Deciding positivity at
arbitrary arity remains open.

## Comparison with other criteria

[[theory/models_computation/tao_power_rate/L14658_splits_cut_out_by_the_basin_of_zero/_index|L14658]]
gives a rational certificate of positive weight for a split
of any size.
[[theory/models_computation/tao_power_rate/L14659_two_triples_with_a_split_of_weight_zero/_index|L14659]]
gives two obstructed triples and a four-map obstruction from
opposed parities. The search here detects these patterns in
remaining maps, also tests two disjoint pairs, and terminates
on both answers even for two against three.
[[theory/models_computation/tao_power_rate/L15333_deciding_singleton_splits/_index|L15333]]
treats singleton splits at arbitrary list size by a separate
method.

## Standing

Proved at tier 0, author-recorded. The horizon and the
three-pair method come from working notes by Astra authors.
A second Astra reader in a separate context checked the
three-pair method using the same projection argument and
derived the parity test for two disjoint pairs with a fifth
row. The proof here derives the finite reduction, uses a
separate calculation on an enlarged set of triples, and
proves termination by excluding an infinite branch of distinct
normalized states. These readings share mathematical sources.
The further calculation for arbitrary partitions treats
the triangle as one state. No independent verification record
is filed.

**Dependency roles.** All four inputs are at tier 0.
[[theory/models_computation/tao_power_rate/L14563_a_measure_of_splits_on_the_affine_group/_index|L14563]]
identifies positive split weights with attainment in (b).
Its proof supplies the denominator estimate in (c), and its
measure supplies the two-block case in (d).
[[theory/models_computation/tao_power_rate/L14676_partition_law_of_a_finite_family_on_fair_digits/_index|L14676(b)]]
gives the probability limit for integer coefficients.
The uniform bound (3) in the proof of
[[theory/models_computation/tao_power_rate/L14552_synchronized_classes_in_growing_windows/_index|L14552]]
permits averaging over the time when the coefficients become
integral. The sufficient separation in the proof of
[[theory/models_computation/tao_power_rate/L14181_the_first_pair_to_coalesce/_index|L14181]]
and its survival law give strict positivity after a suitable
prefix. These uses concern fair bits only. The horizon and
the decision procedure follow directly from the branch formulas.

## How to verify

In the [horizon argument](forcing_horizon.md) check the joint
estimate at fixed counts and the simultaneous treatment of ties.
In the [decision proof](_proof.md) check the reduction to
integral relative intercepts, the projection onto two edges,
and the parity of the shared endpoint when a third edge meets
two disjoint pairs. Run the
[[theory/models_computation/tao_power_rate/L15334_deciding_splits_through_five_maps/evidence/_index|finite calculation]]
of the projection tables and the remaining triples.

In the [proof of the partition criterion](partition_support.md)
check the upper bounds on exponents and intercepts after changing
the fresh input to the site of least count, and the integrable
bound at the random prefix where all coefficients are integral.

For [partitions through five rows](five_partitions.md) check
the projection on a triangle and a separate pair. The argument
uses actual choices inside the triangle.

The [measure and dimension argument](partition_measures.md)
uses the sum over restrictions and independent finite groups of
balanced signs for each possible parity pattern.

## Roadmap

The decision through five maps is proved. With six rows three
short disjoint pairs can occupy all six vertices. The argument
using a shared endpoint for the third pair then needs a
replacement. Two components of three vertices each can also
require monitoring four edges at once.
