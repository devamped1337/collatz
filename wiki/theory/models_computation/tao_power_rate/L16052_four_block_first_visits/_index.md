---
name: theory/models_computation/tao_power_rate/L16052_four_block_first_visits
desc: |
  A four-block comparison in the inverse tree gives
  more than X/(2^2764000000 z) odd starts in (X/4,X)
  reaching z within both logarithmic deadlines once
  log_2(X/z) reaches 2776000000. This uses estimates
  from L13795 and imposes no residue test on starts.
tags: []
sources: []
id: L16052
statement: |
  Use the estimates in L13795 counting (2), (11), (12)
  and routing (1), (4), (7), (9), the coefficient bounds
  in routing Section 9 and the transition certificate (10),
  with the precision check in the proof. An ordinary step
  halves an even number and sends odd x to 3x+1. An odd
  return takes positive odd x to the odd part of 3x+1.
  Let z be a positive odd integer prime to three and X real
  with log_2(X/z)>=2776000000. More than X/(2^2764000000 z)
  positive odd integers x in (X/4,X) first reach z within
  ln(x/z)/ln(4/3) odd returns and 3 ln(x/z)/ln(4/3)
  ordinary steps on the same starts. At z=1 and X=N every
  positive integer N gives at least floor(N/2^2776000000)
  such starts. The lower natural density of the positive
  integers reaching one exceeds 2^(-2764000000).
  [map: odd Syracuse and ordinary Collatz]
status: proved
tier: 0
depends_on: [L13795]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16052_four_block_first_visits

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16052_four_block_first_visits/_proof|_proof]]: Project across four blocks while advancing one test.
Score the first four prefix masses together, route
to a selected residue, and count distinct starts by
adjustment of the last inverse gap.

[[theory/models_computation/tao_power_rate/L16052_four_block_first_visits/evidence/_index|evidence/]]: Recompute both routing passes in integer units, checking
clock and deficit bounds for every row. Certify rational
inequalities for the delay and the two time limits.

***

**For every positive integer $N$ at least
$\lfloor N/2^{2776000000}\rfloor$ odd starts in $(N/4,N)$
reach one by both time limits below.**

## Statement

An ordinary step halves an even number and sends an odd
number $x$ to $3x+1$. An odd return $S$ sends positive odd
$x$ to the odd part of $3x+1$. For a positive odd integer
$z$ prime to three and real $X$ with
$\log_2(X/z)\ge2776000000$, more than
$$
                       \frac{X}{2^{2764000000}z}
$$
odd positive integers $x\in(X/4,X)$ first reach $z$ within
$$
  \frac{\ln(x/z)}{\ln(4/3)}\ \text{odd returns and}\quad
  \frac{3\ln(x/z)}{\ln(4/3)}\ \text{ordinary steps}.
$$
The same starts meet both deadlines.

At $X=N$, $z=1$, the count is at least
$\lfloor N/2^{2776000000}\rfloor$ for every positive integer
$N$. The lower natural density of all positive integers
reaching one exceeds $2^{-2764000000}$. The argument uses
the intermediate estimates of L13795 specified below.

## What it says

The comparison of residue distributions looks four blocks
ahead. Each step imposes a test on only one more block.
The first four masses can all be scored at one precision,
and each later mass is controlled by an earlier comparison.
This permits a lower initial precision for the inverse path.

## What it does not give

The estimate allows arbitrary residues of the starts.
It gives no bound in a specified growing ternary class
and does not show that the basin of one has density one.

## Comparison

L13795 at unrestricted residues gives exponent $3750000000$
starting at $3750000000+2^{27}$ in $\log_2(X/z)$. Here both
numbers decrease, keeping its two deadlines. L14009 treats
other exponents for target one with additional assumptions
on the mass and timing, in a different interval.

## Standing

Author proof at tier 0. The GPT-6 card author read the working
argument, derived the delayed comparison, checked the
precision requirements in the inverse construction, and
recomputed the schedule and final count. No independent
verification record is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.** [[theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound/_index|L13795]]
is a tier 0 input. In its
[[theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound/counting|counting proof]],
(2) bounds the central mass, (11) compares precisions with
the total retained, and (12) supplies a starting class.
In its [[theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound/routing|routing proof]],
(1), (4), (7), (9), and the coefficient bounds of Section 9
give one block of growth, and (10) supplies probabilities
for a stopped path. Those estimates and their underlying
certificates are taken as inputs. The argument below checks
their use at the new precision. The count stated on L13795
alone would not suffice.

## How to verify

In the [proof](_proof.md), check the comparison before
discarding a suffix, the delay of four steps, the ranges
of the routing estimates, and the multiplicity after changing
one gap. Run the
[[theory/models_computation/tao_power_rate/L16052_four_block_first_visits/evidence/_index|integer schedule and rational comparisons]]
for the two passes and the numerical bounds.

## Roadmap

The unrestricted count holds with the stated inputs.
Extending it to prescribed classes would require controlling
the change in the starting residue under the final adjustment.
