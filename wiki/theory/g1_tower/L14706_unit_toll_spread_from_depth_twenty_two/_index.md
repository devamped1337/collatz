---
name: theory/g1_tower/L14706_unit_toll_spread_from_depth_twenty_two
desc: |
  The spread bound of L14465 for unit toll cycles with exponent
  25/6 in place of 133/10. Its coefficient of log2 t is positive
  from depth 22, and the growth rates of the period and the
  spread rise by the factor 3.192.
tags: []
sources: []
id: L14706
statement: |
  Use the notation of L14465: integers d, h >= 1 and a positive
  integer cycle 2^K_i m_(i+1) = 3^d m_i + 1 with integer K_i >= h,
  least period t, M = min m_i, X = max m_i, R = X/M and
  D = d log2 3. Put
  J' = (D/log2(eD) - 31/6) log2 t - (25/6) log2 d - 54.
  Then log2 M < (25/6) log2 d + (31/6) log2 t - D + 53,
  log2 R > J', and for t > 1 also 2 log2 R > J' + D. The
  coefficient of log2 t in J' is positive for every d >= 22 and
  negative at d = 21. Uniformly in the cycle and floor as d grows,
  ln t >= (6/25) d ln 3 - O(ln d) and
  ln R >= (6/25) (ln 3)^2 d^2/ln(eD) - O(d).
  The proof uses L14465 and L13505 (b), and through L13505 the
  published results that it uses.
  [map: positive unit toll with multiplier 3^d]
status: proved
tier: 0
depends_on: [L13505, L14465]
created: 2026-12-24T10:50:53Z
updated: 2026-12-26T04:14:58Z
---

# theory/g1_tower/L14706_unit_toll_spread_from_depth_twenty_two

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L14706_unit_toll_spread_from_depth_twenty_two/_proof|_proof]]: Bound the positive sum of L14465 from below by L13505 (b) in
place of L328, then repeat the subtraction of L14465 and its
asymptotic argument with the exponent 25/6.

[[theory/g1_tower/L14706_unit_toll_spread_from_depth_twenty_two/evidence/_index|evidence/]]: Exact checks of the rational bounds for e and log2 3, the sign
of the period coefficient at depths 22 and 21, and the constants
54 and 3.192.

***

**From depth $22$ the lower bound on the spread $R$ of a unit
toll cycle with multiplier $3^d$ increases with its period.
Uniformly, $\ln R\ge (6/25)(\ln3)^2d^2/\ln(eD)-O(d)$.**

## Statement

Use the notation of
[[theory/g1_tower/L14465_period_and_spread_of_unit_toll_cycles/_index|L14465]]:
integers $d,h\ge1$ and a positive integer cycle
$$
 2^{K_i}m_{i+1}=3^dm_i+1,\qquad K_i\ge h,
$$
with least period $t$, $M=\min m_i$, $X=\max m_i$, $R=X/M$ and
$D=d\log_23$. Put
$$
 J'=\Bigl(\frac D{\log_2(eD)}-\frac{31}6\Bigr)\log_2t
 -\frac{25}6\log_2d-54 .
$$
Then
$$
 \log_2M<\tfrac{25}6\log_2d+\tfrac{31}6\log_2t-D+53,\qquad
 \log_2R>J',
$$
and for $t>1$ also $2\log_2R>J'+D$. The coefficient of $\log_2t$ in
$J'$ is positive for every $d\ge22$ and negative at $d=21$.
Uniformly in the cycle and the floor as $d$ grows,
$$
 \ln t\ge\tfrac6{25}d\ln3-O(\ln d),\qquad
 \ln R\ge\frac{6(\ln3)^2}{25}\,\frac{d^2}{\ln(eD)}-O(d).
$$
The proof uses L14465 and
[[theory/g0_cycles/L13505_cycle_spread_five_halves/_index|L13505]]
(b), and through L13505 the published results that it uses.

## What it says

L14465 bounds the least bank $M$ by the separation of $N=\sum K_i$
from $dt\log_23$, taken from L328 with exponent $133/10$. The toll
$+1$ makes $N\ln2-dt\ln3$ positive, so L13505 (b) applies as
stated and gives the exponent $25/6$. The period count of L14465
is unchanged. The coefficient of $\log_2t$ turns positive at
$d=22$ instead of $76$, and both growth rates gain the factor
$(133/10)/(25/6)=3.192$.

## What it does not give

These are necessary conditions; they allow growing periods and
spreads. The depth table of L14465 for bounded drop counts is not
redone here, and nothing is said for toll $-1$. The question of
L10771, existence at unbounded depth, is untouched.

## What was on file and what is new

[[theory/g1_tower/L14465_period_and_spread_of_unit_toll_cycles/_index|L14465]]
proves the same bounds with $\alpha=133/10$ and $C=360/\ln2$, a
positive coefficient from $d\ge76$, and growth rates with $1/\alpha$
in place of $6/25$. New here are the constants $25/6$ and $54$, the
depth $22$ and the factor $3.192$. The lemma
`lem_irrationality_log3_2` in
`paper/parts/p05_non_reaching_orbits/rising_blocks.tex` bounds the
same linear form with the smaller exponent $4.12$ but no explicit
constant; it is not used here, and it bears only on the growth
rates, not on the explicit bounds or the depth $22$.

**The search behind "new".** A search on 2026-12-24 with `git grep`
of the ledger, the theory and research pages, the library's cards
and the paper's parts for the spread of unit toll cycles, the depths
$22$ and $76$, the expression $3^dm_i+1$ and later uses of L14465
found L14465, L10767,
[[theory/g1_tower/pointwise_slack/L15005_unit_toll_cycles_against_slack_suppliers/_index|L15005]],
which concerns unit toll cycles with every $K_i$ large and bounds no
spread, and the research pages on the periodic construction, and no
form with exponent $25/6$. No search of the literature outside the
repository was made.

## Standing

Proved, tier 0. The result is author-recorded and no independent
verification record is filed. The substitution and the depth $22$
come from a working text by Claude Opus (versions 5.5 and 5.6). A
second reader, a separate fresh-context session of Claude Opus
(versions 5.5 and 5.6) charged to refute that text, found it to
hold. The card's author, a separate session of Claude Opus (versions
5.5 and 5.6) that took no part in the working text or its check,
derived the bounds and the asymptotics and checked the depths $22$
and $21$ in exact arithmetic. The parts of L14465 named below and
L13505 (b) are used as stated. Before the card was filed, a further
separate fresh-context session of Claude Opus (versions 5.5 and 5.6)
rederived each step of the proof and ran the evidence; that reading
is not a review under the verification rules and confers no tier.
Every reader is a language model in its own context and none is a
human reader; the author and the readers are one model family in
separate contexts.

**Dependency roles.** The tier 0
[[theory/g1_tower/L14465_period_and_spread_of_unit_toll_cycles/_index|L14465]]
supplies the period count $\log_2X>(D/\log_2(eD))\log_2t-D-1$, the
fixed cut for $t>1$, the bound $\sum_i1/m_i=O(1+\ln t)$ with constants
independent of $h$ and the cycle, and the identity
$N\ln2-dt\ln3=\sum_i\ln(1+1/(3^dm_i))$; none of these uses L328 or
L10772. The tier 0
[[theory/g0_cycles/L13505_cycle_spread_five_halves/_index|L13505]]
(b) gives the lower bound for that sum; it rests on the published
bounds on primes and Khinchin's Theorems 13 and 19.

## How to verify

In the [proof](_proof.md) check the subtraction that gives $J'$,
the monotonicity of $x/\log_2(ex)$, and the two power comparisons
at $d=22$ and $d=21$. Then run the
[[theory/g1_tower/L14706_unit_toll_spread_from_depth_twenty_two/evidence/_index|evidence program]].

## Roadmap

Redo the depth table of L14465 with these constants, together with
the constants of
[[theory/g1_tower/L14704_two_drop_cycles_from_depth_eighteen/_index|L14704]]
for the period bound.
