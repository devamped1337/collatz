---
name: theory/models_computation/tao_power_rate/L15301_weighted_disagreement_upper_bound
desc: |
  Within any invariant set of positive odd starts omitting one,
  at most 40.82992% of the discounted weight lies on starts
  congruent to five modulo six whose left odd neighbor is
  outside the set. The bound holds at every odd return count.
tags: []
sources: []
id: L15301
statement: |
  For positive odd x put g(x)=v_2(3x+1), Sx=(3x+1)/2^g(x),
  H_n(x)=sum_(0<=i<n) g(S^i x), C_n(x)=2^H_n(x) S^n x / 3^n
  and w_n(x)=C_n(x)^(-8/7). Let F be a nonempty set of positive
  odds omitting 1 with x in F iff Sx in F. Put D_F={x in F:
  x=5 mod 6 and x-2 not in F} and Z_n(F)=sum_(x in F) w_n(x).
  For every integer n>=0, sum_(x in D_F) w_n(x) <=
  0.4082992 Z_n(F). The same inequality holds for the
  pointwise limit weights w_infinity(x)=lim_n w_n(x).
  [map: positive odd returns S]
status: proved
tier: 0
depends_on: [L15300]
created: 2026-12-25T05:54:34Z
updated: 2026-12-25T05:54:45Z
---

# theory/models_computation/tao_power_rate/L15301_weighted_disagreement_upper_bound

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15301_weighted_disagreement_upper_bound/_proof|_proof]]: Each first merger of a pair at equal counts removes a
disjoint set of starts from consideration. A nonnegative
potential on thirteen ternary digits bounds the weight
of the remaining starts.

[[theory/models_computation/tao_power_rate/L15301_weighted_disagreement_upper_bound/evidence/_index|evidence/]]: Generate a nonnegative potential and test its residual
on all 4,782,969 lifts. Recompute the merger classes by
following parities and the inverse sums by individual gaps.

***

**At every odd return count, the starts $6j+5$ in the set
whose neighbors $6j+3$ are outside it carry at most
40.82992% of its weight.**

## Statement

On positive odd integers use
$$
 g(x)=v_2(3x+1),\qquad Sx=(3x+1)/2^{g(x)},\qquad
 H_n(x)=\sum_{i=0}^{n-1}g(S^ix).
$$
Let $F$ be a nonempty set of positive odd integers omitting
one, with $x\in F$ if and only if $Sx\in F$. Write
$$
 D_F=\{x\in F:x\equiv5\pmod6,\ x-2\notin F\},
 \qquad C_n(x)=2^{H_n(x)}S^nx/3^n.
$$
For $w_n(x)=C_n(x)^{-8/7}$ and $Z_n(F)=\sum_{x\in F}w_n(x)$,
$$
             \sum_{x\in D_F}w_n(x)\le 0.4082992\,Z_n(F).
$$
This holds for every integer $n\ge0$ and also at $n=\infty$,
where each weight is its limit. A limiting share is defined
only if $Z_\infty(F)>0$.

## What it says

At date zero the weight is $x^{-8/7}$. When $F$ consists of
all odd starts missing one, $x-2$ reaches one for each
$x\in D_F$. For a smaller invariant union the other start
need only belong to a different component. Equal-count
mergers force both inputs to have the same membership.
Subtracting their contributions bounds the weight left
for disagreement.

## What it does not give

The bound is compatible with the lower share above $0.016$
at date zero in L15300. Its upper bound $0.043$ for the
signed difference of two residue masses allows cancellation
across different pairs. It does not bound the weight of
this one orientation of disagreement by $0.043$.

## Related bounds

[[theory/models_computation/tao_power_rate/L14311_permanent_failure_of_counted_coalescence/_index|L14311]]
studies permanent failure to meet at equal counts for
uniformly sampled starts, including a fixed shift of two.
Here the sampling weight is summable, and the comparison
is relative to the weight of the chosen invariant set.
An asymptotic count of large starts misses the contribution
from any fixed initial interval.

## Standing

Proved, tier 0. The [proof](_proof.md) derives the bound
from an integer inequality on all residues modulo $3^{14}$.
The calculation constructs the sum of two potentials from
the working notes and verifies it by a separate enumeration.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L15300_signed_odd_residue_weights/_index|L15300]]
supplies the descent check giving $\min F>10^6$. This
ensures that both reconstructed starts are positive. Its
signed weight bounds serve only for comparison.

## How to verify

Check the unique reconstruction of the start and the
direction of the weight inequality in Sections 1 and 2 of
the proof. Run the
[[theory/models_computation/tao_power_rate/L15301_weighted_disagreement_upper_bound/evidence/_index|full residue check]]
for Section 3. The calculation omits nonnegative parent
terms and rounds every retained contribution down.

## Roadmap

An upper share at most $0.016$ at date zero would contradict
L15300 for any nonempty $F$. The finite collection of mergers
used here leaves a larger upper bound.
