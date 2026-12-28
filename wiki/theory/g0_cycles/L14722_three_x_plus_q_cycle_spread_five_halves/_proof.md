---
name: theory/g0_cycles/L14722_three_x_plus_q_cycle_spread_five_halves/_proof
desc: |
  Proof of the spread theorem for the cycles of 3x + q: the reduction to
  primitive cycles, a count of confined words that needs no order, the
  order of the normalized points and the tight pairs that can break it,
  the range above 2^8192 odd points by clusters and a pair-sum bound for
  clustered convex lists, a backward tree that excludes tight pairs for
  |q| <= 2000 and cannot for every q, the tree of least elements and the
  list of 80 cycles, and what the proof does not give.
tags: []
sources: []
created: 2026-12-26T13:48:14Z
updated: 2026-12-27T06:01:38Z
---

# theory/g0_cycles/L14722_three_x_plus_q_cycle_spread_five_halves/_proof

[[theory/g0_cycles/L14722_three_x_plus_q_cycle_spread_five_halves/_index|..]]

***

Proof of [the claim](_index.md). The plan is that of the
[[theory/g0_cycles/L14721_three_x_minus_one_cycle_spread_five_halves/_proof|proof of L14721]],
which treats `3x - 1`, and of sections 7 to 12 of the
[[theory/g0_cycles/L13505_cycle_spread_five_halves/_proof|proof of L13505]],
which treats `3x + 1`. Every step is proved here for `3x + q`, with its
dependence on q, and each lemma that has a counterpart in the proof of
L14721 names it and says what differs. Three things have no
counterpart there: the count of section 3, which needs no order of the
points; the tight pairs of sections 4 and 7, which do not exist for
`|q| = 1`; and the clusters of section 6, which rank the points by the
time at which the map meets them. Section 2 proves clause (a), section
3 clause (b), section 6 clause (c), whose last sentence is in Lemma
4.2, and sections 4, 5, 7 and 8 clause (d). Section 9 reads the theorem
at `q = 1` and `q = -1`, and section 10 says what the proof does not
give.

**What the proof uses.**

- *Two clauses of statements.* Clause (d) of
  [[theory/g0_cycles/L14701_rational_cycles_of_either_sign/_index|L14701]],
  as stated on its card: three ceilings for the least element of a
  cycle of `3y + c`. It enters sections 3, 6 and 8. And clause (b) of
  [[theory/g0_cycles/L14700_two_sided_log_bound/_index|L14700]], as
  stated on its card: a lower bound for `|n ln 2 - K ln 3|` at all
  integers n and `K >= 1`. It enters Lemma 6.4.
- *One lemma of a proof.* Lemma 11.2 of the proof of L13505. It is
  about random vectors, no map occurs in it, and it is not part of the
  statement of L13505. Section 6 repeats its statement. Lemma 6.5
  repeats the proof of Lemma 11.1 of that page for another kind of
  list and does not use its statement.
- *Two finite computations,* marked **Certificate** in sections 7 and
  8, which the [evidence](evidence/_index.md) reruns. Both belong to
  clause (d) only. Clauses (a), (b) and (c) use no computation beyond
  comparisons of numbers. The six cycles computed at the end of
  section 7 are used by no clause.

## 1. Conventions

Throughout, q is an odd integer prime to 3, positive or negative, and
`L = log2 |q|`. On the positive integers, `U(x) = x/2` for even x and
`U(x) = (3x + q)/2` for odd x; the map depends on q, which is fixed in
each statement. A **cycle** is a finite set of positive integers that U
permutes cyclically, so every value of U on a cycle is positive. For a
cycle, z is its least element, K the number of its odd elements, which
are called its **odd points**, and n the number of its elements. The
**successor** of an odd point is the next odd point that U meets.

A cycle is **narrow** when all its odd points are at most `5z/2`, and
**primitive** when all its elements are prime to q. A **tight pair** is
an ordered pair `(x, x')` of odd points of one cycle with

    x' = 2x + c,    c q > 0,    3 |c| < |q|.

The integer c is odd, because `x'` is. There is no tight pair when
`|q| = 1`.

`ln` is the natural logarithm, `log2` and `log3` are logarithms to base
2 and 3, and `alpha = log2 3`. For a cycle put

    Lambda = n ln 2 - K ln 3,    eta = |Lambda| / ln 2 = |n - K alpha|,

and `h = log2 K`. Put `w = log2(5/4)` and `rho = log3(5/4)`. Two
comparisons are used throughout: `alpha > 19/12`, because
`3^12 > 2^19`, and `rho < 13/64`, because `5^64 < 4^64 * 3^13`.

**Clause (a).** `gcd(x, q)` is the same at every element x of a cycle.
The narrow cycles of `U_q` are the sets `g C`, where g is a positive
divisor of q and C a narrow primitive cycle of `U_(q/g)`, each cycle
once, and C and `g C` have the same K.

**Clause (b).** A narrow cycle with `K <= 2^8192` has `K < 2^33 |q|`.

**Clause (c).** For every q, no narrow cycle of `U_q` has
`K > 2^8192` and `K >= |q|^64`. Hence every narrow cycle of `U_q` has
`K < max(2^33 |q|, |q|^64)` and `z < 2^53 |q| K^(31/6)`, the narrow
cycles of each `U_q` are finitely many, and `K < 2^33 |q|` when
`|q| <= 2^128`. A narrow cycle with `z > |q|` and no tight pair has
`gcd(n, K) = 1`.

**Clause (d).** For `|q| <= 2000` the narrow primitive cycles of `U_q`
are exactly the 80 cycles of the table in section 8.

## 2. The cycle identities and the reduction

**Lemma 2.1.** Let a cycle be given.

- (i) z is odd.
- (ii) Let `x_0, ..., x_(K-1)` be the odd points in the order in which U
  meets them, with `x_K = x_0`, and `e_i = v2(3 x_i + q)`. Then
  `2^(e_i) x_(i+1) = 3 x_i + q` and `e_0 + ... + e_(K-1) = n`.
- (iii) `2^n / 3^K` is the product of the `1 + q/(3 x_i)`. So Lambda
  has the sign of q, and if `3z > |q|` then
  `|Lambda| < K |q| / (3z - |q|)`.
- (iv) If `z >= 3 |q|`, then `|Lambda| < 3 K |q| / (8z)` and
  `eta < 9 K |q| / (16 z)`.

*Proof.* (i) `U(x) < x` for even x, so the least element is odd. (ii)
From an odd x, U gives `(3x + q)/2` and then halves until the value is
odd; that takes `v2(3x + q)` steps in all and ends at
`(3x + q) / 2^(v2(3x + q))`. The steps of one lap number n. (iii) The
product of the equations of (ii) is the product formula. Each factor
`1 + q/(3 x_i)` equals `2^(e_i) x_(i+1) / (3 x_i)`, which is positive,
and it is above 1 for `q > 0` and below 1 for `q < 0`. For a real u
with `0 < |u| < 1`, `|ln(1 + u)| <= -ln(1 - |u|) < |u| / (1 - |u|)`. At
`u = q/(3 x_i)` the right side is `|q| / (3 x_i - |q|)`, which is at
most `|q| / (3z - |q|)`. (iv) If `z >= 3|q|`, then
`3z - |q| >= 8z/3`, and `1/ln 2 < 3/2`. ∎

This is Lemma 2.1 of L14721 with q in the place of `-1`. There Lambda
is negative and its absolute value is called Delta.

**Lemma 2.2 (clause (a)).** Let d be a positive divisor of q.

- (i) For every positive integer x, d divides x if and only if d
  divides `U(x)`. So `gcd(x, q)` is the same at every element of a
  cycle.
- (ii) If C is a cycle of `U_(q/d)`, then `d C` is a cycle of `U_q`.
  If C' is a cycle of `U_q` and `d = gcd(x, q)` on it, then `C'/d` is
  a primitive cycle of `U_(q/d)`.
- (iii) C and `d C` have the same number of odd points, and one is
  narrow exactly when the other is.

*Proof.* (i) d is odd and prime to 3, because q is. For even x, d
divides x exactly when it divides `x/2`. For odd x, `2 U(x) = 3x + q`;
since d divides q and is prime to 6, d divides `U(x)` exactly when it
divides `3x`, that is, x. (ii) and (iii) Since d is odd, `d x` has the
parity of x, and `U_q(d x) = d U_(q/d)(x)` in both cases. The offset
`q/d` is again odd and prime to 3. On C', every element is `d x` with
`gcd(x, q/d) = 1`. Multiplication by d preserves order, parity and
ratios. ∎

So the narrow cycles of `U_q` are the `g C` of clause (a). The divisor
g is `gcd(x, q)` for any element x of `g C`, so each cycle arises once.

**Cycles with one odd point.** If `K = 1`, then (ii) reads
`(2^n - 3) z = q`. On a primitive cycle `z = 1`, so `q = 2^n - 3` and
the cycle is `{1, 2^(n-1), ..., 2}`; its only odd point is 1, and it is
narrow. This is the cycle through 1 of the table, which occurs for
`q = -1, 1, 5, 13, 29, 61, 125, 253, 509, 1021`.

## 3. A count that needs no order

For a real z, a real u and e in `{1, 2}` put `F_e(u) = (3u + q)/2^e`.
A **confined real path** of length k with the word `(e_0, ..., e_(k-1))`
is a sequence of reals `u_0, ..., u_k` in `[z, 5z/2]` with
`u_(i+1) = F_(e_i)(u_i)`.

**Lemma 3.1 (the crude count).** Let a narrow cycle have `z > 4|q|`,
and let `k >= 0` be an integer with `3^k > 3z/2`. Then:

- (i) every exponent `e_i` of Lemma 2.1 is 1 or 2;
- (ii) distinct odd points have distinct words of their first k
  exponents;
- (iii) `K <= (k + 1) 2^((k + 1)/2)`.

*Proof.* (i) For an odd point x with successor x',
`2^e x' = 3x + q <= 15z/2 + |q| < 8z` and `x' >= z`, so `2^e < 8`.

(ii) Let `x_0` be an odd point with successors `x_1, ..., x_k` and
exponents `e_0, ..., e_(k-1)`, and let `E_i` be the sum of the first i
exponents. By induction on i,

    2^(E_i) x_i = 3^i x_0 + q B_i,    B_0 = 0,  B_(i+1) = 3 B_i + 2^(E_i),

where the integers `B_i` depend only on the word. So the word fixes
`2^(E_k) x_k` modulo `3^k`, and it fixes `x_k` modulo `3^k`, because 2
is invertible modulo `3^k`. Two integers of `[z, 5z/2]` differ by less
than `3z/2 < 3^k`. So the word fixes `x_k`, and `x_0` is the odd point
k successor steps before `x_k`.

(iii) By (i) and (ii), K is at most the number of words of length k
that have a confined real path with this z. Fix such a word. Each `u_i`
is an increasing affine function of `u_0`, so the starting points of
its confined paths form a closed interval, the intersection of the
intervals on which `z <= u_i <= 5z/2`. Take the path from the left end
of that interval. One of its conditions `u_l >= z` holds with equality,
for some `0 <= l <= k`.

If `l >= 1`, then `u_(l-1) = (2^(e_(l-1)) z - q)/3`. With the exponent
1 this is `(2z - q)/3 < z`, because `|q| < z`. So `e_(l-1) = 2` and
`u_(l-1) = P`, where `P = (4z - q)/3`. So the word is fixed by l, by
the word of a confined path of length `k - l` that starts at z, and,
when `l >= 1`, by the word of a confined path of length `l - 1` that
ends at P.

*Forward words.* From a point u both exponents keep the next point in
`[z, 5z/2]` only if `F_2(u) >= z` and `F_1(u) <= 5z/2`, that is, only
if u lies in `[P, Q]` with `Q = (5z - q)/3`. For such u, `F_1(u)` lies
in `[2z, 5z/2]`, which is above Q because `|q| < z`; and `F_2(u)` lies
in `[z, 5z/4]`, which is below P because `4q < z`. A point above Q has
at most the exponent 2, and a point below P at most the exponent 1. So
after a step with two choices, each of the two next points has at most
one choice. Let `f(m)` be the largest number of words of confined
paths of length m from one point. Then `f(0) = 1`, `f(1) <= 2` and
`f(m) <= max(f(m - 1), 2 f(m - 2))` for `m >= 2`, so
`f(m) <= 2^ceil(m/2)`.

*Backward words.* A point v has the two possible predecessors
`(2v - q)/3` and `(4v - q)/3`. Both lie in `[z, 5z/2]` only if v lies
in `[P', Q']` with `P' = (3z + q)/2` and `Q' = (15z + 2q)/8`. For such
v the first predecessor lies in `[z, (15z - 2q)/12]`, which is below
`P'` because `-8q < 3z`; the second lies in `[2z + q/3, 5z/2]`, which
is above `Q'` because `-2q < 3z`. A point below `P'` has at most the
second predecessor in the band, and a point above `Q'` at most the
first. So the same recursion holds, and the words of confined paths of
length m that end at one point number at most `2^ceil(m/2)`.

Adding up over l, and using `ceil(a/2) + ceil(b/2) <= (a + b + 2)/2`,

    K <= 2^ceil(k/2) + sum over 1 <= l <= k of
             2^(ceil((k - l)/2) + ceil((l - 1)/2))
      <= (k + 1) 2^((k + 1)/2).  ∎

Part (ii) is the first paragraph of the proof of Lemma 4.3 of L14721,
read on exponents instead of tolls. Part (iii) has no counterpart
there. It replaces the bound `K <= (k_0 + 1) 2^(k_0)` of Lemma 4.3 (i)
of L14721, which is proved through the rotation of the ranks. For
`|q| >= 3` the ranks need not rotate (section 4), and this lemma does
not use them.

**The ceilings.** Let a cycle of `U_q` be given.
[[theory/g0_cycles/L14701_rational_cycles_of_either_sign/_index|L14701]]
(d), with `c = q` and positive elements, bounds `3z` when `q > 0` and
`3z - |q|` when `q < 0`. Since `K >= 1`, in both cases

    z < 2^53 |q| K^(31/6),                                         (3.1)
    z < (8230/(3 ln 2) + 1/3) |q| K^2 < 2^12 |q| K^2,              (3.2)
    z < (57/(3 ln 2) + 1/3) |q| K^2 < 28 |q| K^2,                  (3.3)

where (3.1) holds for every K, (3.2) for `K <= 2^8192` and (3.3) for
`K <= 2^48`.

**Proposition 3.2 (clause (b)).** A narrow cycle with `K <= 2^8192`
has `K < 2^33 |q|`.

*Proof.* The odd integers of `[z, 5z/2]` number at most `3z/4 + 1`. So
if `z <= 4|q|`, then `K <= 3|q| + 1 < 2^33 |q|`. Let `z > 4|q|`, and
let `k_0 = ceil(log3(2z))`, so that `3^(k_0 - 1) < 2z <= 3^(k_0)`. Then
`3^(k_0) > 3z/2`, and Lemma 3.1 gives
`K <= (k_0 + 1) 2^((k_0 + 1)/2)`. By (3.2), `2z < 2^(13 + L + 2h)`.
From `alpha > 19/12`,

    k_0 + 1 < 2 + (12/19)(13 + L + 2h) = (194 + 12 L + 24 h)/19,
    (k_0 + 1)/2 < 1 + (6/19)(13 + L + 2h) = (97 + 6 L + 12 h)/19.

So `2^h < ((194 + 12 L + 24 h)/19) 2^((97 + 6 L + 12 h)/19)`, that is

    2^((7 h - 97 - 6 L)/19) < (194 + 12 L + 24 h)/19.              (3.4)

Suppose `h >= 33 + L`, and write `h = 33 + L + t` with `t >= 0` and
`v = L + 7t`. The left side of (3.4) is `2^((134 + v)/19)`, and the
right side is `(986 + 36 L + 24 t)/19 <= (986 + 36 v)/19`. At `v = 0`
the left side is at least 54, because `2^134 >= 54^19`, and the right
side is below 52. The derivative of the left side in v is at least
`54 (ln 2)/19 > 36/19`, the derivative of the bound for the right
side. So (3.4) is false for every `v >= 0`. Hence `h < 33 + L`. ∎

## 4. The order of the normalized points

From here to the end of section 5, a **narrow cycle with `z > |q|`**
is fixed.

**Normalized points.** For an odd point x put `t = 2` if `x < 2z` and
`t = 1` otherwise, and `y = t x`. Then y is an integer in `[2z, 4z)`,
and x is the odd part of y, so distinct odd points have distinct y.
List them as `y_0 < y_1 < ... < y_(K-1)`. The **rank** of an odd point
is the index of its y, and `t_j` is the **toll** of the point of rank
j. The point z has `y_0 = 2z`. Extend the list by `y_(j+K) = 2 y_j` for
all `j >= 0`. Put

    g_j = 3 y_j + q t_j  (0 <= j < K),    g_K = 2 g_0 = 12z + 4q.

**Lemma 4.1 (the order).** `g_0 < g_1 < ... < g_(K-1) < g_K` if and
only if the cycle has no tight pair.

*Proof.* In each case below an inequality `3|c| <= |q|` is found, and
it is strict because 3 does not divide q.

*If the order fails, there is a tight pair.* Let j be an index with
`g_(j+1) <= g_j`. First let `j + 1 < K`, and let x and x' be the points
of ranks j and `j + 1`. Then
`g_(j+1) - g_j = 3 (y_(j+1) - y_j) + q (t_(j+1) - t_j)`, and the first
term is positive. So the tolls differ. If they are 2 and 1, then
`y_j = 2x`, `y_(j+1) = x'` and `3 (x' - 2x) <= q`: with
`c = x' - 2x > 0` this is `3c < q`, and `(x, x')` is a tight pair. If
they are 1 and 2, then `y_j = x`, `y_(j+1) = 2x'` and
`3 (2x' - x) <= -q`: with `c = x - 2x' < 0` this is `3|c| < |q|` and
`q < 0`, and `(x', x)` is a tight pair. Now let `j + 1 = K`, and let x
be the point of rank `K - 1`. If its toll is 1, then
`g_(K-1) = 3x + q <= 15z/2 + q`, and `g_K - g_(K-1) >= 9z/2 + 3q > 0`,
because `z > |q|`. So its toll is 2, `g_(K-1) = 6x + 2q`, and
`g_K - g_(K-1) = 6 (2z - x) + 2q <= 0`: with `c = x - 2z < 0` this is
`3|c| < |q|` and `q < 0`, and `(z, x)` is a tight pair.

*If there is a tight pair, the order fails.* Let `x' = 2x + c` be one.
Let `q > 0`. Then `2x < x' <= 5z/2`, so x has toll 2, and
`x' > 2x >= 2z`, so `x'` has toll 1. The normalized points are `2x`
and `2x + c`, in this order, and the second g minus the first is
`3c - q < 0`. Let `q < 0`. Then `2x = x' + |c| < 5z/2 + z/3`, so x has
toll 2 and normalized point `x' + |c|`. If `x' >= 2z`, then `x'` has
toll 1 and the smaller normalized point, and the g of x minus the g of
x' is `3|c| + q < 0`. If `x' < 2z`, then `x'` has toll 2, and its g is
`6x' + 2q = 12x - 6|c| + 2q`, which exceeds `g_K = 12z + 4q` by
`12 (x - z) - 6|c| + 2|q| > 0`. ∎

For `|q| = 1` there is no tight pair, and the lemma gives the order
that the proofs of L13505 and L14721 obtain from `y_(j+1) >= y_j + 1`.
For `|q| >= 3` the order can fail: the cycle of `U_(-17)` with the odd
points 73, 101, 143, 103 has `z = 73 > 17` and the tight pair
`(73, 143)`, with `143 = 2 * 73 - 3`.

**Lemma 4.2 (rotation).** Suppose the cycle has no tight pair. Then
there is an integer s such that the successor of the odd point of rank
j has rank `(j + s) mod K`, and

    2 y_(j+s) = 3 y_j + q t_j    (0 <= j < K).                     (4.1)

Moreover `s = n - K` and `gcd(s, K) = 1`.

*Proof.* Let x be an odd point with successor
`x' = (3x + q) / 2^e`, and let `y, t` and `y', t'` belong to them. Put
`g = 3y + q t = t (3x + q)`. Then `g / y' = t 2^e / t'` is a power of
2. From `2z <= y < 4z` and `1 <= t <= 2`:
`6z - 2|q| <= g < 12z + 2|q|`. With `2z <= y' < 4z` and `z > |q|` this
gives `1 < g / y' < 8`. So `g / y'` is 2 or 4, and

    y' = g/2 if g < 8z,    y' = g/4 if g >= 8z.

By Lemma 4.1 the `g_j` strictly increase. Let s be the number of
`j < K` with `g_j >= 8z`; they are the last s ranks. Their images
`g_j / 4` increase with j and are at most `g_(K-1)/4`. The images
`g_j / 2` of the other ranks increase with j and are at least
`g_0 / 2 = g_K / 4 > g_(K-1)/4`, again by Lemma 4.1. So every image of
the first kind is below every image of the second kind. The K images
are the normalized points of the K odd points. So the image of rank j
has rank `j + s - K` when `j >= K - s` and rank `j + s` otherwise, and
in both cases `2 y_(j+s) = g_j` by the extension.

The successor map permutes the K odd points in one cycle, so
`j -> (j + s) mod K` is one cycle, and `gcd(s, K) = 1`. On an edge,
`2^e = (g / y') (t' / t)`. Around the cycle the factors `t' / t` cancel
and the factors `g / y'` multiply to `2^(K-s) 4^s`. So `n = K + s`. ∎

Conversely, suppose that the successor adds a fixed residue to the
ranks. Since `y_j / t_j > |q|`, we have `y_j < g_j / 2 < 2 y_j`.
The point `g_j / 2` is a power of two times the normalized successor,
so in the extended order it is `y_(j+s)` for some `0 < s < K`.
Its residue shift fixes s uniquely, independently of j. The `g_j`
therefore strictly increase through `g_K = 2 g_0`. By Lemma 4.1
there is no tight pair.

This is Lemma 3.1 of L14721 with `3y + q t` in the place of `3y - t`.
There the order of the `g_j` is automatic. Here it is Lemma 4.1, and
it needs the absence of a tight pair. The comparison of the two kinds
of images uses the last inequality `g_(K-1) < g_K` of that lemma.
Since `n = K + s`, the lemma gives `gcd(n, K) = 1`: this is the last
sentence of clause (c).

**From here to the end of section 5 the cycle has no tight pair.** For
a starting rank j and `i >= 0` write `a_i = floor((j + i s) / K)` and
`r_i = (j + i s) mod K`, so that the point after i steps has rank `r_i`
and `y_(j + i s) = 2^(a_i) y_(r_i)`. Multiplying (4.1) at rank `r_i` by
`2^(a_i)`:

    2 y_(j + (i+1) s) = 3 y_(j + i s) + q 2^(a_i) t_(r_i).         (4.2)

**Lemma 4.3 (positions).** For `0 <= j < K`,
`|log2(y_j / (2z)) - j/K| <= eta`.

*Proof.* Start at rank 0 and let `x^(l)` be the odd point after l
steps. Since `2^(a_l) t_(r_l) / y_(l s) = 1 / x^(l)`, (4.2) reads
`2 y_((l+1) s) = 3 y_(l s) (1 + q/(3 x^(l)))`. So for `0 <= i < K`,

    log2 y_(i s) = log2(2z) + i (alpha - 1) + S_i,

where `S_i` is the sum of `log2(1 + q/(3 x^(l)))` over `l < i`. All
these terms have the sign of q, and by Lemma 2.1 (iii) their sum over a
whole lap is `Lambda / ln 2`, which is `eta` or `-eta`. So `S_i` lies
between 0 and `Lambda / ln 2`. From `n = K + s` and
`n = alpha K + Lambda / ln 2`:
`alpha - 1 = s/K - Lambda / (K ln 2)`. With `j = (i s) mod K`,

    log2(y_j / (2z))
        = i s / K - floor(i s / K) + S_i - i Lambda / (K ln 2)
        = j/K + S_i - i Lambda / (K ln 2),

and both `S_i` and `i Lambda / (K ln 2)` lie between 0 and
`Lambda / ln 2`. As i runs from 0 to `K - 1`, j runs over all ranks. ∎

This is Lemma 3.2 of L14721, with either sign of Lambda.

**Lemma 4.4 (the available ranks).** Let M be the number of j with
`y_j <= 5z/2`. Then `t_j = 2` for `j >= M`, and

    M / K <= w + eta + 1/K.

*Proof.* A point of toll 1 has `y = x`, which is at most `5z/2`
because the cycle is narrow. So the ranks of toll 1 are among the
first M. `M >= 1`, and Lemma 4.3 at `j = M - 1` gives
`(M - 1)/K - eta <= log2(y_(M-1) / (2z)) <= w`. ∎

This is Lemma 3.3 of L14721, with the same proof. A rank below M is
called **available**: it may have toll 1 or 2.

## 5. The first count

Fix a **clock** `k >= 1`. For a starting rank j put

    A_i = i + floor((j + i s) / K)    (0 <= i <= k),

and let `tau_i = t_(r_i)` be the toll met at time i.

**Lemma 5.1 (the endpoint).** With `y_end` the normalized point of rank
`r_k`,

    2^(A_k) y_end
        = 3^k y_j + q * sum over i < k of 3^(k-1-i) 2^(A_i) tau_i.

*Proof.* By induction on k, `2^k y_(j + k s)` is `3^k y_j` plus q times
the sum of `3^(k-1-i) 2^(i + a_i) tau_i` over `i < k`: this is trivial
at `k = 0`, and (4.2) at `i = k`, multiplied by `2^k`, gives the step.
And `y_(j + k s) = 2^(a_k) y_end`. ∎

This is Lemma 4.1 of L14721 with the factor q before the sum.

**Cells.** As j runs over the ranks, `j + i s` runs over K consecutive
integers, so the floor `floor((j + i s) / K)` changes at most once, for
each `1 <= i <= k`. The test `r_i < M`, for each `0 <= i < k`, holds on
a cyclic interval of ranks and so changes at most twice. So the ranks
are cut into at most `3k + 1` intervals, the **cells**, on each of
which the k floors and the k tests are constant. A time i whose test
holds on a cell is an **available position** of the cell. At the other
times the toll is 2, by Lemma 4.4. Nothing in this paragraph depends on
the map.

**Lemma 5.2 (averaging).** Let `beta >= 0` and `gamma >= 0` be reals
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

This is Lemma 4.2 of L14721, word for word.

**Lemma 5.3 (the first count).** Suppose in addition that
`z >= 2^20 q^2`, and let `k_0 = ceil(log3(2z))`. Then:

- (i) at the clock `k_0`, the floors and the tolls determine the
  starting rank;
- (ii) `k_0 eta < 1/16`;
- (iii) `K < (19/2) (k_0 + 1) z^rho`.

*Proof.* Take the clock `k = k_0`, so `3^(k-1) < 2z <= 3^k`.

(i) By Lemma 5.1 the numbers `A_1, ..., A_k` and the tolls
`tau_0, ..., tau_(k-1)` determine `2^(A_k) y_end` modulo `3^k`, because
`y_j` is an integer, and so they determine `y_end` modulo `3^k`,
because 2 is invertible modulo `3^k`. `y_end` is an integer in
`[2z, 4z)`, an interval of length `2z <= 3^k`. So they determine
`y_end`, hence `r_k`, hence j.

(ii) The hypothesis gives `z > 4|q|` and `|q| <= 2^(-10) z^(1/2)`. By
Lemma 2.1 (iv), `eta < 9 K |q| / (16 z) <= 9 K / (2^14 z^(1/2))`. By
Lemma 3.1 (iii), with `3^k >= 2z > 3z/2`:
`K <= (k + 1) 2^(1/2) 2^(k/2)`. And `z > 3^k / 6`, so
`z^(-1/2) < 6^(1/2) 3^(-k/2)`. Together,

    eta < (9 * 12^(1/2) / 2^14) (k + 1) (2/3)^(k/2)
        < 2^(-9) (k + 1) (2/3)^(k/2),

because `81 * 12 < 32^2`. Put `psi(k) = 2^(-9) k (k + 1) (2/3)^(k/2)`.
Then `(psi(k + 1) / psi(k))^2 = 2 (k + 2)^2 / (3 k^2)`, which is above
1 for `k <= 8` and below 1 for `k >= 9`. So psi is largest at `k = 9`,
where `psi(9)^2 = 8100 * 2^9 / (2^18 * 3^9) < 1/256`.

(iii) On a cell with b available positions there are at most `2^b`
strings of tolls, and its ranks have the same floors, so by (i) it has
at most `2^b` ranks. By Lemma 5.2 with `beta = 0` and `gamma = 1`, and
Lemma 4.4,

    log2 K <= log2(3k + 1) + k w + k eta + k/K.

Here `2^(k w) = 3^(k rho) < (6z)^rho`, because `3^(k-1) < 2z`, and
`6^rho < 6^(13/64) < 3/2`, because `2^77 < 3^51`. With
`3k + 1 < 3 (k + 1)`,

    K < (9/2) (k + 1) z^rho 2^(k eta + k/K).

If `K <= k`, then (iii) holds trivially. Let `K > k`, so
`2^(k/K) < 2`. By (ii), `2^(k eta) < 2^(1/16)`, and
`9 * 2^(1/16) < 19/2`, because `2 * 18^16 < 19^16`. ∎

This is Lemma 4.3 of L14721. Part (i) is the same. In (ii) the bound
for K comes from Lemma 3.1 in the place of the rotation, and the factor
`|q|` of eta is absorbed by the hypothesis `z >= 2^20 q^2`, which has
no counterpart there. The constant `19/2` of (iii) stands where that
lemma has 13 for `z > 2^30`.

## 6. Above 2^8192 odd points

This section proves the first sentence of clause (c) and its
consequences. It uses sections 2 and 3 and nothing of sections 4 and
5: no order of the normalized points is assumed, and tight pairs do
not occur in it. The points are ranked by the time at which the map
meets them, and when `gcd(n, K) > 1` several points share a rank.

**Lemma 6.1 (the size of z).** A narrow cycle with `K > 2^8192` and
`K >= |q|^64` has `z >= 2^10 K^3 q^2`. In particular `z > 4|q|` and
`eta < 2^(-10) K^(-2)`.

*Proof.* The second hypothesis says `L <= h/64`. The odd integers of
`[z, 5z/2]` number at most `3z/4 + 1`. If `z <= 4|q|`, then
`K <= 3|q| + 1 <= 3 K^(1/64) + 1 < K`. So `z > 4|q|`. Suppose
`z < 2^10 K^3 q^2`, and let `k_0 = ceil(log3(2z))`, so that
`3^(k_0 - 1) < 2z <= 3^(k_0)` and `3^(k_0) > 3z/2`. Then
`2z < 2^(11 + 3h + 2L) <= 2^(11 + 97h/32)`, and from `alpha > 19/12`,

    k_0 + 1 < 2 + (12/19)(11 + 97h/32) = 170/19 + (291/152) h
            < 9 + 31h/16,

because `170 < 9 * 19` and `291 * 16 < 31 * 152`. Lemma 3.1 (iii)
gives `K <= (k_0 + 1) 2^((k_0 + 1)/2) < (9 + 2h) 2^(9/2 + 31h/32)`,
that is

    2^(h/32) < 2^(9/2) (9 + 2h).

This is false at `h = 8192` and from there on. So
`z >= 2^10 K^3 q^2`. Then `z >= 3|q|`, and Lemma 2.1 (iv) gives
`eta < 9 K |q| / (16 z) <= 9 / (2^14 K^2 |q|) < 2^(-10) K^(-2)`. ∎

The proof of L14721 obtains its lower bound for z from the first
count. Here the bound comes from Lemma 3.1 alone, so that sections 4
and 5 are not needed.

**Ranks by time.** Let a narrow cycle be given. Put

    G = gcd(n, K),    K' = K/G,    n' = n/G,

so `gcd(n', K') = 1`. Let `x_0 = z`, and for `i >= 0` let `x_(i+1)` be
the successor of `x_i`, so that `x_(i+K) = x_i`. Let
`e_i = v2(3 x_i + q)` and `E_i = e_0 + ... + e_(i-1)`. For `i >= 0`
divide:

    i n' = m_i K' + kappa_i,    0 <= kappa_i < K'.

In this section the **rank** of the index i is `kappa_i`; it is not
the rank of section 4. Since `K n' = n K'`: `m_(i+K) = m_i + n`,
`kappa_(i+K) = kappa_i` and `E_(i+K) = E_i + n`.

**Lemma 6.2 (clusters).** Suppose `eta < 1/K'` and `eta <= 1/2`. Then:

- (i) `m_i - E_i` is 0 or 1 for every `i >= 0`. Put `T_i = 2` in the
  first case and `T_i = 1` in the second, the **toll**, and
  `Y_i = T_i x_i`, the **normalized point**. Then `T_i` and `Y_i` have
  period K in i, and there are reals `delta_i` with

      Y_i = 2z * 2^(kappa_i / K' + delta_i),    |delta_i| <= eta.

- (ii) The K integers `Y_0, ..., Y_(K-1)` are distinct, each rank
  `0, ..., K' - 1` is the rank of exactly G indices `0 <= i < K`, and
  `kappa_(i+1) = (kappa_i + n') mod K'`.
- (iii) `2^(a_i) Y_(i+1) = 3 Y_i + q T_i`, where
  `a_i = floor((kappa_i + n') / K')`.
- (iv) If `T_i = 1`, then `kappa_i <= (w + eta) K'`.

*Proof.* (i) The numbers `m_i - E_i`, `kappa_i` and `x_i` have period
K in i, so let `0 <= i < K`. The product of the equations
`2^(e_l) x_(l+1) = 3 x_l (1 + q/(3 x_l))` over `l < i` is
`2^(E_i) x_i = 3^i z` times the product of the `1 + q/(3 x_l)`. Let
`S_i` be the sum of `log2(1 + q/(3 x_l))` over `l < i`. All these
terms have the sign of q, and by Lemma 2.1 (iii) their sum over a
whole lap is `n - K alpha`, which is `eta` or `-eta`. So `S_i` lies
between 0 and `n - K alpha`. And `alpha = n'/K' - (n - K alpha)/K`, so

    log2(x_i / z) = i alpha - E_i + S_i
                  = kappa_i / K' + (m_i - E_i) + delta_i,
    delta_i = S_i - (i/K)(n - K alpha).

Both terms of `delta_i` lie between 0 and `n - K alpha`, so
`|delta_i| <= eta`. The left side lies in `[0, log2(5/2)]`, and
`kappa_i / K' + delta_i` lies in `[-eta, 1 - 1/K' + eta]`. So the
integer `m_i - E_i` is at least `-(1 - 1/K' + eta)`, which is above
`-1` because `eta < 1/K'`, and at most `log2(5/2) + eta`, which is
below 2 because `eta <= 1/2` and `5^2 < 2^5`. So it is 0 or 1. And
`log2(Y_i / z) = log2(x_i / z) + 1 - (m_i - E_i)`, which is the
displayed formula.

(ii) `Y_i = Y_j` gives `T_i x_i = T_j x_j` with odd `x_i` and `x_j`,
so `T_i = T_j` and `x_i = x_j`; and the K odd points are distinct.
`kappa_i = kappa_j` holds exactly when `K'` divides `(i - j) n'`, that
is, `i - j`; among the indices `0 <= i < G K'` each residue modulo
`K'` occurs G times. The last statement is the definition.

(iii) `3 Y_i + q T_i = T_i (3 x_i + q) = T_i 2^(e_i) x_(i+1)
= 2^(e_i) (T_i / T_(i+1)) Y_(i+1)`. By the definition of the tolls,
`T_i / T_(i+1) = 2^((m_(i+1) - E_(i+1)) - (m_i - E_i))
= 2^(m_(i+1) - m_i - e_i)`. And
`m_(i+1) - m_i = floor((kappa_i + n') / K')`.

(iv) If `T_i = 1`, then `Y_i = x_i <= 5z/2`, so
`kappa_i / K' + delta_i <= w`. ∎

For `K' >= 2` the second hypothesis follows from the first. It is
used once, in the proof of (i). For `K' = 1` the first hypothesis
alone allows eta up to 1: the cycle of `U_7` with the odd points 5 and
11 has `(n, K) = (4, 2)`, `K' = 1` and `eta > 0.83`.

The G indices `0 <= i < K` of one rank form a **cluster**. By (i) the
normalized points of the cluster of rank kappa lie within the factor
`2^eta` of the **center** `c_kappa = 2z * 2^(kappa/K')`. The order of
the points inside a cluster is not controlled, and nothing below uses
it. The toll `T_i` is the toll of `x_i` in section 4, except when
`T_i = 1` and `x_i < 2z`; by (i) that can happen at rank 0 only, and
there section 4 doubles the point. The cycle of `U_(-17)` with the odd
points 73, 101, 143, 103 has `(n, K) = (6, 4)` and `eta < 0.35`, so
`G = 2`, `K' = 2`, and the lemma applies: the ranks are 0, 1, 0, 1,
the tolls 2, 2, 1, 2 and the normalized points 146, 202, 143, 206, in
the clusters `{146, 143}` and `{202, 206}`.

**Lemma 6.3 (the endpoint).** Under the hypotheses of Lemma 6.2, for
`i >= 0` and `k >= 0`,

    2^(A_k) Y_(i+k)
        = 3^k Y_i + q * sum over l < k of 3^(k-1-l) 2^(A_l) T_(i+l),
    A_l = floor((kappa_i + l n') / K').

The numbers `A_l` depend on i only through its rank.

*Proof.* Since `kappa_i + l n' = (m_(i+l) - m_i) K' + kappa_(i+l)`,
`A_l = m_(i+l) - m_i`, and `A_(l+1) - A_l = a_(i+l)`. The formula is
trivial at `k = 0`, and Lemma 6.2 (iii) at the index `i + k`,
multiplied by `2^(A_k)`, gives the step from k to `k + 1`. ∎

This is Lemma 5.1 with `kappa_i`, `n'`, `K'` in the places of j,
`K + s`, K. It needs no order of the points.

**Available ranks.** Under the hypotheses of Lemma 6.2 let `M'` be the
number of ranks kappa with `kappa <= (w + eta) K'`. They are the ranks
`0, ..., M' - 1`, and

    M' / K' <= w + eta + 1/K'.

By Lemma 6.2 (iv) every index whose rank is at least `M'` has toll 2.
A rank below `M'` is called **available**.

**Lemma 6.4 (the ceiling).** Every cycle has
`z < 2^53 |q| K'^(31/6)`.

*Proof.* If `3z <= |q|` this is trivial. Let `3z > |q|`. Then
`Lambda = G (n' ln 2 - K' ln 3)`, and clause (b) of
[[theory/g0_cycles/L14700_two_sided_log_bound/_index|L14700]], as
stated on its card, says that `|n ln 2 - K ln 3| > 2^(-53) K^(-25/6)`
for all integers n and `K >= 1`. At the integers `n'` and `K'` it
gives `|Lambda| > G 2^(-53) K'^(-25/6)`. By Lemma 2.1 (iii),
`3z - |q| < K |q| / |Lambda| < 2^53 |q| K'^(31/6)`. So
`z < (2^53 K'^(31/6) + 1) |q| / 3`. ∎

This is (3.1) with `K'` in the place of K. It needs no hypothesis on
eta.

**Equal pair sums in a clustered convex list.** The next lemma is
about lists of reals; no map and no cycle occurs in it.

**Lemma 6.5 (clustered convex lists).** Let `N' >= 1` and `G >= 1` be
integers, `r > 0` a real, and `c_0 < c_1 < ... < c_(N'-1)` reals with

    c_(j+1) - c_j > 4r,    c_(j+2) - 2 c_(j+1) + c_j >= 8r

for all j for which the left sides are defined. Let P be a finite set
of reals, and let each p in P have a **class** `j(p)` in
`{0, ..., N' - 1}` with `|p - c_(j(p))| <= r`, such that each class
has at most G elements. Then the ordered quadruples
`(p_1, p_2, p_3, p_4)` of elements of P with `p_1 + p_2 = p_3 + p_4`
number at most `192 G^3 N'^(5/2)`.

*Proof.* For an ordered pair of classes `(i, j)` put
`B(i, j) = floor((c_i + c_j) / (4r))`, the **bin** of the pair, and
let `R_v` be the number of pairs of classes in the bin v.

*Step 1: from points to bins.* Let `p_1 + p_2 = p_3 + p_4` with
classes `i_1, ..., i_4`. Then
`|c_(i_1) + c_(i_2) - c_(i_3) - c_(i_4)| <= 4r`, so the bins of
`(i_1, i_2)` and `(i_3, i_4)` differ by at most 1. For four given
classes there are at most `G^3` such quadruples of points, because
`p_1, p_2, p_3` determine `p_4`. So the quadruples number at most

    G^3 * sum over v of R_v (R_(v-1) + R_v + R_(v+1))
        <= 3 G^3 * sum over v of R_v^2,

because `R_v R_(v+1) <= (R_v^2 + R_(v+1)^2)/2`.

*Step 2: the sum of the `R_v^2` is at most `64 N'^(5/2)`.* Two pairs
`(i, j)` and `(i', j')` of one bin have
`|c_i + c_j - c_(i') - c_(j')| < 4r`. If `i = i'`, then
`|c_j - c_(j')| < 4r`, so `j = j'`, by the first hypothesis. If
`i < i'`, then `c_j - c_(j') > c_(i') - c_i - 4r > 0`, so `j > j'`.
So list the pairs of a bin by increasing i; then j strictly decreases.
Two consecutive entries `(i, j)` and `(i + d, j - e)` of that list,
with `d, e >= 1`, form a **step** of the bin; the bin v has `R_v - 1`
steps.

Let `R_v >= u` for a real `u >= 2`. The d of the steps of v add up to
less than `N'`, so fewer than `u/8` steps have `d > 8N'/u`; likewise
for e. So at least `R_v - 1 - u/4 >= u/4` steps have `d <= 8N'/u` and
`e <= 8N'/u`. Call these **short**.

A step satisfies `|(c_(i+d) - c_i) - (c_j - c_(j-e))| < 4r`. For a
fixed `e >= 1`, the difference `c_j - c_(j-e)` increases by at least
`8r` when j increases by 1, because it increases by a sum of e second
differences. So at most one j has `c_j - c_(j-e)` in the open interval
of length `8r` around `c_(i+d) - c_i`. So `(i, d, e)` determines j,
and then the bin. Hence the short steps of all bins number at most
`N' (8N'/u)^2`, and

    #{v : R_v >= u} <= 256 N'^3 / u^3    (u >= 2).

Also `#{v : R_v >= u} <= N'^2 / u` for `u > 0`, because the `R_v` add
up to `N'^2`. The sum of the `R_v^2` is the integral over `u > 0` of
`2u #{v : R_v >= u}`. With the second bound for `u <= 16 N'^(1/2)` and
the first beyond, each part is at most `32 N'^(5/2)`. ∎

Step 2 is the proof of Lemma 11.1 of the
[[theory/g0_cycles/L13505_cycle_spread_five_halves/_proof|proof of L13505]]
with bins in the place of sums; that lemma is the case `G = 1` of a
list with strictly increasing gaps, with the constant 64. A set of
`G N'` points has `G^4 N'^4` quadruples, and the bound has `G^3`.

**The cube.** One lemma of the proof of L13505 is used as it is
printed there, with its proof. No map and no cycle occurs in it.

**Lemma 11.2 of L13505 (the cube).** Let `b >= 0` and let
`V_1, ..., V_4` be independent random vectors in `{0, 1}^b` with one
common law. Then `P(V_1 + V_2 = V_3 + V_4) >= (3/8)^b`, where the sums
are taken in `Z^b`. Nothing is assumed about how the coordinates of
one vector depend on each other.

**From here to the end of the proof of clause (c)** a narrow cycle
with

    K > 2^8192,    K >= |q|^64

is fixed, and a contradiction is derived. The second condition says
`L <= h/64`; it follows from the first when `|q| <= 2^128`. Lemma 6.1
gives

    z >= 2^10 K^3 q^2,    eta < 2^(-10) K^(-2).

So `eta < 1/K'` and `eta <= 1/2`, and Lemmas 6.2 and 6.3 apply. Put
`h' = log2 K'`.

**Lemma 6.6 (the size of K').** `h' > 4748`, `h < 2h'` and
`57 + 7h' < K'`.

*Proof.* By Lemmas 6.1 and 6.4,
`2^10 K^3 q^2 <= z < 2^53 |q| K'^(31/6)`, so
`K'^(31/6) > 2^(-43) K^3`, that is `31 h' > 18 h - 258`. With
`h > 8192`: `h' > (18 * 8192 - 258)/31 > 4748`. And
`18 h < 31 h' + 258 < 36 h'`, because `5 h' > 258`. The last
inequality holds at `h' = 4748` and from there on. ∎

**The clock and the cells.** Take the clock `k = ceil(log3(4z))`, so
`3^(k-1) < 4z <= 3^k`. Put

    theta = (2/3) log2(8/3) = 2 - 2 alpha / 3,    sigma = theta rho.

From `alpha > 19/12`: `theta < 17/18`. So
`sigma < (17/18)(13/64) < 24/125`, because `221 * 125 < 1152 * 24`.

For a rank kappa and `0 <= l <= k` put
`A_l(kappa) = floor((kappa + l n') / K')`, and call the time `l < k`
**available** for kappa when `(kappa + l n') mod K' < M'`. As kappa
runs over the ranks, `kappa + l n'` runs over `K'` consecutive
integers, so `A_l(kappa)` changes at most once, for each
`1 <= l <= k`. The set of kappa for which l is available is a cyclic
interval of ranks, so availability changes at most twice, for each
`0 <= l < k`. So the ranks are cut into at most `3k + 1` intervals,
the **cells**, on each of which the numbers `A_1, ..., A_k` and the
set of available times are constant. This is the paragraph on cells
of section 5, with `n'`, `K'`, `M'` in the places of `K + s`, K, M. A
cell with `N'` ranks has `G N'` indices `0 <= i < K`, by Lemma 6.2
(ii). For an index i of rank kappa, the rank of `i + l` is
`(kappa + l n') mod K'`; so the toll `T_(i+l)` is 2 at every time l
that is not available for kappa.

**Lemma 6.7 (a cell).** A cell with `N'` ranks and b available times
has

    N' G^(2/3) < 34 * 2^(theta b).

*Proof.* Let I be the set of the `N = G N'` indices `0 <= i < K`
whose rank is in the cell. The **endpoint** of i is `Y_(i+k)`.

*The endpoints.* The rank of `i + k` is `kappa_i + k n' - A_k K'`,
and `A_k` is constant on the cell. So the ranks of the endpoints are
`N'` consecutive ranks. The map `i -> (i + k) mod K` is injective on
I, and by Lemma 6.2 (ii) the endpoints are N distinct integers: all G
points of each of `N'` consecutive clusters. Let F be the set of
these endpoints.

*F is a clustered convex list.* Take the centers
`c_kappa = 2z * 2^(kappa/K')` of these `N'` ranks, and `r = 4 z eta`.
A point of the cluster of rank kappa is `Y = c_kappa 2^delta` with
`|delta| <= eta`, so `|Y - c_kappa| <= c_kappa |delta| < 4 z eta`,
because `|2^delta - 1| <= |delta|` for `|delta| <= 1`, and
`c_kappa < 4z`. The gaps of the centers are
`c_kappa (2^(1/K') - 1) >= 2z ln 2 / K'`, and this exceeds
`4r = 16 z eta`, because `eta < 2^(-10) / K'` and `ln 2 > 2^(-7)`.
The second differences are
`c_kappa (2^(1/K') - 1)^2 >= 2z (ln 2)^2 / K'^2 > (24/25) z / K'^2`,
because `(ln 2)^2 > 12/25`, and this exceeds `8r = 32 z eta`, because
`eta < 2^(-10) K'^(-2)` and `2^(-5) < 24/25`. So Lemma 6.5 applies to
F, with at most G points in a class: the ordered quadruples of F with
`p_1 + p_2 = p_3 + p_4` number at most `192 G^3 N'^(5/2)`.

*The tolls.* Draw four indices from I, independently and uniformly.
Each has its string of tolls `T_(i+l)` at the b available times; at
the other times `l < k` its tolls are 2. The four strings are
independent with one common law on `{1, 2}^b`. By Lemma 11.2 of
L13505, applied to the strings with 1 subtracted from every toll,
with probability at least `(3/8)^b` the first two strings have the
same sum as the last two. Then
`T^(1) + T^(2) = T^(3) + T^(4)` at every time `l < k`. The four
indices have the same `A_l`. So by Lemma 6.3,

    2^(A_k) (Y_end^(1) + Y_end^(2) - Y_end^(3) - Y_end^(4))
        = 3^k (Y^(1) + Y^(2) - Y^(3) - Y^(4)),

where the `Y^(.)` are the four starting points, which are integers,
and the `Y_end^(.)` the four endpoints. So the two sums of endpoints
are congruent modulo `3^k`, because 2 is invertible modulo `3^k`. By
Lemma 6.2 (i) every normalized point lies in
`[2z * 2^(-eta), 2z * 2^(1 - 1/K' + eta)]`, which is inside
`[2z * 2^(-eta), 4z * 2^(-eta)]`, because `2 eta <= 1/K'`. So both
sums are integers in an interval of length `4z * 2^(-eta) < 3^k`, and
they are equal.

*The comparison.* The four endpoints are independent and uniform on
F. So their two sums are equal with probability at most
`192 G^3 N'^(5/2) / (G N')^4`. Hence

    (3/8)^b <= 192 / (G N'^(3/2)),

that is `N' G^(2/3) <= 192^(2/3) (8/3)^(2b/3)`, and `192^(2/3) < 34`,
because `192^2 < 34^3`. ∎

This is Lemma 8.1 of L14721 with clusters in the place of points.
There `G = 1`, the endpoints are consecutive terms of the sorted list,
and the bound is `N <= 16 * 2^(theta b)`. Here the lower bound
`(3/8)^b` is the same, and the upper bound carries the factor `1/G`.

**Proposition 6.8 (the count).** `K' G^(2/3) < 816 (k + 1) z^sigma`.

*Proof.* Let the cells have `N'_c` ranks and `b_c` available times;
the `N'_c` add up to `K'`. As in Lemma 5.2, the logarithm is concave,
so the sum of `(N'_c / K') log2(K' / N'_c)` is at most the logarithm
of the number of cells. With Lemma 6.7,

    log2 K' = sum of (N'_c / K') (log2(K' / N'_c) + log2 N'_c)
           < log2(3k + 1) + log2 34 - (2/3) log2 G +
             theta * sum of (N'_c / K') b_c.

The sum of `N'_c b_c` counts the pairs `(kappa, l)` with `l < k` and
`(kappa + l n') mod K' < M'`. For each l there are `M'` such kappa,
because `kappa -> (kappa + l n') mod K'` is a bijection. So

    K' G^(2/3) < 34 (3k + 1) 2^(theta k M' / K'),
    k M' / K' <= k w + k eta + k / K'.

By Lemma 6.4, `log2 z < 53 + L + 31h'/6`. From `3^(k-1) < 4z`:
`k + 1 < 2 + (2 + log2 z) / alpha < 4 + log2 z < 57 + L + 6h'`. And
`L <= h/64 < h'/32`, by Lemma 6.6, so `k + 1 < 57 + 7h' < K'`. So
`k/K' < 1`, and `k eta < K eta < 1`. Since `theta < 1`,

    2^(theta k M' / K') < 4 * 2^(theta k w) = 4 * 3^(k sigma)
                        < 4 (12 z)^sigma < 8 z^sigma,

because `2^(k w) = (5/4)^k = 3^(k rho)`, `3^k < 12z`, and
`12^sigma < 12^(24/125) < 2`, because `12^24 < 2^125`. With
`3k + 1 < 3 (k + 1)` this gives
`K' G^(2/3) < 34 * 3 * 8 (k + 1) z^sigma`. ∎

This is Proposition 8.2 of L14721, with `K' G^(2/3)` in the place of
K and 816 in the place of `2^9`; the bounds for eta and for `k + 1`
carry the terms in q.

*End of the proof of clause (c).* By Proposition 6.8, the bound
`k + 1 < 57 + L + 6h'` and Lemma 6.4,

    K' G^(2/3) < 816 (57 + L + 6h') (2^53 |q| K'^(31/6))^(24/125)
               = 816 * 2^(1272/125) (57 + L + 6h') |q|^(24/125)
                 K'^(124/125).

Here `816 * 2^(1272/125) < 2^20`, because `816^125 < 2^1228`. Divide
by `K'^(124/125)`. Since `G >= 1`,
`K'^(1/125) G^(2/3) >= (K' G)^(1/125) = K^(1/125)`. On the right,
`h' <= h` and `L <= h/64` give `57 + L + 6h' < 57 + 7h` and
`|q|^(24/125) <= K^(3/1000)`. So
`K^(1/125) < 2^20 (57 + 7h) K^(3/1000)`, that is

    2^(h/200) < 2^20 (57 + 7h).

This is false at `h = 8192` and from there on. This contradiction
shows that no narrow cycle has `K > 2^8192` and `K >= |q|^64`. ∎

**Corollary 6.9 (the uniform bound).** Every narrow cycle has

    K < max(2^33 |q|, |q|^64),    z < 2^53 |q| K^(31/6).

If `|q| <= 2^128`, then `K < 2^33 |q|`. For each q the narrow cycles
of `U_q` are finitely many.

*Proof.* If `K <= 2^8192`, then `K < 2^33 |q|` by Proposition 3.2. If
`K > 2^8192`, then `K < |q|^64` by what was just proved. If
`|q| <= 2^128`, then `|q|^64 <= 2^8192`, and the second case does not
occur. The bound for z is (3.1). For a given q these bounds leave
finitely many z, and a cycle is determined by its least element. ∎

With the last statement of Lemma 4.2 this is clause (c). For
`|q| > 2^128` the corollary bounds the narrow cycles with
`2^8192 < K < |q|^64` and does not exclude them.

In each comparison of this section and of sections 3 and 8 that is
said to be false from a point on, the logarithm of the left side has a
constant derivative in h, and that of the right side a smaller one at
the named point, which decreases from there on.

## 7. Tight pairs, followed backwards

In this section a narrow cycle with `z > 4|q|` is fixed. By Lemma 3.1
(i) its exponents are 1 or 2.

**Pair states.** Let x and x' be two odd points, m in `{0, 1}` and c a
nonzero integer. The ordered pair `(x, x')` has the **state** `(m, c)`
when `x' = 2^m x + c`. A tight pair has a state `(1, c)` with
`3|c| < |q|`.

**Lemma 7.1 (one step back).** Let `(x, x')` have the state `(m, c)`
with `|c| <= 2|q|`. Let p and p' be the odd points whose successors
are x and x', with exponents e and f, so that `2^e x = 3p + q` and
`2^f x' = 3p' + q`. Put `mu = m + f - e`. Then `mu` is `-1`, 0 or 1,
and:

- if `mu` is 0 or 1, then `(p, p')` has the state `(mu, c')` with
  `3 c' = (2^mu - 1) q + 2^f c`;
- if `mu = -1`, then `(p', p)` has the state `(1, c')` with
  `3 c' = q - 4c`.

In a state `(0, c')` the integer `c'` is even, and in a state
`(1, c')` it is odd.

*Proof.* From the three equations,

    3p' + q = 2^(f+m) x + 2^f c = 2^mu (3p + q) + 2^f c.

So `3p' = 3 * 2^mu p + (2^mu - 1) q + 2^f c`. Since m is 0 or 1 and e
and f are 1 or 2, `mu` lies between `-1` and 2. If `mu = 2`, then
`p' = 4p + q + 4c/3 >= 4z - |q| - (8/3)|q| > 5z/2`, because
`3z/2 > 6|q|`; this contradicts `p' <= 5z/2`. If `mu` is 0 or 1, the
displayed equation is `p' = 2^mu p + c'`. If `mu = -1`, then
`m = 0`, `f = 1`, `e = 2`, and twice the displayed equation is
`6p' = 3p - q + 4c`, that is `p = 2p' + c'`. The points p and p' are
odd, which gives the parity of `c'`. The points x and x' are distinct:
for `m = 0` because `c` is not 0, and for `m = 1` because `x' = x`
would give `x = -c <= 2|q| < z`. So p and p' are distinct, and `c'` is
not 0 in a state `(0, c')`. ∎

**Lemma 7.2 (positions).** In the setting of Lemma 7.1 put
`lambda = x/z` and let delta be a real with `delta >= 5|q|/(2z)`. Then:

- (P1) `1 <= lambda <= 5/2`, `2^m lambda >= 1 - delta` and
  `2^m lambda <= 5/2 + delta`;
- (P2) if `e = 1`, then `lambda >= 3/2 - delta`; if `e = 2`, then
  `lambda <= 15/8 + delta`;
- (P3) if `f = 1`, then `2^m lambda >= 3/2 - 2 delta`; if `f = 2`,
  then `2^m lambda <= 15/8 + 2 delta`;
- (P4) the first point of the new pair, which is p when `mu >= 0` and
  p' when `mu = -1`, has `|p/z - 2^e lambda/3| <= delta` in the first
  case and `|p'/z - 2^(f+m) lambda/3| <= delta` in the second.

*Proof.* Put `epsilon = |q|/z`, so `delta >= 5 epsilon/2`, and
`|c|/z <= 2 epsilon`. (P1) x and x' lie in `[z, 5z/2]`, and
`x'/z = 2^m lambda + c/z`. (P2) `p/z = 2^e lambda/3 - q/(3z)`. With
`e = 1`, `p >= z` gives `lambda >= 3/2 - epsilon/2`; with `e = 2`,
`p <= 5z/2` gives `lambda <= 15/8 + epsilon/4`. (P3) In the same way
`x'/z >= 3/2 - epsilon/2` if `f = 1` and `x'/z <= 15/8 + epsilon/4` if
`f = 2`, and `|x'/z - 2^m lambda| <= 2 epsilon`. (P4) In the first
case the absolute difference is `|q|/(3z)`. In the second,
`p'/z = 2^f (2^m lambda + c/z)/3 - q/(3z)` with `f = 1`, and the
difference is at most `(4 epsilon + epsilon)/3`. ∎

**The tree of pair states.** Fix q and a tolerance delta. A node is
`(m, c, J)` with a closed interval J; it stands for the pairs of state
`(m, c)` with `x/z` in J. The roots are the nodes `(1, c, [1, 5/2])`
with c odd, `c q > 0` and `3|c| < |q|`. The children of a node are
formed as follows, for each of the four pairs `(e, f)`. Compute `mu`
and discard the pair if `mu = 2`, if the number `3c'` of Lemma 7.1 is
not divisible by 3, or if `c'` is 0 or has the wrong parity. Cut J by
the conditions (P1) to (P3); discard the pair if nothing is left.
Multiply what is left by `2^e/3`, or by `2^(f+m)/3` when `mu = -1`,
widen it by delta at both ends, and discard the pair if the result
does not meet `[1, 5/2]`. Otherwise the result is the interval of the
child, whose state is the new state of Lemma 7.1. Level d holds the
nodes d steps from a root.

**Certificate.** For every q with `|q| <= 2000` and the tolerance
`delta = 2^(-10)`, the tree is empty at level 25, and every node of
every level has `|c| <= 2|q|`. Level 24 is not empty for
`q = 499` and `q = -499`; the 1334 trees have 517954 nodes in all.

**Proposition 7.3.** Let `|q| <= 2000`. A narrow cycle of `U_q` with
`z >= 2^12 |q|` has no tight pair.

*Proof.* Suppose `(x, x')` is one. Then `z > 4|q|` and
`5|q|/(2z) <= 5/2^13 < 2^(-10)`. Define pairs `(x_i, x'_i)` with
states `(m_i, c_i)` for `i >= 0`: the pair of index 0 is `(x, x')`,
and the pair of index `i + 1` is the pair that Lemma 7.1 gives before
the pair of index i, as long as `|c_i| <= 2|q|`. Claim: for every
`i >= 0` the pair of index i is defined and level i has a node
`(m_i, c_i, J)` with `x_i / z` in J. At `i = 0` this is a root. If it
holds at i, then `|c_i| <= 2|q|` by the certificate, so Lemma 7.1
applies; the pair `(e, f)` of that lemma is not discarded for `mu` or
for `c'`, by Lemma 7.1; `x_i / z` satisfies (P1) to (P3), by Lemma
7.2; and by (P4) the position of `x_(i+1)` lies in the interval of the
child and in `[1, 5/2]`. So the claim holds at `i + 1`. At `i = 25` it
contradicts the certificate. ∎

For `|q| <= 7` and `z >= 2^12 |q|` no computation is needed. At a
root `(1, c)` the pair `e = 1, f = 2` has `mu = 2`; the pair
`e = f = 1` is excluded by (P1) and (P2), which ask
`2 lambda <= 5/2 + delta` and `lambda >= 3/2 - delta`; and the pair
`e = f = 2` by (P1) and (P3), which ask `lambda >= 1` and
`2 lambda <= 15/8 + 2 delta`. The remaining pair `e = 2, f = 1` has
`3c' = 2c`, so 3 divides c, while `3|c| < |q| <= 7` leaves
`|c| = 1`.

**Proposition 7.3 does not extend to every q.** The rest of this
section is used by no clause. It shows that for some q a narrow cycle
with `z >= 2^12 |q|` has a tight pair, so the certificate above cannot
be had for every q. The notation is that of section 6:
`G = gcd(n, K)`, `K' = K/G`, `n' = n/G`, and the tolls `T_i` and the
normalized points `Y_i` of Lemma 6.2. Proposition 7.4 does not need
the hypothesis `z > 4|q|` of this section.

**Proposition 7.4 (doubled cycles).** Let a narrow cycle satisfy the
hypotheses of Lemma 6.2 and have `G = 2`, so that `K = 2K'`, and
suppose that exactly one index j with `0 <= j < K'` has
`T_j != T_(j+K')`. Then the cycle has a tight pair `(x, x')`: the
point `x'` is the one of toll 1 among `x_j` and `x_(j+K')`, x is the
other, and

    x' = 2x + c,    c = q 3^(K'-1) / (2^(n') + 3^(K')).

In particular `2^(n') + 3^(K')` divides q.

*Proof.* The indices i and `i + K'` have the same rank, so the same
`a_i`. Put `D_i = Y_(i+K') - Y_i`; then `D_(i+K') = -D_i`, because
`Y_i` has period `2K'`, and by Lemma 6.2 (iii),

    2^(a_i) D_(i+1) = 3 D_i + q (T_(i+K') - T_i).

Among the `K'` indices `j, ..., j + K' - 1` the tolls `T_i` and
`T_(i+K')` differ at `i = j` only, by the hypothesis and the period.
The `a_i` of these indices add up to `floor((kappa_j + K' n') / K')`,
which is `n'`. So

    2^(n') D_(j+K') = 3^(K') D_j + 3^(K'-1) q (T_(j+K') - T_j),

and with `D_(j+K') = -D_j`:
`D_j (2^(n') + 3^(K')) = -3^(K'-1) q (T_(j+K') - T_j)`. If `T_j = 2`
and `T_(j+K') = 1`, then `D_j = x_(j+K') - 2 x_j`, and the equation
says `D_j = c`. In the other case `D_j = 2 x_(j+K') - x_j = -c`, that
is `x_j = 2 x_(j+K') + c`. In both cases `c q > 0` and
`3|c| = |q| 3^(K') / (2^(n') + 3^(K')) < |q|`. The number
`2^(n') + 3^(K')` divides `q 3^(K'-1)` and is prime to 3. ∎

**Six computed cycles.** For `n'/K'` equal to 8/5, 19/12, 65/41,
84/53, 485/306 and 1054/665, which are convergents of alpha, take the
word of `2K'` exponents `e_i = a_i + u_i - u_(i+1)`, with indices
modulo `2K'`, where `a_i = floor(((i n') mod K' + n') / K')`, and
where `u_i = 1` at one index below `K'` and `u_i = 0` elsewhere. The
index is one whose rank is positive and at most `w K'`; the evidence
names the choice. The word determines a cycle for the offset
`2^(2n') - 3^(2K')`, as in Lemma 3.1 (ii), and after division by the
common factor of its elements and the offset a primitive cycle of
`U_q` for a divisor q of that offset; the evidence builds it and
iterates the map around it. Each of the six is a narrow primitive
cycle with `2K'` odd points, `2n'` elements and exactly one tight
pair, and the c of that pair is the one of Proposition 7.4. The table
gives K, the number of binary digits of `|q|`, and `floor(z / |q|)`:

    n'/K'       K     bits of |q|    floor(z / |q|)
    8/5         10        13                  23
    19/12       24        33                 213
    65/41       82       125                 860
    84/53      106       161                6107
    485/306    612       962               71984
    1054/665  1330      2095             3663055

Five of the six satisfy the hypotheses of Lemma 6.2, with one index j
as in Proposition 7.4. At 65/41 the hypothesis `eta < 1/K'` fails, and
the tight pair with that c is found by the computation alone. The
cycle at 84/53 has

    q = -1565793456925113265436846423769454767917652536873,
    z = 9562610169332541978425276581054704399224026421881549,

and the tight pair `x' = 2x + c` with

    x = 10617359559444601391264618006512949467170615851799373,
    c = -261238041389269860396023347006087485080796319587.

The last three cycles of the table have `z > 2^12 |q|`. So
Proposition 7.3 does not extend to their three offsets. On each of
the three the evidence follows the pairs that Lemma 7.1 gives
before the tight pair: after K steps the pair and its state return,
and every state met has `5|c| < |q|`. So the induction in the proof of
Proposition 7.3 runs at every index without the certificate, and for
these three offsets the tree with the tolerance `2^(-10)` has a node
at every level.

**The size of `z / |q|`.** A narrow cycle with `3z > |q|` has

    (2/15) (K / |Lambda| - 1) <= z / |q| < K / (3 |Lambda|) + 1/3.

The upper bound is Lemma 2.1 (iii). For the lower bound, each
`|ln(1 + q/(3 x_i))|` is at least `|q| / (3 x_i + |q|)`, and
`x_i <= 5z/2`, so `|Lambda| >= K |q| / (15z/2 + |q|)`. So `z / |q|`
has the order of `K / |Lambda|`, with or without a tight pair. And
`K / |Lambda| = K' / |n' ln 2 - K' ln 3|`, which is unbounded along
the convergents `n'/K'` of alpha. Whether a narrow cycle as in
Proposition 7.4 exists at every convergent is not proved; the six
above are computed. In such a cycle `|q| >= 2^(n') + 3^(K')`, so
`K < 2 log2 |q|`, far inside the bounds of clauses (b) and (c).

## 8. The offsets with |q| at most 2000

**Proposition 8.1.** Let `|q| <= 2000`. A narrow cycle of `U_q` has
`z < 2^45 |q|`.

*Proof.* If `z < 2^20 q^2`, then `z < 2^20 * 2000 |q| < 2^45 |q|`. Let
`z >= 2^20 q^2`. Then `z >= 2^12 |q|`, and by Proposition 7.3 the cycle
has no tight pair. So sections 4 and 5 apply. By clause (c),
`K <= 2^8192`, because `2000^64 < 2^8192`. Lemma 5.3 (iii) gives

    K < (19/2) (k_0 + 1) z^rho.                                    (8.1)

Here `L < 11`.

*Step 1.* By (3.2), `z < 2^12 |q| K^2`, so as in Proposition 3.2
`k_0 + 1 < (194 + 12 L + 24 h)/19`. And
`z^rho < (2^12 |q| K^2)^(13/64) = 2^(39/16) |q|^(13/64) K^(13/32)`,
with `2^(39/16) < 11/2` because `2^55 < 11^16`. So (8.1) gives

    2^(19 h / 32) < (11/4) (194 + 12 L + 24 h) 2^(13 L / 64).

With `L = 11` on the right, this is false at `h = 48` and from there
on. So `K < 2^48`.

*Step 2.* By (3.3), `z < 28 |q| K^2`. Then
`3^(k_0 - 1) < 2z < 2^(6 + L + 2h)`, so

    k_0 + 1 < 2 + (12/19) (6 + L + 2h) = (110 + 12 L + 24 h) / 19.

And `z^rho < (28 |q| K^2)^(13/64) < 2 |q|^(13/64) K^(13/32)`, because
`28^13 < 2^64`. So (8.1) gives

    2^(19 h / 32) < (110 + 12 L + 24 h) 2^(13 L / 64).

With `L = 11` on the right, this is false at `h = 20` and from there
on: `2^617 >= 722^64`. So `K < 2^20`, and
`z < 28 * 2^40 |q| < 2^45 |q|`. ∎

Steps 1 and 2 are those of the second proof of Proposition 5.1 of
L14721, with the constant of Lemma 5.3 and the terms in L.

**Confined paths.** Consider an odd integer `z' > 4|q|` and the path
`x_0 = z'`, `x_(i+1) = (3 x_i + q) / 2^(v2(3 x_i + q))`. Say that it is
**confined for d steps** when `z' <= x_i <= 5z'/2` for `0 <= i <= d`.
Then each of its first d exponents is 1 or 2, because
`0 < 3 x_i + q <= 15 z'/2 + |q| < 8 z'` and `x_(i+1) >= z'`. For a word
of d exponents in `{1, 2}`, with partial sums `E_i` and sum `E = E_d`,
the i-th point of a path with these exponents is
`x_i = (3^i z' + q B_i) / 2^(E_i)`, with the `B_i` of Lemma 3.1. The
path of `z'` has these exponents exactly when every `x_i` with
`1 <= i <= d` is an odd integer. That holds exactly when
`3^d z' + q B_d = 2^E (mod 2^(E+1))`. Indeed this congruence says that
`x_d` is an odd integer, and it implies the same congruence for the
word without its last exponent. To see this, write `E'` for `E_(d-1)`
and `u = 3^(d-1) z' + q B_(d-1)`, so that
`3^d z' + q B_d = 3u + q 2^(E')`. The number `2^E` vanishes modulo
`2^(E' + 1)`, and `q 2^(E')` is congruent to `2^(E')` there, because q
is odd. So `3u = 2^(E') (mod 2^(E' + 1))`. Then u is an odd multiple of
`2^(E')`, and every odd multiple of `2^(E')` is congruent to `2^(E')`
modulo `2^(E' + 1)`. The two inequalities `z' <= x_i <= 5z'/2` are
linear in `z'`. So the `z'` whose path has these exponents and is
confined for d steps are the integers of one residue class modulo
`2^(E+1)` in an interval, both of which are computed from the word.

**Certificate.** For every q with `|q| <= 2000`:

- the odd `z'` with `4|q| < z' < 2^45 |q|` whose path is confined for
  64 steps are exactly the least elements above `4|q|` of the cycles
  `g C`, where g is a positive divisor of q and C a cycle of the table
  below for the offset `q/g`;
- among the odd `z' <= 4|q|`, those whose odd successors stay in
  `[z', 5z'/2]` until they return to `z'` are exactly the least
  elements at most `4|q|` of the same cycles.

The evidence walks, for each q, the tree of words level by level and
keeps a word when its set meets `(4|q|, 2^45 |q|)`; at depth 54 and at
every depth up to 64 the members of the kept sets are exactly the
least elements named, and at depth 53 one tree has another member. The
widest level of a tree has 2052 words, and the 1334 trees have
15921768 words in all, through depth 64. For `z' <= 4|q|` it iterates
the map.

**The table.** Each line gives q, K, n and the elements of one cycle
in the order of U, starting at the least. There are 80 cycles, for 53
values of q. The other 1281 values of q with `|q| <= 2000` have no
narrow primitive cycle.

    q = 1, K = 1, n = 2: 1, 2
    q = -1, K = 1, n = 1: 1
    q = -1, K = 2, n = 3: 5, 7, 10
    q = 5, K = 1, n = 3: 1, 4, 2
    q = 5, K = 3, n = 5: 23, 37, 58, 29, 46
    q = 7, K = 2, n = 4: 5, 11, 20, 10
    q = -11, K = 3, n = 4: 19, 23, 29, 38
    q = 13, K = 1, n = 4: 1, 8, 4, 2
    q = 13, K = 5, n = 8: 283, 431, 653, 986, 493, 746, 373, 566
    q = 13, K = 5, n = 8: 319, 485, 734, 367, 557, 842, 421, 638
    q = -17, K = 4, n = 6: 73, 101, 143, 206, 103, 146
    q = 23, K = 2, n = 5: 7, 22, 11, 28, 14
    q = 25, K = 4, n = 8: 17, 38, 19, 41, 74, 37, 68, 34
    q = 29, K = 1, n = 5: 1, 16, 8, 4, 2
    q = 37, K = 3, n = 6: 23, 53, 98, 49, 92, 46
    q = 37, K = 3, n = 6: 29, 62, 31, 65, 116, 58
    q = 47, K = 4, n = 7: 85, 151, 250, 125, 211, 340, 170
    q = 47, K = 4, n = 7: 101, 175, 286, 143, 238, 119, 202
    q = -49, K = 4, n = 5: 65, 73, 85, 103, 130
    q = 61, K = 1, n = 6: 1, 32, 16, 8, 4, 2
    q = 101, K = 3, n = 7: 37, 106, 53, 130, 65, 148, 74
    q = -115, K = 5, n = 7: 227, 283, 367, 493, 682, 341, 454
    q = -115, K = 5, n = 7: 251, 319, 421, 574, 287, 373, 502
    q = 119, K = 2, n = 7: 11, 76, 38, 19, 88, 44, 22
    q = 125, K = 1, n = 7: 1, 64, 32, 16, 8, 4, 2
    q = -139, K = 7, n = 11: 3155, 4663, 6925, 10318, 5159, 7669,
        11434, 5717, 8506, 4253, 6310
    q = -139, K = 7, n = 11: 3443, 5095, 7573, 11290, 5645, 8398,
        4199, 6229, 9274, 4637, 6886
    q = -139, K = 7, n = 11: 3479, 5149, 7654, 3827, 5671, 8437,
        12586, 6293, 9370, 4685, 6958
    q = -139, K = 7, n = 11: 3767, 5581, 8302, 4151, 6157, 9166,
        4583, 6805, 10138, 5069, 7534
    q = -145, K = 8, n = 12: 617, 853, 1207, 1738, 869, 1231, 1774,
        887, 1258, 629, 871, 1234
    q = 175, K = 4, n = 8: 101, 239, 446, 223, 422, 211, 404, 202
    q = 175, K = 4, n = 8: 143, 302, 151, 314, 157, 323, 572, 286
    q = -179, K = 5, n = 6: 211, 227, 251, 287, 341, 422
    q = -217, K = 6, n = 9: 881, 1213, 1711, 2458, 1229, 1735, 2494,
        1247, 1762
    q = -217, K = 6, n = 9: 977, 1357, 1927, 2782, 1391, 1978, 989,
        1375, 1954
    q = 229, K = 3, n = 8: 53, 194, 97, 260, 130, 65, 212, 106
    q = 233, K = 8, n = 13: 1907, 2977, 4582, 2291, 3553, 5446,
        2723, 4201, 6418, 3209, 4930, 2465, 3814
    q = 253, K = 1, n = 8: 1, 128, 64, 32, 16, 8, 4, 2
    q = 269, K = 5, n = 9: 367, 685, 1162, 581, 1006, 503, 889,
        1468, 734
    q = 269, K = 5, n = 9: 431, 781, 1306, 653, 1114, 557, 970, 485,
        862
    q = 295, K = 6, n = 10: 1213, 1967, 3098, 1549, 2471, 3854,
        1927, 3038, 1519, 2426
    q = 337, K = 8, n = 16: 227, 509, 932, 466, 233, 518, 259, 557,
        1004, 502, 251, 545, 986, 493, 908, 454
    q = 431, K = 4, n = 9: 175, 478, 239, 574, 287, 646, 323, 700,
        350
    q = -473, K = 6, n = 8: 697, 809, 977, 1229, 1607, 2174, 1087,
        1394
    q = -473, K = 6, n = 8: 745, 881, 1085, 1391, 1850, 925, 1151,
        1490
    q = 481, K = 6, n = 12: 353, 770, 385, 818, 409, 854, 427, 881,
        1562, 781, 1412, 706
    q = -485, K = 11, n = 17: 4249, 6131, 8954, 4477, 6473, 9467,
        13958, 6979, 10226, 5113, 7427, 10898, 5449, 7931, 11654,
        5827, 8498
    q = 503, K = 2, n = 9: 19, 280, 140, 70, 35, 304, 152, 76, 38
    q = 509, K = 1, n = 9: 1, 256, 128, 64, 32, 16, 8, 4, 2
    q = -601, K = 6, n = 7: 665, 697, 745, 817, 925, 1087, 1330
    q = 781, K = 5, n = 10: 431, 1037, 1946, 973, 1850, 925, 1778,
        889, 1724, 862
    q = 781, K = 5, n = 10: 503, 1145, 2108, 1054, 527, 1181, 2162,
        1081, 2012, 1006
    q = 781, K = 5, n = 10: 557, 1226, 613, 1310, 655, 1373, 2450,
        1225, 2228, 1114
    q = 781, K = 5, n = 10: 581, 1262, 631, 1337, 2396, 1198, 599,
        1289, 2324, 1162
    q = 781, K = 5, n = 10: 653, 1370, 685, 1418, 709, 1454, 727,
        1481, 2612, 1306
    q = -791, K = 8, n = 10: 919, 983, 1079, 1223, 1439, 1763, 2249,
        2978, 1489, 1838
    q = 943, K = 4, n = 10: 239, 830, 415, 1094, 547, 1292, 646,
        323, 956, 478
    q = 997, K = 3, n = 10: 97, 644, 322, 161, 740, 370, 185, 776,
        388, 194
    q = 1021, K = 1, n = 10: 1, 512, 256, 128, 64, 32, 16, 8, 4, 2
    q = -1163, K = 7, n = 10: 2491, 3155, 4151, 5645, 7886, 3943,
        5333, 7418, 3709, 4982
    q = -1163, K = 7, n = 10: 2683, 3443, 4583, 6293, 8858, 4429,
        6062, 3031, 3965, 5366
    q = -1163, K = 7, n = 10: 2707, 3479, 4637, 6374, 3187, 4199,
        5717, 7994, 3997, 5414
    q = -1163, K = 7, n = 10: 2899, 3767, 5069, 7022, 3511, 4685,
        6446, 3223, 4253, 5798
    q = 1201, K = 7, n = 13: 1339, 2609, 4514, 2257, 3986, 1993,
        3590, 1795, 3293, 5540, 2770, 1385, 2678
    q = -1241, K = 12, n = 18: 5233, 7229, 10223, 14714, 7357,
        10415, 15002, 7501, 10631, 15326, 7663, 10874, 5437, 7535,
        10682, 5341, 7391, 10466
    q = 1319, K = 6, n = 11: 1549, 2983, 5134, 2567, 4510, 2255,
        4042, 2021, 3691, 6196, 3098
    q = 1319, K = 6, n = 11: 1805, 3367, 5710, 2855, 4942, 2471,
        4366, 2183, 3934, 1967, 3610
    q = -1417, K = 9, n = 12: 2153, 2521, 3073, 3901, 5143, 7006,
        3503, 4546, 2273, 2701, 3343, 4306
    q = 1631, K = 8, n = 13: 12377, 19381, 29887, 45646, 22823,
        35050, 17525, 27103, 41470, 20735, 31918, 15959, 24754
    q = 1631, K = 8, n = 13: 13529, 21109, 32479, 49534, 24767,
        37966, 18983, 29290, 14645, 22783, 34990, 17495, 27058
    q = 1631, K = 8, n = 13: 14501, 22567, 34666, 17333, 26815,
        41038, 20519, 31594, 15797, 24511, 37582, 18791, 29002
    q = -1675, K = 7, n = 9: 2123, 2347, 2683, 3187, 3943, 5077,
        6778, 3389, 4246
    q = -1675, K = 7, n = 9: 2219, 2491, 2899, 3511, 4429, 5806,
        2903, 3517, 4438
    q = -1675, K = 7, n = 9: 2363, 2707, 3223, 3997, 5158, 2579,
        3031, 3709, 4726
    q = 1805, K = 5, n = 11: 781, 2074, 1037, 2458, 1229, 2746,
        1373, 2962, 1481, 3124, 1562
    q = -1843, K = 11, n = 17: 14267, 20479, 29797, 43774, 21887,
        31909, 46942, 23471, 34285, 50506, 25253, 36958, 18479,
        26797, 39274, 19637, 28534
    q = 1909, K = 7, n = 12: 4663, 7949, 12878, 6439, 10613, 16874,
        8437, 13610, 6805, 11162, 5581, 9326
    q = 1909, K = 7, n = 12: 5095, 8597, 13850, 6925, 11342, 5671,
        9461, 15146, 7573, 12314, 6157, 10190
    q = -1931, K = 7, n = 8: 2059, 2123, 2219, 2363, 2579, 2903,
        3389, 4118
    q = 1967, K = 4, n = 11: 415, 1606, 803, 2188, 1094, 547, 1804,
        902, 451, 1660, 830

The numbers of cycles with K = 1, 2, ..., 12 are 10, 5, 7, 10, 13, 9,
15, 7, 1, 0, 2 and 1. The largest least element is 14501, at
`q = 1631`, and the largest K is 12, at `q = -1241`.

*Proof of clause (d).* Let `|q| <= 2000`, and let a narrow cycle of
`U_q` have least element z. The path of z runs around the cycle for
ever, so it is confined for every d, and it returns to z. By
Proposition 8.1, `z < 2^45 |q|`. By the certificate z is the least
element of a cycle `g C` of the kind named there, and a cycle is
determined by one of its elements. If the given cycle is primitive,
then `g = 1`, by Lemma 2.2. Conversely every line of the table is a
narrow primitive cycle of its map: this is a finite verification,
which the evidence makes. ∎

## 9. The offsets 1 and -1

For `q = 1` the table has one cycle, `{1, 2}`. Every cycle of `U_1` is
primitive. So clause (d) says that a cycle of `3x + 1` other than
`{1, 2}` has an odd element above `5z/2`, which is clause (a) of
[[theory/g0_cycles/L13505_cycle_spread_five_halves/_index|L13505]].
For `q = -1` the table has `{1}` and `{5, 7, 10}`, and clause (d) is
clause (a) of
[[theory/g0_cycles/L14721_three_x_minus_one_cycle_spread_five_halves/_index|L14721]].
The proof here does not use either statement. At `|q| = 1` it differs
from those proofs in four places: the count of Lemma 3.1 stands for
the count through the rotation in the bound for eta; the ceilings are
taken from L14701 (d) and L14700 (b); the range of at most `2^8192`
odd points is closed by the constant `19/2` of Lemma 5.3 and a tree
below `2^45`; and above `2^8192` odd points section 6 ranks the points
by time and counts with Lemma 6.5, with the constants 34 and 816
where those proofs have 16 and `2^9`.

## 10. What the proof does not give

These remarks are not part of the claim.

**Where the argument stops for a general q.** Clause (c) excludes a
narrow cycle with more than `2^8192` odd points only when
`K >= |q|^64`. For `|q| > 2^128` the range `2^8192 < K < |q|^64` is
open: Corollary 6.9 bounds the narrow cycles there and does not
exclude them. The hypothesis `K >= |q|^64` enters Lemma 6.1 and the
last comparison of section 6, where q appears as `|q|^(24/125)`;
whether a smaller power of `|q|` suffices is not worked out. Up to
`2^8192` odd points the bound of clause (b) is not improved for a
general q. Lemma 6.2 asks only `eta < 1/K'` and `eta <= 1/2`, so the
first count of section 5 might be made with clusters in the place of
sorted ranks, without a hypothesis on tight pairs; this is not
attempted here.

**Tight pairs occur.** The evidence builds the narrow primitive cycles
that the words of at most 16 exponents in `{1, 2}` give for the
offsets `2^n - 3^K` and their divisors, and adds the listed cycles.
Of these 1228 cycles, 1195 have `z > |q|`, and 829 of the 1195 have a
tight pair. These 829 are
exactly the cycles among the 1195 whose ranks do not rotate. The cycle
of `U_(-17)` through 73 is one: its odd points 73, 101, 143, 103 have
the normalized points 146, 202, 286, 206 of section 4, its `(n, K)` is
`(6, 4)`, and `gcd(n, K) = 2`. In all 829, `z < 27 |q|`. The cycles
computed in section 7 have a tight pair and `z / |q|` up to 3663055.
The tree of section 7 excludes tight pairs one q at a time, for
`z >= 2^12 |q|`, and it cannot do so for every q. No bound
`z < C |q|` for the narrow cycles with a tight pair holds with
`C <= 3663055`, and whether any holds is not decided: the cycles of
Proposition 7.4 are computed at six convergents of alpha and not
proved to exist at every one. No clause needs such a bound.

**The bound of clause (b) is far from the list.** For `|q| <= 2000`
the largest K of a narrow primitive cycle is 12, against
`2^33 |q|`. Clause (b) is what Lemma 3.1 and the ceiling (3.2) give
without any order. With the order, steps 1 and 2 of section 8 give
`K < 2^20` for `|q| <= 2000`; the corresponding bound for a general q
is not worked out here.

**No bound independent of q.** The offsets `2^n - 3` have the narrow
primitive cycle through 1, so infinitely many q have one. The offset
`-7153 = 2^19 - 3^12` has a narrow primitive cycle of 12 odd points
with least element 1416233, the rational cycle that the proof of
L14721 uses as a control, and `-1241` has one in the table. The words
of at most 16 exponents give narrow primitive cycles with every K from
1 to 16, for offsets below `2^31` in absolute value. Whether K is
unbounded over all q is not proved here.

**No wider band is claimed.** In the last comparison of section 6 the
powers of `K'` and of `|q|` on the right amount to at most the power
`(31/6 + 1/64) sigma` of K, and this exponent is below `199/200`. For
a band `[z, R z]` sigma becomes `theta log3(R/2)`, and
the comparison needs `(31/6 + 1/64) theta log3(R/2) < 1`, which holds
only for R below about 2.5039. Lemma 3.1 and the trees are made here
for `R = 5/2` only.

**Integers are needed.** Lemma 3.1 (ii), Lemma 5.3 (i) and Lemma 6.7
pass from a congruence modulo a power of 3 to an equality of integers
in a short interval. A cycle of `U_q` is a rational cycle of `3x + 1`
or `3x - 1` with denominator `|q|` only after division by `|q|`, and
then the interval has length `3z/(2|q|)`; the clock and every count
here are taken for the integer cycle, which is why the thresholds
`z > 4|q|`, `z >= 2^20 q^2` and `z >= 2^10 K^3 q^2` carry q.

**No statement about `3x + 1`.** At `q = 1` the claim is L13505 (a)
again, with another proof. It excludes no cycle of `3x + 1` whose odd
elements spread beyond a factor `5/2`, and it does not bear on the
Collatz conjecture.
