---
name: research/kills_and_linear_floor/controls_by_place
title: "Controls by place and the properties of positive integers"
desc: |
  The shortcut map removes one remaining factor 3 from a denominator
  at each odd step and preserves every factor at primes from 5 on.
  Allowing positive starts with denominators that are powers of 3 preserves the
  cycle and divergence questions. For every prime p from 5 on, no
  positive rational with reduced denominator p reaches 1. The tables
  compare controls for these questions and the linear floor.
tags: []
sources: []
created: 2026-12-24T07:10:07Z
updated: 2026-12-27T05:30:29Z
---

# Controls by place and the properties of positive integers

[[research/kills_and_linear_floor/_index|..]]

***

**This page compares controls for the open kills and the linear
floor by sign and by integrality at 2, at 3 and at larger primes.
It derives what the shortcut map does to a rational start at each
place. A proof that all positive integers reach 1 cannot transfer
unchanged to all negative integers or to the positive rationals of
any fixed reduced denominator prime to 6 and greater than 1.
The kills and the linear floor remain open.**

**Standing words.** *Cited* refers to a claim card, with its tier,
or a library card, with what that card says was read. *Reported*
refers to a statement on a research page at that page's standing.
*Derived here* marks arguments from the definitions. The author
tested the statements listed under "What was computed" in exact
arithmetic with programs that the repository does not hold.
*Proposed* marks a definition or question. *Data* marks a computation,
which proves nothing. One derivation by one reader is not a review.
No record is filed, and nothing here has a tier except the cards.

## The setting

`T(x) = x/2` for even x and `(3x + 1)/2` for odd x. R is the ring of the
rationals with odd denominator. Parity in R is that of the reduced
numerator, and T maps R to R. For a prime p, `v_p` is the p-adic
valuation, with `v_p(0) = +infinity`. The condition `v_p(x) < 0` says
that p divides the denominator of x in lowest terms, and x is **integral at p** when `v_p(x) >= 0`. A
**place** is a prime or the real place, where a number has a sign and a
size. For an integer `d >= 1` prime to 6 put

    Q_d = { a/d : a >= 1 an integer, gcd(a, d) = 1 },

the positive rationals whose denominator in lowest terms is d. So `Q_1`
is the set of the positive integers. For any signed odd integer c,
`T_c` on the integers sends even a to `a/2` and odd a to `(3a+c)/2`.
A word has 1 for an odd term and 0 for an even term, and for a word w of N letters
with K ones, `S(w)` and `D(w) = 2^N - 3^K` are as on
[[research/kills_and_linear_floor/common_wall|the page of the common wall, under "Words and starts"]].
`E_t(x)` is the number of even terms among the first t terms of x,
`c_0 = 1 - log_3 2 = 0.36907...`, and (LF_c) says that there is B
with `E_t(n) >= c t - B (1 + b(n))` for every positive integer n and
every t, where `b(n)` is the bit length, as on
[[theory/g2_divergence/L13553_linear_floor_above_critical_density/_index|the card of L13553 (tier 0)]].
The values on this page are x, and not the shifted `y = x + 1` of
[[research/kills_and_linear_floor/barriers|the page of barriers]].

**The targets.**
[[theory/spine_potential/L315_reaching_one_iff_kills/_index|L315 (tier 2) states that every positive orbit reaches 1 if and only if the three kills L526, L527 and L528 hold]].
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526 (open) says that 1 and 2 are the only positive periodic points]],
and
[[theory/spine_potential/L529_no_divergent_orbit/_index|L529 (open) says that no positive orbit tends to infinity]].
By Proposition 4 below, with `d = 1`, every positive integer reaches 1
if and only if L526 and L529 both hold. This page calls that the
**conjunction**.

## What the map does at each place

**Proposition 1 (derived here).** Let x be in R.

1. **At 2.** `T(x)` is in R. A rational with an even reduced
   denominator has no parity under this rule. The first
   N parities of x depend only on the class of x modulo `2^N R`, and
   each word of N letters is followed by exactly one class. Each class
   holds positive integers, negative integers, and members of `Q_d` for
   every `d >= 1` prime to 6.
2. **At 3.** If `v_3(x) >= 0` then `v_3(T(x)) >= 0`. If `v_3(x) = -k`
   with `k >= 1`, an even step leaves the valuation at `-k`. An odd
   step gives `v_3(T(x)) = 1 - k` when `k >= 2`, and
   `v_3(T(x)) >= 0` when `k = 1`.
3. **At a prime p from 5 on.** If `v_p(x) >= 0` then
   `v_p(T(x)) >= 0`. If `v_p(x) < 0` then `v_p(T(x)) = v_p(x)`.
4. **At the real place.** If `x > 0` then `T(x) > 0`. If x is an
   integer and `x <= -1`, then `T(x) <= -1`. A negative x that is not
   an integer may leave the negative numbers. For example, `T(-1/5) = 1/5` and
   `T(-1/3) = 0`. The map `x -> -x` carries T on R to the map with
   `3x - 1` in the place of `3x + 1`.

**Argument.** *Part 1.* If the denominator of x is odd, so are those of
`x/2` at an even numerator and of `(3x + 1)/2` at an odd one.
[[theory/g0_cycles/L118_joint_local_blindness/_index|Clause (A) of L118 (tier 0) has the bijection between the classes modulo `2^N` and the words of N letters for the integers]],
and
[[theory/wall/adelic/L219_halo_law/_index|L219 (tier 0) has it for the 2-adic integers, which contain R]].
A member `a/d` of `Q_d` lies in the class of r exactly when
`a = d r` modulo `2^N`. An integer a with that residue and with
`a = 1` modulo d exists, because `2^N` and d are coprime, and it can be
taken positive. *Parts 2 and 3.* The numbers 2 and 3 are units at every
prime from 5 on, and 2 is a unit at 3. So a halving changes no
valuation at an odd prime. At an odd step, `v_p(3x) = v_p(x)` for
`p >= 5` and `v_3(3x) = v_3(x) + 1`. When that valuation is negative it
is below `v_p(1) = 0`, so adding 1 does not change it, and when it is
at least 0 the sum has a valuation of at least 0. *Part 4.* Both
branches keep a positive number positive, and `3x + 1 <= -2` for an
integer `x <= -1`. And `-T(-x)` is `x/2` or `(3x - 1)/2`.

**Corollary 2 (derived here).** Let x be in R, with the denominator
`3^k d` in lowest terms, d prime to 6.

1. Every term of the orbit of x has the denominator `3^j d` for some
   `0 <= j <= k`. The number d never changes.
2. The exponent of 3 drops by exactly one at each odd step until it is
   0, and then it stays 0.
3. If `x > 0`, the orbit has infinitely many odd steps. So after
   exactly k odd steps it is in `Q_d`, and it stays in `Q_d`.

**Argument.** 1 and 2 restate parts 2 and 3 of Proposition 1. For 3, if
every step from the time t on were even, `T^t(x)/2^j` would be in R for
every j, so `T^t(x)` would be 0, and a positive orbit stays positive.

**What it says.**

- **The positive members of R that are integral at 3 are the disjoint
  union of the sets `Q_d`,** over the `d >= 1` prime to 6, and T maps
  each `Q_d` into itself. The positive integers are the part `d = 1`.
- **Nothing is lost by a denominator `3^k`.** A positive start in
  `Z[1/3]` enters the positive integers after as many odd steps as its
  denominator has factors 3. So each of L526, L529 and the conjunction
  holds on the positive members of `Z[1/3]` if and only if it holds on
  the positive integers. A periodic point has `k = 0`, and an orbit
  that tends to infinity keeps doing so after it enters the integers.
- **A denominator at a prime from 5 on is never repaired.** If an x in
  R reaches 1, then x is in `Z[1/3]`, whatever its sign. So the
  positive starts in R that reach 1 form a subset of the positive
  members of `Z[1/3]`, and the statement that every positive integer
  reaches 1 is the statement that the two sets are equal. A negative
  member of `Z[1/3]` can reach 1 as well, for example `-1/9`.

**On file.**
[[theory/g0_cycles/L2803_multiplier_power_returns/_index|L2803 (tier 0) has part 2 for the odd map on starts whose denominator is a power of 3. After h steps the start `(c x + (3^h - c) y)/3^h` is a positive odd integer, and its proof says that exactly one factor 3 leaves the denominator at each step]].
[[theory/models_computation/L9249_rational_companion_entrance/_index|L9249 (tier 0) enters the integers in the same way, after exactly D letters of two of its kinds, from a start with the denominator `3^D` in its own coordinates]].
[[theory/g1_tower/L3901_complete_bank_shadow_transport/_index|L3901 (tier 0) has the exact count for a start z of `Z[1/3]` of its own form. Under its hypotheses the reduced denominator of `T^h(z)` is `3^max(r + D - nu - q, 0)`, with q the number of odd terms among the first h]].
[[research/kills_and_linear_floor/common_wall|The page of the common wall has one orbit of this kind, `-4/9, -2/9, -1/9, 1/3, 1`, in its first mechanism]].
[[../library/lagarias_1990_rational_cycles/_index|The library has Lagarias's paper on rational cycles, whose introduction says that all the rationals of one cycle have the same denominator in lowest terms]].
The card records that its introduction was read as context. The end of
its Section 2 says that T does not change the denominator of any
rational with odd denominator. That sentence was read in the library's
transcription and was not checked against the print. It gives the
conclusion of Proposition 1(3) for denominators prime to 3. It fails
at 3, where `T(1/3) = 1`.
[[theory/models_computation/tao_power_rate/L15799_split_paths_from_integer_and_inverse_samples/_proof|The proof of L15799]] also uses the removal of one factor 3 per odd departure until integrality on ternary grids.
[[theory/models_computation/tao_power_rate/L15793_negative_gap_and_the_first_integer/_index|L15793]]
and [[theory/models_computation/tao_power_rate/L15794_joint_first_integers_on_ternary_grids/_index|L15794]]
study entry into the integers on those grids. The searches at the end
did not find the full law for arbitrary starts in R together with the
three consequences above.

**Another multiplier (derived here).** For an odd `q >= 3` and the map
with `q x + 1` in the place of `3x + 1`, the same argument gives a
drop of `min(j,v_p(q))` in each odd prime's denominator exponent j
at an odd step. Even steps preserve every such exponent.
With `5x + 1` a denominator `5^k` is removed and a
denominator 3 stays. So a change of the multiplier changes which places
are repaired and which are kept.
[[research/kills_and_linear_floor/common_wall|The page of the common wall says where else the multiplier enters, through `log_3 2 > 1/2`]].

## The denominator and the offset are one datum

**Proposition 3 (cited, with a line of argument).** For `d >= 1` prime
to 6, `a -> a/d` is a bijection from the positive integers prime to d
onto `Q_d`, and `T(a/d) = T_d(a)/d`. So T on `Q_d` is the map with
`3a + d` on the integers prime to d.

**Argument.** The parity of `a/d` is that of a. At an odd a,
`T(a/d) = (3a + d)/(2d)`, and `gcd((3a + d)/2, d) = gcd(3a, d) = 1`.
[[../library/lagarias_1990_rational_cycles/_index|Lagarias's paper has it in its Section 3]].
`T_k` maps the integers n with `gcd(n, k) = g` into themselves, and
acts on them as `T_(k/g)` on the integers prime to `k/g`, up to the
factor g. A cycle of `T_k` on the integers prime to k is a
**primitive** cycle. That passage was read in the library's
transcription for this page and was not checked against the print.

The table compares the rational and integer descriptions. Take
`a > 0` prime to d in the first two rows. For the three word rows
assume `K >= 1`, `D(w) > 0` and positive offsets e prime to 6.
A word describes a return after N steps, allowing repetitions.

| On R, for the map T | On the integers |
| --- | --- |
| a positive start with the denominator d in lowest terms | a positive start prime to d for the map with `3a + d` |
| a negative start `-a/d` | the start a for the map with `3a - d` |
| the periodic point `S(w)/D(w)` of a word w with `D(w) > 0` | a primitive cycle of `T_q` through `S(w)/g`, with `g = gcd(S(w), D(w))` and `q = D(w)/g` |
| the word w is the word of a cycle of integers | `q = 1`, that is, `D(w)` divides `S(w)` |
| the word w is the word of a cycle of integers of `T_e` | q divides e, that is, `D(w)` divides `e S(w)` |
| a start x in R and an odd integer c with `c x` integral | `c T(x) = T_c(c x)`, with the same parities at every step |

[[theory/g0_cycles/L6_cycle_algebra_package/_index|Parts (ii) to (iv) of L6 (tier 0) have the periodic point of a word, that its orbit follows the word, and the criterion for a cycle of integers, for both signs]].
[[theory/g0_cycles/L13572_cofactor_fence/_index|Clause (b) of L13572 (tier 0) uses the fifth row. A cycle of `T_e` on the integers prime to e gives a word w with `D(w)/e` dividing `S(w)`]].
[[theory/g0_cycles/L13715_pointwise_multicut_and_moving_modulus_cycle_denominator_floors/_index|L13715 (tier 0) defines the q of the third row as the reduced denominator of the periodic point of a word, and bounds it from below on families of words]].
[[theory/g0_cycles/L14542_crossings_force_long_odd_gaps/_index|L14542 (tier 0) has the same number, as d, for the positive rational cycle of a primitive word, and computes from it the denominators of the differences `x_(i+l) - 2^k x_i` between odd terms of the cycle]].
The fifth row follows from
[[theory/g0_cycles/L13572_cofactor_fence/_proof|L13572, Lemmas 1.1 to 1.3]].
The forced fixed point `e S(w)/D(w)` is an integer exactly when q
divides e. In that case it follows w under `T_e`. Thus `q(w)` is the
least positive offset giving an integer cycle with word w. The last
row includes the first with `c = d`.

## A cycle or a divergent orbit in every Q_d

**Proposition 4 (cited, with its argument).** For `d >= 1` prime to 6,
every orbit in `Q_d` is eventually periodic or tends to infinity.

**Argument.** The values lie in `(1/d) Z` and are positive. An orbit
that does not tend to infinity returns below some bound infinitely
often, so it takes one value twice, and from then on it is periodic.
[[../library/lagarias_1990_rational_cycles/_index|The card of Lagarias's paper records the statement from its page 37, for every trajectory on the rationals with odd denominator, as checked against the print]].

**Corollary 5 (derived here).** Let `d > 1` be prime to 6.

1. No orbit in `Q_d` reaches 1.
2. `Q_d` holds a periodic point or an orbit that tends to infinity,
   and every orbit in `Q_d` ends in one or is one.
3. So the conjunction, read on `Q_d`, is false. No point of `Q_d`
   equals 1 or 2.

**Argument.** T maps `Q_d` into itself, and Proposition 4 gives the
two possible behaviors.

**What it does not say.** The dichotomy does not say which behavior
occurs for every d. A periodic point in every `Q_d` would give a
positive primitive cycle for every allowed offset d. The Primitive
Cycles Existence Conjecture in Section 3.1 of Lagarias's paper allows
either sign. The paper calls it difficult. This passage was read in
the transcription only. No orbit of any `Q_d` is known to tend to
infinity.

**Lemma 6 (derived here).** For every prime `p >= 5` there is a
positive periodic point of T in R that is not integral at p. For every
finite set of primes from 5 on there is a positive periodic point of T
in R that is not an integer and is integral at every prime of the set.

**Argument.** *First part.* Take `K >= 1` and `N > K`, both multiples
of `p - 1`, with `2^N > 3^K`. Then p divides `D = 2^N - 3^K`. Let w be
`1^K 0^(N-K)` and let `w'` be w with its last 1 moved one place to the
right. Then `S(w') - S(w) = 2^(K-1)`, which p does not divide, so p
does not divide both `S(w)` and `S(w')`, and one of `S(w)/D`,
`S(w')/D` has p in its denominator. Both are positive periodic points,
by part (iii) of L6. *Second part.* Let m be the least common multiple
of the `p - 1` over the set, `K >= 1` a multiple of m, and N one more
than a multiple of m with `2^N > 2 * 3^K`. Then `D = 1` modulo each p
of the set, and
[[theory/g2_divergence/L13553_linear_floor_above_critical_density/_index|by clause (b) of L13553 (tier 0)]]
`x = (3^K - 2^K)/D` is a positive periodic point. It lies strictly
between 0 and 1.
[[research/g2_divergence/growth_ceiling_l984/rational_twins_and_controls|The page of rational controls reports the choice of K and N, under "Cycles with one run"]].

**Data on cycles of small offsets, recomputed for this page.** For
each d below, every positive start below 20000 prime to d was followed
under `T_d` until it repeated. Every one entered a cycle. A cycle is
given by its least member, its period and its number of odd terms.

| d | cycles found | least share of even terms |
| ---: | --- | --- |
| 5 | 1 (3, 1), 19 (5, 3), 23 (5, 3), 187 (27, 17), 347 (27, 17) | `10/27` |
| 7 | 5 (4, 2) | `1/2` |
| 11 | 1 (6, 2), 13 (14, 8) | `3/7` |
| 13 | 1 (4, 1), 131 (24, 15), and seven of period 8 with 5 odd terms, through 211, 227, 251, 259, 283, 287, 319 | `3/8` |
| 17 | 1 (7, 2), 23 (31, 18) | `13/31` |
| 19 | 5 (11, 5) | `6/11` |
| 23 | 5 (5, 2), 7 (5, 2), 41 (43, 26) | `17/43` |
| 25 | 7 (16, 8), 17 (8, 4) | `1/2` |
| 29 | 1 (5, 1), 11 (17, 9), 3811 (65, 41), 7055 (65, 41) | `24/65` |
| 31 | 13 (23, 12) | `11/23` |
| 35 | 13 (8, 4), 17 (8, 4) | `1/2` |

The search does not show that a list is complete. So on these eleven
sets the kill L526 itself is false, and on no set tested was an orbit
seen to grow without bound.

## What a proof must use

[[research/g2_divergence/growth_ceiling_l984/rational_twins_and_controls|The page of rational controls says what a control is]].
If every property that an argument uses also holds for an object on
which its conclusion is false, the argument proves something false.
The table gives, for each target, the control at each place. A cell
says what the control is, and "none known" says that no object on file
has the properties named.

| Target | Without the sign | Without integrality at one prime p from 5 on | With integrality at a finite set of primes only |
| --- | --- | --- | --- |
| the conjunction | false on the negative integers | false on `Q_p`, by Corollary 5 | false on `Q_d` for any `d > 1` prime to 6 and to the set |
| L526 alone | false on the negative integers by three known cycles | false on `Q_p` for `5 <= p <= 31` by the table above. For general p, Lemma 6 allows other primes in the denominator | false by Lemma 6, second part |
| L529 alone | none known | none known | none known |
| (LF_c) for `c > 0` | false at `-1` and at `-2`, which reaches it in one step | false on positive starts in `Z[1/p]` measured by real size (reported) | false for `c > c_0`, measured by height (L13553 (b), and the reported remark on its denominators) |

**Proposition 7 (derived here, with the fourth table row cited and reported).**

1. **The sign.** The negative integers are integral at every prime,
   every finite word has a start among them, and T maps them into themselves.
   The conjunction and L526 are false there. The fixed point
   `-1`, the cycle `-5, -7, -10`, and the cycle of 11 terms through
   `-17` are three cycles.
   [[theory/g0_cycles/L6_cycle_algebra_package/_index|Part (v) of L6 (tier 0) has that a cycle of negative integers forces `2^n < 3^k`]].
   So a proof of the conjunction, or of L526, has a step that is false
   or has no meaning on the negative integers.
2. **Each prime from 5 on, one at a time.** For a prime `p >= 5`,
   `Q_p` is a set of positive rationals that are integral at every
   prime except p. T maps it into itself, every finite word has a start in
   it, and its values lie in `(1/p) Z`. The conjunction is false
   there. So a proof of the conjunction cannot transfer unchanged to
   `Q_p`, for any prime `p >= 5`. The same step could exclude all
   these sets without naming any prime.
3. **No finite set of primes is enough.** For a finite set of primes
   from 5 on, take `d > 1` prime to 6 and to the set. `Q_d` is
   positive, integral at 2, at 3 and at every prime of the set, and
   the conjunction is false there. So is L526, at a suitable d, by
   Lemma 6.
4. **At 3.** On the positive members of `Z[1/3]`, L526, L529 and
   the conjunction each hold exactly when they hold on the positive
   integers, by Corollary 2. A uniform floor depends also on the size
   charged to the start, as discussed under the threshold below.
5. **At 2.** The rational map requires an odd denominator. By part 1
   of Proposition 1 every finite word occurs in each `Q_d`. Every
   infinite word has one start among the 2-adic integers. Outside R
   there is no canonical real size, sign or valuation at another prime.
6. **For L529 alone the places give nothing known.** No orbit that
   tends to infinity is known on the negative integers or in any
   `Q_d`. The cycles above do not refute an argument that proves only
   that no orbit tends to infinity. The control on file for such an
   argument is an abstract model.
   [[theory/g2_divergence/b2/L34_ghost_ray_divergence/_index|L34 (tier 1) adjoins a ray of abstract points to the integers, in a system that keeps the counting, branching and equidistribution statistics of the map, and the ray diverges]].

These tests give necessary conditions for a proof to transfer. They
do not say that using the sign and every prime is enough.

**A valuation inequality.** A positive integer Y satisfies
`Y >= 2^(v_2(Y)) 3^(v_3(Y))`, since the quotient is a positive integer.
[[research/g2_divergence/growth_ceiling_l984/rational_twins_and_controls|The page of rational controls]]
uses the shifted coordinate `Y = x + 1`. It reports the inequality
through any prescribed finite window on suitable `Z[1/p]` starts and
at every phase of the cycles with `(L,K) = (46,87)` and `(2004,3793)`.
The shifted inequality alone does not distinguish these examples
from integer orbits over those times.

## The controls on file, by place

Each row is a control on file, with the places at which it differs
from a positive integer. Every rational start listed is integral at
2 and at 3. More generally, every positive rational start in R
becomes integral at 3 by Corollary 2. The shares of even terms of
the cycles were recomputed for this page.

| Control | At 2 | At 3 | At the primes from 5 on | Sign | Share of even terms |
| --- | --- | --- | --- | --- | --- |
| the start `-1` | integral | integral | integral | negative | 0 |
| the cycle `-5, -7, -10` | integral | integral | integral | negative | `1/3` |
| the cycle through `-17`, 11 terms | integral | integral | integral | negative | `4/11` |
| `-(3^k - 2^k)/(3^k - 2^(k+1))`, `k >= 3` | integral | integral | not at the primes of its denominator | negative | `1/(k + 1)` |
| the cycles through `1/5`, `19/5`, `23/5`, `187/5`, `347/5` | integral | integral | not at 5 | positive | `2/3`, `2/5`, `2/5`, `10/27`, `10/27` |
| the cycles through `211/13`, `283/13`, `203/13` | integral | integral | not at 13 | positive | `3/8` |
| the cycle through `3811/29` | integral | integral | not at 29 | positive | `24/65` |
| the cycle through `158534627/5077565`, 27 terms | integral | integral | not at the primes of `5077565 = 2^27 - 3^17`, of which 5 is one | positive | `10/27` |
| `(3^K - 2^K)/(2^N - 3^K)` for `K >= 1`, `2^N > 3^K` | integral | integral | not at the primes of its denominator, which can avoid a finite set | positive | `(N - K)/N`, above `c_0` |
| the superposition cycles and the cycles of blocks | integral | integral | not at the primes of their denominators | positive | above `c_0` |
| the rational of five gaps | integral | integral | not at the primes of its denominator, a divisor of `2^(N+t) + 1` | positive | a window only |
| starts in `Z[1/p]` with the real size of an integer | integral | integral | not at p | positive | a window only |
| a 2-adic integer outside R | integral | no meaning | no meaning | no meaning | any finite word can occur |
| real numbers that satisfy the cycle identity | no meaning | no meaning | no meaning | positive | just above `c_0` |
| the ghost ray, which is no start of the map | no meaning | no meaning | no meaning | sizes only | 0 |

The rows are from
[[research/g2_divergence/growth_ceiling_l984/rational_twins_and_controls|the list of the page of rational controls]],
[[research/kills_and_linear_floor/barriers|the page of barriers]],
[[theory/g0_cycles/L5_real_relaxation_barrier/_index|L5 (tier 0), for the real numbers]],
and L34, for the ray. Three things can be read off.

- **Neither 2 nor 3 alone separates the conjunction.** The rational
  rule excludes even denominators. A positive start with denominator
  a power of 3 enters the integers, by Corollary 2.
  [[research/kills_and_linear_floor/common_wall|The page of the common wall records, as a finding about the arguments tried, that sign and integrality are all that separate the integers from the controls and that the places 2 and 3 do not see the difference]].
- **The maps with `3x - 1` and `3x + d` give transports.** The first
  corresponds to negative integer starts. For the second, positive
  starts prime to d correspond to `Q_d`. Otherwise divide the start
  and d by their common gcd. Setting `k = 2` in the fourth family's
  formula gives the cycle `-5, -7, -10`. The map with `5x + 1` differs.
  It has the cycles through 13 and through 17, of 7 terms each, and it changes which places are
  repaired.
- **Every positive cycle has a share of even terms above `c_0`.** A
  positive periodic point `S(w)/D(w)` has `D(w) > 0`, that is,
  `2^N > 3^K`, and then `(N - K)/N > c_0`. So no cycle in any `Q_d` is
  a control for (LF_c) with `c <= c_0`. A single start in `Q_d` whose
  defect `c t - E_t(x)` is unbounded above for some `c <= c_0` is not
  eventually periodic, so by Proposition 4 its orbit tends to
  infinity. *Derived here.*
  [[research/g2_divergence/growth_ceiling_l984/rational_twins_and_controls|The page of rational controls reports that a periodic word of even density below `c_0` has a negative cycle, and no positive height-based control is known at or below `c_0`]].

## The instruments on file, by the places they read

The cards below say, each in its own statement, which places an
argument of its kind reads.

| Result | What it reads | What it does not read |
| --- | --- | --- |
| L218 (tier 0) | for one word, the places 2 and 3 as exact congruences modulo `2^N 3^K`, and the real place once, through the size of `S(w)` | the primes from 5 on |
| L219 (tier 0) | at 2, the valuation of `D(V) y - C(V)` gives the agreement length of the itinerary of y with the periodic repetition of V | every other place |
| L118 (tier 0) | at 2, the joint run conditions of a pattern give one class modulo `2^n`, and every pattern has positive integer starts | the closure of a cycle |
| L5 (tier 0) | real numbers above any floor satisfy the cycle identity | every prime |
| L211 (tier 0) | classes in the quotient of the product of the reals, the 2-adic and the 3-adic numbers by `Z[1/6]` | the sign, and whether the orbit is one of the map |
| L16 (tier 0), L143 (tier 0), L48 (tier 1) | what the negation of residues carries to itself | the sign of the additive term |
| L34 (tier 1) | counting, branching and equidistribution statistics | whether a point is a start of the map |

[[theory/wall/adelic/L218_adelic_dichotomy_void/_index|L218]]
and
[[theory/wall/foundations/L211_solenoid_grade_blindness/_index|L211]]
name the places in their statements. Clause (5) of L211 gives the
difference of the two additive signs modulo `5^4` along a common
word as `2 rho_k 2^(-E)` in that card's notation.
[[theory/g2_divergence/c2/L16_negation_transfer_isomorphism/_index|L16]],
[[theory/spine_potential/L143_negation_mirror_transfer/_index|L143]]
and
[[theory/models_computation/L48_b_blindness_theorem/_index|L48]]
are the transfers under negation.
[[research/wall/adelic/_index|The research index of the adelic family states the wall place by place for one word, and says that the wild places, the primes from 5 on, carry its open doors]],
and
[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/wild_primes/_index|a door of the research on L526 says that no instrument in the corpus reads those primes]].
[[research/wall/adelic/halo_law_l219/doors/o2_wild_prime_analog/_index|A door of the halo law asks for a rule that computes the valuation at such a prime from the statistics of a word, and records that none reading only the runs exists for the primes up to 59]].
Two cards have statements named for wild primes.
[[theory/g1_tower/L13692_wild_prime_zp_l580_funnel_and_constant_bank/_index|L13692 (tier 0, conditional on provisional statements) has a finiteness statement for chains of two consecutive anchors with fixed gaps, whose odd banks may hold any primes]],
and
[[theory/g1_tower/L13725_wild_prime_whop_returns_and_two_sided_h1_rigidity/_index|L13725 (tier 0) has statements on chains of any number of anchors]].
They were not read for this page beyond their statements, and the
door's sentence is the door's own.

**What the two tables say together.** Every finite parity word occurs
both in the positive integers and in every `Q_d`. The tests that hold
on both domains cannot by themselves imply the conjunction, since it
fails on `Q_d` for `d > 1`. This does not imply blindness of every
test at 2, at 3 or at the real place. L218, for example, uses a real
comparison to decide integer closure of one pointed word.
Proposition 7 concerns orbits.

**Beside the lead on barrier unification.**
[[research/spine_potential/reaching_one_iff_kills_l315/leads/barrier_unification/_index|That lead types nine no-go rows by what each constrains, and states when a row constrains a proof of the conjecture and not only one shape of certificate]].
This page does not retype its rows. In that lead's terms, each of
parts 1 to 3 of Proposition 7 gives a structure in which the
properties named hold and the conjecture fails, which is the case of
its first lemma with the conjecture itself as the target. That reading
is this page's own, and no second reader has checked it against the
lead's definitions.

## Transports

Here a transport carries a statement about starts under T to a
statement about scaled starts under a map with another offset.
The three cases use `c = -1`, `c = d` and `c = -d` in the last row
of the table of offsets, `c T(x) = T_c(c x)`.

- **Negation.** `x -> -x` carries the negative integers under T to the
  positive integers under the map with `3x - 1`.
  [[theory/wall/sign_datum/L146_additive_sign_datum/_index|L146 (tier 0) defines when a statement consumes the sign. Its truth changes under the exchange of `+1` and `-1`]],
  and
  [[theory/wall/sign_datum/L147_sign_consumption_witnesses/_index|L147 (tier 0) has witnesses]].
- **Scaling.** `x -> d x` carries `Q_d` under T to the positive
  integers prime to d under `T_d`. The guide `docs/approach_vetting.md`
  has it for cycles as "candidate scaling", beside "twin transport"
  for negation.
- **Both.** `x -> -d x` carries a negative member of R with the
  denominator d to a positive integer under the map with `3a - d`.
  The scaled orbit may leave the positive integers. For `d > 1`,
  `T(-1/d) = (d-3)/(2d) > 0`. For `d = 1` negative integers stay
  negative under T. Theorem 3.5 of
  Lagarias's paper, read in the transcription only, says that a
  negative `n_0` is in no primitive cycle of `T_k` for `k > |n_0|`.

**Proposed meaning of consuming integrality at d.** Research pages
use "must consume integrality" to mean that an argument must fail on
some model other than the integers. This does not specify a prime.
By analogy with L146, say that a
statement about the orbits of `Q_1`, in words that can be read on
every `Q_d` (the map, the order, the size of the numerator, the
residues of the numerator, the valuations at the primes that do not
divide d), **consumes integrality at d** when it is true on `Q_1` and
false on `Q_d`. The conjunction is not known to be true on `Q_1`. By
Corollary 5 it is false on `Q_d` for every `d > 1` prime to 6, so if
it is true, it consumes integrality at every such d. In the same way,
by the three negative cycles, if it is true it is false after the
exchange of `+1` and `-1`. For `0 < c <= c_0`, whether a fixed
`Q_d` violates (LF_c) by numerator bit length remains open.
Defect unbounded above on one start would force divergence, but there
could also be no uniform B across starts with defects individually
bounded above. This definition is a proposal. L146 separates the truth of a statement
from the step of an argument that reads the datum, and nothing of that
kind is done here.

## A threshold for the floor on each class (proposed)

**Proposed definition.** A class X is a nonempty set of starts in R
with a finite size `h(x) >= 0` at each start. Its **threshold** is

    c*(X) = sup { c >= 0 : there is B >= 0 with E_t(x) >= c t - B (1 + h(x)) for every x in X and every t }.

The set is not empty, since `c = 0` is in it, and `c*(X) <= 1`. With
the same size on common starts, a larger class has a smaller or equal
threshold. The floor fails for every `c > c*(X)`. Attainment at the
supremum is a separate question. For the positive integers with bit
length, `c* > 0` is the linear floor of
[[theory/g2_divergence/L13535_linear_even_floor_equivalent_forms/_index|L13535 (tier 0), which states (LF) and proves equivalent forms]].
For reduced `a/b` with `b > 0` write `H = max(|a|,b)` for the height.

**Effect of allowing powers of 3 (derived here).** On positive
`Z[1/3]` starts with `h = log2 H` the floor holds for exactly the
same c as on positive integers by bit length. Indeed, take
`x = a/3^k` in lowest terms. For `0 <= c <= 1` the defect
`c t - E_t(x)` is at most the number of odd steps. Through the first
integer this is at most `k <= h`. Each odd step multiplies `x + 1`
by `3/2` and each halving decreases it, so the first integer has
bit length `O(1 + h)`. Applying the integer floor from there gives
the required bound. The converse follows by restriction since on
integers the two sizes differ by at most one.

With `h = log2(1 + x)` the threshold on positive `Z[1/3]` is zero.
For large N put `k = floor(N log_3 2) - 1` and `x = 2^N/3^k - 1`.
Then `2 <= x < 8` and `v_2(x + 1) = N`, so all N initial steps are
odd. The real size of the start stays bounded as N grows.

**What is on file, as bounds for thresholds.**

| Class | Size | What is known | Source |
| --- | --- | --- | --- |
| the positive integers | bit length | `0 <= c* <= 1/2`. Positivity is open. A threshold above `c_0` would give L529 and finitely many cycles | L13553 (a), tier 0 |
| any class that holds `-1` | any | `c* = 0` | the start `-1` has no even step |
| the integers `n <= -2` | bit length of `-n` | `c* = 0` | the start `-2` has only one even term and then stays at `-1` |
| the nonzero members of R | `log2 H` | `c* = 0` | the start `-1`, also reported negative rational examples |
| the positive members of `Z[1/p]`, prime `p >= 5` | `log2(1 + x)` | `c* = 0` | reported windows with at most logarithmically many even steps |
| the positive members of R | `log2 H` | `c* <= c_0`. No positive lower bound is known here | L13553 (b), tier 0 |
| `Q_d` for one `d > 1` | any | each cycle gives an upper bound on `c*` equal to its share of even terms, which exceeds `c_0` | derived here, for example `10/27` at 5 and `24/65` at 29 |

The examples in the fourth and fifth rows are from
[[research/g2_divergence/growth_ceiling_l984/rational_twins_and_controls|the page of rational controls, under "The sign" and "A start in Z[1/p]"]],
at that page's standing. Its matching logarithmic lower bound uses a
valuation hypothesis. In the last row fix a cycle start and repeat
the cycle arbitrarily often, keeping the size of that start fixed.

**What the table suggests.** Three ranges appear. The threshold is 0
for a class that holds `-1`, for the nonzero members of R by height, and
when the size is the real size while a prime is dropped. Real size
does not see the denominator, and height does. The threshold is at
most `c_0` on the positive members of R by height. For a fixed
denominator, each known cycle gives a bound above `c_0`. This uses
neither existence for every d nor attainment of a least share.
No class on file has a threshold known to lie strictly between 0
and `c_0`.

**Proposed questions.** None is settled here.

1. Is `c*` of the positive members of R, by height, equal to `c_0`?
   [[theory/g2_divergence/L13582_rational_long_gap_floors_and_rf_c0_witness/_index|L13582 (3) (tier 0) gives a witness requiring B above 1.0105 at the endpoint]]
   since `H <= a + b`. The page of rational controls says that
   boundedness there is open. See also
   [[theory/g2_divergence/L13717_opposite_sign_cone_rf_equivalence_and_optimal_rational_prefix_floor/_index|L13717(a1) for an equivalent condition at fixed c]].
2. For a fixed `d > 1`, is `c*(Q_d)`, by the bit length of the
   numerator, positive?
   [[theory/g2_divergence/L13555_squared_log_floor_two_sided_walks_and_rationals/_index|Clause (d) of L13555 (tier 0) has the squared-logarithm floor for every positive rational by the size of numerator plus denominator]].
3. By clause (b) of L13553 the infimum over d of `c*(Q_d)` is at most
   `c_0`. Is some `c*(Q_d)` below `c_0`? By the last item under the
   table of controls, a cycle cannot show it.

**Data.** Over the starts below 20000 prime to d, the largest value of
`(c_0 t - E_t)/(1 + b)`, with b the bit length of the numerator, is
`0.768...` at `d = 1`, `0.730...` at 5, `0.598...` at 7, `0.668...` at
13 and `0.809...` at 29, each over the terms up to the first repeated
value. So at these sizes the five sets show defects of one size. This
proves nothing.

## Candidate statements for claims

No claim id is asked for or assumed here. These are the statements of
this page that could be cards, with what each would need.

1. **The denominator law.** Parts 2 and 3 of Proposition 1 and
   Corollary 2, for every x in R, with the case of a general odd
   multiplier. Exact arithmetic can test the law. Lagarias's paper
   gives the conclusion of Proposition 1(3) for denominators prime
   to 3. The full law includes the drop at 3.
2. **The starts that reach 1.** A positive member of R that reaches 1
   is in `Z[1/3]`, and each of L526, L529 and the conjunction holds on
   the positive members of `Z[1/3]` if and only if it holds on the
   positive integers.
3. **A control at every prime.** Corollary 5 and Lemma 6, with the
   reading of Proposition 7 kept as prose and not as a part of the
   statement, since "an argument uses a property" is not a
   mathematical statement.

The least-offset observation is already a consequence of the proof
of L13572. For `K >= 1` and `D(w) > 0`, the positive offsets prime to
6 giving the word w are precisely the multiples of `q(w)` prime to 6.
The threshold and its questions are proposals and are not candidates
for a card as they stand.

## What was computed

The author reports exact integer and fraction checks of part 2 of
Proposition 1 on 20000 random starts with denominator `3^k d`,
including the odd count of Corollary 2, and of part 3 on 20000 random
starts of either sign followed for 300 steps. The checks covered
Proposition 3 on random pairs, the same valuation rules for the
multipliers 5, 7, 9 and 15, the orbits in part 4 of Proposition 1,
the small-offset cycles, the map with `3x - 1` from positive starts
below 2000 and the periods and odd counts of the cycles in the
control table. They also covered all 1024 words of length 10 in
`Q_5`, `Q_7` and `Q_35`, the two words of Lemma 6 at primes from
5 to 23, its second part at three sets of primes, the two named
cycles of the map with `5x + 1` and the data under the threshold.
No test failed. The programs are not in the repository, and their output is
no evidence in the corpus's sense.

## The searches behind "on file" and "not found"

Each search was a literal search of the ledger, of the pages under the
research and theory folders of the wiki, and of the pages of the
library, run on 24 December 2026 (UTC).

- **For the denominator law.** `exact denominator`,
  `power of 3 in the denominator`, `denominator a power of 3`,
  `denominator divisible by 3`, `3 divides the denominator`,
  `negative 3-adic valuation`, `same denominator`,
  `denominator never changes`, `frozen denominator`, `Z[1/3]`. They
  lead to the proof of L2803, to L9249, and to cards that work in
  `Z[1/3]` for other purposes. Three of the terms have long lists of
  pages (`exact denominator`, `Z[1/3]` and `same denominator` give 194,
  117 and 73 pages respectively), which were not read in full. In their place the
  ledger was searched for the rows that hold `denominator` together
  with a power of 3 and a word for an orbit. The fifteen rows are L218,
  L436, L2185, L3901, L4549, L4618, L9394, L12173, L13117, L13119,
  L13138, L13715, L13718, L13751 and L13752. Each was read around the
  term, and not in full. L3901 has the count of part 2 for its own
  starts, and L13715 has the q of the table of offsets. None has the
  law for every start in R. In the library, `same denominator` matches
  the sentence of Lagarias's paper that is cited under Corollary 2.
- **For the starts that reach 1.** `basin of 1`, `basin of {1, 2}`,
  `becomes an integer`, `enters the integers`. None has the statement.
- **For the control at every prime.** `primitive cycle`,
  `Primitive Cycles Existence`, `primitive integers`, `gcd(y, d)`,
  `prime to d`. They lead to Lagarias's paper in the library and to
  [[theory/g0_cycles/L13704_effective_finiteness_small_radical_3xd_cycles/_index|L13704 (tier 0, conditional), which defines a primitive cycle of `T_d` and bounds those of a few circuits]].
  None reads the sets `Q_d` as controls for the conjunction.
- **For the classification.** `by place`, `place by place`,
  `controls by place`, `integrality at p`,
  `integrality at each prime`, `consumes integrality`, `wild prime`.
  The phrase "place by place" is that of the index pages of the
  adelic family, for one word. "Consumes integrality", with its other
  forms of the verb, is on 35 pages, of which nine were read around
  the phrase. Each uses it of an argument and of all the primes
  together, and none defines it. "Wild prime" is on 25 pages, of
  which the two doors linked above, the index of the adelic family
  and the statements of two cards were read.
- **For the threshold.** `barrier spectrum`, `spectrum of constants`,
  `c*(P)`, `c^*(`. The first three have no page. The last has twelve,
  and in the three under the theory folder it names other constants.

No search of the literature was run. Lagarias's paper is the one
outside source read.

## What this page does not give

- **No resolution of any kill.** A
  control shows that one kind of argument cannot work. It does not
  show that the target is true or false.
- **No sufficient condition.** A proof must fail to transfer to
  these controls. The page does not say which extra properties
  suffice or how to use integrality at all primes at once.
- **No positive rational control for L529 alone or for the floor
  by height at `0 < c <= c_0`.** None is known here and none is
  excluded here.
- **No new instrument at a prime from 5 on.** The page says why the
  controls live there. It reads nothing at those primes.
- **No definition of "uses".** The statements of Proposition 7 are
  about sets on which a target is false. What they say about an
  argument is the reading of the page of rational controls, and it is
  as informal here as it is there.
- **No filed review.** The derivations here remain at the standing of
  research notes. No record of a review is filed.
