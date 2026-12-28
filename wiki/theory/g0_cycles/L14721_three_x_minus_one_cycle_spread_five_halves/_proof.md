---
name: theory/g0_cycles/L14721_three_x_minus_one_cycle_spread_five_halves/_proof
desc: |
  Proof that a cycle of 3x - 1 other than {1} and {5, 7, 10} has an odd
  point above five halves of its least element: the cycle identities,
  the rotation of the ranks with the step 3y - t, a first count, the
  range of at most 2^8192 odd points from the floors of L14702 and
  again from a finite tree, convexity, the pair-sum lemmas of L13505, a
  second count, the negative cycles of 3x + 1, and what the proof does
  not give.
tags: []
sources: []
created: 2026-12-26T12:08:14Z
updated: 2026-12-26T12:08:14Z
---

# theory/g0_cycles/L14721_three_x_minus_one_cycle_spread_five_halves/_proof

[[theory/g0_cycles/L14721_three_x_minus_one_cycle_spread_five_halves/_index|..]]

***

Proof of [the claim](_index.md). The argument is that of sections 7 to
12 of the
[[theory/g0_cycles/L13505_cycle_spread_five_halves/_proof|proof of L13505]],
which treats `3x + 1`. Every step is proved here for `3x - 1`, with its
constants, and each lemma names the lemma of that proof to which it
corresponds and says what differs. Clause (a) is proved by
contradiction in sections 3 to 8, section 9 gives a second proof of one
proposition, section 10 proves clause (b), and section 11 says what the
proof does not give.

**What the proof uses.**

- *Three clauses of a statement.* Clauses (a), (b) and (c) of
  [[theory/g0_cycles/L14702_three_x_minus_one_cycle_floor/_index|L14702]],
  as stated on its card. Clause (a) enters in sections 5, 6, 8 and 9;
  clauses (b) and (c) enter only in the first proof of Proposition 5.1.
- *Two lemmas of a proof.* Lemmas 11.1 and 11.2 of the proof of L13505.
  They are about lists of reals and about random vectors, no map occurs
  in them, and they are not part of the statement of L13505. Section 7
  repeats their statements.
- *One finite computation,* marked **Certificate** in section 9, which
  the [evidence](evidence/_index.md) reruns. It belongs to the second
  proof of Proposition 5.1. The first proof needs no computation beyond
  those of L14702.

## 1. Conventions

On the positive integers, `U(x) = x/2` for even x and
`U(x) = (3x - 1)/2` for odd x. A **cycle** is a finite set of positive
integers that U permutes cyclically. For a cycle, z is its least
element, K the number of its odd elements, which are called its **odd
points**, and n the number of its elements.

`ln` is the natural logarithm, `log2` and `log3` are logarithms to base
2 and 3, and `alpha = log2 3`. For a cycle put

    Delta = K ln 3 - n ln 2,    eta = Delta / ln 2 = K alpha - n.

Delta is the negative of the number Lambda of L13505. On a cycle of U
it is positive (Lemma 2.1). Put `w = log2(5/4)` and `rho = log3(5/4)`.
Two comparisons are used throughout: `alpha > 19/12`, because
`3^12 > 2^19`, and `rho < 13/64`, because `5^64 < 4^64 * 3^13`.

**Clause (a).** A cycle other than `{1}` and `{5, 7, 10}` has an odd
point greater than `5z/2`.

**Clause (b).** Let `T(x) = x/2` for even x and `T(x) = (3x + 1)/2` for
odd x, on the negative integers. A cycle of T there other than `{-1}`
and `{-5, -7, -10}`, with greatest element `-z`, has an odd element
less than `-5z/2`.

## 2. The cycle identities and the known cycles

**Lemma 2.1.** Let a cycle be given.

- (i) z is odd. If the cycle is not `{1}`, then `z >= 3` and `K >= 2`.
- (ii) Let `x_0, ..., x_(K-1)` be the odd points in the order in which U
  meets them, with `x_K = x_0`, and `e_i = v2(3 x_i - 1)`. Then
  `2^(e_i) x_(i+1) = 3 x_i - 1` and `e_0 + ... + e_(K-1) = n`.
- (iii) Delta is the sum of the `-ln(1 - 1/(3 x_i))`, and it satisfies
  the bounds `0 < Delta < K / (3z - 1)`.

*Proof.* (i) `U(x) < x` for even x, so the least element is odd.
`U(1) = 1`, so a cycle that contains 1 is `{1}`; hence `z >= 3`
otherwise. (ii) From an odd x, U gives `(3x - 1)/2` and then halves
until the value is odd; that takes `v2(3x - 1)` steps in all and ends
at `(3x - 1) / 2^(v2(3x - 1))`. The steps of one lap number n. (iii)
The product of the equations of (ii) is `2^n = product of (3 - 1/x_i)`.
Take logarithms, and use `0 < -ln(1 - u) < u/(1 - u)` for `0 < u < 1`
at `u = 1/(3 x_i)`, where `u/(1 - u) = 1/(3 x_i - 1)` and `x_i >= z`.
Last, if `K = 1` then (ii) reads `(3 - 2^n) z = 1`, so `z = 1`. ∎

This is Lemma 2.1 of L13505 with `3x - 1` in the place of `3x + 1`. The
sign of the logarithm changes, and `3z - 1` takes the place of `3z`.
Parts (i) and (iii) are also part of L14702 (a).

**The known cycles.** U fixes 1, it sends 5 to 7, 7 to 10 and 10 to 5,
and it runs through

    17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34

and back to 17. So `{1}`, `{5, 7, 10}` and these eleven numbers are
cycles, with `(n, K)` equal to `(1, 1)`, `(3, 2)` and `(11, 7)`. In the
first the only odd point is 1, which is below `5/2`. In the second the
largest odd point is 7, which is below `25/2`. In the third the odd
point 91 is above `85/2`. So the two cycles that clause (a) excludes
fail its conclusion, and the cycle through 17 satisfies it.

## 3. The rotation of the ranks

From here to the end of section 4, a cycle other than `{1}` is fixed
**whose odd points are all at most `5z/2`**. The cycle `{5, 7, 10}` is
one, so the lemmas of these two sections hold for it. By Lemma 2.1, z
is odd, `z >= 3` and `K >= 2`.

**Normalized points.** For an odd point x put `t = 2` if `x < 2z` and
`t = 1` otherwise, and `y = t x`. Then y is an integer in `[2z, 4z)`;
for `t = 1` this uses `x <= 5z/2`. And x is the odd part of y, so
distinct odd points have distinct y. List them as
`y_0 < y_1 < ... < y_(K-1)`. The **rank** of an odd point is the index
of its y, and `t_j` is the **toll** of the point of rank j. The point z
has `y_0 = 2z`. Extend the list by `y_(j+K) = 2 y_j` for all `j >= 0`.

**Lemma 3.1 (rotation).** There is an integer s such that the successor
of the odd point of rank j has rank `(j + s) mod K`, and

    2 y_(j+s) = 3 y_j - t_j    (0 <= j < K).                       (3.1)

Moreover `s = n - K` and `gcd(s, K) = 1`.

*Proof.* Let x be an odd point with successor
`x' = (3x - 1) / 2^e`, and let `y, t` and `y', t'` belong to them. Put
`g = 3y - t = t (3x - 1)`. Then `g / y' = t 2^e / t'` is a power of 2.
From `2z <= y <= 4z - 1` and `1 <= t <= 2`:
`6z - 2 <= g <= 12z - 4`. With `2z <= y' < 4z` and `z >= 3` this gives
`4/3 <= (6z - 2)/(4z) < g / y' < 6`. So `g / y'` is 2 or 4, and

    y' = g/2 if g < 8z,    y' = g/4 if g >= 8z.

Along the list, `g_j = 3 y_j - t_j` strictly increases, because
`y_(j+1) >= y_j + 1` and the tolls are 1 or 2, so that
`g_(j+1) - g_j >= 3 - 1`. Let s be the number of j with `g_j >= 8z`;
they are the last s ranks. Their images `g_j / 4` are at most `3z - 1`
and increase with j. The images `g_j / 2` of the other ranks are at
least `3z - 1` and increase with j. The K images are the normalized
points of K distinct odd points, so they are distinct, and therefore
every image of the first kind is below every image of the second kind.
So the image of rank j has rank `j + s - K` when `j >= K - s` and rank
`j + s` otherwise, and in both cases `2 y_(j+s) = g_j` by the
extension.

The successor map permutes the K odd points in one cycle, so
`j -> (j + s) mod K` is one cycle, and `gcd(s, K) = 1`. On an edge,
`2^e = (g / y') (t' / t)`. Around the cycle the factors `t' / t` cancel
and the factors `g / y'` multiply to `2^(K-s) 4^s`. So `n = K + s`. ∎

This is Lemma 7.1 of L13505 with `3y - t` in the place of `3y + t`. For
`3x + 1` the two kinds of images lie in the disjoint intervals
`[2z, 3z)` and `(3z, 4z)`. Here both ranges contain `3z - 1`, and the
order of the images follows from their being distinct.

For a starting rank j and `i >= 0` write `q_i = floor((j + i s) / K)`
and `r_i = (j + i s) mod K`, so that the point after i steps has rank
`r_i` and `y_(j + i s) = 2^(q_i) y_(r_i)`. Multiplying (3.1) at rank
`r_i` by `2^(q_i)`:

    2 y_(j + (i+1) s) = 3 y_(j + i s) - 2^(q_i) t_(r_i).           (3.2)

**Lemma 3.2 (positions).** For `0 <= j < K`,
`|log2(y_j / (2z)) - j/K| <= eta`.

*Proof.* Start at rank 0 and let `x^(l)` be the odd point after l
steps. Since `2^(q_l) t_(r_l) / y_(l s) = 1 / x^(l)`, (3.2) reads
`2 y_((l+1) s) = 3 y_(l s) (1 - 1/(3 x^(l)))`. So for `0 <= i < K`,

    log2 y_(i s) = log2(2z) + i (alpha - 1) - S_i,

where `S_i` is the sum of `-log2(1 - 1/(3 x^(l)))` over `l < i`. By
Lemma 2.1 (iii) the sum over a whole lap is eta, so `0 <= S_i <= eta`.
From `n = K + s` and `n = alpha K - eta`: `alpha - 1 = s/K + eta/K`.
With `j = (i s) mod K`,

    log2(y_j / (2z)) = i s / K - floor(i s / K) + i eta / K - S_i
                     = j/K + i eta / K - S_i,

and both `S_i` and `i eta / K` lie in `[0, eta]`. As i runs from 0 to
`K - 1`, j runs over all ranks. ∎

This is Lemma 7.2 of L13505. The two terms `S_i` and `i eta / K` enter
with the opposite signs, and the bound is the same.

**Lemma 3.3 (the available ranks).** Let M be the number of j with
`y_j <= 5z/2`. Then `t_j = 2` for `j >= M`, and

    M / K <= w + eta + 1/K.

*Proof.* A point of toll 1 has `y = x`, which is at most `5z/2` by the
hypothesis of this section. So the ranks of toll 1 are among the first
M. `M >= 1`, and Lemma 3.2 at `j = M - 1` gives
`(M - 1)/K - eta <= log2(y_(M-1) / (2z)) <= w`. ∎

This is Lemma 7.3 of L13505, with the same proof. A rank below M is
called **available**: it may have toll 1 or 2.

## 4. The first count

Fix a **clock** `k >= 1`. For a starting rank j put

    A_i = i + floor((j + i s) / K)    (0 <= i <= k),

and let `tau_i = t_(r_i)` be the toll met at time i.

**Lemma 4.1 (the endpoint).** With `y_end` the normalized point of rank
`r_k`,

    2^(A_k) y_end = 3^k y_j - sum over i < k of 3^(k-1-i) 2^(A_i) tau_i.

*Proof.* By induction on k,
`2^k y_(j + k s)` is `3^k y_j` minus the sum of
`3^(k-1-i) 2^(i + q_i) tau_i` over `i < k`: this is trivial at `k = 0`,
and (3.2) at `i = k`, multiplied by `2^k`, gives the step. And
`y_(j + k s) = 2^(q_k) y_end`. ∎

This is Lemma 8.1 of L13505 with a minus sign before the sum.

**Cells.** As j runs over the ranks, `j + i s` runs over K consecutive
integers, so the floor `floor((j + i s) / K)` changes at most once, for
each `1 <= i <= k`. The test `r_i < M`, for each `0 <= i < k`, holds on
a cyclic interval of ranks and so changes at most twice. So the ranks
are cut into at most `3k + 1` intervals, the **cells**, on each of
which the k floors and the k tests are constant. A time i whose test
holds on a cell is an **available position** of the cell. At the other
times the toll is 2, by Lemma 3.3. Nothing in this paragraph depends on
the map.

**Lemma 4.2 (averaging).** Let `beta >= 0` and `gamma >= 0` be reals
such that every cell, with N ranks and b available positions, has
`log2 N <= beta + gamma b`. Then

    log2 K <= log2(3k + 1) + beta + gamma k M / K.

*Proof.* Let the cells have `N_c` ranks and `b_c` available positions.
The logarithm is concave, so the sum of `(N_c / K) log2(K / N_c)` is at
most the logarithm of the number of cells. Hence

    log2 K = sum of (N_c / K) (log2(K / N_c) + log2 N_c)
          <= log2(3k + 1) + beta + gamma * sum of (N_c / K) b_c.

The sum of `N_c b_c` counts the pairs (j, i) with `r_i < M`. For each i
there are M such j, because `j -> r_i` is a bijection. ∎

This is Lemma 8.2 of L13505, word for word.

**Lemma 4.3 (the first count).** Let `k_0 = ceil(log3(2z))`. Then:

- (i) `K <= (k_0 + 1) 2^(k_0)`;
- (ii) `k_0 eta < (27/8) k_0 (k_0 + 1) (2/3)^(k_0) <= 40/3`, and
  `k_0 eta < 1/2` if `z > 2^30`;
- (iii) `K < 2^17 (k_0 + 1) z^rho`; if `z > 2^30`, then
  `K < 13 (k_0 + 1) z^rho`; and if `z > 2^30` and `256 k_0 <= K`, then
  also `K < 7 (k_0 + 1) z^rho`.

*Proof.* Take the clock `k = k_0`, so `3^(k-1) < 2z <= 3^k`. By Lemma
4.1 the numbers `A_1, ..., A_k` and the tolls `tau_0, ..., tau_(k-1)`
determine `2^(A_k) y_end` modulo `3^k`, because `y_j` is an integer,
and so they determine `y_end` modulo `3^k`, because 2 is invertible
modulo `3^k`. `y_end` is an integer in `[2z, 4z)`, an interval of
length `2z <= 3^k`. So they determine `y_end`, hence `r_k`, hence j.

(i) The k floors alone cut the ranks into at most `k + 1` intervals,
and there are `2^k` strings of tolls.

(ii) By Lemma 2.1 (iii), `eta < K / ((3z - 1) ln 2)`. Here
`3z - 1 >= 8z/3`, because `z >= 3`; `1/z < 6/3^k`; and `1/ln 2 < 3/2`.
With (i),

    eta < 9K / (16 z) < 27 K / (8 * 3^k) <= (27/8) (k + 1) (2/3)^k.

Put `f(k) = (27/8) k (k + 1) (2/3)^k`. Then
`f(k + 1) / f(k) = 2 (k + 2) / (3k)`, which is above 1 for `k < 4`,
equal to 1 at `k = 4` and below 1 for `k > 4`. So f is largest at
`k = 4` and `k = 5`, where it is `40/3`, and it decreases from 5 on. If
`z > 2^30`, then `3^k >= 2z > 2^31 > 3^19`, so `k >= 20`, and
`f(k) <= f(20) < 1/2`.

(iii) On a cell with b available positions there are at most `2^b`
strings of tolls, and its ranks have the same floors, so by the first
paragraph it has at most `2^b` ranks. By Lemma 4.2 with `beta = 0` and
`gamma = 1`, and Lemma 3.3,

    log2 K <= log2(3k + 1) + k w + k eta + k/K.

Here `2^(k w) = 3^(k rho) < (6z)^rho`, because `3^(k-1) < 2z`, and
`6^rho < 6^(13/64) < 3/2`, because `2^77 < 3^51`. With
`3k + 1 < 3 (k + 1)`,

    K < (9/2) (k + 1) z^rho 2^(k eta + k/K).                       (4.1)

If `K <= k`, the first two bounds of (iii) hold trivially. Let `K > k`,
so `2^(k/K) < 2`. By (ii), `2^(k eta) < 2^(40/3)`, and
`9 * 2^(40/3) < 2^17` because `9^3 < 2^11`. If `z > 2^30`, then
`2^(k eta) < 2^(1/2)`, and `9 * 2^(1/2) < 13` because `162 < 169`. If
moreover `256 k <= K`, then `2^(k/K) <= 2^(1/256)`, and
`(9/2) 2^(1/2 + 1/256) < 7` because `2^129 * 9^256 < 14^256`. ∎

This is Lemma 8.3 of L13505. The first paragraph and (i) are the same.
In (ii) and (iii) the bound for eta has `3z - 1` in the place of `3z`,
which is why `z >= 3` is used, and the constants are derived afresh:
`2^17` stands where that lemma has `2^16`, and 13, for `z > 2^30`,
where it has `2^5` for `z >= 2^40`. The third bound of (iii) has no
counterpart there. It is needed in section 5, whose last comparison
would not close with 13.

## 5. The range of at most 2^8192 odd points

From here to the end of section 9 the fixed cycle is, in addition,
other than `{5, 7, 10}`. Its odd points are at most `5z/2`, so it is
not the cycle through 17 either. By
[[theory/g0_cycles/L14702_three_x_minus_one_cycle_floor/_index|L14702]]
(b) and (c), therefore,

    z > 2^30    and    K >= 31867.                                 (5.1)

**Proposition 5.1.** `K > 2^8192`.

Two proofs are given. The first, below, uses (5.1) and no computation.
The second, in section 9, uses a finite tree and does not use (5.1).
Sections 6 to 8 use the proposition and L14702 (a), and not (5.1).

*First proof.* Suppose `K <= 2^8192`, and write `h = log2 K`.

*Step 0.* By L14702 (a), `3z - 1 < 2^53 K^(31/6)`, so
`2z < 2^(54 + 31h/6)`. From `3^(k_0 - 1) < 2z` and `alpha > 19/12`:

    k_0 < 1 + (12/19) (54 + 31h/6) < 36 + 4h,

because `1 + 648/19 < 36` and `62/19 < 4`. The function
`K - 256 (36 + 4 log2 K)` increases for `K >= 1478`, because
`1478 ln 2 > 1024`, and at `K = 31867` it exceeds
`31867 - 256 * 96 > 0`, because `31867 < 2^15`. So `256 k_0 < K`, and
by (5.1) and Lemma 4.3 (iii),

    K < 7 (k_0 + 1) z^rho.                                         (5.2)

*Step 1.* By L14702 (a), `3z - 1 < 8230 K^2 / ln 2`, so
`z < (8230 / (3 ln 2) + 1/3) K^2 < 2^12 K^2`. Then
`3^(k_0 - 1) < 2z < 2^(13 + 2h)`, so

    k_0 + 1 < 2 + (12/19) (13 + 2h) = (194 + 24h) / 19.

And `z^rho < (2^12 K^2)^(13/64) = 2^(39/16) K^(13/32)`, with
`2^(39/16) < 11/2` because `2^55 < 11^16`. So (5.2) gives
`K < 7 ((194 + 24h)/19) (11/2) K^(13/32)`, that is

    2^(19 h / 32) < (77/38) (194 + 24h).

This is false at `h = 48` and from there on. So `K < 2^48`.

*Step 2.* By L14702 (a) again, `3z - 1 < 57 K^2 / ln 2`, so
`z < (57 / (3 ln 2) + 1/3) K^2 < 28 K^2`. Then
`3^(k_0 - 1) < 2z < 2^(6 + 2h)`, so

    k_0 + 1 < 2 + (12/19) (6 + 2h) = (110 + 24h) / 19.

And `z^rho < (28 K^2)^(13/64) < 2 K^(13/32)`, because `28^13 < 2^64`.
So (5.2) gives `K < 7 ((110 + 24h)/19) * 2 K^(13/32)`, that is

    2^(19 h / 32) < (14/19) (110 + 24h).

This is false at `h = 71/5` and from there on. So `K < 2^(71/5)`, which
is below 18821, because `2^71 < 18821^5`. This contradicts
`K >= 31867`. ∎

In each step the left side grows faster than the right from the named
point on: the derivative of the logarithm of the left side is
`(19/32) ln 2`, and that of the right side is `24 / (194 + 24h)` or
`24 / (110 + 24h)`, which is smaller there and decreases.

This replaces Proposition 9.1 of L13505, whose three steps end at a
finite tree. Steps 1 and 2 are its steps 1 and 2 with the constants of
Lemma 4.3 and with `alpha > 19/12` in the bound for `k_0`. Its step 3
is not needed, because step 2 ends below the floor 31867 for K.

## 6. Convexity of the normalized points

By Proposition 5.1, `K > 2^8192`. Write `h = log2 K`, so `h > 8192`.

**Lemma 6.1 (the height).** `K^4 < z < 2^53 K^(31/6)`.

*Proof.* The upper bound is L14702 (a), since `z <= 3z - 1`. Suppose
`z <= K^4`. Then `3^(k_0 - 1) < 2z <= 2^(1 + 4h)`, so
`k_0 + 1 < 3 + 4h`, and Lemma 4.3 (iii) with `rho < 13/64` gives
`K < 2^17 (3 + 4h) K^(13/16)`, that is
`2^(3h/16) < 2^17 (3 + 4h)`. This is false at `h = 8192` and from there
on. ∎

This is Lemma 10.1 of L13505, with `2^17` in the place of `2^16` and
with L14702 (a) in the place of clause (b) of L13505.

**Lemma 6.2 (convexity).** `y_(j+2) - 2 y_(j+1) + y_j > 0` for
`0 <= j <= K - 3`. So the gaps `y_(j+1) - y_j` strictly increase.

*Proof.* Put `G_j = 2z * 2^(j/K)`. By Lemma 3.2,
`y_j = G_j exp(eps_j)` with `|eps_j| <= eta ln 2 = Delta`, and by Lemma
2.1 (iii), with `3z - 1 >= 8z/3` and Lemma 6.1,
`Delta < 3K / (8z) < 1/2`. Since `|exp(u) - 1| < 2 |u|` for
`0 < |u| <= 1/2`, and `G_j < 4z`,

    |y_j - G_j| < 8 z Delta < 3K.

The second difference of the `G_j` is `G_j (2^(1/K) - 1)^2`, which is
at least `2z (ln 2 / K)^2 > z / (2 K^2)`. The second difference of the
errors is at most `4 * 3K` in absolute value. And
`z / (2 K^2) > K^2 / 2 > 12 K`. ∎

This is Lemma 10.2 of L13505. Here the errors `eps_j` may have either
sign, and the bound `3K` takes the place of `8K/3`.

## 7. Two bounds on equal pair sums

Two lemmas of the
[[theory/g0_cycles/L13505_cycle_spread_five_halves/_proof|proof of L13505]]
are used as they are printed there, with their proofs. No map and no
cycle occurs in either.

**Lemma 11.1 of L13505 (convex lists).** Let
`a_0 < a_1 < ... < a_(N-1)` be reals whose gaps `a_(i+1) - a_i`
strictly increase. Then the ordered quadruples of indices with
`a_(i_1) + a_(i_2) = a_(i_3) + a_(i_4)` number at most `64 N^(5/2)`.

**Lemma 11.2 of L13505 (the cube).** Let `b >= 0` and let
`V_1, ..., V_4` be independent random vectors in `{0, 1}^b` with one
common law. Then `P(V_1 + V_2 = V_3 + V_4) >= (3/8)^b`, where the sums
are taken in `Z^b`. Nothing is assumed about how the coordinates of
one vector depend on each other.

## 8. The second count, and the end of the proof

Take the clock `k = ceil(log3(4z))`, so `3^(k-1) < 4z <= 3^k`, and its
cells. Put

    c = (2/3) log2(8/3) = 2 - 2 alpha / 3,    sigma = c rho.

From `alpha > 19/12`: `c < 17/18`. So
`sigma < (17/18)(13/64) < 24/125`, because `221 * 125 < 1152 * 24`.

**Lemma 8.1.** A cell with N ranks and b available positions has
`log2 N <= 4 + c b`.

*Proof.* The floor `q_k` is constant on the cell, so the ending ranks
`r_k = j + k s - q_k K` are N consecutive integers. The endpoints of
the cell are therefore N consecutive terms of the list
`y_0, ..., y_(K-1)`, and their gaps strictly increase, by Lemma 6.2.

Draw four starting ranks from the cell, independently and uniformly.
Each has its string of tolls at the b available positions; at the other
positions its tolls are 2. The four strings are independent with one
common law on `{1, 2}^b`. By Lemma 11.2 of L13505, applied to the
strings with 1 subtracted from every toll, with probability at least
`(3/8)^b` the first two strings have the same sum as the last two. Then
`tau_i^(1) + tau_i^(2) = tau_i^(3) + tau_i^(4)` at every time `i < k`.
The four ranks have the same `A_i`. So by Lemma 4.1,

    2^(A_k) (y_end^(1) + y_end^(2) - y_end^(3) - y_end^(4))
        = 3^k (y^(1) + y^(2) - y^(3) - y^(4)),

where the `y^(.)` are the four starting points, which are integers. So
the two sums of endpoints are congruent modulo `3^k`, because 2 is
invertible modulo `3^k`. Both are integers in `[4z, 8z)`, an interval
of length `4z <= 3^k`. So they are equal.

The map from starting rank to endpoint is injective, so the four
endpoints are independent and uniform on the N endpoints of the cell.
By Lemma 11.1 of L13505 their two sums are equal with probability at
most `64 N^(5/2) / N^4`. Hence `(3/8)^b <= 64 N^(-3/2)`, that is
`log2 N <= 4 + (2/3) log2(8/3) b`. ∎

This is Lemma 12.1 of L13505. The sums of tolls enter Lemma 4.1 with a
minus sign and cancel as before. This step, like the first paragraph
of the proof of Lemma 4.3, uses that the cycle consists of integers:
two sums of rationals with a common denominator can be congruent
modulo `3^k`, lie in the same interval, and differ.

**Proposition 8.2 (the second count).** `K < 2^9 (k + 1) z^sigma`.

*Proof.* By Lemmas 8.1 and 4.2, with `3k + 1 <= 4 (k + 1)`,

    K <= 64 (k + 1) 2^(c k M / K),

and by Lemma 3.3, `k M / K <= k w + k eta + k/K`. By Lemma 6.1,
`log2 z < 53 + 31h/6`. From `3^(k-1) < 4z`:
`k + 1 < 2 + (2 + log2 z) / alpha < 4 + log2 z < 57 + 6h < K`. So
`k/K < 1`. And `eta < K / ((3z - 1) ln 2) < K/z`, because
`3z - 1 >= 8z/3` and `ln 2 > 2/3`; so `k eta < K^2 / z < 1`, by Lemma
6.1. Since `c < 1`,

    2^(c k M / K) < 4 * 2^(c k w) = 4 * 3^(k sigma) < 4 (12 z)^sigma,

and `12^sigma < 12^(24/125) < 2`, because `12^24 < 2^125`. ∎

This is Proposition 12.2 of L13505; only the bound for eta differs.

*End of the proof of clause (a).* By Proposition 8.2 and the bounds on
`k + 1` and z just used,

    K < 2^9 (57 + 6h) (2^53 K^(31/6))^(24/125)
      < 2^20 (57 + 6h) K^(124/125),

because `9 + 53 * 24/125 < 20`. That is `2^(h/125) < 2^20 (57 + 6h)`.
It is false at `h = 8192` and from there on. This contradiction shows
that no cycle other than `{1}` and `{5, 7, 10}` has all its odd points
at most `5z/2`. ∎

## 9. A second proof of Proposition 5.1, by a finite tree

This proof uses Lemma 4.3 and L14702 (a). It does not use (5.1), that
is, it does not use L14702 (b) or (c), and nothing of sections 6 to 8.

*Second proof of Proposition 5.1.* Suppose `K <= 2^8192`, and write
`h = log2 K`.

*Step 1.* As in step 1 of the first proof, `z < 2^12 K^2`,
`k_0 + 1 < (194 + 24h)/19` and `z^rho < (11/2) K^(13/32)`. The first
bound of Lemma 4.3 (iii) gives
`K < 2^17 ((194 + 24h)/19) (11/2) K^(13/32)`, that is

    2^(19 h / 32) < 2^16 * 11 (194 + 24h) / 19.

This is false at `h = 48` and from there on. So `K < 2^48`.

*Step 2.* As in step 2 of the first proof, `z < 28 K^2`,
`k_0 + 1 < (110 + 24h)/19` and `z^rho < 2 K^(13/32)`. Suppose
`z > 2^30`. Then the second bound of Lemma 4.3 (iii) gives
`K < 13 ((110 + 24h)/19) * 2 K^(13/32)`, that is

    2^(19 h / 32) < (26/19) (110 + 24h).

This is false at `h = 16` and from there on. So `K < 2^16`, and
`z < 28 * 2^32 < 2^37`. If `z <= 2^30`, then `z < 2^37` as well.

*Step 3.* Consider any odd integer `z' >= 3` and the path
`x_0 = z'`, `x_(i+1) = (3 x_i - 1) / 2^(v2(3 x_i - 1))`. Say that it is
**confined for d steps** when `z' <= x_i <= 5z'/2` for `0 <= i <= d`.
Then each of its first d exponents is 1 or 2, because
`3 x_i - 1 <= 15 z'/2 - 1 < 8 z'` and `x_(i+1) >= z'`. For a word of d
exponents in `{1, 2}`, with partial sums `E_i` and sum `E = E_d`, the
i-th point of a path with these exponents is
`x_i = (3^i z' + c_i) / 2^(E_i)`, where `c_0 = 0` and
`c_(i+1) = 3 c_i - 2^(E_i)`. The path of `z'` has these exponents
exactly when every `x_i` with `1 <= i <= d` is an odd integer. That
holds exactly when `3^d z' + c_d = 2^E (mod 2^(E+1))`. Indeed this
congruence says that `x_d` is an odd integer, and it implies the same
congruence for the word without its last exponent. To see this, write
`E'` for `E_(d-1)` and `u = 3^(d-1) z' + c_(d-1)`, so that
`3^d z' + c_d = 3u - 2^(E')`. The number `2^E` vanishes modulo
`2^(E' + 1)`, so `3u = 2^(E') (mod 2^(E' + 1))`. Then u is an odd
multiple of `2^(E')`, and every odd multiple of `2^(E')` is congruent
to `2^(E')` modulo `2^(E' + 1)`. The two inequalities
`z' <= x_i <= 5z'/2` are linear in `z'`. So the `z'`
whose path has these exponents and is confined for d steps are the
integers of one residue class modulo `2^(E+1)` in an interval, both of
which are computed from the word.

**Certificate.** Among the odd `z'` with `3 <= z' < 2^53`, only
`z' = 5` has a path confined for 42 steps. The evidence walks the tree
of words level by level, and keeps a word when its set meets
`[3, 2^53)`; at depth 42 one word is kept, and its set is `{5}`. For
`3 <= z' < 2^37` the same holds from depth 30.

The path of z runs around the cycle for ever, and by the hypothesis of
section 3 it is confined for every d. With `3 <= z < 2^37` this gives
`z = 5`, and the cycle is `{5, 7, 10}`, which section 5 excludes. ∎

Steps 1 and 2 are those of Proposition 9.1 of L13505 with the constants
of Lemma 4.3, and step 3 is its step 3 for the map `3x - 1`. There the
tree is empty at depth 41. Here it cannot become empty, because the
path of 5 is confined for ever, and the certificate says that it is the
only such path. The proof needs the tree below `2^37` only; the
evidence runs it below `2^53`, the range of the tree of L13505.

## 10. Clause (b)

Let T be the shortcut map of clause (b), taken on all nonzero integers.
For a positive integer x, `T(-x) = -x/2 = -U(x)` when x is even, and
`T(-x) = (-3x + 1)/2 = -U(x)` when x is odd. So `x -> -x` carries the
cycles of U onto the cycles of T in the negative integers. It carries
the least element z to the greatest element `-z`, odd elements to odd
elements, an odd element above `5z/2` to one below `-5z/2`, and the
cycles `{1}` and `{5, 7, 10}` to `{-1}` and `{-5, -7, -10}`. So clause
(b) is clause (a). ∎

## 11. What the proof does not give

These remarks are not part of the claim.

**What each proof of Proposition 5.1 rests on.** The first proof rests
on the three clauses of L14702, and so on its two finite computations:
the scan of the odd starts below `2^30` and the search among the
convergents of alpha with denominator below 33413. Its step 2 ends at
`K < 2^(71/5)`, below 18821, against the floor 31867; at `K = 31867`
the left side of its comparison is above 471 and the right side below
347. With 13 in the place of 7 the comparison would hold at
`K = 31867`, so the third bound of Lemma 4.3 (iii) is needed there. The
second proof rests on L14702 (a) and on the tree below `2^37`. With
L14702 (b) and without (c), step 2 of section 9 would leave the tree
only the range `2^30 < z' < 2^37`.

**The cycle through 5.** The cycle `{5, 7, 10}` satisfies the
hypothesis of sections 3 and 4. So those sections alone exclude
nothing, and the exclusion enters through (5.1) or through the tree.

**No wider band is claimed.** For a band `[z, R z]` with
`5/2 <= R < 4`, the last comparison of section 8 would have the
exponent `c log3(R/2)`, and it needs that exponent times `31/6` to be
below 1, which holds only for R below about 2.5056, as for `3x + 1`.
That comparison is made above `2^8192`, where the floors of L14702 do
not help. The comparisons of sections 5, 6 and 9 are made here for
`R = 5/2` only.

**Integers are needed.** The exponents 1, 1, 2, 2, 1, 2, 2, 1, 1, 2,
2, 2 give a rational cycle of 12 odd points with denominator
`3^12 - 2^19 = 7153`. Its least point is `1416233/7153` and its
greatest `3366799/7153`, which is below `5z/2`; its normalized list is
strictly convex and its ranks rotate. At the clock 6, where
`3^5 < 2z <= 3^6`, two of its starting ranks lie in one cell with the
same tolls and have different endpoints. The first paragraph of the
proof of Lemma 4.3 fails for it at the passage from a congruence to an
equality.

**No exclusion of cycles.** Clause (a) forces one odd point above
`5z/2`. It does not bound the largest odd point from above, it does
not bound K, and it says nothing more about a cycle that has such a
point; in the cycle through 17 the ratio is `91/17`.
