---
name: theory/g0_cycles/L16089_pair_spread_of_integer_cycles
desc: |
  On a nontrivial positive integer cycle, every orbit of the
  square of the shortcut map has maximum greater than three
  times its minimum. A floor rule for the numbers of odd
  departures in successive pairs of steps is impossible.
tags: []
sources: []
id: L16089
statement: |
  Use T(2v)=v, T(2v+1)=3v+2 on positive integers. In any
  cycle of T other than {1,2}, take any orbit of T^2,
  write N for its least T^2 period and z_i for its sites
  in order. Put w_i=(z_i mod 2)+(T(z_i) mod 2),
  K=sum_(0<=i<N) w_i. For no choice of z_0 does
  sum_(0<=j<i) w_j=floor(iK/N) hold for every 0<=i<=N.
  Consequently max_i z_i>3 min_i z_i. This uses the finite
  bounds of L14485 and the height bounds of L14701(c) on
  their stated inputs. [map: shortcut T]
status: proved
tier: 0
depends_on: [L14485, L14701]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g0_cycles/L16089_pair_spread_of_integer_cycles

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L16089_pair_spread_of_integer_cycles/_proof|_proof]]: The ordered powers of three force the pair weights. Compare
sums at common returns to weight two. Exclude a persistent
tie by a recurrence on the ranks, then count binary
orientations by equal prefixes.

[[theory/g0_cycles/L16089_pair_spread_of_integer_cycles/evidence/_index|evidence/]]: Compute the return carries from actual shortcut steps.
Enumerate the possible signed jumps, compare rank itineraries,
and check the bounds in each period range.

***

**The maximum exceeds three times the minimum separately on
each orbit of $T^2$ within a nontrivial positive integer cycle.**

## Statement

Use $T(2v)=v$, $T(2v+1)=3v+2$ on positive integers. In a
cycle of $T$ other than $\{1,2\}$, take any orbit of $T^2$.
Let its distinct sites in order be $z_0,\ldots,z_{N-1}$,
with subscripts read modulo $N$. Count the odd departures
in the two steps from $z_i$ to $z_{i+1}$ by
$$
 w_i=(z_i\bmod2)+(T(z_i)\bmod2),\qquad K=\sum_{i=0}^{N-1}w_i .
$$

For no choice of $z_0$ does the floor rule
$$
 \sum_{j=0}^{i-1}w_j=\left\lfloor\frac{iK}{N}\right\rfloor
 \qquad(0\le i\le N)                                          \tag{1}
$$
hold. Consequently,
$$
 \max_i z_i>3\min_i z_i.                                     \tag{2}
$$
We use L14485 and L14701(c) at the scope given under Standing.

## What it says

For even shortcut period, (2) holds separately at the even
dates and at the odd dates, whatever the origin. For odd period
the $T^2$ orbit visits every site. The exclusion of (1) allows
either orientation at each pair with one odd departure. The
proof first shows that small spread forces (1) by ordering
all translates by powers of three.

The floor rule would give an interval of ranks on which
sums of two or four sites determine the multiset of summands.
Their two-step carries, recorded as binary choices, cannot
encode that many distinct sums under the height bounds.
For large periods the key to uniqueness is that a tie would
produce a short linear recurrence on a long interval of
integer values close to an exponential function.

## What it does not give

There is no bound here on the period. Neither a larger
spread on the two date classes nor a failure of the floor
rule rules out a cycle. The argument uses integrality of the
sites and does not exclude the same parity patterns on
rational cycles.

## What was on file and what is new

[[theory/g0_cycles/L15504_adaptive_slices_for_odd_spread/_index|L15504]]
bounds the ratio of largest to smallest **odd site** under
its prime estimate and finite exclusion. That selection uses
the parity of the value. Here the selection uses the parity
of the date, which can include both odd and even values on
each orbit. The rank argument uses the possible carries of
two shortcut steps. This comparison is with the stated
result and makes no claim of outside priority.

## Standing

Proved at tier 0. The floor rule, the comparison at common
returns, the recurrence argument, and the spread consequence
come from a working text. The GPT-6 card author read those
arguments and derived the [proof](_proof.md), including the
prefix counts for the finite range and a determinant proof of
the required bound for algebraic integers. No independent
verification record is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.**
[[theory/g0_cycles/unit_support/L14485_twenty_odd_primes/_index|L14485]]
gives descent below $2^{40}$ and the least shortcut period
bound $17\,087\,915$.
[[theory/g0_cycles/L14701_rational_cycles_of_either_sign/_index|L14701(c)]]
bounds the least site in terms of the odd count, with the two
quadratic ranges and a bound of exponent $31/6$ elsewhere.
We take both results as stated, including the finite
computations and the prime and continued fraction inputs
through L13505 and L14700. These inputs are not rederived here.

## How to verify

In the [proof](_proof.md) check the two possible lap lengths,
the return across the rank cut, and the sign of a nonzero
jump to a tie. In the recurrence argument check the passage
to an integral characteristic polynomial, the count of primes
preserving degree, and the length used by the averaging
polynomial. Run the [finite checks](evidence/_index.md) for the
carries, the return intervals, and the numerical bounds.

## Roadmap

The two assertions are complete. The argument needs a common
sequence of pair weights on short rank intervals. Bounded
discrepancy by itself does not supply the exact return
calculation used here.
