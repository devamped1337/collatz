---
name: theory/g0_cycles/L14722_three_x_plus_q_cycle_spread_five_halves
desc: |
  For every odd q prime to 3, of either sign: the cycles of 3x + q whose
  odd elements lie within five halves of the least element. Each has
  fewer than max(2^33 |q|, |q|^64) odd elements, so each q has finitely
  many; for |q| <= 2000 the primitive ones are 80 listed cycles.
  Contains L13505 (a) and L14721 (a). It does not exclude the range
  from 2^8192 to |q|^64 odd elements for |q| > 2^128, and it excludes
  no cycle of wider spread.
tags: []
sources: []
id: L14722
statement: |
  q is an odd integer prime to 3, positive or negative. U_q(x) = x/2
  for even x and (3x + q)/2 for odd x. A cycle of U_q is a finite set
  of positive integers that U_q permutes cyclically; z is its least
  element, K the number of its odd elements and n the number of its
  elements. It is narrow when all its odd elements are at most 5z/2,
  and primitive when its elements are prime to q. A tight pair is an
  ordered pair (x, x') of odd elements of one cycle with x' = 2x + c,
  where c q > 0 and 3|c| < |q|.
  (a) gcd(x, q) is the same at every element x of a cycle. The narrow
  cycles of U_q are the sets g C, with g a positive divisor of q and C
  a narrow primitive cycle of U_(q/g), each cycle once; C and g C have
  the same K.
  (b) For every q, a narrow cycle of U_q with K <= 2^8192 has
  K < 2^33 |q|.
  (c) For every q, no narrow cycle of U_q has K > 2^8192 and
  K >= |q|^64. Hence every narrow cycle of U_q has
  K < max(2^33 |q|, |q|^64) and z < 2^53 |q| K^(31/6), the narrow
  cycles of each U_q are finitely many, and K < 2^33 |q| when
  |q| <= 2^128. A narrow cycle with z > |q| and no tight pair has
  gcd(n, K) = 1.
  (d) For |q| <= 2000 the narrow primitive cycles of U_q are exactly
  the following 80, given by their odd elements in the order of the
  map, least first; a value of q that is not named has none.
  q = 1: (1); q = -1: (1), (5, 7); q = 5: (1), (23, 37, 29); q = 7:
  (5, 11); q = -11: (19, 23, 29); q = 13: (1), (283, 431, 653, 493,
  373), (319, 485, 367, 557, 421); q = -17: (73, 101, 143, 103); q =
  23: (7, 11); q = 25: (17, 19, 41, 37); q = 29: (1); q = 37: (23, 53,
  49), (29, 31, 65); q = 47: (85, 151, 125, 211), (101, 175, 143,
  119); q = -49: (65, 73, 85, 103); q = 61: (1); q = 101: (37, 53,
  65); q = -115: (227, 283, 367, 493, 341), (251, 319, 421, 287, 373);
  q = 119: (11, 19); q = 125: (1); q = -139: (3155, 4663, 6925, 5159,
  7669, 5717, 4253), (3443, 5095, 7573, 5645, 4199, 6229, 4637),
  (3479, 5149, 3827, 5671, 8437, 6293, 4685), (3767, 5581, 4151, 6157,
  4583, 6805, 5069); q = -145: (617, 853, 1207, 869, 1231, 887, 629,
  871); q = 175: (101, 239, 223, 211), (143, 151, 157, 323); q = -179:
  (211, 227, 251, 287, 341); q = -217: (881, 1213, 1711, 1229, 1735,
  1247), (977, 1357, 1927, 1391, 989, 1375); q = 229: (53, 97, 65); q
  = 233: (1907, 2977, 2291, 3553, 2723, 4201, 3209, 2465); q = 253:
  (1); q = 269: (367, 685, 581, 503, 889), (431, 781, 653, 557, 485);
  q = 295: (1213, 1967, 1549, 2471, 1927, 1519); q = 337: (227, 509,
  233, 259, 557, 251, 545, 493); q = 431: (175, 239, 287, 323); q =
  -473: (697, 809, 977, 1229, 1607, 1087), (745, 881, 1085, 1391, 925,
  1151); q = 481: (353, 385, 409, 427, 881, 781); q = -485: (4249,
  6131, 4477, 6473, 9467, 6979, 5113, 7427, 5449, 7931, 5827); q =
  503: (19, 35); q = 509: (1); q = -601: (665, 697, 745, 817, 925,
  1087); q = 781: (431, 1037, 973, 925, 889), (503, 1145, 527, 1181,
  1081), (557, 613, 655, 1373, 1225), (581, 631, 1337, 599, 1289),
  (653, 685, 709, 727, 1481); q = -791: (919, 983, 1079, 1223, 1439,
  1763, 2249, 1489); q = 943: (239, 415, 547, 323); q = 997: (97, 161,
  185); q = 1021: (1); q = -1163: (2491, 3155, 4151, 5645, 3943, 5333,
  3709), (2683, 3443, 4583, 6293, 4429, 3031, 3965), (2707, 3479,
  4637, 3187, 4199, 5717, 3997), (2899, 3767, 5069, 3511, 4685, 3223,
  4253); q = 1201: (1339, 2609, 2257, 1993, 1795, 3293, 1385); q =
  -1241: (5233, 7229, 10223, 7357, 10415, 7501, 10631, 7663, 5437,
  7535, 5341, 7391); q = 1319: (1549, 2983, 2567, 2255, 2021, 3691),
  (1805, 3367, 2855, 2471, 2183, 1967); q = -1417: (2153, 2521, 3073,
  3901, 5143, 3503, 2273, 2701, 3343); q = 1631: (12377, 19381, 29887,
  22823, 17525, 27103, 20735, 15959), (13529, 21109, 32479, 24767,
  18983, 14645, 22783, 17495), (14501, 22567, 17333, 26815, 20519,
  15797, 24511, 18791); q = -1675: (2123, 2347, 2683, 3187, 3943,
  5077, 3389), (2219, 2491, 2899, 3511, 4429, 2903, 3517), (2363,
  2707, 3223, 3997, 2579, 3031, 3709); q = 1805: (781, 1037, 1229,
  1373, 1481); q = -1843: (14267, 20479, 29797, 21887, 31909, 23471,
  34285, 25253, 18479, 26797, 19637); q = 1909: (4663, 7949, 6439,
  10613, 8437, 6805, 5581), (5095, 8597, 6925, 5671, 9461, 7573,
  6157); q = -1931: (2059, 2123, 2219, 2363, 2579, 2903, 3389); q =
  1967: (415, 803, 547, 451).
  Each has K <= 12 and z <= 14501. At q = 1 and q = -1 clause (d) is
  L13505 (a) and L14721 (a).
  Not proved: that for |q| > 2^128 no narrow cycle has more than
  2^8192 odd elements; clause (c) leaves those with
  2^8192 < K < |q|^64. No bound for K below 2^33 |q| is proved for
  |q| > 2000.
  The proof uses L14701 (d) and L14700 (b) as stated, Lemma 11.2 of the
  proof of L13505, and for clause (d) two exact finite computations: a
  backward tree of pair states for each q, and a tree of least elements
  below 2^45 |q| for each q. Through L14701 and L14700 it rests on
  Corollary 6.2 of the proof of L13505 and on the published results
  and finite computations of those claims.
  [map: shortcut 3x+q]
status: proved
tier: 0
depends_on: [L13505, L14700, L14701]
created: 2026-12-26T13:48:14Z
updated: 2026-12-27T06:01:38Z
---

# theory/g0_cycles/L14722_three_x_plus_q_cycle_spread_five_halves

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L14722_three_x_plus_q_cycle_spread_five_halves/_proof|_proof]]: Proof of the spread theorem for the cycles of 3x + q: the reduction to
primitive cycles, a count of confined words that needs no order, the
order of the normalized points and the tight pairs that can break it,
the range above 2^8192 odd points by clusters and a pair-sum bound for
clustered convex lists, a backward tree that excludes tight pairs for
|q| <= 2000 and cannot for every q, the tree of least elements and the
list of 80 cycles, and what the proof does not give.

[[theory/g0_cycles/L14722_three_x_plus_q_cycle_spread_five_halves/evidence/_index|evidence/]]: Exact checks for the narrow cycles of 3x + q: the 80 listed cycles,
the count of confined words, the order and rank lemmas on the cycles
of words, the cluster and cell lemmas on cycles with gcd(n, K) > 1,
every integer comparison of the proof, the two certificates (the trees
of pair states and of least elements for |q| <= 2000), six cycles with
a tight pair and a large least element, a direct search, and controls
at q = 1, -1, 7, -17 and -7153.

***

**For `3x + q` with any odd q prime to 3, the cycles whose odd
elements stay within five halves of the least element are finitely
many, with an explicit bound for their size, and for `|q| <= 2000`
they are 80 listed cycles and their multiples.**

## Statement

Let q be an odd integer prime to 3, positive or negative. On the
positive integers let `U_q(x) = x/2` for even x and
`U_q(x) = (3x + q)/2` for odd x. A **cycle** is a finite set of
positive integers that `U_q` permutes cyclically; z is its least
element, K the number of its odd elements and n the number of its
elements. A cycle is **narrow** when all its odd elements are at most
`5z/2`, and **primitive** when its elements are prime to q. A **tight
pair** is an ordered pair `(x, x')` of odd elements of one cycle with
`x' = 2x + c`, where `c q > 0` and `3|c| < |q|`.

- **(a), the reduction.** `gcd(x, q)` is the same at every element x
  of a cycle. The narrow cycles of `U_q` are the sets `g C`, with g a
  positive divisor of q and C a narrow primitive cycle of `U_(q/g)`,
  each cycle once; C and `g C` have the same K.
- **(b), up to `2^8192` odd elements, every q.** A narrow cycle of
  `U_q` with `K <= 2^8192` has `K < 2^33 |q|`.
- **(c), above `2^8192` odd elements, every q.** For every q, no
  narrow cycle of `U_q` has `K > 2^8192` and `K >= |q|^64`. Hence every
  narrow cycle of `U_q` has `K < max(2^33 |q|, |q|^64)` and
  `z < 2^53 |q| K^(31/6)`, the narrow cycles of each `U_q` are finitely
  many, and `K < 2^33 |q|` when `|q| <= 2^128`. A narrow cycle with
  `z > |q|` and no tight pair has `gcd(n, K) = 1`.
- **(d), the classification for `|q| <= 2000`.** The narrow primitive
  cycles of `U_q` are exactly the 80 cycles below, for 53 values of q.
  Each has `K <= 12` and `z <= 14501`. The other 1281 values of q in
  the range have no narrow primitive cycle.

**The list of clause (d).** Each line gives q, K, n and the odd
elements of one cycle in the order of the map, least first. The
[proof page](_proof.md) prints every cycle with all its elements.

    q = 1, K = 1, n = 2: 1
    q = -1, K = 1, n = 1: 1
    q = -1, K = 2, n = 3: 5, 7
    q = 5, K = 1, n = 3: 1
    q = 5, K = 3, n = 5: 23, 37, 29
    q = 7, K = 2, n = 4: 5, 11
    q = -11, K = 3, n = 4: 19, 23, 29
    q = 13, K = 1, n = 4: 1
    q = 13, K = 5, n = 8: 283, 431, 653, 493, 373
    q = 13, K = 5, n = 8: 319, 485, 367, 557, 421
    q = -17, K = 4, n = 6: 73, 101, 143, 103
    q = 23, K = 2, n = 5: 7, 11
    q = 25, K = 4, n = 8: 17, 19, 41, 37
    q = 29, K = 1, n = 5: 1
    q = 37, K = 3, n = 6: 23, 53, 49
    q = 37, K = 3, n = 6: 29, 31, 65
    q = 47, K = 4, n = 7: 85, 151, 125, 211
    q = 47, K = 4, n = 7: 101, 175, 143, 119
    q = -49, K = 4, n = 5: 65, 73, 85, 103
    q = 61, K = 1, n = 6: 1
    q = 101, K = 3, n = 7: 37, 53, 65
    q = -115, K = 5, n = 7: 227, 283, 367, 493, 341
    q = -115, K = 5, n = 7: 251, 319, 421, 287, 373
    q = 119, K = 2, n = 7: 11, 19
    q = 125, K = 1, n = 7: 1
    q = -139, K = 7, n = 11: 3155, 4663, 6925, 5159, 7669, 5717,
        4253
    q = -139, K = 7, n = 11: 3443, 5095, 7573, 5645, 4199, 6229,
        4637
    q = -139, K = 7, n = 11: 3479, 5149, 3827, 5671, 8437, 6293,
        4685
    q = -139, K = 7, n = 11: 3767, 5581, 4151, 6157, 4583, 6805,
        5069
    q = -145, K = 8, n = 12: 617, 853, 1207, 869, 1231, 887, 629,
        871
    q = 175, K = 4, n = 8: 101, 239, 223, 211
    q = 175, K = 4, n = 8: 143, 151, 157, 323
    q = -179, K = 5, n = 6: 211, 227, 251, 287, 341
    q = -217, K = 6, n = 9: 881, 1213, 1711, 1229, 1735, 1247
    q = -217, K = 6, n = 9: 977, 1357, 1927, 1391, 989, 1375
    q = 229, K = 3, n = 8: 53, 97, 65
    q = 233, K = 8, n = 13: 1907, 2977, 2291, 3553, 2723, 4201,
        3209, 2465
    q = 253, K = 1, n = 8: 1
    q = 269, K = 5, n = 9: 367, 685, 581, 503, 889
    q = 269, K = 5, n = 9: 431, 781, 653, 557, 485
    q = 295, K = 6, n = 10: 1213, 1967, 1549, 2471, 1927, 1519
    q = 337, K = 8, n = 16: 227, 509, 233, 259, 557, 251, 545, 493
    q = 431, K = 4, n = 9: 175, 239, 287, 323
    q = -473, K = 6, n = 8: 697, 809, 977, 1229, 1607, 1087
    q = -473, K = 6, n = 8: 745, 881, 1085, 1391, 925, 1151
    q = 481, K = 6, n = 12: 353, 385, 409, 427, 881, 781
    q = -485, K = 11, n = 17: 4249, 6131, 4477, 6473, 9467, 6979,
        5113, 7427, 5449, 7931, 5827
    q = 503, K = 2, n = 9: 19, 35
    q = 509, K = 1, n = 9: 1
    q = -601, K = 6, n = 7: 665, 697, 745, 817, 925, 1087
    q = 781, K = 5, n = 10: 431, 1037, 973, 925, 889
    q = 781, K = 5, n = 10: 503, 1145, 527, 1181, 1081
    q = 781, K = 5, n = 10: 557, 613, 655, 1373, 1225
    q = 781, K = 5, n = 10: 581, 631, 1337, 599, 1289
    q = 781, K = 5, n = 10: 653, 685, 709, 727, 1481
    q = -791, K = 8, n = 10: 919, 983, 1079, 1223, 1439, 1763, 2249,
        1489
    q = 943, K = 4, n = 10: 239, 415, 547, 323
    q = 997, K = 3, n = 10: 97, 161, 185
    q = 1021, K = 1, n = 10: 1
    q = -1163, K = 7, n = 10: 2491, 3155, 4151, 5645, 3943, 5333,
        3709
    q = -1163, K = 7, n = 10: 2683, 3443, 4583, 6293, 4429, 3031,
        3965
    q = -1163, K = 7, n = 10: 2707, 3479, 4637, 3187, 4199, 5717,
        3997
    q = -1163, K = 7, n = 10: 2899, 3767, 5069, 3511, 4685, 3223,
        4253
    q = 1201, K = 7, n = 13: 1339, 2609, 2257, 1993, 1795, 3293,
        1385
    q = -1241, K = 12, n = 18: 5233, 7229, 10223, 7357, 10415, 7501,
        10631, 7663, 5437, 7535, 5341, 7391
    q = 1319, K = 6, n = 11: 1549, 2983, 2567, 2255, 2021, 3691
    q = 1319, K = 6, n = 11: 1805, 3367, 2855, 2471, 2183, 1967
    q = -1417, K = 9, n = 12: 2153, 2521, 3073, 3901, 5143, 3503,
        2273, 2701, 3343
    q = 1631, K = 8, n = 13: 12377, 19381, 29887, 22823, 17525,
        27103, 20735, 15959
    q = 1631, K = 8, n = 13: 13529, 21109, 32479, 24767, 18983,
        14645, 22783, 17495
    q = 1631, K = 8, n = 13: 14501, 22567, 17333, 26815, 20519,
        15797, 24511, 18791
    q = -1675, K = 7, n = 9: 2123, 2347, 2683, 3187, 3943, 5077,
        3389
    q = -1675, K = 7, n = 9: 2219, 2491, 2899, 3511, 4429, 2903,
        3517
    q = -1675, K = 7, n = 9: 2363, 2707, 3223, 3997, 2579, 3031,
        3709
    q = 1805, K = 5, n = 11: 781, 1037, 1229, 1373, 1481
    q = -1843, K = 11, n = 17: 14267, 20479, 29797, 21887, 31909,
        23471, 34285, 25253, 18479, 26797, 19637
    q = 1909, K = 7, n = 12: 4663, 7949, 6439, 10613, 8437, 6805,
        5581
    q = 1909, K = 7, n = 12: 5095, 8597, 6925, 5671, 9461, 7573,
        6157
    q = -1931, K = 7, n = 8: 2059, 2123, 2219, 2363, 2579, 2903,
        3389
    q = 1967, K = 4, n = 11: 415, 803, 547, 451

**What is proved and what is not.** Clauses (a), (b) and (c) hold for
every q. For `|q| <= 2000` clause (d) is complete: with clause (a) it
names every narrow cycle, at every length. The uniform statement that
is proved is: a narrow cycle of `U_q` has `K < 2^33 |q|`, or it has
`2^8192 < K < |q|^64`; the second case needs `|q| > 2^128`. For
`|q| > 2^128` it is **not** proved that no narrow cycle has more than
`2^8192` odd elements: clause (c) bounds the cycles with
`2^8192 < K < |q|^64` and does not exclude them. The bounds on K
and z in clause (c) require no hypothesis on tight pairs.

**The offsets 1 and -1.** At `q = 1` the list has only `{1, 2}`, and
at `q = -1` only `{1}` and `{5, 7, 10}`. These are clause (a) of
[[theory/g0_cycles/L13505_cycle_spread_five_halves/_index|L13505]]
and clause (a) of
[[theory/g0_cycles/L14721_three_x_minus_one_cycle_spread_five_halves/_index|L14721]].
The proof here does not use either statement.

**Inputs, by kind.** The proof uses clause (d) of the statement of
[[theory/g0_cycles/L14701_rational_cycles_of_either_sign/_index|L14701]],
the ceilings for the least element of a cycle of `3y + c`; clause (b)
of the statement of
[[theory/g0_cycles/L14700_two_sided_log_bound/_index|L14700]], the
lower bound for `|n ln 2 - K ln 3|`; and one lemma from inside the
[[theory/g0_cycles/L13505_cycle_spread_five_halves/_proof|proof of L13505]],
Lemma 11.2, which is not part of the statement of L13505.
Clause (d) also uses two exact finite computations, which the
[proof page](_proof.md) marks as certificates. Everything else is
proved on the proof page. Standing names what these inputs rest on.

## What it says

The claim is about the shape of a cycle of `3x + q`: when can all its
odd elements lie within a factor `5/2` of the least element. For
`q = 1` the answer on file is "only in the cycle `{1, 2}`", and for
`q = -1` "only in `{1}` and `{5, 7, 10}`". For other q there are more
such cycles, and the claim lists them for `|q| <= 2000` and bounds
their size for every q.

A cycle that shares a factor g with q is g times a cycle of the
smaller offset `q/g`, so only primitive cycles need to be listed.
Dividing a primitive cycle of `U_q` by `|q|` gives a rational cycle of
`3x + 1` or `3x - 1` with denominator `|q|`, so the claim is also a
statement about rational cycles of those two maps, one denominator at a
time.

The proof follows the proof of L14721 and tracks q in every step. The
offset enters in five ways.

- **The margin.** `n ln 2 - K ln 3` has the sign of q. When
  `3z > |q|`, its absolute value is below `K |q| / (3z - |q|)`.
  The factor `|q|` also enters the ceilings of L14701 (d).
- **Integers in an interval.** The counts rest on the fact that an
  integer fixed modulo a power of 3 in a shorter interval is fixed. The
  intervals have length of order z for the integer cycle, whatever q
  is, so the clock does not change; but the thresholds `z > 4|q|` and
  `z >= 2^20 q^2` are needed before the margin is small enough.
- **The order of the doubled elements.** In a narrow cycle with
  `z > |q|`, take `t = 2` for odd elements `x < 2z` and `t = 1` for
  the rest. Order them by `y = t x` in `[2z, 4z)`. The values
  `3y + q t`, followed by twice the first value, increase strictly
  exactly when the cycle has no tight pair. This is equivalent to
  rank rotation by `n - K` as in (4.1). For `|q| = 1` no tight pair
  is possible. The cycle of `3x - 17`
  with the odd elements 73, 101, 143, 103 has the tight pair
  `(73, 143)`, its ranks do not rotate, and `gcd(n, K) = 2`.
- **Clusters.** Put `G = gcd(n, K)`, `K' = K/G` and
  `eta = |n - K log2 3|`. When `eta < 1/K'` and `eta <= 1/2`,
  Lemma 6.2 groups the normalized points `Y_i` into `K'` clusters
  of G points. The odd successor rotates the clusters. In the
  example with `q = -17`, the point 143 has `Y_i = 143` even though
  the preceding ordering uses `y = 286`.
- **Small cycles.** For each allowed `|q| <= 2000` the tree of least
  elements at depth 64 in `4|q| < z' < 2^45 |q|` gives exactly the
  minima above `4|q|` of the listed cycles and their multiples at q.
  Direct iteration accounts for the remaining minima.

The count of confined words of exponents in clause (b) needs no
ordering. For clause (c), the proof excludes `K > 2^8192` with
`K >= |q|^64` by counting clusters without ordering the points
inside them. The time index i determines the cluster by the residue
of `i (n/G)` modulo `K'`. The ceiling for `z/|q|` depends on `K'`
alone. The bound on equal pair sums costs a factor of `G^3` out
of the possible `G^4`, so the multiplicity G helps the count.

For clause (d), a tight pair followed backwards along the cycle
stays a pair of nearly equal or nearly doubled elements with an
integer defect. Each backward step requires divisibility by 3.
For each allowed `|q| <= 2000` the tree of these pairs, with a
tolerance covering `z >= 2^12 |q|`, is empty at depth 25. In that
range there is no tight pair and the ranks rotate. Proposition 8.1
applies the first count of Lemma 5.3 when `z >= 2^20 q^2` and
bounds smaller z directly.

## What it does not give

- **No exclusion above `2^8192` for the largest q.** For
  `|q| > 2^128` the claim does not exclude a narrow cycle with
  `2^8192 < K < |q|^64`; it bounds such a cycle.
- **No exclusion of tight pairs for every q.** The backward tree
  excludes tight pairs one q at a time, for `z >= 2^12 |q|`, and it
  cannot do so for every q: the proof page computes three narrow
  primitive cycles with a tight pair and `z > 2^12 |q|`, the smallest
  with 106 odd elements and an offset of 161 binary digits. No clause
  needs tight pairs to be excluded beyond `|q| <= 2000`.
- **Clause (b) is not sharp.** For `|q| <= 2000` the largest K in the
  list is 12, against the bound `2^33 |q|`. For `|q| > 2000` no bound
  below `2^33 |q|` is proved.
- **No bound independent of q.** The offsets `2^n - 3` all have the
  narrow primitive cycle through 1, and the offset `-7153` has one with
  12 odd elements. The claim gives no bound for K that holds for all q
  at once.
- **No wider band.** Nothing is claimed for a factor above `5/2`. The
  last comparison of the proof has the exponent `199/200` against 1.
- **No exclusion of other cycles.** A cycle with an odd element above
  `5z/2` is outside the claim. The claim does not decide which cycles
  `3x + q` has outside the band. Within the band every site is at
  most `max(5z/2, 15z/4 + |q|/2)` since each even step decreases it.
- **Nothing new about `3x + 1`.** At `q = 1` the claim is L13505 (a)
  again. It does not bear on the Collatz conjecture.
- **Not free of imports.** Through L14701 and L14700 the proof rests
  on two published results and on finite computations of other claims.

## What was on file and what is new

[[theory/g0_cycles/L13505_cycle_spread_five_halves/_index|L13505]]
(a) is the statement for `q = 1` and
[[theory/g0_cycles/L14721_three_x_minus_one_cycle_spread_five_halves/_index|L14721]]
(a) the statement for `q = -1`. L14721 claims nothing for `3x + c`
with another odd c; its proof has the rational cycle with denominator
7153 as a control.
[[theory/g0_cycles/L14701_rational_cycles_of_either_sign/_index|L14701]]
(d) gives the ceilings for the least element of a cycle of `3y + c`
that the proof here uses, and
[[theory/g0_cycles/L14700_two_sided_log_bound/_index|L14700]] the
bound behind them.
[[theory/g2_divergence/zeta/L268_chi_completeness_rotation/_index|L268]]
describes the positive cycles of `3x + c` by their words of exponents.
[[theory/g0_cycles/L2636_narrow_cycle_exclusion/_index|L2636]] treats
the factor 2 for the rational cycles of `3x + 1`: a word whose cycle
has all points within a factor 2 is mechanical, with `gcd(K, n) = 1`.

For positive rational cycles of `3x + 1`, that is for `q > 0`, larger
factors are on file under a hypothesis on the denominator:
[[theory/g0_cycles/L13713_correlated_pair_all_alphabet_cycle_spread_and_denominator_moments/_index|L13713]]
(d2) states that a primitive cycle with `K >= 2` and spread at most
2.68179 has `q > K^(1/65536)`, and
[[theory/g0_cycles/L13714_full_window_all_alphabet_spread_and_binary_sixfold_eightfold_exclusions/_index|L13714]]
(c1) states the same with 3.83525 for `2 <= u <= 2^16777216`, where u
is K divided by `gcd(n, K)`.
[[theory/g0_cycles/L15485_all_period_odd_spread_above_three/_index|L15485]]
states it at every `K >= 2` with 3.11212, and
[[theory/g0_cycles/L15499_fixed_distance_bounds_for_odd_spread/_index|L15499]]
(A) with 3.12725.
[[theory/g0_cycles/L13712_coupled_ternary_binary_cycle_counts_and_all_alphabet_spread_bounds/_index|L13712]]
(b1) counts, uniformly in the denominator, the rational periodic
points of bounded spread with exponents 1 and 2, with a constant that
is not effective. Read for a narrow primitive cycle of `U_q` with
`q > 0` and `K >= 2`, each of L13713 (d2), L15485 and L15499 (A) says
`K < q^65536`, at every K and with or without a tight pair. The claim
here uses none of them. Neither side contains the other: for
`q > 1` the bound `max(2^33 q, q^64)` of clauses (b) and (c) is
smaller, and the three statements cover the spread up to 2.68179,
3.11212 and 3.12725, each wider than `5/2`. None of the five treats
negative q, and none lists cycles.
[[theory/g0_cycles/L15441_cycle_counts_by_logarithmic_gap/_index|L15441]]
counts, for each denominator and for both signs, the rational cycles
whose `|n ln 2 - K ln 3|` is at least a given d; it has no statement
on the spread.

This result covers q of both signs and reduces narrow cycles to
primitive ones. Counting confined words gives clause (b). For narrow
cycles with `z > |q|`, the tight pair criterion characterizes the
strict order in Lemma 4.1 and the rank shift in (4.1).
Clause (c) also treats the cases in which the order fails. The proof
uses a backward tree of pair states. It also gives examples for large
offsets in which a tight pair occurs. The list in clause (d) comes
with trees of least elements for the 1334 offsets.

**The search behind "new".** A search on 2026-12-27 of the ledger, the
theory and research pages, the pages of the problems and the library's
cards for the map under its names (`3x + q`, `3x + c`, `3x + d`,
`3n + d`, `3y + c`, `T_c`, offsets, rational cycles with a
denominator) together with spread, narrow, five halves and `5z/2`,
for the cycles through 23, 37, 29, through 19, 23, 29 and through 73,
101, 143, and for the proof's own terms (tight pair, rotation of the
ranks, tree of least elements, confined paths) found the pages named
above, the paragraph on the sign test in `wiki/research/frontiers.md`,
and beyond them no spread statement for an offset of either sign, no
list of narrow cycles and no notion of a tight pair. The spread
statements found for positive rational cycles that rest on a
hypothesis, and those for integer cycles of `3x + 1` alone, are not
named above. No search of the literature outside the
repository was made, so nothing is asserted about what is in print.

## Standing

Proved, tier 0. The result is author-recorded and no independent
verification record is filed. Claude Fable wrote the argument. A
second pass of Claude Fable read the proof page line by line,
recomputed its comparisons, compared the cited clauses of L14701 and
L14700 with their cards and read the two tree routines of the evidence
against sections 7 and 8, and found no gap. That reading is not a
review under the verification rules and confers no tier. Both are
passes of one model. No Lean declaration covers the claim.

**Dependency roles.**

- *Used through their statements.* The tier 0
  [[theory/g0_cycles/L14701_rational_cycles_of_either_sign/_index|L14701]].
  Its clause (d) gives, for a cycle of `U_q` with K odd elements and
  least element z, the bound `3z < 2^53 |q| K^(31/6)` when `q > 0` and
  `3z - |q| < 2^53 |q| K^(31/6)` when `q < 0`, and the same with
  `8230 |q| K^2/ln 2` for `K <= 2^8192` and with `57 |q| K^2/ln 2` for
  `K <= 2^48`. It enters sections 3, 6 and 8 of the proof. And the
  tier 0
  [[theory/g0_cycles/L14700_two_sided_log_bound/_index|L14700]]. Its
  clause (b) says that `|n ln 2 - K ln 3| > 2^(-53) K^(-25/6)` for all
  integers n and `K >= 1`. It enters Lemma 6.4 of the proof, at the
  integers `n / gcd(n, K)` and `K / gcd(n, K)`, that is clause (c).
- *Used through one lemma of its proof.* The tier 0
  [[theory/g0_cycles/L13505_cycle_spread_five_halves/_index|L13505]].
  Lemma 11.2 of its proof bounds from below the chance that two pairs
  of random binary vectors have equal sums. It is proved inside that
  proof, it mentions no map, and it is not part of the statement of
  L13505. It enters section 6 only, that is clause (c). Lemma 6.5 of
  the proof here repeats the argument of Lemma 11.1 of that proof for
  lists of clusters and does not use its statement. Clause (a) of
  L13505 itself is not used.
- *Reached through L14701 and L14700.* Corollary 6.2 of the proof of
  L13505, with the published results that those claims use as stated
  and their finite computations; the cards of L14701 and L14700 name
  them.
- *Not a dependency.* The tier 0
  [[theory/g0_cycles/L14721_three_x_minus_one_cycle_spread_five_halves/_index|L14721]]
  is the template of the proof. No statement and no lemma of it is
  used; each step is proved again with q.
- *Finite computations of this claim.* The two certificates belong to
  clause (d). Clauses (a), (b) and (c) use only comparisons of
  numbers.

## How to verify

Read the [proof page](_proof.md) beside the
[[theory/g0_cycles/L14721_three_x_minus_one_cycle_spread_five_halves/_proof|proof of L14721]];
each lemma with a counterpart there names it and says what differs.
Check first the five places that have no counterpart: the count of
Lemma 3.1, with its two recursions; the case analysis of Lemma 4.1,
where the order of the doubled elements is tied to tight pairs; Lemma
6.2, where the clusters are set up, with its two hypotheses on eta;
Lemma 6.5, the bound for the equal pair sums of a list of clusters;
and Lemmas 7.1 and 7.2 with the description of the backward tree, on
which Proposition 7.3 rests. Then the comparisons with the least room:
step 2 of Proposition 8.1, which needs `2^617 >= 722^64`, the second
differences in Lemma 6.7, which need `(ln 2)^2 > 12/25`, and the end
of section 6, where the exponent is `199/200`. Then rerun the evidence
from the repository root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L14722_three_x_plus_q_cycle_spread_five_halves/evidence/main.py

The full run takes about a minute and a half, and `--quick` a few
seconds.
The [evidence page](evidence/_index.md) says what the checks can and
cannot show.

## Roadmap

No mathematical gap is known in the proof of the four clauses as
stated. The claim stands at tier 0 until an independent review of this
text is filed, and it inherits the tier 0 standing of L14701, L14700
and L13505 and their imports.

The open step is the range `2^8192 < K < |q|^64` for `|q| > 2^128`.
The hypothesis `K >= |q|^64` enters the proof of clause (c) twice: in
the lower bound for z, and in the last comparison, where q appears as
`|q|^(24/125)`. Whether a smaller power of `|q|` suffices there is not
worked out.

A second step is the size of K up to `2^8192`. Clause (b) comes from
the count of confined words, which bounds K by a power of z with the
exponent `log9 2`. The first count of the proof gives a smaller
exponent, but it is made for cycles without a tight pair. The clusters
of clause (c) need no such hypothesis, only that `n ln 2 - K ln 3` is
small against `gcd(n, K) / K`, so the first count might be made with
them; this is not attempted.

A third step concerns tight pairs. A bound `z < C |q|` for the narrow
cycles with a tight pair fails for `C <= 3663055`, by the computed
cycles of the proof page. Those cycles double a rotation by a
convergent of `log2 3`. Whether such a narrow cycle exists at every
convergent is not proved; six are computed.

Three smaller questions are left. Whether the list can be extended:
the trees cost about a tenth of a second for each offset, so
`|q| <= 4000` needs the range `2^47 |q|` and some minutes, and nothing
else changes in the proof. How large K can be in terms of `|q|` on a
narrow primitive cycle: the list has `K <= 12`, and clause (b) allows
`2^33 |q|`. And whether the larger factors that L13713, L13714,
L15485 and L15499 state for positive q carry to negative q.
