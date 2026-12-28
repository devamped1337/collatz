---
name: theory/models_computation/tao_power_rate/L16030_effective_prefix_count
desc: |
  Count integer starts in a translated binary block whose odd
  counts stay above a line at every prefix. With explicit prime
  estimates the saving reaches 0.051728. A separate implication
  uses a radical bound and reaches 0.0579932.
tags: []
sources:
  - "S. Broadbent, H. Kadiri, A. Lumley, N. Ng, and K. Wilk, Sharper bounds for the Chebyshev function theta(x), Math. Comp. 90 (2021), arXiv:2002.11068v2, Corollary 2.1 and Theorem 1 with Table 14."
id: L16030
statement: |
  Let T halve even integers and send odd n to (3n+1)/2.
  Count starts in any interval of 2^h consecutive integers for
  which J_i, the number of odd departures before date i, satisfies
  (log_2 3) J_i >= (1-1/r)i at every i from 1 to floor(Lh).
  The count is at most 2^((1-g)h) for every integer h>=H under
  either of the following sets of hypotheses.
  (a) Assume the prime estimates of Broadbent, Kadiri, Lumley,
  Ng, and Wilk, Corollary 2.1 and Theorem 1 with Table 14 at
  log X_0=20. Take H=47000000000, L=45/37, and (r,g) equal to
  (1000,0.0512114), (2000,0.05146938), (4000,0.05159863),
  (10000,0.05167627), or (10^7,0.051728).
  (b) Fix real Y>=10^13. Assume that positive coprime integers
  a,b with c=a+b and ln c>=Y always have rad(abc)>c^(1-10^-6),
  where rad is the product of the distinct prime factors.
  Take H=3Y, L=3/2, and (r,g) equal to (158,0.05367126)
  or (10^7,0.0579932). [map: shortcut T on the integers]
status: proved
tier: 0
depends_on: [L13532]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16030_effective_prefix_count

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16030_effective_prefix_count/_proof|_proof]]: Choose the second length by a window test. Separate its
offsets by two Padé orders with common prime divisors, or
by a radical bound. The last piece occupies distinct bins.
Two energy bounds and an entropy estimate count each class.

[[theory/models_computation/tao_power_rate/L16030_effective_prefix_count/evidence/_index|evidence/]]: Exact rational cover for the two Padé orders, integer
computation of the energy polynomial, and seven entropy
certificates in ball arithmetic. Small polynomials test
the algebra separately.

***

**Two separated pieces of the parity word give an explicit saving
beyond the count from its first $h$ letters.**

## Statement

Use $T(2v)=v$ and $T(2v+1)=3v+2$ on the integers. Write
$\theta=\log_2 3$ and $J_i(n)$ for the number of odd $T^j n$ with
$0\le j<i$. For every integer $h\ge H$ and every interval $\mathcal I$
of $2^h$ consecutive integers,
$$
 \#\{n\in\mathcal I:\ \theta J_i(n)\ge(1-1/r)i
       \text{ for all }1\le i\le\lfloor Lh\rfloor\}
                  \le 2^{(1-g)h}.                                      \tag{1}
$$
Use a row of the table with the corresponding hypothesis.

| Part | $H$ | $L$ | $r$ | $g$ |
| --- | ---: | ---: | ---: | ---: |
| (a) | $47\cdot10^9$ | $45/37$ | $1000$ | $0.0512114$ |
| (a) | $47\cdot10^9$ | $45/37$ | $2000$ | $0.05146938$ |
| (a) | $47\cdot10^9$ | $45/37$ | $4000$ | $0.05159863$ |
| (a) | $47\cdot10^9$ | $45/37$ | $10000$ | $0.05167627$ |
| (a) | $47\cdot10^9$ | $45/37$ | $10^7$ | $0.051728$ |
| (b) | $3Y$ | $3/2$ | $158$ | $0.05367126$ |
| (b) | $3Y$ | $3/2$ | $10^7$ | $0.0579932$ |

**(a)** Assume the bounds of Broadbent, Kadiri, Lumley, Ng, and Wilk
on $\vartheta(x)=\sum_{p\le x,\ p\ {\rm prime}}\ln p$. For $x>e^{20}$
we use
$$
 (1-9.1639\cdot10^{-5})x\le\vartheta(x)
                     \le(1+1.93378\cdot10^{-8})x .
$$

**(b)** Instead fix a real $Y\ge10^{13}$ and assume that for all
coprime positive integers $a,b$ with $c=a+b$ and $\ln c\ge Y$,
$$
                 \operatorname{rad}(abc)>c^{1-10^{-6}}.              \tag{2}
$$
Here $\operatorname{rad}$ multiplies the distinct prime factors.
This is a hypothesis at one exponent with a supplied threshold.

## What it says

With binary entropy $H_2$, the constraint at $i=h$ alone gives the
saving $1-H_2((1-1/r)/\theta)$ by the binomial bound. Even its limit
as $r\to\infty$ is less than $0.050045$. The extra letters restrict
where the first $h$-letter word can lie in a longer binary period.
The proof uses a Padé estimate to choose a second piece after
fixing its length. Under (2) the piece can start at a prescribed cut.

## What it does not give

The proof requires the prefix inequalities. It does not give (1)
for a test only at the last date. No value of $Y$ is asserted.
The two hypotheses are separate. The prime estimates alone are
used for (a).

## What was on file and what is new

The ledger, proofs, research pages, and library cards were searched
for parity windows, tilted heads, effective deadlines, and the
exponents in (1). The comparison is internal.
[[theory/spine_potential/L13533_joint_projection_half_floor/_index|L13533]]
gives a general projection method with a Subspace Theorem input.
[[theory/g2_divergence/L13707_tilted_head_four_density_equivalence_and_elementary_power_law/_proof|L13707, Step 2 of the power law]]
uses Padé approximation for a piece of length $t$ in an estimate
on infinite paths. Here a length $u<t$ is chosen by testing windows,
and the last allowed cut moves to $h-u$. This keeps the terminal
odd count in the estimate and yields an explicit threshold for
translated intervals and finite tests.

## Standing

Proved at tier 0. The working text supplied the three pieces,
the two separation arguments, and numerical witnesses. A separate
GPT-6 reader examined the source independently of its writer and
the card author and suggested the prime constants used here.
The card author (GPT-6) derived the separation and count, reduced
the window cases to one set of inequalities per row, and checked
the certificates including the positive tilt $10^{-7}$. The
numerical refinements use input from that reader. This is an
author record. There is no independent verification record for
the resulting card.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
This focused reading confers no tier.

**Dependency roles.** [[theory/spine_potential/L13532_block_energy_half_floor/_index|L13532 (a)]]
bounds the energy of consecutive blocks for both parts, with
blocks of twelve and one letter. Its clause (b) is unused.
For the prime intervals in (a),
[[../library/broadbent_kadiri_lumley_ng_wilk_2021_explicit_bounds_theta/corollary_2_1|Corollary 2.1]]
bounds $\vartheta$ above at their lower ends and
[[../library/broadbent_kadiri_lumley_ng_wilk_2021_explicit_bounds_theta/theorem_1_table_14|Theorem 1 and Table 14]]
bound it below at their upper ends, at $\ln X_0=20$.
The library records both as claims checked on arXiv:2002.11068v2,
without verification of the proofs. Part (b) uses (2) as an
assumption only.

## How to verify

Read the [proof](_proof.md), checking the order of choice of length
and cut, the common prime intervals for both Padé orders, and
the two projections of the difference set. Replay the
[[theory/models_computation/tao_power_rate/L16030_effective_prefix_count/evidence/_index|cell cover and entropy certificates]].
Both modes check all rows.

## Roadmap

The two implications are proved. They supply the finite tests for
[[theory/models_computation/tao_power_rate/L16031_effective_deadline/_index|L16031's bounds for signed orbits]].
