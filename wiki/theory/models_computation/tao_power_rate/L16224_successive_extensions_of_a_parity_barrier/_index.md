---
name: theory/models_computation/tao_power_rate/L16224_successive_extensions_of_a_parity_barrier
desc: |
  A fixed number of successive matches extends the lower
  bound for the stopping count to any coefficient below
  1.77251467... times the binary logarithm. The matching
  upper bound has a shorter range.
tags: []
sources:
  - "P. Corvaja and U. Zannier, On the length of the continued fraction for values of quotients of power sums (2005), p. 741, Subspace Theorem"
id: L16224
statement: |
  Assume the finite-place rational Subspace Theorem at infinity,
  2 and 3. Let T halve evens and take odd x to (3x+1)/2 on
  positive integers. Let J_i(x) count odd departures in i steps.
  For fixed 1/2 <= p <= log_3 2 put d=p(1-p)/(p^2+(1-p)^2).
  Take fixed c>=0 and 1<a<1/(1-d). Uniformly for integers
  x0>=1 and 0<=K<=cm, at least 2^(m-(1-H_2(p))am-o(m))
  indices 0<=u<2^m give J_i(x0+3^K u)>=p i through floor(a m).
  At p=log_3 2 such starts stay strictly above themselves
  at every positive time through that deadline. [map: shortcut T]
status: proved
tier: 0
depends_on:
- L14501
created: 2026-12-28T02:49:54Z
updated: 2026-12-28T02:49:54Z
---

# theory/models_computation/tao_power_rate/L16224_successive_extensions_of_a_parity_barrier

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16224_successive_extensions_of_a_parity_barrier/_proof|_proof]]: Match one section at a time, preserving an independent
pair of measures before imposing each congruence.

[[theory/models_computation/tao_power_rate/L16224_successive_extensions_of_a_parity_barrier/evidence/_index|evidence/]]: The threshold for successive additions, the entropy
factor, and a direct check of the staged congruences.

***

**Each new section of parities helps determine where
the next section can begin.** With a fixed number of
sections the admissible extra lengths form a geometric sum.

## Statement

Take the positive shortcut $T$ and count its odd departures
in $i$ steps by $J_i$. Let $H_2$ be binary entropy. Fix
$1/2\le p\le\lambda=\log_3 2$, $c\ge0$, and
$$
               d=\frac{p(1-p)}{p^2+(1-p)^2},\qquad
               1<a<1/(1-d).
$$
For $x=x_0+3^K u$ with integers $x_0\ge1$, $0\le K\le cm$,
write $B$ for the number of integers $0\le u<2^m$ with
$J_i(x)\ge p i$ throughout $1\le i\le\lfloor am\rfloor$.
On the finite-place rational Subspace Theorem at infinity,
two, and three,
$$
                  \log_2 B\ge m-(1-H_2(p))am-o(m)
$$
uniformly in $x_0,K$ as $m\to\infty$.

## Consequences

At $p=\lambda$ every such start has $T^ix>x$ throughout
those positive times. Here $1/(1-d)=1.77251467\ldots$.
In particular at $a=44/25$ the lower exponent exceeds
$0.91192$. The bound applies on every interval of consecutive
positive integers of length $2^m$.

## What it does not give

There is no endpoint assertion at $1/(1-d)$. The number
of sections is fixed before taking the large $m$ limit.
Above $142/95$ the upper estimate in
[[theory/models_computation/tao_power_rate/L14501_stopping_and_continuation_ranges/_index|L14501]]
need not match this lower estimate.

## What was on file and what is new

The proof of L14501 uses two matches and ends the common
range of the two bounds at $142/95$.
[[theory/models_computation/tao_power_rate/L14188_three_fifths_on_progressions/_index|L14188]]
uses seven stages at slope $3/5$ for a decreasing size
barrier. Here the geometric sum permits any fixed number
of stages and any fixed slope from $1/2$ through the critical
slope $\lambda$. We give the induction from L14501 so the
lower bound does not depend on the ternary norm estimate. The question of the longest
necessary wait in Muralidhara Subbarao's
[[../library/subbarao_2026_collatz_companion/proposition_2_1|Proposition 2.1]]
motivates the longer deadline. The application to corrected
logarithms is [[theory/g2_divergence/L16225_waiting_for_a_corrected_logarithm_to_decrease/_index|L16225]].

## Standing

Proved, tier 0, on the stated input. We use the separation,
group norm, and reverse estimates in the proof of L14501.
That proof specifies where the Subspace Theorem enters.
An independent mathematical reader (GPT-6) checked the
iteration, including the order of the tolerances and the
error from deleting large atoms.

## How to verify

Check the order of the tolerances, the cost of deleting
heavy atoms, and the restoration of the product after each
match. The [[theory/models_computation/tao_power_rate/L16224_successive_extensions_of_a_parity_barrier/evidence/_index|checks]]
cover the rate constants and the arithmetic of staged
addition.

## Roadmap

An upper bound of the same order would have to control
atypical counts within the blocks as well as their total.
