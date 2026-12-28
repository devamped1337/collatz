---
name: theory/models_computation/tao_power_rate/L15549_singleton_columns_of_affine_marks
desc: |
  In a dyadic interval the matrix of all ternary sections
  contains every singleton column and its complement through
  a small constant times the square root of the bit length.
  Its rank bounds the product of passes and storage for
  exact readers in bases two and three.
tags: []
sources: []
id: L15549
statement: |
  Use T(2x)=x, T(2x+1)=3x+2 on positive integers. Fix a
  Boolean f with f(Tx)=f(x) off a finite set and natural
  mean p in (0,1). There are constants c,c'>0 and a positive
  integer C such that for all sufficiently large real B and
  all integers 1<=k<=c sqrt B, with M=3^k, the matrix
  (f(Mn+t)) on rows 0<=t<M and integer columns
  2^B<=n<2^(B+1) has the following property. For each row s
  the unit vector e_s and its complement each occur on at
  least a fraction c' k 2^(-Ck)/sqrt B of columns. The rank is
  M over every field. The matrix (f(2^(6k)n+r)) on all
  0<=r<2^(6k) and the same columns has rank >=2M/3 over
  every field. Consequently d log_2 q >>_f sqrt N for
  deterministic exact q-state readers of f on all canonical
  N-digit inputs in base two or three, making d>=1 full
  passes in prescribed directions, for all sufficiently
  large N. Only the state is retained. Rules may depend on
  length, pass and position. Both conclusions apply to
  visiting 5 and, given a positive start missing 1, to
  membership in its fixed component under meeting at possibly
  different dates. [map: shortcut T]
status: proved
tier: 0
depends_on: [L14132, L14133, L14135, L14401]
created: 2026-12-26T11:50:07Z
updated: 2026-12-26T11:50:07Z
---

# theory/models_computation/tao_power_rate/L15549_singleton_columns_of_affine_marks

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15549_singleton_columns_of_affine_marks/_proof|_proof]]: Move one row onto a string of even steps. Reduce the other
rows to a short ordered list and subtract directed changes
along it. Inverse odd steps realize the unit rows on
binary inputs.

[[theory/models_computation/tao_power_rate/L15549_singleton_columns_of_affine_marks/evidence/_index|evidence/]]: Check signed lifts and the inverse suffix for every unit
row at small depths. Exhibit both singleton orientations
for the actual visit to five.

[[theory/models_computation/tao_power_rate/L15549_singleton_columns_of_affine_marks/pairs|pairs]]: Compare both directions of a change of mark on two affine
rows with survival on fair bits. A short initial exposure
allows even a small linear number of prescribed trits.

***

**Every row can be singled out on actual positive inputs, even
when the number of rows grows exponentially in the square root
of the bit length.**

## Statement

Take $T(2x)=x$, $T(2x+1)=3x+2$ on the positive integers. A
Boolean mark $f$ takes values in $\{0,1\}$ and satisfies
$f(Tx)=f(x)$ off a fixed finite set of defects. Assume its
natural mean $p$ lies in $(0,1)$ and put $V=p(1-p)$.

There are constants $c,c'>0$ and an integer $C\ge1$ such that
for every sufficiently large real $B$ and every integer
$1\le k\le c\sqrt B$ the following holds. Put $M=3^k$ and
use all integer columns $n\in[2^B,2^{B+1})$ in both matrices
$$
 A_{t,n}=f(Mn+t)\quad(0\le t<M),\qquad
 D_{r,n}=f(2^{6k}n+r)\quad(0\le r<2^{6k}).
$$
For every $s$, each of $e_s$ and $\mathbf 1-e_s$ occurs as a
column of $A$ on at least a fraction
$$
                     c' k\,2^{-Ck}/\sqrt B
$$
of the columns. Over every field,
$\operatorname{rank} A=M$ and $\operatorname{rank} D\ge2M/3$.

Consequently for base two or three, any deterministic reader
giving $f$ exactly on all canonical $N$-digit inputs satisfies
$$
                     d\log_2 q\gg_f\sqrt N
$$
for all sufficiently large $N$. Here $q$ is the number of
states and $d\ge1$ the number of complete passes. Each pass
has a prescribed direction. Only the state carries over
between digits and passes. The initial state, directions,
transition tables, and output from the final state can be
chosen separately at each length. Transitions can also depend
on pass and position. The same bound holds when the domain
includes all strings with leading zeros.

## What it says

One example is the indicator of ever visiting $5$, counting
time zero. Its only defect is $5$. By
[[theory/models_computation/tao_power_rate/L14132_predecessors_in_every_dyadic_interval/_index|L14132]]
the starts visiting $5$ and those visiting $32$ each have
positive natural density. These sets are disjoint since
neither target visits the other. They have a common future
at $8$, which alone would give no separation.

If some positive start misses $1$, fix any such start. Mark
membership in its component under meeting at possibly
different dates. This mark has no defects. Its component and
the component of $1$ are disjoint invariant sets, both of
positive natural density by
[[theory/models_computation/tao_power_rate/L14133_density_from_the_least_invariant_element/_index|L14133]].
This includes the least miss, whether eventually periodic
or escaping.

## What it does not give

The column frequencies may be small. Rank alone gives no
lower bound here at fixed mean error. No effective constant
$c$ or existence of a miss is asserted.

## What was on file and what is new

For a fixed list, the witness $-s/3^k$ in
[[theory/models_computation/tao_power_rate/L14658_splits_cut_out_by_the_basin_of_zero/_index|L14658]]
isolates $s$ under the zero-basin test. The other images are
nonzero integers and cannot reach zero. The depth estimates of
[[theory/models_computation/tao_power_rate/L15333_deciding_singleton_splits/_index|L15333]]
allow constants depending on the number of neighbors.
[[theory/models_computation/tao_power_rate/L14562_independence_of_affine_sections/_index|L14562]]
gives independence over real rational functions for a fixed
list, using the finite-place rational Subspace Theorem for
the mark conclusion. The
[[research/basin_section_rigidity/kernel_geometry|section comparison]]
explains the corresponding infinite kernels. Here a finite
interval already witnesses the full rank over every field,
with both orientations at every row of a growing list.

The inverse construction specializes
[[theory/models_computation/L14629_binary_automatic_invariants_are_constant/_index|L14629(a)]]
to uniform suffix length and keeps the paths above the defects.
The proof repeats this elementary step. The rectangle argument
also occurs in
[[theory/models_computation/tao_power_rate/L14510_predicting_marks_from_digits/_index|L14510]],
which treats fixed pass and state counts.

**The search behind "new".** On 2026-12-26 a search of
the ledger, theory, research, and library pages covered
singleton columns and splits, affine sections, binary kernels,
$3^k n+t$, rank over every field, digit readers, and states
and passes. The comparison concerns this corpus. No outside
literature search was made.

## Standing

Author-recorded at tier 0. An Astra writer gave the signed
prefix, the rank test, and an argument using a law for a growing
family. Two Astra readers independent of that writer and the
card author read the working text. They supplied a reduction
to directed pair probabilities and a way to handle the ends
of the interval. The card author derived the proof below,
including the uniform pair comparison and the restriction to
canonical strings. The cited claims and manuscript estimates
are inputs. Their proofs are not rederived here. No independent
verification record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14132_predecessors_in_every_dyadic_interval/_index|L14132]]
and
[[theory/models_computation/tao_power_rate/L14133_density_from_the_least_invariant_element/_index|L14133]]
give the two examples above.
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
controls short translations and survival from a scaled gap.
Only the fair-bit part of
[[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_index|L14401]]
is used for relative survival. These are tier 0 inputs. The
[[theory/models_computation/tao_power_rate/L15549_singleton_columns_of_affine_marks/pairs|pair calculation]]
specifies the manuscript estimates for the ternary digits
and the two marks. Section 2 of the proof uses
`short_intervals_family` in
`paper/parts/p02_two_starts/short_intervals.tex`
to bound the surviving list and its offsets. No arithmetic
hypothesis on permanent labels enters.

## How to verify

In the [[theory/models_computation/tao_power_rate/L15549_singleton_columns_of_affine_marks/_proof|proof]]
check the mass of a prescribed binary residue, the order of
choice of the two prefix lengths, and the sign of each
directed edge. In the pair calculation check that the errors
are charged only on surviving histories. The
[[theory/models_computation/tao_power_rate/L15549_singleton_columns_of_affine_marks/evidence/_index|finite checks]]
compare signed and positive lifts and recover the unit rows
by inverse blocks.

## Roadmap

The stated rank and exact pass bounds have no remaining step.
The [[theory/models_computation/tao_power_rate/L15550_reading_binary_marks_from_the_high_end/_index|high-first binary bound]]
and the [[theory/models_computation/tao_power_rate/L15551_the_cost_of_a_message_about_low_digits/_index|low-block prediction bound]]
give stronger storage requirements for a single pass.
