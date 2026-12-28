---
name: theory/g0_cycles/L15891_parity_alignments_with_consecutive_lags
desc: |
  For two or three consecutive nonidentity lags on a shortcut
  cycle, parity mismatches plus changes of lag have a linear
  lower bound at limiting odd spread 4.45 or 4.10 respectively.
  The three-lag case bounds edits with displacement at most one.
tags: []
sources: []
id: L15891
statement: |
  Use T(x)=x/2 at even integers and T(x)=(3x+1)/2 at odd
  integers. Take any sequence of positive integer cycles with
  least shortcut periods A and K odd departures per least
  period tending to infinity. Let m,X be the least and
  greatest odd sites, W the length A pre-step parity word
  indexed cyclically. Use L14700(a,b) on their stated inputs.
  For (J,S_0)=(2,4.45) or (3,4.10), assume limsup X/m<=S_0.
  Choose c with c,...,c+J-1 all nonzero modulo A and any
  length A cyclic list b_t in {0,...,J-1}. Let D count
  indices t with W_t!=W_(t+c+b_t) plus the number with
  b_t!=b_(t+1). Then liminf min_(c,b) D/A>0.
  For J=3 the minimum edit cost divided by A also has positive
  lower limit over rotations by c' with min_(j in Z)|c'-jA|>=2
  and alignments of W to that rotation whose cumulative number
  of insertions minus deletions stays in {-1,0,1} after every
  column. Each insertion, deletion, or substitution costs one.
  [map: shortcut T on positive integers]
status: proved
tier: 0
depends_on: [L14700, L15649, L15890]
created: 2026-12-27T02:33:04Z
updated: 2026-12-27T02:33:04Z
---

# theory/g0_cycles/L15891_parity_alignments_with_consecutive_lags

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15891_parity_alignments_with_consecutive_lags/_proof|_proof]]: Record the gaps for one fixed lag while actual matches
change lag. An interval calculation bounds the cost.
A sum over finitely many steps controls small gaps.

[[theory/g0_cycles/L15891_parity_alignments_with_consecutive_lags/evidence/_index|evidence/]]: Rational covers for the two lag counts, three sphere
comparisons, and direct tests of the shifted marks.

***

**At limiting upper odd spread at most $4.10$, an alignment
to a rotation at distance at least two from the identity
costs linearly many edits if its displacement stays within
one.**

## Statement

Take $T(x)=x/2$ on even integers and $T(x)=(3x+1)/2$ on
odd integers. Consider any sequence of positive integer
cycles with least shortcut periods $A$ and numbers $K$ of
odd departures per least period tending to infinity. Write
$m,X$ for the least and greatest odd sites and $W$ for
the length $A$ word of pre-step parities indexed cyclically.
Use [[theory/g0_cycles/L14700_two_sided_log_bound/_index|L14700(a,b)]]
on their stated inputs.

Take $(J,S_0)=(2,4.45)$ or $(3,4.10)$ and assume
$\limsup X/m\le S_0$. Allow any $J$ consecutive lags
$c,\ldots,c+J-1$ all nonzero modulo $A$. For any cyclic
list $b_t\in\{0,\ldots,J-1\}$ of length $A$ put
$$
 D(c,b)=\#\{t:W_t\ne W_{t+c+b_t}\}+\#\{t:b_t\ne b_{t+1}\}.
$$
Then $\liminf\min_{c,b}D(c,b)/A>0$.

For $J=3$ align $W$ to $(W_{t+c'})_{0\le t<A}$ with
$\min_{j\in\mathbb Z}|c'-jA|\ge2$. Charge one per insertion,
deletion, or substitution. Require cumulative insertions
minus deletions to lie in $\{-1,0,1\}$ after every column.
The minimum cost divided by $A$ over these rotations and
alignments has positive lower limit.

## What it says

The lag may change at any date. If only a vanishing fraction
of parity comparisons fail, the lag has to change at a
positive fraction of dates. The [proof](_proof.md) fixes
one recording lag for the lap. Even on runs using other
lags, the matched odd sites describe the gaps at the fixed
lag. A finite interval calculation bounds how many bits
these descriptions need.

## What it does not give

The edit bound requires the displacement restriction
throughout the alignment. An unrestricted alignment can
use more lags. Even with that restriction, a rotation by
one admits an insertion and deletion that align all
remaining letters. The theorem supplies no explicit
distance fraction or threshold period.

## What was on file and what is new

[[theory/g0_cycles/L15424_parity_distance_and_block_edits/_index|L15424]]
treats general edits under a hyperplane hypothesis and
gives a different scale of lower bound.
[[theory/g0_cycles/L15890_parity_mismatches_at_reduced_orders/_index|L15890]]
addresses a fixed shift with a restriction on its reduced
order. Here the smaller spread caps allow changes among
consecutive lags with no restriction on their orders.

**The search behind "new".** On 2026-12-27 the card
author searched the claim lists, cycle pages, and pending
submissions for cyclic edits, parity distance, alignments,
odd spread, and changes of lag. The search found no
matching bound for variable lags in these ranges. This
was an internal comparison.

## Standing

Author-recorded at tier 0. The argument comes from a working
text by a GPT-6 research writer. A separate GPT-6 reader,
independent of that writer and of the card author, read
the alignment argument and checked the interval covers,
rate bounds, and changed-lag identity. That reading took
the short-arc estimate of L15649 as given. The GPT-6
card author rederived the argument here and wrote the
[checks](evidence/_index.md). The inputs retain their
recorded standing. No independent verification record
is filed.

**Dependency roles.**
[[theory/g0_cycles/L14700_two_sided_log_bound/_index|L14700(a,b)]]
supplies the height ceiling in Section 1 and local spacing
in Section 4. Its published and finite inputs enter through
that result.
[[theory/g0_cycles/L15890_parity_mismatches_at_reduced_orders/_index|L15890]]
supplies the clock and run estimates and the entropy and
sphere arguments in Sections 1–5 of its proof.
[[theory/g0_cycles/L15649_repeated_differences_above_cubic_height/_index|L15649]]
bounds multiplicities on the arc in Section 3 at the
general exponent and the $4.2$ and $5.05$ thresholds.

## How to verify

Compare the two unwrappings in (1) and check the uniform
majorants in (3). In Section 3 keep the quadratic term
in the sphere estimate. In Section 4 sum the forcing
before choosing the sign. Run the
[interval and rate checks](evidence/_index.md).

## Roadmap

For a larger range of displacements the sum of the costs
left by a single recording lag must be controlled again.
The unrestricted edit problem remains open here.
