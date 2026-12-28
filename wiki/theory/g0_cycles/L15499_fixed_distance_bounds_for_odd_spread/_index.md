---
name: theory/g0_cycles/L15499_fixed_distance_bounds_for_odd_spread
desc: |
  The largest odd site of a nontrivial positive integer cycle
  exceeds 3.139 times its least site. The exclusion extends
  to rational cycles of small reduced denominator. The proof
  uses fixed Hamming distances and two logarithmic integrals.
  Wider cycles remain possible.
tags: []
sources:
- "Pierre Dusart, Estimates of some functions over primes without R.H., arXiv:1002.0442 (2010), Proposition 5.1"
id: L15499
statement: |
  Use S(y)=(3y+1)/2^(v_2(3y+1)) on positive rationals with odd
  numerator and denominator, with v_2 the exponent of two.
  Let K>=2 be the least period of a cycle, M its minimum, X its
  maximum, and q the common reduced denominator. Suppose
  q<=K^(1/65536). Both rows use the finite exclusion L13714(c1).
  (A) With L14700(a) including its prime and continued fraction
  inputs, X>3.12725 M.
  (B) Assuming sum_{p prime <= y} ln p < 1.000081 y for every
  real y>0, X>3.139 M. In particular this holds for the odd
  sites of every nontrivial positive integer cycle of T(2z)=z,
  T(2z+1)=3z+2. Under the prime bound, for integers a,u with
  u>=2^(2^24), |a ln 2-u ln 3|>2^(-61) u^(-4.1268).
  [map: odd Syracuse]
status: proved
tier: 0
depends_on: [L13505, L13714, L14700, L15438, L15485]
created: 2026-12-26T08:59:01Z
updated: 2026-12-26T09:05:11Z
---

# theory/g0_cycles/L15499_fixed_distance_bounds_for_odd_spread

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15499_fixed_distance_bounds_for_odd_spread/_proof|_proof]]: The rank construction has room for more active positions
when one fixes the distances before estimating the code.
A sharper integral estimate reduces the number of positions
needed. Both ranges begin at the finite exclusion.

[[theory/g0_cycles/L15499_fixed_distance_bounds_for_odd_spread/code|code]]: Prune vertices with high weighted degree, fix the two
distances, and test compatibility on the signed supports.
The entropy estimate counts pairs sharing an endpoint
separately.

[[theory/g0_cycles/L15499_fixed_distance_bounds_for_odd_spread/evidence/_index|evidence/]]: Bound the logarithm, entropy, and rank constants in both
rows. Check minority decoding and count compatible signs
on small supports.

[[theory/g0_cycles/L15499_fixed_distance_bounds_for_odd_spread/height|height]]: Two signed integrals and a bound on prime powers give
an explicit exponent 4.1268 for large linear forms in
the logarithms of two and three.

***

**Every nontrivial positive integer cycle has odd spread
above $3.139$**, using the finite exclusion and prime
estimate specified below.

## Statement

On positive reduced rationals with odd numerator and
denominator use $S(y)=(3y+1)/2^{v_2(3y+1)}$, with $v_2$
the exponent of two. Let $K\ge2$ be the least period of
a cycle, $M$ its minimum, $X$ its maximum, and $q$ the
common reduced denominator. Denominators agree since they
can only decrease by divisibility.

Assume $q\le K^{1/65536}$. Use L13714(c1) in both rows.

* **A.** With the explicit logarithm bound L14700(a),
  $X>3.12725M$.
* **B.** With the prime estimate
  $\vartheta(y)<1.000081y$ for all $y>0$, where $\vartheta$
  sums the natural logs of the primes through $y$,
  $X>3.139M$.

In particular row B applies to the odd sites of every
positive integer cycle of $T(2z)=z$, $T(2z+1)=3z+2$ other
than $\{1,2\}$. The large-height input proved for B under
that prime estimate is
$$
 |a\ln2-u\ln3|>2^{-61}u^{-4.1268}\qquad
 (a,u\in\mathbb Z,\ u\ge2^{2^{24}}).
$$

## What it says

The period in the denominator condition is the full odd
period. Only the height estimate uses the denominator of
the reduced mean of the exponents. Under a small spread,
the cycle gives many words with distinct triple sums.
Fixing the number of single bits and marked pairs that
change between two words gives more control over their
differences than counting all words together.

## What it does not give

The argument leaves wider cycles, larger rational
denominators, and escape open. It does not bound the
number of visits above the threshold. The logarithm
estimate of B has a large lower cutoff.

## What was on file and what is new

[[theory/g0_cycles/L15485_all_period_odd_spread_above_three/_index|L15485]]
gives $3.11212$ for all periods with the same denominator
condition and the inputs of A. Here we test signs on the
supports of differences at fixed distances. Row B also
uses a sharper estimate of the integrals.
[[theory/g0_cycles/L15438_odd_cycle_visits_above_three/_index|L15438]]
gives many visits above $3.12704M$ for sufficiently long
integer cycles under Wu and Wang's logarithm estimate.
Neither row here uses that estimate.

**The search behind "new".** On 2026-12-26 the ledger,
theory, research, and library were searched for odd spread,
signed supports, fixed distances, $3.12725$, $3.13876$,
$3.139$, and the exponent $4.1268$. The comparison is
internal. No external priority search was made.

## Standing

Author-recorded, tier 0. Astra mathematical writers developed
the fixed-distance argument, the bounds at a common polynomial
index, and the height estimate in working texts. Separate
Astra readers checked the source arguments. A further
Astra reader, independent of the writers and the card author,
checked the cycle application with the full denominator
loss and supplied the smaller allowance in the kernel.
The Astra card author derived the two rows, the sharper
height estimate, and the numerical comparisons. The earlier
finite certificates and the published prime estimate are
taken at their stated standing. No independent verification
record is filed.

**Dependency roles.**

* [[theory/g0_cycles/L13714_full_window_all_alphabet_spread_and_binary_sixfold_eightfold_exclusions/_index|L13714(c1)]]
  supplies the finite exclusion through reduced denominator
  $2^{2^{24}}$ of the mean, for both rows.
* [[theory/g0_cycles/L15485_all_period_odd_spread_above_three/_index|L15485]]
  supplies the preliminary count and rank proof for both
  rows. The new phase conditions are checked here.
* [[theory/g0_cycles/L15438_odd_cycle_visits_above_three/_index|L15438]]
  supplies only the finite subset polynomial identities,
  independent of the logarithm estimate in its statement.
* [[theory/g0_cycles/L14700_two_sided_log_bound/_index|L14700(a)]]
  supplies the two-sided exponent $79/19$ in A, with
  its prime estimates, continued fraction inputs, and
  finite computations at their stated standing.
* [[theory/g0_cycles/L13505_cycle_spread_five_halves/_index|L13505]]
  supplies the integral denominators and the circle
  estimate in B.
  [[../library/dusart_2010_estimates_some_functions_over_primes_without_r_h/proposition_5_1|Dusart's Proposition 5.1]]
  implies the assumed prime estimate in B, applied to
  the prime powers through $h$ for $h\ge8\,000\,000$.
  The library records **claims checked**. The proof of
  that proposition has not been verified here.

## How to verify

In the [word estimate](code.md), check that pruning
precedes the choice of distances, that the adjacent
coefficients use the same index, and that the minority
probability is taken before revealing a word.
Check both integer cases in the [height estimate](height.md).
In the [cycle proof](_proof.md) distinguish the full and
reduced periods. The [finite checks](evidence/_index.md)
use both parameter rows.

## Roadmap

The estimates exclude a range of spreads for every period.
To extend the range by this method one needs a stronger
bound on triple sums or a shorter word determining the
terminal value.
