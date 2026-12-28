---
name: theory/models_computation/tao_power_rate/L16076_weak_min_plus_tuples
desc: |
  A weakly decreasing lexicographic tuple of bounded-below
  min-plus readouts equals its maximum off a thin regular
  set. Missing paths are allowed. Even without lower bounds
  a scalar cannot pay a fixed positive margin on one parity.
  Uses the paper's results on regular sets and normal digits.
tags: []
sources: []
id: L16076
statement: |
  Use T(2a)=a, T(2a+1)=3a+2 on U={n>=1:3 does not divide n},
  or S(n)=oddpart(3n+1) on its odd subset O. Call the pair
  (D,G)=(U,T) or (O,S). Take finite automata reading canonical
  numerals in one common integer base b>=2, either direction,
  one digit per edge, with real initial, edge, and final
  weights and missing paths allowed. A readout is the minimum
  total accepting weight, required finite on D. Assume the
  paper's factors and aligned blocks, finite block agreement,
  first visits, digits in a progression, and minimum cost per
  digit results stated in the proof. If a nonempty finite
  tuple F of readouts, each bounded below on D, satisfies
  F(Gn)<=F(n) lexicographically for all n>1 in D, then it
  attains a lexicographic maximum on D. The set B where F
  differs from it is base-b regular, closed under G off 1,
  and has count O(X^(1-delta)) through X for some delta>0.
  A scalar has finite range. For T, assuming L14155, infinite B
  requires b a power of two and has count c(ln X)^d plus
  O((1+ln X)^(d-1)) with c>0 and integer d>=1. Strict drop
  on all odd departures, or for T on all even departures,
  is impossible. In particular there is no instance of
  L7712 or L7723 giving their required natural tuple.
  Without a lower bound a weakly decreasing scalar cannot
  drop by a fixed positive amount on all such odd departures
  or for T on all such even ones. [map: shortcut T and odd S]
status: proved
tier: 0
depends_on: [L7712, L7723, L14155]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16076_weak_min_plus_tuples

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16076_weak_min_plus_tuples/_proof|_proof]]: Construct expanding and contracting paths from every
nonthin regular set with both numerals normal. Apply
the least cost rate on successive sets of ties, then
compare the two length ratios for a signed scalar.

[[theory/models_computation/tao_power_rate/L16076_weak_min_plus_tuples/evidence/_index|evidence/]]: Replay both normal-digit path constructions on a
two-start block, check the prescribed digit periods,
and test a lexicographic tuple whose second coordinate
is unbounded on the exceptional set.

***

**A bounded-below min-plus tuple cannot decrease even
on every odd departure while staying weakly decreasing
on the other steps.**

## Statement

Let $U$ be the positive integers prime to three and $O$
their odd subset. Choose either
$$
 (D,G)=(U,T),\quad T(2a)=a,\quad T(2a+1)=3a+2,
 \qquad\text{or}\qquad
 (D,G)=(O,S),\quad S(n)=\operatorname{oddpart}(3n+1).
$$
Only departures at $n>1$ are tested. Fix one integer
base $b\ge2$. Read canonical numerals with no leading
zeros. Each readout uses a finite automaton in a fixed
direction of its choice, one digit per edge. It minimizes
the sum of real initial, edge, and final weights over
accepting paths. Transitions and initial or final choices
may be absent. Require a finite value at each $n\in D$.

Assume the five manuscript inputs in §1 of the
[proof](_proof.md). Let $F$ be a nonempty finite tuple
of readouts. Assume
$$
          F(Gn)\le_{\rm lex}F(n)\qquad(n\in D,\ n>1).
$$

1. If every coordinate is bounded below on $D$, there is
   an attained lexicographic maximum $M$. The exception
   set $B=\{n\in D:F(n)\ne M\}$ has a regular language
   of base-$b$ numerals, is closed under $G$ off one,
   and has count $O(X^{1-\delta})$ through $X$ for some
   $\delta>0$. A single coordinate taken as a weakly
   decreasing scalar has finite range.
2. For $G=T$, assume also L14155. In the infinite case
   $b$ is a power of two and $B$ has count
   $c(\ln X)^d+O((1+\ln X)^{d-1})$ with $c>0$ and
   integral $d\ge1$.
3. Under the lower bounds, strict decrease on every odd
   departure is impossible, as is strict decrease on
   every even departure for $T$. In particular the
   source and quotient conditions of L7712 and L7723
   cannot be met.
4. For a scalar, drop the lower bound. There is still no
   $\epsilon>0$ giving a decrease of at least $\epsilon$
   on every odd departure, or for $T$ on every even
   departure. For rational weights any strict decrease
   has a fixed positive lower bound, so strictness on
   either indicated class is impossible.

## What it says

A scalar with finite sublevel sets would be bounded
below and thus have finite range on an infinite set,
a contradiction. For the tuple, later coordinates may
vary where an earlier one falls below its maximum. The
proof restricts to successive regular sets of ties.

## What it does not give

The proof does not assume that comparison of two
readouts is a rational relation. It gives no bound
on a later coordinate away from earlier ties. It does
not exclude shrinking strict drops for a signed real
scalar without a lower bound, nor does it treat sums
that mix bases or arbitrary extra valuation terms.

## What was on file and what is new

L5342 excludes a proper weak scalar in binary. L7718
treats ternary tuples with extra terms under positivity
and boundary assumptions. Here all readouts share a
base, which may be arbitrary, and no product of digit
matrices has to be finite in all entries. The
[[research/models_computation/automatic_order_compatibility/joint_word_costs/sparse_construction|sparse construction with missing boundary paths]]
would still have to produce a strictly decreasing
natural tuple. The exception theorem excludes this
within its hypotheses.

**Search scope.** The comparison uses the ledger,
the min-plus and automatic relation cards, the sparse
construction, the manuscript on automatic relations,
and the library's digest of
[[../library/nashida_2026_arctic_interpretation_barriers/_index|Nashida's matrix and arctic interpretations]].
The latter concerns rule removal. No external priority
claim is made.

## Standing

Author-recorded, conditional on the specified inputs.
A working text on ranking functions supplied the
minimum-cost argument and the use of contracting pairs.
The card author (GPT-6) derived the tuple induction
and the signed obstruction, using a common construction
for both length ratios and both maps. The five
manuscript results are taken at their stated scope,
without a review of their proofs. No independent
verification record is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.** The manuscript results behind
[[theory/models_computation/L14155_exceptional_rows_of_a_transitive_rational_relation/_index|L14155]]
give access to every target, paths between normal
numerals, and the cost estimate. L14155 itself is used
only for the count in part 2.
[[theory/models_computation/L7712_minplus_source_quotient_certificate/_index|L7712]]
and [[theory/models_computation/L7723_missing_boundary_minplus_certificate/_index|L7723]]
specify the certificate hypotheses in part 3. Their
payment implication is checked directly in the proof.

## How to verify

Check the two prescribed binary strings in §2 of the
[proof](_proof.md), the restriction to the set of ties
in §4, and the sign of the rate for the two length
ratios. The
[[theory/models_computation/tao_power_rate/L16076_weak_min_plus_tuples/evidence/_index|finite checks]]
replay both paths and test the digit periods.

## Roadmap

The obstruction is conditional on the inputs above.
Changing the readout class or permitting decreases
only on selected returns requires a separate argument.
