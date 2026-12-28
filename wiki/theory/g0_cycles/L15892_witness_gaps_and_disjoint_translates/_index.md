---
name: theory/g0_cycles/L15892_witness_gaps_and_disjoint_translates
desc: |
  On a short arc of a hypothetical positive cycle, many rank
  gaps witness a factor four between marks at a first failed
  equality. Each gap has a shape with many disjoint translates.
  The six rows through odd spread 4.264 assume height bounds
  and a uniform exponential sum estimate.
tags: []
sources: []
id: L15892
statement: |
  Take the odd return F(x)=(3x+1)/2^e(x), e(x)=v_2(3x+1),
  on positive odd integers. For a sequence of cycles of least
  period K tending to infinity write m,X for the least and
  greatest sites and A for the sum of e over a lap. Fix
  7/3<=beta<=3 and assume m=K^(beta+o(1)), limsup X/m<=S_0.
  Assume Bourgain's Theorem 4 (3.19) uniformly on smooth
  normalized real phases on [1/2,1] with common positive
  lower bounds on absolute derivatives of orders 2 through
  4 and common upper bounds at every fixed order after
  subtraction of constants. Order all lifts 2^l x of cycle
  sites for integral l as Y_j with Y_0=4m and mark H_j=2^l.
  Take any K^(1-o(1)) distinct integer ranks in an interval
  of length o(K). Count rectangles u<v<w<z there with
  Y_u+Y_z=Y_v+Y_w. At the first positive i where translating
  the ranks by -iA breaks equality, a witness is two
  positions on opposite sides with mark ratio four, in
  either order. Its gap is their positive rank difference.
  For each (S_0,q,g,a) below, eventually there are more
  than K^q rectangles and more than K^g distinct gaps each
  with one shape (offsets from the least rank) having more
  than K^a pairwise disjoint translates among the selected
  ranks witnessing that gap in the same positions with the
  same orientation, possibly at different first mismatches.
  Rows (4,1.5909,.29545,.2194), (4.20,1.4246,.2123,.0531),
  (4.22,1.4071,.2035,.0356), (4.24,1.3873,.1936,.0158),
  (4.26,1.3738,.1869,.0023), (4.264,1.3717,.1858,.0002).
  [map: odd Syracuse]
status: proved
tier: 0
depends_on: [L15564, L15883]
created: 2026-12-27T02:34:37Z
updated: 2026-12-27T02:34:37Z
---

# theory/g0_cycles/L15892_witness_gaps_and_disjoint_translates

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15892_witness_gaps_and_disjoint_translates/_proof|_proof]]: Code the preceding dates by pairs, singles, and triples.
Bound two moments of positive kernels on the three blocks.
Transfer the count of rectangles to disjoint translates
and to many different gaps at the first mismatch.

[[theory/g0_cycles/L15892_witness_gaps_and_disjoint_translates/evidence/_index|evidence/]]: Enumerate marks and triple differences, test the
scalar on alternating vectors, and certify the
kernel costs and gap and translate exponents.

***

**At limiting odd spread at most $4.264$, the stated
hypotheses force more than $K^{.1858}$ witness gaps.
For each, a shape has more than $K^{.0002}$ disjoint
translates with that witness.**

## Statement

Use $F(x)=(3x+1)/2^{e(x)}$ on positive odd integers,
$e(x)=v_2(3x+1)$. Consider cycles of least period
$K\to\infty$, minimum $m$, maximum $X$, and $A$ the sum
of $e$ over one lap. For fixed $7/3\le\beta\le3$ assume
$$
              m=K^{\beta+o(1)},\qquad \limsup X/m\le S_0 .
$$
Assume Bourgain's Theorem 4, (3.19), uniformly on smooth
normalized real phases on $[1/2,1]$ with common positive
lower bounds on the magnitudes of derivatives two through
four and common upper bounds at every fixed order after
subtracting constants.

Order all dyadic lifts $2^l x$ of odd sites $x$, $l$ integral,
as $Y_j$ with $Y_0=4m$. The mark of this lift is $H_j=2^l$.
Take any $K^{1-o(1)}$ different integer ranks in an interval
of length $o(K)$. A rectangle consists of four selected ranks
$$
              u<v<w<z,\qquad Y_u+Y_z=Y_v+Y_w .
$$
Its shape is $(0,v-u,w-u,z-u)$. Trace the ranks back
together by $-iA$ to the first positive $i$ at which the
equality fails. A witness edge joins positions on opposite
sides of the equation whose marks at this mismatch differ
by a factor four. Its orientation specifies which position
has the larger mark. Its gap is the positive rank difference.

For each row, eventually there are more than $K^q$ rectangles.
There are more than $K^g$ distinct gaps for which one shape
has more than $K^a$ pairwise disjoint translates among the
selected ranks, all with this witness gap in the same two
positions and the same orientation at their respective
first mismatches.

| $S_0$ | $q$ | $g$ | $a$ |
| ---: | ---: | ---: | ---: |
| 4 | 1.5909 | .29545 | .2194 |
| 4.20 | 1.4246 | .2123 | .0531 |
| 4.22 | 1.4071 | .2035 | .0356 |
| 4.24 | 1.3873 | .1936 | .0158 |
| 4.26 | 1.3738 | .1869 | .0023 |
| 4.264 | 1.3717 | .1858 | .0002 |

## What it says

The choice of the terminal ranks is arbitrary within
the size and span conditions. A count of all rectangles
forces many witness gaps even after removing shapes with
few translates. The argument allows either orientation
of the marks above spread four.

## What it does not give

The height ceiling is a hypothesis. The translates are
disjoint at the terminal date. Their mismatch dates and
their intervening histories can differ. The table supplies
necessary conditions on cycles in the stated ranges and
gives no exclusion of all such cycles.

## What was on file and what is new

L15528 bounds each signed difference separately. L15529
bounds minimum growth from below on its Subspace Theorem
input. L15532 proves convexity in a shrinking range above
four. L15564(c) finds a large family with one common
difference near four and counts separations by convexity
at spread at most four. Here the second moment of record
multiplicities and the total count of rectangles give
simultaneous lower bounds on gaps and translates even
at a fixed cap above four. L15668 is a fourth moment
on the exact exponential progression.

**The search behind "new".** On 2026-12-27 the comparison
covered the ledger, cycle theory and research, the frontiers,
the library index, and related claim drafts. The search
included first mismatch, disjoint translates, mark ratio,
and $4.264$. The higher height and parity shift arguments
use related records for a different conclusion. No external
literature priority search was made.

## Standing

Proved at tier 0 on the stated hypotheses. GPT-6 working
arguments supplied the sphere and triple estimates and
the two counts. A separate GPT-6 reader independent of the
writers and card author checked those arguments, including
the low exceptional interval and the doubled carry, before
transcription. The GPT-6 card author read the source
derivations used here, derived the clock partition, record
moments, and gap and translate comparisons, and checked the
parameters by rational bounds. No independent verification
record is filed.

**Dependency roles.** [[theory/g0_cycles/L15564_odd_spread_and_repeated_differences/_index|L15564]]
supplies the subset projections and their restriction
formulas in Sections 5–6 of its proof. Section 3 here
extends the binary calculation to the radii used in
the table. [[theory/g0_cycles/L15883_signed_targets_and_shapes_on_short_arcs/_index|L15883(b)]]
bounds the shapes with $\kappa=0$ and radius exponent
$57/35$. Only through this bound do we use
[[../library/bourgain_2017_decoupling_exponential_sums_riemann_zeta/theorem_4|Bourgain's Theorem 4]],
with the uniformity assumed above. The library checked
the statement. The dependence on the phase is unspecified
there. The shape estimate and the projection formulas
are taken as inputs.

## How to verify

Read the [proof](_proof.md), especially the raw carry
in Section 1, the simultaneous distance cutoffs, the
trace comparison in (10), and the full count in (11).
The [finite checks](evidence/_index.md) test the alphabets,
projection scalars, and cost inequalities.

## Roadmap

The counts leave open whether a cycle can realize the
required families of rectangles. No contradiction from
the multiplicities alone is proved.
