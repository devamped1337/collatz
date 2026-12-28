---
name: research/kills_and_linear_floor/seed_lattice
title: "The seed lattice of a word and its two places"
desc: |
  The rational followers of a nonempty prefix correspond up to sign to
  vectors of its plane lattice primitive in the integer plane. A vector
  off the line of the least positive integer follower bounds it from
  below. Ten cards measure lattice vectors. The same seed series appears
  at the places 2 and infinity under several names. This concordance
  records the standing of each statement. It proves no orbit exclusion.
tags: []
sources: []
created: 2026-12-24T07:11:19Z
updated: 2026-12-27T05:42:50Z
---

# The seed lattice of a word and its two places

[[research/kills_and_linear_floor/_index|..]]

***

**This page puts in one notation what the repository holds about the rational
numbers that follow a word. Each nonempty prefix has a plane lattice.
Its vectors primitive in the integer plane correspond up to sign to the
rational followers. A vector off the line of the least positive integer
follower bounds that integer from below. Ten claim cards measure lattice
vectors in different norms and regions. The seed series has a 2-adic sum
and, for some words, a real sum. Several pages name the same real
quantities differently. Most single statements below were on file. The
page derives a few connecting statements and gives counterexamples to
two false forms. It proves no orbit exclusion and leaves all kills open.**

**Standing words.** *Cited* refers to a claim card with the status and tier
read from the ledger. *Reported* refers to an author-recorded statement
of a research page without a tier. *Derived here* marks an argument given
on this page by one author. The source reports no independent reading
of those derivations. No tier is claimed. That author also
reported exact arithmetic tests with programs the repository does not hold.
The ranges accompany the statements. These reports are outside the retained
evidence. *Proposed* marks an unproved target. One derivation by one author
is not a review.

## Words, followers and the seed

The notation is that of
[[research/kills_and_linear_floor/common_wall|the page on the common wall, under "Words and starts"]].
`T(x) = x/2` for even x and `(3x + 1)/2` for odd x, on the integers, on the
rationals with odd denominator by the parity of the numerator, and on `Z_2`. A
word has 1 for an odd term and 0 for an even term. W is an infinite word with
its ones at `q_0 < q_1 < ...` (a possibly finite list). `W_N` is its prefix of N letters, and `K_N` is
the number of ones of `W_N`. Put

    S(W_N) = sum over i < K_N of 3^(K_N - 1 - i) 2^(q_i).

A 2-adic integer x follows `W_N` when its first N terms have the parities of
`W_N`. Then `2^N T^N(x) = 3^(K_N) x + S(W_N)`, the followers are one class
modulo `2^N`, and `R_N` in `[0, 2^N)` is its residue.
[[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2, is the source of the class for the integers]].
`m(W_N)` is the least positive integer follower. It equals `R_N`, or `2^N` when
`R_N = 0`. The seed of W is the one 2-adic integer that follows W,

    nu(W) = - sum over i of 2^(q_i) / 3^(i+1)      in Z_2.

[[../library/bernstein_1994_noniterative_2adic/_index|Bernstein (1994), display (2), has this series]].
Three more quantities are used below.

    g_N = 3^(K_N) / 2^N,
    L_N = S(W_N) / 3^(K_N) = sum over i < K_N of 2^(q_i) / 3^(i+1),
    r_N = - L_N.

`L(W)` is the limit of the `L_N` in `[0, infinity]`. It is the sum of the series
of the seed, without the sign, taken in the real numbers.

## The lattice of a prefix

    Lambda_N = { (a, b) in Z^2 : a nu(W) + b in 2^N Z_2 }.

*Cited.*
[[theory/g2_divergence/L1014_seed_certificate_characterization/_index|L1014 (proved, tier 0) has `Lambda_N = Z (1, -R_N) + Z (0, 2^N)`, of determinant `2^N`]].
The lattice depends on the prefix `W_N` alone.

**The dictionary.** *Derived here, on file in other words.* Let `N >= 1`.
Primitive means primitive in the ambient integer plane, so the coordinates
are coprime.

1. A vector `(a, b)` of `Lambda_N` with `gcd(a, b) = 1` has odd `a`. For odd a
   and any integer b, `(a, b)` is in `Lambda_N` if and only if the rational
   `-b/a` follows `W_N`.
2. So the primitive vectors of `Lambda_N`, up to sign, are the rationals with
   odd denominator that follow `W_N`. Choose the sign with `a > 0`. The
   positive followers have `b < 0`, the negative ones have `b > 0`, and
   the integers have `a = 1`. Zero corresponds to `(1, 0)` and follows
   exactly when `R_N = 0`.
3. The vectors of `Lambda_N` with both coordinates even are `2 Lambda_(N-1)`.
   For a nonzero vector `g (a, b)` with `(a, b)` primitive and `j = v_2(g)`,
   membership in `Lambda_N` is equivalent to membership of `(a, b)` in
   `Lambda_(max(N-j, 0))`. An odd common factor loses no letters. At
   level zero the lattice is the whole integer plane. The primitive
   direction need not represent a rational with odd denominator, as
   `(0, 2^N)` shows.

*Proof.* If a is even and `gcd(a, b) = 1`, then b is odd and `a nu + b` is a
2-adic unit, which is not in `2^N Z_2`. For odd a, the rational `-b/a` follows
`W_N` exactly when it is congruent to `nu` modulo `2^N`, since the followers
are the class of `nu`. Also `-b/a - nu` is in `2^N Z_2` exactly when `a nu + b`
is, a being a unit. For item 3, `2 (a' nu + b')` is in `2^N Z_2` exactly when
`a' nu + b'` is in `2^(N-1) Z_2`, and an odd factor changes nothing. ∎

[[theory/g1_tower/L13560_word_follower_elementary_floors/_index|L13560 (proved, tier 0) has the same objects as the pairs `(p, s)` of a word, with `p/s` the follower for odd s]].
Its pair `(p, s)` is the vector `(s, -p)` here.
[[theory/g2_divergence/L13777_compact_certificates_and_least_rational_followers/_index|L13777 (proved, tier 0) defines the lattice of followers in the coordinate of the two-block problem]].

**The prefix vectors and the orbit.** *Derived here.* `(3^(K_N), S(W_N))` is a
primitive vector of `Lambda_N` when `K_N >= 1`. Its follower is `r_N`, the one
rational that follows `W_N` and is 0 after N steps. For every follower x of
`W_N`, the value of this vector on x is the orbit scaled by `2^N`.

    3^(K_N) x + S(W_N) = 2^N T^N(x),      T^N(x) = g_N (x - r_N).

*Proof.* The affine identity at `nu` puts the vector in `Lambda_N`. The last
term of `S(W_N)` is a power of 2, so `gcd(3^(K_N), S(W_N)) = 1`. By the
dictionary `r_N` follows `W_N`, and the identity at `r_N` gives
`2^N T^N(r_N) = 0`. ∎
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/certificate_identities|A page on prefix lattices reports, in the coordinate `x + 1`, that the shifted prefix vectors of all lengths up to N, each multiplied by its missing power of 2, span the lattice of level N when the prefix has an even step]].

**A short vector, and what it is a follower of.** *Derived here.* For every
`N >= 0` there is a nonzero `(a, b)` in `Lambda_N` with
`max(|a|, |b|) <= 2^(N/2)`. Consequently, for `N >= 1`, there are n with
`N/2 <= n <= N` and a rational follower of `W_n` of height at most
`2^(n - N/2)`, where the height of `-b/a` in lowest terms is
`max(|a|, |b|)`.

*Proof.* Let F be the integer part of `2^(N/2)`. The `(F + 1)^2 > 2^N` pairs
`(a, b)` with `0 <= a, b <= F` give two pairs with the same `a nu + b` modulo
`2^N`. Their difference is the vector. Write it as `g (a', b')` with
`(a', b')` primitive and `2^j` the power of 2 in g. Then
`max(|a'|, |b'|) <= 2^(N/2 - j)`, so `j <= N/2`, and by item 3 `(a', b')` is a
primitive vector of `Lambda_n` for `n = N - j`. ∎

The statement cannot be made about `W_N` itself. For `N >= 3` and `W_N = 0^(N-1) 1` the
class is that of `2^(N-1)`, a vector `(a, b)` with odd `a` has
`b = 2^(N-1)` modulo `2^N`, and so every rational follower has height at least
`2^(N-1)`. A shortest vector in the max norm is `(2, 0)`. Its primitive
direction represents zero, a follower of the prefix `0^(N-1)`.

*Tests covered* the dictionary, the short vector and its prefix form for every
class at `1 <= N <= 11` and the prefix vectors on 400 random words of up to 40
letters.

## Certificates

Let `m = m(W_N)`. The integer follower m is the vector `(1, -m)`. A vector
`(a, b)` of `Lambda_N` is **off the line** when `a m + b != 0`.

**The inequality.** *Cited, recorded in three places.* If `(a, b)` is in
`Lambda_N` and an integer k follows `W_N`, then `2^N` divides `a k + b`. So if
`a k + b != 0`, then `|a| |k| + |b| >= 2^N`. A vector off the line gives

    m (|a| + |b|) >= 2^N.

[[theory/g2_divergence/L1014_seed_certificate_characterization/_index|L1014 (tier 0) has it for a seed that is a positive integer]].
[[theory/g1_tower/L13560_word_follower_elementary_floors/_index|L13560 (tier 0) has it in clause (d), and in clause (c) the general fact that two distinct rationals `P/S` and `P'/S'` with odd denominators have exactly `v_2(P S' - P' S)` common first letters]].
[[research/g2_divergence/growth_ceiling_l984/approximation_methods|A page on approximation methods reports it as "Liouville at 2"]].
The exact form with large coefficients is empty. `(1, 2^N - R_N)` is off the
line and returns `k = R_N` modulo `2^N`. The cost of a certificate is its
size. Put

    mu(W_N) = the least |a| + |b| over the vectors off the line,
    beta(W_N) = N - log2 mu(W_N),

the bits that the best certificate of level N certifies. The inequality is
`beta(W_N) <= log2 m`.

**The duality on file.** *Cited.*
[[theory/g1_tower/L12070_positive_polynomial_affine_ceiling/_index|L12070 (proved, tier 0) gives this bound for an odd class modulo `q = 2^K`. The least `a + b` over the vectors with `a, b >= 1`, times the least `max(p, s)` over the positive pairs `(p, s)`, lies in `[q, 2q)`]].
Write `h_-` and `h_+` for these two minima. Both use all pairs, including
those with even common factors. At modulus 8 and residue 3, the minimizing
`(a,b) = (2,2)` gives -1, whose residue is 7. At residue 5, `(p,s) = (2,2)`
gives `h_+ = 2`, yet no positive follower with odd denominator has height
below `m = 5`. Thus `q/h_-` estimates `h_+` within a factor two. When
`h_+ = m` it estimates m to that precision.
[[theory/g1_tower/L13560_word_follower_elementary_floors/_index|L13560 (d) gives the other case. If the least positive pair `h_+` is below the least integer follower `n_w`, then `n_w h_+ > 2^L`]].
*Tests covered* both statements for every odd class at `K <= 10`.

**Two statements that are false.** *Derived here.* The first says "m is large
exactly when a negative or zero rational follower of small height exists."
The seed `1/3` has the word `1 (10)^infinity`, and `(3, -1)` is in every
`Lambda_N`. A nonzero vector with `a, b >= 0` has `a + 3b` a positive multiple of
`2^N`, so `a + b >= 2^N / 3`, while m is `(2^N + 1)/3` or `(2^(N+1) + 1)/3`.
Thus `2^N/(a + b)` is at most 3 for those vectors, whereas the vector
`(3, -1)`, a positive follower, certifies `m >= 2^N / 4`. This compares
only the coarse size bound. The exact divisibility for `(1, 2^N - m)`
already gives the lower bound m on every positive integer follower.
The second false statement is
the short rational follower of `W_N` itself, refuted above by `0^(N-1) 1`.

**The two-sided bound, for every class and every sign.** *Derived here.* For
every word and every `N >= 0`,

    min(m, 2^(N/2)) / 2 <= 2^N / mu(W_N) <= m.

In bits this gives `min(log2 m, N/2) - 1 <= beta(W_N) <= log2 m`.

*Proof.* The right side is the inequality. For the left side, if
`m <= 2^(N/2)`, take `a = floor(2^N / m)` and `b = 2^N - a m`. Then
`a m + b = 2^N`, so the vector is in `Lambda_N` and off the line, and
`a + b <= 2^N / m + m - 1 < 2 * 2^N / m`. If `m > 2^(N/2)`, take the short
vector of the last section. A nonzero multiple of `(1, -m)` has a coordinate of
absolute value at least m, so the short vector is off the line, and
`|a| + |b| <= 2 * 2^(N/2)`. ∎

For odd classes the bound also follows from L12070 and L13560 (d). The cap at
`N/2` is needed. The word `0110011101` has `m = 934`, and up to sign its least vectors
off the line are `(11, -34)` and `(23, 22)`, of size 45, which certify
`m >= 23`. *Tests covered* every class at `1 <= N <= 11`.

For a family showing why the cap matters, put `Q = 2^N` and take even
`N >= 4`, `s = 2^(N/2)` and `m = Q - s`. Then `b = s a` modulo Q forces s
to divide b. If b is zero, s divides a. Thus every nonzero vector has
size at least s, and `(s, 0)` attains s off the line. Here `beta = N/2`
while `N - log2 m` tends to zero.

**The linear floor as a statement about certificates.** *Derived here.*
Fix `c > 0`. Let (LF_c) mean that some `B > 0` gives
`E_t(n) >= c t - B (1 + b(n))` for every `n >= 1` and `t >= 0`, where
`E_t(n)` counts the even terms among the first t terms of the orbit of n
and `b(n)` is the bit length. Let (CF_c) mean that some `B > 0` gives
the following bound for every finite word w of t letters with e letters 0.

    beta(w) >= (c t - e)/B - 1.

Then (CF_c) with B gives (LF_c) with B, and (LF_c) with B gives (CF_c) with
`3 max(B, 2)`.

*Proof.* Let w be the first t letters of n. Then `b(n) >= b(m(w)) > beta(w)`,
which gives the first implication. For the second, (LF_c) forces `c <= 1`,
and it holds with `B' = max(B, 2)`. Put `u = (c t - e)/B'`, so `u <= t/2`.
At `n = m(w)` the floor gives `b(m) >= u - 1`, so
`beta(w) >= min(b(m) - 1, t/2) - 1 >= u - 3`. Also `beta(w) >= 0`, by the
vector `(0, 2^t)`. And `max(0, u - 3) >= u/3 - 1`. ∎

[[research/kills_and_linear_floor/barriers|The page of barriers reports, under "One word at one cut has one invariant", that a row not vanishing at a small follower is (LF) in both directions, and that the report puts no bound on the coefficients]].
With `Q = 2^N`, the proof gives `Q/m <= mu < 2Q/m` when `m <= sqrt(Q)`.
When `m > sqrt(Q)` it gives only `Q/m <= mu <= 2 sqrt(Q)`. For example,
at `m = Q - 1` and `N >= 2` the vector `(1, 1)` gives `mu = 2`, while the
preceding family attains `sqrt(Q)`. The equivalence restates the floor
and gives no method.
[[theory/g2_divergence/L1014_seed_certificate_characterization/_index|L1014 says of its own equivalence that it is a change of coordinates and supplies no certificate]].

## Where the filed criteria sit

Each card below measures vectors of `Lambda_N`, or of the lattice of a general
2-adic number. Every row was read on its card or in its row of the ledger.
The proof was also read for L1014, L3683, L3188 and L12411. All are proved at
tier 0.

| card | vectors measured | size | what it decides |
|---|---|---|---|
| L1014 | nonzero, with no positive integer root, at unbounded levels | `abs(A) + abs(B)` | the seed is not a positive integer |
| L1015 | subgroups of `Lambda_M` cut out by order conditions on the word series | index | the index of the odd saturation |
| L3683 | the first and second minima, also of a sublattice of bounded index | Euclidean | the number is irrational |
| L3188 | primitive, nonzero on the number, all levels at once | any rational polyhedral norm | irrational. On `p/q` the gain is the dual height |
| L12411 | primitive with `a, b >= 0`, nonzero on the number, all levels at once | `a + b` | irrational. Equal to `log2 C` on an integer `C >= 1` |
| L11048 | the lattice of the ratio of two values of a pencil | least vector | the two values are independent over Q |
| L12070 | `a, b >= 1` against the positive pairs, one odd class | `a + b`, `max(p, s)` | the product is in `[q, 2q)` |
| L13560 | the pairs of one word, by sign | `max`, `a + b` | floors for `h_+` and clause (d) |
| L13558 | positive odd-denominator followers of a word that goes on with a heavy period | height | a floor at every length |
| L13777 | followers inside `[-2, 1]` against those outside, in the two-block coordinate | multiplier, height | the least height outside is `D/G` up to a factor 3 |

[[theory/g2_divergence/L1015_order_image_odd_saturation/_index|L1015]],
[[theory/g1_tower/L3683_proportional_gap_second_minimum/_index|L3683]],
[[theory/g1_tower/L3188_primitive_gain_rationality/_index|L3188]],
[[theory/g1_tower/L12411_positive_affine_irrationality_criterion/_index|L12411]],
[[theory/g1_tower/L11048_fixed_pencil_value_criterion/_index|L11048]] and
[[theory/g1_tower/L13558_balanced_plateau_floor_every_length/_index|L13558]]
are the cards of the table not linked above.

**What the placement shows.** *Derived here, from the statements.*

- **Four unboundedness tests detect irrationality.** L3683, L3188 and
  L12411 test the indicated number. L11048 tests the ratio of its two
  nonzero values. Remove the common power of two, lower the level by
  its exponent and put a unit in the denominator, swapping coordinates
  if needed. The relevant gains or least lengths stay bounded for
  rational inputs. The word of a cycle has a rational seed and the word
  of a divergent integer orbit has an integer seed. Testing either seed
  for irrationality cannot distinguish these cases. The criteria serve
  the tower kill, where the seed of a specified word is to be shown
  irrational. The proof of L3683 notes that this is more than excluding
  positive integers.
- **Finite values can still measure height.** L12411 gives `log2 C`, and L3188
  with the norm `|u| + |v|` gives `max(|p|, q)` on `p/q`.
- **One-level comparisons.** The inequality bounds an integer follower.
  The product of L12070 estimates a minimum over positive pairs, and
  L13560(d) compares that minimum to the least positive integer.
  L13777(b) compares heights inside and outside an interval in a
  different coordinate. The two-sided bound for beta works for any class.
- **The cards hardly cite one another.** Among the ten, L13560 cites L12411,
  L12070 and L13558, and L12070 and L13558 cite L13560. No other card of the
  ten names another, in its page or its proof (searched on the date below).

[[research/spine_potential/g1_tower_kill_l527/kernel_rows_concordance|A concordance in the tower area indexes a related frame, the kernel rows of a word series and the cost of a row off the line of an integer start]].
Of the ten cards it names L12070 only.

## One series at two places

The partial sums of the series of the seed are the rationals `r_N = -L_N`.
In `Z_2` they converge to `nu(W)` for every word. In the real numbers they
decrease to `-L(W)`, which may be minus infinity.

*Reported, in two places.*
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/integer_tapes|A page on the integer points of a two-block language states this under "One series in two completions". For a positive start the real limit of `2^t x_t / 3^(o_t)` is the start plus the real sum, the 2-adic sum is minus the start, and no equality of the two is proved for an aperiodic word]].
[[research/g2_divergence/growth_ceiling_l984/approximation_methods|The page on approximation methods states it in the coordinate `x + 1` under "The real shadow, Mahler's problem and Pisot's theorem", with a series of the same shape whose two sums are 1 and -1]].
This section adds the equivalence with the divergence half and its standing.

**The orbit of a positive integer.** For a positive integer x with word W
and orbit `x_t`, the following are equivalent.

1. `L(W)` is finite.
2. The sum of `1/x_t` over the odd terms is finite.
3. `x_t` tends to infinity.

*Standing.* 1 and 2 are equivalent by the product formula

    x + L_N = x * product over odd x_t, t < N, of (1 + 1/(3 x_t)),

which holds because an odd step multiplies `x_t / g_t` by `1 + 1/(3 x_t)` and
an even step leaves it.
[[theory/g2_divergence/div/L325_divclose_equivalence_package/_index|L325 (proved, tier 1) gives this equivalence with constants in clause (c) for pairwise distinct odd points]].
The product argument above needs no distinctness.
For 1 giving 3, *derived here*, a positive integer word has infinitely
many ones. For `q_i < N <= q_(i+1)` we have
`1/g_N <= 2^(q_(i+1))/3^(i+1)`, three times the next series term.
This tends to zero, so `x_N = g_N (x + L_N) >= g_N x` tends to infinity.
The implication from 3 to 2 uses
[[theory/spine_potential/L683_garcia_tal_floor/_index|L683 (proved, tier 0), which states that a divergent positive orbit has a convergent sum of reciprocals over its odd points]].
[[theory/g2_divergence/L4676_completed_carry_excess/_index|L4676 (proved, tier 0) states the equivalence of 1 and 3 in the coordinate `x + 1`]].
When they hold, the completed coordinate is

    kappa(x) = x + L(W) = the limit of x_N / g_N.

**The divergence half, as a statement on one series.** Let (2P) mean that no
increasing sequence `q_0 < q_1 < ...` of nonnegative integers has the series
`sum of 2^(q_i)/3^(i+1)` convergent in the real numbers and of 2-adic sum
`-x` with x a positive integer.

- If (2P) fails, a positive orbit tends to infinity. *Derived here.* The word
  with ones at the `q_i` has seed x, so x follows it, and 1 gives 3.
- If a positive orbit tends to infinity, (2P) fails. This rests on L683, at
  tier 0.

In a counterexample the two sums have opposite signs. The real sum is
positive, and the 2-adic sum is minus a positive integer. Their difference is
`kappa(x)`.

**Cycles in the same words.** A positive integer whose orbit does not tend to
infinity is eventually periodic, and its series diverges in the real numbers.
[[theory/g2_divergence/div/L325_divclose_equivalence_package/_index|Clause (a) of L325 (tier 1) has that an unbounded positive orbit tends to infinity]].
[[../library/lagarias_1990_rational_cycles/theorem_2_1|Lagarias (1990), Theorem 2.1, gives every periodic word one rational start with odd denominator]].
For a word repeating w from the start, with N letters and `K >= 1` ones
per period, that start is `S(w)/(2^N - 3^K)`. If `3^K > 2^N` the signed
seed series converges in the reals to the same rational, so
`nu = -L(W) < 0` and `kappa = 0`. If `2^N > 3^K` the real series diverges
and the seed is positive. The all-zero word gives zero in both places.
[[theory/g0_cycles/L2_cycle_equation_admissibility/_index|L2 (proved, tier 1) has the sign for nonzero integer cycles in clause (b)]].
So the whole conjecture says that if the 2-adic sum of the series is minus a
positive integer, then the `q_i` end in steps of exactly 2.

**The control by sign.** *Derived here.* For positive x, the shortcut map with odd
branch `(3x - 1)/2` and even branch `x/2` equals `-T(-x)`.
The words of `-1`, of `-5, -7, -10` and of `-17` are periodic
with `3^K > 2^N`, and for each the real sum and the 2-adic sum are the same
positive integer, respectively 1, 5, 7, 10 and 17. So the statement (2P) with the sign of
the 2-adic sum reversed is false. A proof of (2P) must use that the real
terms are positive while the 2-adic sum is negative. *Tests covered* the five
sums and the product formula for `1 <= x < 600` over 60 steps.

## The real place for an arbitrary word

For a finite or infinite word put `L(0 W') = 2 L(W')` and
`L(1 W') = 1/3 + (2/3) L(W')`. This is the series again. With `sigma^N W` the
word after its first N letters,

    L(W) = L_N + L(sigma^N W) / g_N.

For a real x, the formal orbit along W is `x_N = g_N (x + L_N)`. If `L(W)` is
finite and `kappa = x + L(W)`, then

    x_N = kappa g_N - L(sigma^N W).                    (R)

*Reported.*
[[research/g2_divergence/growth_ceiling_l984/approximation_methods|The page on approximation methods has (R) in the coordinate `x + 1`, as `y_t + rho_t = Lambda 3^(O_t)/2^t`]],
and
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/certificate_identities|the page on prefix lattices has it as `z_t = xi alpha_t - f_t`]].
The two coordinates are tied by `L_N = 1 + D_N - 1/g_N`, where `D_N` is
the sum of `2^j / 3^(O_j)` over the letters 0 at `j < N`, with `O_j = K_j`.
This finite sum differs in definition from the shifted infinite tail
`rho_N` on the approximation page. *Derived here, tested on 400 random words.*

**Integers along (R).** *Derived here.* Let W have infinitely many ones and
`L(W)` finite, and let `0 = N_0 < N_1 < ...` be any cut times. An integer x
has the word W if and only if `kappa g_(N_j) - L(sigma^(N_j) W)` is an integer
for every j, with `kappa = x + L(W)`. The integer is positive exactly when
`kappa > L(W)`.

*Proof.* If two consecutive cut values u and v are integers, then
`2^n v = 3^k u + S(b)` for the block b between them, of n letters with k
ones. So u is in the class of followers of b, and the terms between are its
orbit. The rest is (R). ∎ *Tests covered* the equivalence of integrality and the
class, for every block of up to 8 letters.

So, with L683 for one direction as above, a positive orbit tends to infinity
if and only if some word W with infinitely many ones and `L(W)` finite, and
some real `kappa > L(W)`, make every `kappa g_N - L(sigma^N W)` an integer.

**Blocks of one shape in the filed forms.** *Derived here, by comparison with
the cards.* Let two blocks have length n and k ones each, with
`p = 3^k > q = 2^n`, let `c_0 < c_1` be their values of S, and put
`h = p - q`, `Delta = c_1 - c_0` and `theta = p/q`. For the word
`b_(e_0) b_(e_1) ...` the cut values `X_j` satisfy, with
`V_j = (h X_j + c_0)/Delta`,

    q V_(j+1) = p V_j + h e_j,
    (h kappa / Delta) theta^j - V_j
        = (h/p) sum over i >= 0 of e_(j+i) theta^(-i),

and the right side lies in `[0, 1]`. The multiplier is fixed and the tail is
an expansion in base `theta` with two digits. This is the shape of three
cards. For the integer windows one needs additional hypotheses. If
`V_i` and `V_(i+1)` are integral then reduction modulo q makes
`s_i = (V_i + e_i)/q` integral. The formal identities alone do not
ensure this.

- [[theory/g2_divergence/L10265_ordinary_rational_power_bridge/_index|L10265 (proved, tier 0) has `V_i`, the recurrence, and a real `xi` whose multiples by `theta^i` stay within `1/p` of an integer]].
  For a positive ordinary path with integral V from cut `j_0` on,
  restarting there gives `xi = theta^(j_0) h kappa / (q Delta)` by the
  limit of `s_(j_0+i) / theta^i`. At 110 and 101 this is `kappa / 16`
  from cut zero. At 243/128 one may have to start at cut one. Keep the
  additional conditions `s_i = 17 + 62 e_i` modulo 115 at 243/128 and
  `s_i = 15 e_i` modulo 139 at 2187/2048.
- [[theory/models_computation/L9570_negative_cycle_z_transfer/_index|L9570 (proved, tier 0) has `g = (x + c)/H` and the real C of its display (3), which is its `lambda` when the tails are small]].
  Its first block fixes the negative integer `-c` and ends in zero.
  The second replaces the last 10 by 01. Thus `c_0 = h c` and
  `Delta = H`. On its positive integer chain C is `kappa / Delta`,
  giving `kappa / 2` at 110 and 101.
- [[theory/g2_divergence/L4579_binary_rational_power_equivalence/_index|L4579 (proved, tier 0) has the same window for coprime `p > q >= 2`]].
  Here take `y = V + 1` and digit `1 - e`, requiring integral states
  `y >= 2`. The two fixed states 0 and 1 are excluded.

*Tests covered* the values of S for the three pairs of blocks of L10265, the
recurrence and the finite form of the second display on rational starts, and
the last octal digit of `(x + 7)/2` on integer starts of 200 words of the
first pair.

Two more cards work in this frame, and were read at their statements only.
[[theory/g2_divergence/L14543_duration_near_the_centered_arc_threshold/_index|L14543 (proved, tier 0) bounds the same quantity from below for coprime `2 <= q < p < q^2`]].
For `|eta| >= 1` let `A_i` be p times the distance of `eta (p/q)^i` to
the nearest integer. For `N > C (1 + ln |eta|)` the largest `A_i` over
`0 <= i < N` exceeds H, with the constant and threshold of that card.
H is below 1, where the window of L10265 allows `A_i` up to 1.
[[theory/g2_divergence/L14544_maximal_matches_of_two_block_words/_index|L14544 (proved, tier 0, using the rational Subspace Theorem) is about words made of blocks of one shape, with `3^w > 2^k` as here]].
For two maximal matches on one such word from a positive integer x,
with different outer intervals and total matched length N tending to
infinity, it gives `log_lambda x + max E_i >= rho N - o(N)`. Here
`E_i` are the ends of the outer intervals, `lambda = 3^w/2^k` and
`rho = 1 + log_lambda(2^k)`.

**Blocks of several shapes.** With blocks of shapes `(n_b, k_b)` and
`theta_b = 3^(k_b)/2^(n_b)`, the multiplier at the j-th cut is the product
of the `theta_b` of the blocks passed, and the tail is an expansion in those
mixed bases. *Reported.*
[[research/g2_divergence/growth_ceiling_l984/approximation_methods|The approximation page says that Pisot's theorem needs a fixed multiplier, and reports no short interval confining the fractional parts in its setting]].
[[research/spine_potential/g1_tower_kill_l527/nonautonomous_height_and_trace/_index|A page of the tower area records that the exact orbit clock is not one autonomous multiplication trace]].
This does not exclude confinement at arbitrary block cuts. Repeating
110 from its fixed point gives constant fractional parts at the cuts.
No card was found that states the integrality criterion above for blocks of
several shapes. The search is recorded below, and it did not read every page
that matched.

**The sign of the real coding point.** *Derived here.* For a nonempty block b of n
letters with k ones put `Phi_b(z) = (2^n z - S(b))/3^k`, the inverse of the
map of the block. It contracts `Z_2`. It contracts the real line exactly when
`3^k > 2^n`, and then its fixed point `-S(b)/(3^k - 2^n)` is negative. For
any word cut into blocks,

    Phi_(b_0) ... Phi_(b_(j-1)) (0) = r_(N_j).

So the compositions converge in `Z_2` to `nu(W)`, and in the real numbers to
`-L(W)` when that is finite. This real limit is negative if W has a one
and zero for the all-zero word. For a finite alphabet of blocks with
`3^k > 2^n` the real limits lie between the least and the greatest fixed
point. A positive integer x with word W and finite `L(W)` has
`nu(W) = x > 0 > -L(W)`, and the two limits differ by `kappa(x)`.
[[theory/g2_divergence/L4718_block_real_attractor/_index|L4718 (proved, tier 0) is the case of the blocks 110 and 1110, with the interval `[-5, -19/11]`]],
and
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/ifs_finiteness_reformulation/_index|the lead on the 2-adic attractor of those two blocks has the translated interval in the coordinate `x + 1`, and the remark that a periodic word has one rational point in both places]].
*Tests covered* 200 random alphabets of three blocks, and 300 eventually periodic
words, where the finite real sum was checked to be minus the seed.

## One dictionary of names

Each row was checked against the page named, by its defining formula.
For L325 take an odd start and read at the p-th odd point, indexed
from zero. If there are `t_0` initial halvings, at `N = t_0 + e_p` the
corresponding entries are `g_N = 2^(-t_0) R_p`,
`L_N = (2^t_0 / 3) sum_(j<p) 1/R_j` and `x + L_N = 2^t_0 y_p`.
The same factor `2^t_0` applies to `y_infinity` when the limit is finite.

| here | name on file | where |
|---|---|---|
| `g_N` | `P_N`, `P_n(t)`, `P_t`, `A_t`, `alpha_t` | L601, L4676, real completion, minimum source descent, prefix lattices |
| `g` at the p-th odd point | `R_p` | L325 |
| `S(W_N)` | `C_N`, `rho_n`, `B_t`, `B_w` | L601, L2, integer tapes, L9570 |
| `L_N` | `S_N`, a third of the sum of `1/R_j` | L601, L325 |
| `x + L_N` | `kappa_t`, `y_p` | real completion, L325 |
| `kappa(x)` | `kappa`, `L(n)`, `y_infinity`, `Lambda(n)`, `Lambda`, `xi` | real completion, minimum source descent, L325, L4676, approximation methods, prefix lattices |
| `L(W) - 1` | `H(x)`, `rho_0`, `c_infinity` | L4676, approximation methods, prefix lattices |
| `g_N (1 + L_N)` | `H_w(N)`, the positional height, `Xhat_n` | the fence lead, L824 |
| `nu(W)` | `nu(w)`, `nu = -F(2)` | L601 and L824, L1015 |
| `R_N` | `R_M`, `R_N`, `r_w` | L1014, L601, L13560 |
| `m(W_N)` | `n_w` | L13560 |

L4676, the page on approximation methods and the page on prefix lattices use
`x + 1`. Their limit equals `kappa(x)` whenever either is finite, since the
two differ by `1/g_N`.
[[theory/g1_tower/L601_tape_infinitude_form/_index|L601 (proved, tier 0) has `x_N = P_N (n + S_N)` and the condition DIV*, that `P_N (1 + S_N)` tends to infinity]].
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/real_completion|The page on real completion has `kappa_t`, the product formula and `kappa(T^k n) = P_k kappa(n)`]].
[[research/minimum_source_descent/_index|The page on minimum source descent has `L(n)`]],
[[research/spine_potential/g1_tower_kill_l527/leads/positional_height_complexity_fence/_index|the fence lead has the positional height]], and
[[theory/g1_tower/L824_normalized_cluster_seed_irrationality/_index|L824 (proved, tier 1) has `Xhat_n`]].

*Outside the comparison* are the quantities of
[[theory/g2_divergence/L13773_block_collision_reduction_of_the_two_block_problem/_index|L13773]]
beyond its coordinate `M = (x + 7)/2`, the `rho` of L3683 and L3188, which
those cards take as a general 2-adic number, and the names used on the many
pages that the searches below matched and that were not read.

## What the dictionary gives

- **One question for the lattice cards.** Which vectors of `Lambda_N`
  does each card measure, in which norm, at one level or at all levels,
  and does it tell `a = 1` from odd `a > 1`? The table answers this for
  ten cards.
- **Transport.** Since `h_+ <= m`, a lower bound for `h_+` gives a lower
  bound for `beta` through the two-sided estimate. Also `mu <= h_-`
  gives `beta >= N - log2 h_-`. A growing beta need not force a growing
  `h_+`. For the word of `1/3` the pair `(1,3)` always gives `h_+ <= 3`.
- **One real number.** On their common domains the parameters of L4676,
  L10265, L9570 and L4579 convert by the displayed factors. Window
  sizes, integrality and residue conditions must be checked separately.
- **The sign, located.** In the lattice the sign is the quadrant of the line
  `(1, -m)` against the prefix vectors for `K_N >= 1`, which have
  `a, b > 0`. In the series
  it is the sign of the 2-adic sum against the positive real terms.

**What must fail on the controls.** The lattice of `-nu` is the mirror image
of that of `nu`, by `(a, b) -> (a, -b)`. So a statement about `Lambda_N` that
is unchanged by the mirror cannot tell `3x + 1` from `3x - 1` by that
symmetry alone. Each finite prefix has followers of every prescribed odd
denominator. For denominator d choose a numerator congruent to `d R_N`
modulo `2^N` and to 1 modulo d. An infinite word has just one seed.
Above the critical constant the floor cannot extend to all positive
rational starts, since
[[theory/g2_divergence/L13553_linear_floor_above_critical_density/_index|L13553 (proved, tier 0) has, in clause (b), the rationals on which the floor fails above the critical constant]].
[[theory/wall/foundations/L211_solenoid_grade_blindness/_index|L211 (proved, tier 0) shows that a statement whose conclusion lives in the solenoid quotient is blind to the sign and to realization]].
The pair of sums of this page is not such a statement, and any use of it must
stay outside that quotient. Starts in `Z[1/p]` were not examined here.

**Statements that could be filed as claims.** The comparisons cover only the sources read.

1. The two-sided bound for `beta`, for every class, with its example for
   the cap, and (CF_c).
2. The short vector in its prefix form, with the word `0^(N-1) 1`.
3. The constants that identify the real numbers of L4676, L10265, L9570 and
   L4579.
4. The equivalence of the divergence half with (2P), with its use of L683
   named.
5. *Proposed, open.* A word whose real series converges and whose seed is
   rational has `nu(W) = -L(W)`. In other words, no rational with odd
   denominator has a finite nonzero `kappa`. For positive integers this is
   the divergence half, given L683. For rationals it is stronger. It
   contains the same finite-sum exclusion for positive integer starts
   of each shortcut map `3x + d` with positive odd d, by dividing the
   start by d.
   A rational start with finite nonzero `kappa` has a word with
   infinitely many ones, so `g_N` tends to infinity and
   `|x_N| = g_N |x + L_N|` does too. Excluding divergent orbits on
   rationals with odd denominator would therefore suffice. That
   exclusion remains open. The argument here covers periodic words.

## The searches behind "on file" and "not found"

The standing of each claim was read from its row of the ledger. On 24
December 2026 the ledger, the research pages, the theory pages and the cards
of the library were searched by fixed strings without regard to case.
`seed lattice` is on 8 pages, among them L1015 and the page on prefix
lattices. `lattice of followers` is on L13777 only, and `Liouville at 2` on
the page on approximation methods only. `rational follower` is on 47 pages.
Of those, L13560, L13777 and the common wall were read. `real attractor` is
on 8 pages. The lead on the attractor and the page on integer tapes were
read. `non-autonomous` and `nonautonomous` are on 8 pages each. The page of
the tower area cited above was read at its description. `two completions`
is on 44 pages and `real shadow` on 96. Of those, the page on integer tapes,
the page on approximation methods and the concordance of kernel rows were
read, the last at its opening. The other matching pages were not read. So
"not found" above means not found on the pages read, and a statement
derived here may be on a page that was not read.

That the ten cards do not cite one another beyond the links stated was
checked on the same date by searching each card's page and proof for the
ids of the other nine.

The library was searched only for the works cited. No search of the
literature was run, and nothing here is claimed as new to the literature.
The series of the seed, the class of the followers and the rational start
of a periodic word are classical, and the pigeonhole vector is Minkowski's
theorem in the plane.

## What this page does not give

No uniform linear floor, construction of the required cheap certificates
or orbit exclusion follows. L1014 describes its equivalence as a change
of coordinates. The cheapest row is within a factor two of `2^N / m`
when `m <= 2^(N/2)`. For larger m the bound gives only an upper estimate
of `2 * 2^(N/2)` on its cost. The two-place statement restates the divergence
half and rests on L683 at tier 0 for one direction. The placement of the ten
cards is a reading of their statements, and no implication between them is
claimed beyond those derived above. The arguments marked *Derived here* have
one author and no verification tier. A reader who needs a verified
result should derive it or commission a review first.
