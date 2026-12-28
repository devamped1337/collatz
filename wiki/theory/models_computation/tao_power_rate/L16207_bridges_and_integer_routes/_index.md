---
name: theory/models_computation/tao_power_rate/L16207_bridges_and_integer_routes
desc: |
  Two residue histograms determine the least cost of matching
  expected stops and the number of exact gap assignments at
  fixed duration. Under a height and duration test, exact
  feasibility on the same labels gives a cycle cover.
tags: []
sources: []
id: L16207
statement: |
  Take N>0 labelled source tokens x mod m, m=3^(k-1), k>=1,
  and N unlabelled target units y mod 3^k. Use positive gaps g
  with 2^g y=3x+1 mod 3^k. On the circle of L=2m positions t
  representing 2^(-t), let e_t count (3x+1)/2 and d_t count y.
  Solve c_t=e_t+c_(t-1)-d_(t-1), sum c=S. Write lg=log2,
  h2 for binary entropy and A=sum c_t h2(d_t/c_t), empty terms
  zero. Expected stops d and expected duration S are feasible
  iff c>=d. The unique minimum of summed KL from 2^(-g) over
  individual gap laws is S-A bits, stopping each visit with
  probability d_t/c_t (one if empty). Excess cost equals summed
  KL to these laws. For free duration shift any difference
  solution by z>max(d-c) so product (1-d_t/(c_t+z))=2^(-L)
  and use the same stopping rule on shifted c.
  Exact assignments with total S exist iff c>=d is integral.
  Their number R=product binom(c_t,d_t)-product binom(c_t-1,d_t)
  has second product zero if any c_t=0. Then
  max(A/2,A-L lg(S+1))-lg(1+S/N)<=lg R<=A.
  For a true positive odd record A equals S times empirical
  parity entropy given output mod 3^k on all S shortcut outputs.
  It dominates N times empirical gap entropy given source mod m,
  decreases weakly with k and vanishes with lg R when 3^k
  exceeds every output. For the same list of N distinct positive
  odd labels at both ends, maximum B, 3^k>3B+1 and 2^S<2*3^N,
  exact feasibility is equivalent to a union of disjoint odd
  return cycles of total duration S. [map: shortcut T]
status: proved
tier: 0
depends_on: [L16206]
created: 2026-12-27T11:51:49Z
updated: 2026-12-27T11:55:10Z
---

# theory/models_computation/tao_power_rate/L16207_bridges_and_integer_routes

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16207_bridges_and_integer_routes/_proof|_proof]]: Determine optimal gap laws from the expected traffic on a circle.
Cancel closed slot cycles to count exact routes, then test when
the resulting permutation must satisfy the integer equations.

[[theory/models_computation/tao_power_rate/L16207_bridges_and_integer_routes/evidence/_index|evidence/]]: Enumerate labelled routes on small rings and check the finite
integer closure test, native traffic and altered records.

***

**A single table of visit counts gives both the best random
gap laws with specified expected counts and the number of
assignments with those counts exactly.**

## Statement

For the shortcut $T(x)=x/2$ on evens and $(3x+1)/2$ on odds,
an odd return satisfies $2^g y=3x+1$ with $g\ge1$.
Fix $k\ge1$, $m=3^{k-1}$, and $L=2m$. Retain $N>0$ source
tokens $x\bmod m$, individually labelled even at equal
residues, and a histogram of $N$ arrivals $y\bmod 3^k$.
Forget the pairing, durations, and time order. Equal arrival
residues carry no labels. A nonunit arrival is infeasible.

Position $t\bmod L$ represents $2^{-t}\bmod 3^k$. Write $e_t$
for the number of entries $(3x+1)/2$ and $d_t$ for the number
of arrivals there. A gap $g$ visits $g$ consecutive positions
starting at the entry, stopping at the last one. Each turn
counts afresh. Given total duration $S$, solve uniquely over
the reals for the traffic
$$
 c_t=e_t+c_{t-1}-d_{t-1},\qquad \sum_t c_t=S .
$$
Use $\lg=\log_2$, entropy $H$ in bits, binary entropy $h_2$,
and relative entropy $D(P\|Q)=\sum P\lg(P/Q)$. For $c\ge d$
put $A_k=\sum_t c_t h_2(d_t/c_t)$, omitting empty positions.

**Expected counts.** Choose a probability law $P_i$ on positive
gaps for each token. Expected stop counts $d$ and expected total
duration $S$ are feasible exactly when $c\ge d$. The unique
minimizing family $P_i^*$ for summed relative entropy from
$2^{-g}$ stops at each visit with probability $d_t/c_t$,
taken as one at empty positions. Its cost is $S-A_k$ bits.
For every feasible family the excess is
$$
 \sum_i D(P_i\|P_i^*)=A_k-\sum_i H(P_i).
$$
If duration is free, start with any solution of the traffic
differences and use the same rule on $c+z$ for the unique
minimizer. The constant shift solves
$$
 z>\max_t(d_t-c_t),\qquad
 \prod_t\left(1-\frac{d_t}{c_t+z}\right)=2^{-L}.
$$

**Exact counts.** A route assigns one positive gap to each
token to produce exactly $d$ with total $S$. Such routes exist
exactly when $c$ is integral and $c\ge d$. Then their number is
$$
 R_k=\prod_t\binom{c_t}{d_t}-\prod_t\binom{c_t-1}{d_t}.
$$
Take the second product as zero if any position is empty.
With the usual zero for an impossible choice,
$$
 \max\{A_k/2,A_k-L\lg(S+1)\}-\lg(1+S/N)
 \le\lg R_k\le A_k .
$$

**Actual records.** For $N$ consecutive positive odd returns
choose a uniform departure $x_i$ with gap $g_i$ by index.
Separately draw $Z$ uniformly by date from all $S$ shortcut
outputs, with $E=Z\bmod2$. Then
$$
 N H(g_i\mid x_i\bmod m)\le A_k=S H(E\mid Z\bmod 3^k).
$$
The fall $A_k-A_{k+1}$ is $S$ times the conditional mutual
information of $E$ with the next trit given $Z\bmod 3^k$.
Both $A_k$ and $\lg R_k$ vanish once $3^k$ exceeds every output.

**Cycle cover.** Use the same list of $N$ distinct positive
odd labels at both ends, with maximum $B$. If $3^k>3B+1$
and $2^S<2\cdot3^N$, exact feasibility is equivalent to the
list forming disjoint odd return cycles of total duration $S$.

## What it says

The [proof](_proof.md) calculates the entropy of stopping
decisions from the traffic. For the exact count it subtracts
closed circulations with no source. In the first seven gaps
from $27$ at $k=2$ there are ten routes. Restoring a particular
route costs $\lg 10$ bits relative to the uniform law on
those routes, and $A_k$ bits relative to the product of
the optimal gap laws at fixed mean.

## What it does not give

The erased data do not prescribe a chronological path or
a single primitive cycle. Rational laps with denominators
prime to three can pass congruence tests at every precision.
For a positive odd integer the least positive odd lift is
eventually constant. This fails for a nonintegral rational.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L15061_parity_counts_from_unordered_histograms/_index|L15061]]
recovers counts from translated binary supports. The question
here fixes both histograms and compares the optimum under
expectation constraints with a count under exact constraints.

## Standing

Proved, tier 0. The source is a working argument on gap laws
and integer routes. The card author derived the traffic shift,
relative entropy identity, circulation subtraction, and
cycle product test. A GPT-6.3 Astra reader independent of
the source and card writers examined the source argument,
taking finite examples as checks of the formulas.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L16206_contraction_for_random_gaps/_index|L16206]]
gives the phase indexing and geometric reference law.

## How to verify

Follow the stops on the circle, check how unrooted circuits
cancel, and compare the product of the lifted edge ratios
with two. From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16207_bridges_and_integer_routes/evidence/main.py
~~~

The [finite checks](evidence/_index.md) include direct route
enumeration, native records, altered maps, rational examples,
and small cycle cover tests.

## Roadmap

[[theory/models_computation/tao_power_rate/L16208_uncertainty_of_long_gap_records/_index|L16208]]
bounds the cost from below on long records with distinct
sources and distinct endpoints at specified precisions.
