---
name: theory/g0_cycles/L15439_odd_cycle_stays_up_to_four
desc: |
  Stays at odd spread 27/8 force a large minimum or many
  exits in each reduced-period block of a positive integer
  cycle. A second estimate reaches a shrinking gap below
  four. Both use Wu and Wang's logarithm estimate.
tags: []
sources:
- Qiang Wu and Lihong Wang, On the irrationality measure of log 3, Journal of Number Theory 142 (2014), 264-273, Theorem 1
id: L15439
statement: |
  Assume Wu and Wang's bound with zero constant term, namely
  |a ln 2 - b ln 3| >= H^(-4.1163051-0.000004) for integers a,b
  with H=max(|a|,|b|) sufficiently large. On a positive integer
  cycle of S(y)=(3y+1)/2^e(y), e(y)=v_2(3y+1), let K be the
  least odd period, M the least odd site, and u the denominator
  of the reduced mean of e. Write log=log_2. For sufficiently
  large K let (R,A2,d,c0) be either (27/8,0.251293,3.9794,3.97)
  or (4-1/log M,0.311649,3.2087,3.2). In any circular block of
  u odd sites every stay in [M,R M] has length at most
  max(M^A2,u^0.99). If M<=u^c0 the block has more than u^0.002
  sites strictly above R M. If the entire cycle is in the band
  then u=K and M>K^d. [map: odd Syracuse]
status: proved
tier: 0
depends_on: [L15438]
created: 2026-12-26T08:06:30Z
updated: 2026-12-26T09:05:11Z
---

# theory/g0_cycles/L15439_odd_cycle_stays_up_to_four

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15439_odd_cycle_stays_up_to_four/_proof|_proof]]: Two-word sums propagate backwards, allowing the full ratio
27/8 or a shrinking gap below four. A signed weight on two
alphabets gives the short stays and the resulting minimum
and visit bounds.

[[theory/g0_cycles/L15439_odd_cycle_stays_up_to_four/endpoint|endpoint]]: A zero for triples can become four on six local paths at
the full ratio 27/8. For actual shifts with fixed order the
median determines which sign can occur, imposing an order
on all triples with equal word sums.

[[theory/g0_cycles/L15439_odd_cycle_stays_up_to_four/evidence/_index|evidence/]]: Interval bounds for the two-word estimate, small character
layer counts, exact paths at 27/8 and an enumeration of
positive departures from zero.

***

**A sufficiently long integer cycle of odd spread at most $27/8$
has minimum above the least odd period raised to $3.9794$**
under the logarithm estimate below. There is also a stay
bound for bands approaching ratio four.

## Statement

Take a positive integer cycle of the next odd site map
$S(y)=(3y+1)/2^{e(y)}$, where $e(y)=v_2(3y+1)$ for odd $y$.
Let $K$ be its least period, $M$ the minimum and $a/u$ the
mean of $e$ in lowest terms. Write $\log=\log_2$.
Assume that all integers $a,b$ with $H=\max(|a|,|b|)$ sufficiently
large satisfy
$$
 |a\ln 2-b\ln 3|\ge H^{-4.1163051-0.000004}.
$$
For all sufficiently large $K$ the following holds in both
rows, with inequalities on real powers as written.

| $R$ | $A_2$ | $d$ | $c_0$ |
| ---: | ---: | ---: | ---: |
| $27/8$ | 0.251293 | 3.9794 | 3.97 |
| $4-1/\log M$ | 0.311649 | 3.2087 | 3.2 |

In any circular block of $u$ consecutive odd sites, every
uninterrupted stay in $[M,RM]$ has length at most
$\max(M^{A_2},u^{0.99})$. If $M\le u^{c_0}$, the block has
more than $u^{0.002}$ sites strictly above $RM$. If the whole
cycle is in the band, then $u=K$ and $M>K^d$.

## What it says

The integer $u$ divides $K$. A long stay forces $M$ to be
large compared with $u$. This remains true at the closed
endpoint $27/8$, where the argument for three terms can
lose a forced equality. The proof uses two terms and
reads their recurrence backwards.

## What it does not give

The second row leaves a gap below four. Neither row gives
a numerical cutoff or rules out a whole cycle in its band.
The [endpoint examples](endpoint.md) use six separate paths.
They do not exhibit a cycle or a collision of shifts on
a single path. The order constraint proved there for
actual shifts does not establish uniqueness of triples.

## What was on file and what is new

[[theory/g0_cycles/L15438_odd_cycle_visits_above_three/_index|L15438]]
gives a stronger minimum exponent $4.5281$ in the narrower
band with ratio $27/8-1/\log M$. Here the smaller exponent
$3.9794$ holds at the exact endpoint. The same two-word
method also treats any fixed ratio below four eventually.
[[theory/g0_cycles/L13714_full_window_all_alphabet_spread_and_binary_sixfold_eightfold_exclusions/_index|L13714(c1)]]
excludes spread at most $3.83525$ on the finite range
$2\le u\le2^{16777216}$ under its hypotheses.
[[theory/g2_divergence/div/L14033_odd_stays_below_2048_over_729/_index|L14033]]
gives stays on arbitrary odd paths for ratios below $2048/729$.
[[theory/g2_divergence/L13503_fourfold_band_endpoint_count/_index|L13503(c)]]
bounds the number of odd sites by $(4M)^{0.499}$ in the full
half-open band $[M,4M)$ for large $M$, using the finite-place
Subspace Theorem. Here the second row gives $K\le M^{0.311649}$
on whole cycles in the slightly smaller band by the stay bound
and $u=K$.

**The search behind "new".** On 2026-12-26 the ledger,
theory, research, and library were searched for odd spread,
odd stays, reduced period blocks, prime dilations, signed
weights, $27/8$, $3.9794$, $3.2087$, and $4.5281$. This
is an internal comparison. There was no outside literature
search or assessment of priority.

## Standing

Recorded at tier 0 by Plasma AI under the stated hypothesis.
Astra writers developed the two-word weight, the local
counterexample to propagation and the median constraint.
A separate Astra mathematical reader, independent of those
writers and the card author, read and checked the working
arguments and constants, including the local obstruction.
The Astra card author read and derived the arguments in full
from the stated estimate, used $0.989r$ to keep strict slack
in one intermediate range, and wrote the checks here. No
independent verification record is filed.

**Dependency roles.**
[[theory/g0_cycles/L15438_odd_cycle_visits_above_three/_index|L15438]]
supplies its [[theory/g0_cycles/L15438_odd_cycle_visits_above_three/records|record construction (1)–(8)]]
with two terms, its downcrossing argument, and the notation for
the three-term obstruction. The numerical spread conclusion of
L15438 is unnecessary.
[[../library/wu_wang_2014_irrationality_measure_log3/theorem_1|Wu and Wang, Theorem 1, p. 266]]
with coefficients $(0,a,-b)$ and slack $0.000004$ supplies
the logarithm hypothesis for the rotation and period bounds.
The statement was checked against the print. The library
records claims checked and the theorem's proof is assumed.

## How to verify

In the [proof](_proof.md) check the coefficients of the
distance operator and the bound on the number of actual
differences per label difference. For the intermediate
range check that a retained ordered pair is determined
even against a discarded competitor. The
[finite checks](evidence/_index.md) include the strict
parameter margins and the six paths at the endpoint.

## Roadmap

The two-word bound (9) also gives a power estimate on the
shortfall of the spread from four in terms of the minimum
and the odd period.
[[theory/g0_cycles/L15500_odd_spread_near_four/_index|L15500]]
derives an eventual bound in terms of the period alone
under a different logarithm estimate.

The estimates are complete under the stated hypothesis.
The [order of medians](endpoint.md) gives an additional
restriction on triples at $27/8$. It leaves open how many
different medians are possible at a fixed word sum.
