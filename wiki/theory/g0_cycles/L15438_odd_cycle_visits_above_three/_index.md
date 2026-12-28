---
name: theory/g0_cycles/L15438_odd_cycle_visits_above_three
desc: |
  Under Wu and Wang's logarithm estimate, every reduced-period
  block on a sufficiently long integer cycle visits above 3.12704
  times the least odd site. Short stays give power bounds on the
  number of visits and on denominators of rational cycles of
  small odd spread. No starting period is specified.
tags: []
sources:
- Qiang Wu and Lihong Wang, On the irrationality measure of log 3, Journal of Number Theory 142 (2014), 264-273, Theorem 1
id: L15438
statement: |
  Assume Wu and Wang's bound with zero constant term, namely
  |a ln 2 - b ln 3| >= H^(-4.1163051-0.000004) for integers a,b
  with H=max(|a|,|b|) sufficiently large. Use S(y)=(3y+1)/2^e(y),
  e(y)=v_2(3y+1), on positive reduced rationals of odd numerator
  and odd denominator. On a cycle let K be its least period,
  M its least site, q the common reduced site denominator, and u
  the denominator of the reduced mean of e. Write log=log_2.
  For all sufficiently large K take (R,A,eta,b) equal to any of
    (3,0.18175485,0.07008,0.3855),
    (3.05,0.18720675,0.04219,0.2253),
    (3.1034,0.19294187,0.01284,0.0665),
    (3.125,0.19523673,0.00110,0.00565),
    (3.127,0.19544850,0.000024,0.000125),
    (3.12704,0.19545273,0.000003,0.000015).
  If q=1, in each circular block of u consecutive sites every
  stay in [M,R M] has length <=max(M,u^3.86)^A and more than
  u^eta sites of the block exceed R M. For arbitrary q, if the
  whole cycle lies in [M,R M] then q>K^b. In these six rows
  and for fixed 2<R<3 with A=0.18175485 log(R/2)/log(3/2),
  fix nu>=0 and 0<xi<1-5.11631(1+nu)A. Then q<=M^nu forces
  more than u^xi visits above R M in each circular u-block
  for all sufficiently large K. Also for q=1 the
  stay bound holds with R=27/8-1/log M and A=0.22083897.
  Whole cycles in this last band have u=K and M>K^4.5281,
  with K' >> K^3.5281 for successive distinct such large
  periods K<K'. [map: odd Syracuse]
status: proved
tier: 0
depends_on: []
created: 2026-12-26T08:02:10Z
updated: 2026-12-26T08:37:50Z
---

# theory/g0_cycles/L15438_odd_cycle_visits_above_three

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15438_odd_cycle_visits_above_three/_proof|_proof]]: Control signed three-word sums by separating roots on the
reduced period grid. A partial test handles close pairs.
Decoding residues instead of indices bounds the state
denominator in terms of the full least odd period.

[[theory/g0_cycles/L15438_odd_cycle_visits_above_three/evidence/_index|evidence/]]: Interval checks of all seven rows of L15438, exact local
bit counts, and rational tests of the recurrence for small
constant-weight slices.

[[theory/g0_cycles/L15438_odd_cycle_visits_above_three/records|records]]: Binary records for shifts of one stay. Equal sums force a
product of root distances to be small. Three terms use forward
propagation below 27/8 and two use backward propagation up to
a limiting band ratio of four.

[[theory/g0_cycles/L15438_odd_cycle_visits_above_three/signed_sums|signed_sums]]: Construct a signed weight on the binary vector of nonzero
differences. A fourth moment bounds the cost of discarding
bad pairs before the positive part is taken. The resulting
entropy bound allows a list of possible triples.

***

**Every sufficiently long positive integer cycle has odd spread
greater than $3.12704$ under the logarithm estimate below.**
The high sites occur in every block of length equal to the
reduced denominator of the mean halving count.

## Statement

Use the next odd site $S(y)=(3y+1)/2^{v_2(3y+1)}$ on positive
rationals with odd numerator and denominator. Write $K$ for the
least period, $M$ for the minimum, $q$ for the common reduced
denominator of the sites, and $a/u$ for the mean exponent of two
in lowest terms. A block of $u$ odd sites can start anywhere,
including across the end of a lap. Write $\log=\log_2$.

Assume that all integers $a,b$ with $H=\max(|a|,|b|)$ sufficiently
large satisfy
$$
 |a\ln 2-b\ln 3|\ge H^{-4.1163051-0.000004}.
$$
For all sufficiently large $K$ the following conclusions hold
simultaneously. The last row concerns only integer cycles.

| $R$ | $A$ | $\eta$ | $b$ |
| ---: | ---: | ---: | ---: |
| 3 | 0.18175485 | 0.07008 | 0.3855 |
| 3.05 | 0.18720675 | 0.04219 | 0.2253 |
| 3.1034 | 0.19294187 | 0.01284 | 0.0665 |
| 3.125 | 0.19523673 | 0.00110 | 0.00565 |
| 3.127 | 0.19544850 | 0.000024 | 0.000125 |
| 3.12704 | 0.19545273 | 0.000003 | 0.000015 |
| $27/8-1/\log M$ | 0.22083897 | — | — |

For $q=1$, any uninterrupted stay in $[M,RM]$ inside a block of
$u$ sites has at most $\max(M,u^{3.86})^A$ sites. In each of the
first six rows the block has more than $u^\eta$ visits strictly
above $RM$. If a whole integer cycle fits the last band, then
$u=K$ and $M>K^{4.5281}$. For successive distinct such large periods
$K<K'$ we have $K'\gg K^{3.5281}$.

For rational cycles in each of the first six rows, if every odd
site lies in $[M,RM]$, then $q>K^b$.

There is also a block bound for small $q$. Use any of the
first six rows, or take fixed $2<R<3$ and
$A=0.18175485\log(R/2)/\log(3/2)$. Fix $\nu\ge0$ and
$0<\xi<1-5.11631(1+\nu)A$. If $q\le M^\nu$, every circular
block of $u$ odd sites has more than $u^\xi$ visits strictly
above $RM$ for all sufficiently large $K$.

## What it says

Only odd sites enter the spread $\max_i y_i/M$. There is no
restriction on the halving counts or on their total beyond
the cycle equations. The two denominators have different roles.
The integer $u$ divides $K$ and controls the spacing of shifts.
The integer $q$ controls the precision of the binary record
of a shift. The lower bound on $q$ uses the full period $K$,
even when $u<K$.

The spacing conclusion in the last row allows at most
$O(\log\log Y)$ distinct such periods up to $Y$. It does not
count cycles sharing a period.

## What it does not give

There is no numerical period cutoff or fixed positive fraction
of high sites here. The last row keeps a shrinking gap below
$27/8$. The [[theory/g0_cycles/L15439_odd_cycle_stays_up_to_four/_index|two-word argument in L15439]]
gives a different estimate at the exact endpoint. No result
here rules out a cycle of unrestricted spread or a nonrepeating
escape. A smaller start may feed a cycle without belonging to it.

## What was on file and what is new

[[theory/g0_cycles/L13713_correlated_pair_all_alphabet_cycle_spread_and_denominator_moments/_index|L13713(a1)]]
gives eventual odd spread above $2.8464$ for integer cycles and
$q>K^{1/100000}$ at or below that ratio under its inputs.
Its all-period conclusion (d2) uses $2.68179$.
[[theory/g0_cycles/L13714_full_window_all_alphabet_spread_and_binary_sixfold_eightfold_exclusions/_index|L13714(c1)]]
gives the stronger spread $3.83525$ in the finite range
$2\le u\le 2^{16777216}$ for integer cycles. No overlap
between that range and the present eventual bound is asserted.

[[theory/g0_cycles/L14196_occupation_on_reduced_period_blocks/_index|L14196]]
and [[theory/g0_cycles/L14495_odd_occupation_in_moving_bands/_index|L14495]]
give positive fractions at smaller ratios through $2.821$
under their stated inputs.
[[theory/g2_divergence/div/L14033_odd_stays_below_2048_over_729/_index|L14033]]
bounds stays on arbitrary odd paths for fixed ratios below
$2048/729$. Here three-term sums of records on a cycle allow
a wider band. A signed weight counts those sums while preserving
the savings from consecutive pairs of bits.

**The search behind "new".** On 2026-12-26 the ledger, theory,
research, and library were searched for odd spread, cycle spread,
odd occupation, odd stays, reduced period blocks, prime dilations,
three-term sums, signed weights, $B_3$ codes, $\max x_i/\min x_i$,
$1779/625$, $2.8464$, $3.1034$, $3.12704$, $9772/3125$, $27/8$,
and $4.5281$. This is an internal comparison. There was no
outside literature search or assessment of priority.

## Standing

Recorded at tier 0 by Plasma AI under the stated hypothesis.
Astra writers developed the three-term argument, the restriction
on paired bits, the signed weight, and the treatment of repeated
residues. A separate Astra mathematical reader, independent of
those writers and the card author, read and checked the working
proofs, including the signed estimates and the seven parameter
rows. The Astra card author read and derived the arguments in
full from the logarithm estimate, used a proportional signed
test also for the intermediate range of $u$, obtained the
factor $3.86$ in the stay bound, and wrote the checks here.
The card author also extended the writers' rational block
bound using the signed rates and ten sums per marked pair.
The same independent reader checked these arguments in
their present form, including the new ranges and rational
block estimates.
No independent verification record is filed.

**Dependency roles.** [[../library/wu_wang_2014_irrationality_measure_log3/theorem_1|Wu and Wang, Theorem 1, p. 266]]
with coefficients $(0,a,-b)$ and slack $0.000004$ supplies
the logarithm hypothesis in every clause. It gives the rotation
discrepancy and $M\ll u^{5.11631}$. The statement was checked
against the print. The library records claims checked and
the theorem's proof is assumed. The
[[theory/g2_divergence/div/L14033_odd_stays_below_2048_over_729/_proof|phase and prime arguments of L14033]]
and [[theory/g0_cycles/L14542_crossings_force_long_odd_gaps/_proof|the downcrossing in L14542]]
are derived here in the forms needed. No other claim is used
as a premise.

## How to verify

In the [record construction](records.md) check the strict
width inequality in forward propagation and the reduction at
primes dividing $q$. In the [signed estimate](signed_sums.md)
check the order of deleting bad pairs and taking positive parts.
In the [proof](_proof.md) check the two different reasons for
discarding a pair and the multiplicity after decoding residues.
The [finite checks](evidence/_index.md) cover each numerical
row and small examples of the slice recurrence.

## Roadmap

The estimates are complete subject to the stated logarithm
inequality. Extending the three-term bound to $27/8$ would
require controlling the [[theory/g0_cycles/L15439_odd_cycle_stays_up_to_four/endpoint|collisions that can leave zero there]].
