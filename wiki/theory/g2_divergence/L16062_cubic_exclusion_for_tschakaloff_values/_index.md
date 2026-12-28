---
name: theory/g2_divergence/L16062_cubic_exclusion_for_tschakaloff_values
desc: |
  At a real or finite place, a shifted determinant excludes
  algebraic degrees through three for a range of rational bases.
  This includes a family of expanding shortcut words.
  Transcendence remains open by this argument.
tags: []
sources: []
id: L16062
statement: |
  Take the ordinary absolute value or the p-adic one with |p|_p=1/p.
  Let q,z be nonzero rationals with Q=|q|_v>1. Put lambda=log_Q H(q),
  with H the larger absolute reduced numerator or denominator,
  T_q(z)=sum_(j>=0) z^j q^(-j(j+1)/2) in the chosen completion,
  C=1/54+sum_(j>=0)(3j+2)^(-2)/(6 sum_(j>=1)j^(-2)), and
  Lambda=(13/18)/(7/18-8/81-C). If T_q(z) is algebraic of degree
  d over Q, then d lambda>=Lambda>3. In particular for lambda=1
  it is transcendental or has degree at least four.
  On Z_2 take the shortcut x/2 at even x and (3x+c)/2 at odd x
  for any odd integer c. Take nonempty binary words U,V with
  distinct infinite repetitions and 3 max(1,o(U) log_2(3)/|U|)<Lambda,
  where o counts ones and |U| is the bit length. After any finite
  prefix take the parity blocks U^(a+kj) V for j>=0 and any fixed
  positive integers a,k. The unique start is transcendental or has
  degree at least four. This includes U=(110)^3 10, V=101.
  [map: shortcut with odd offset]
status: proved
tier: 0
depends_on: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g2_divergence/L16062_cubic_exclusion_for_tschakaloff_values

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L16062_cubic_exclusion_for_tschakaloff_values/_proof|_proof]]: Center a Hankel determinant at a negative index. Estimate its
first nonzero term at the chosen place and remove its forced
polynomial factors before taking a number field norm.

[[theory/g2_divergence/L16062_cubic_exclusion_for_tschakaloff_values/evidence/_index|evidence/]]: Test exact polynomial divisibility before specialization of
the base, signed tail expansions, the rational degree bounds,
and the parity example with offsets of either sign.

***

**A rational argument at every real integer base of magnitude
at least two gives a Tschakaloff value of degree at least four
or a transcendental value, provided the argument is nonzero.**

## Statement

Use the ordinary absolute value or the $p$-adic one normalized by
$|p|_p=1/p$. For nonzero rationals $q,z$ put $Q=|q|_v>1$ and
$\lambda=\log_Q H(q)$ with $H$ the larger absolute reduced
numerator or denominator. In the chosen completion put
$$
 T_q(z)=\sum_{j\ge0} z^j q^{-j(j+1)/2},\quad
 C=\frac1{54}+\frac{\sum_{j\ge0}(3j+2)^{-2}}{6\sum_{j\ge1}j^{-2}},
 \quad \Lambda=\frac{13/18}{7/18-8/81-C}.
$$
If $T_q(z)$ is algebraic of degree $d$ over $\mathbb Q$, then
$d\lambda\ge\Lambda>3$. In particular $\lambda=1$ rules out
degrees one through three. This includes the $p$-adic base $1/p$.

On $\mathbb Z_2$ use $x/2$ at even $x$ and $(3x+c)/2$ at odd
$x$ for any odd integer $c$. Take nonempty binary words $U,V$
with distinct infinite repetitions and
$$
 3\max\big(1,o(U)\log_2(3)/|U|\big)<\Lambda ,
$$
where $o$ counts ones and $|U|$ is the bit length.
After any finite prefix take the parity blocks $U^{a+kj}V$,
$j\ge0$, with fixed positive integers $a,k$. The unique start
is transcendental or has degree at least four.
This includes $U=(110)^3 10$, $V=101$.

## What it says

The word in the example has an expanding repeated block since
$3^7>2^{11}$. The estimate constrains the algebraic degree of its
parity start even with that expansion.

## What it does not give

There is no exclusion here of all algebraic degrees, and the
cubic conclusion does not apply to an all-ones repeated block.
At that block $\lambda=\log_2 3$.

## What was on file and what is new

The comparison covered the claim ledger for Tschakaloff bounds
and algebraic starts, and the library statement of
[[../library/rochev_2011_q_series_linear_independence/theorem_1_1|Rochev's Theorem 1.1]].
At $P(y)=y$, $m=s=1$ its threshold (1.13) is
$(7/6)/(11/24-C)<3$, using $\sum_{j\ge0}(3j+2)^{-2}
\le1/4+1/6$ by integration and $\sum_{j\ge1}j^{-2}>7/5$
by the first four terms.
[[theory/g2_divergence/L14482_polynomial_measure_for_tschakaloff_values/_index|L14482]]
gives a rational approximation bound at finite places with
a nonnegative shift.
[[theory/g2_divergence/L14515_multipoint_tschakaloff_bounds/_index|L14515]]
uses negative shifts with total multiplicity at least two.
Here the shift is $-n/3$ for a single value, and dominance
of one term gives nonvanishing even at the real place with
mixed signs.

## Standing

The statement and centered determinant argument come from a
project working text on algebraic degrees. The card author
(GPT-6) read it and derived the proof here, including the
real-place comparison, the cyclotomic order, and the word
criterion. This is an author record.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.** The proof derives the needed divisibility,
height estimates, and parity formula directly. The other results
are comparisons.

## How to verify

Read [the proof](_proof.md), checking the relative estimate for
changed indices, the separate costs of row and column patterns,
and which conjugate supplies the small factor in the norm.
[The finite checks](evidence/_index.md) test the polynomial
divisors, constants, and word expansion.

## Roadmap

The degree exclusion is closed. The gap to transcendence remains.
