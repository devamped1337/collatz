---
name: theory/g0_cycles/L14722_three_x_plus_q_cycle_spread_five_halves/evidence
desc: |
  Exact checks for the narrow cycles of 3x + q: the 80 listed cycles,
  the count of confined words, the order and rank lemmas on the cycles
  of words, the cluster and cell lemmas on cycles with gcd(n, K) > 1,
  every integer comparison of the proof, the two certificates (the trees
  of pair states and of least elements for |q| <= 2000), six cycles with
  a tight pair and a large least element, a direct search, and controls
  at q = 1, -1, 7, -17 and -7153.
tags: []
sources: []
created: 2026-12-26T13:48:14Z
updated: 2026-12-27T05:14:06Z
---

# theory/g0_cycles/L14722_three_x_plus_q_cycle_spread_five_halves/evidence

[[theory/g0_cycles/L14722_three_x_plus_q_cycle_spread_five_halves/_index|..]]

[[theory/g0_cycles/L14722_three_x_plus_q_cycle_spread_five_halves/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L14722_three_x_plus_q_cycle_spread_five_halves/evidence/main.py

The full run takes about a minute and a half and makes 97 checks.
`--quick` makes the same 97 checks on reduced ranges and takes a few
seconds: the offsets with `|q| <= 100` in the place of 2000, words of
at most 10 exponents in the place of 16, the rotation by 84/53
repeated at most twice in item 5, the doubled cycles of item 6 up to
84/53, the direct search below `2^12` in the place of `2^14`, and the
first control below `2^45` in the place of `2^53`. Exit status 0 means
every check passed. The
program uses the Python standard library and the repository checker,
reads no input and writes no file.

Integer and fraction arithmetic is exact. `ln 2` and `ln 3` enter only
through two rational bounds each, from the series of `2 atanh(1/3)` and
`2 atanh(1/5)` at 256 bits, and a comparison counts only when it holds
at the unfavourable bound.

**What the checks can and cannot show.** [The proof](../_proof.md)
marks two finite computations as **Certificate**: the tree of pair
states of section 7, which item 6 reruns, and the tree of least
elements of section 8 with the direct iteration below `4|q|`, which
item 7 reruns. This proof of clause (d) requires both. Only the full run
reruns them over the whole range `|q| <= 2000`; `--quick` reruns them
for `|q| <= 100`. Clauses (a), (b) and (c) use no computation of this
program beyond the comparisons of items 2, 4 and 5. The other items
confirm identities and constants on cycles that exist: the 80 listed
cycles, the narrow primitive cycles that the words of exponents in
`{1, 2}` give for the offsets `2^n - 3^K` and their divisors, and the
cycles that items 5 and 6 build from rotations. No narrow cycle with
`z >= 2^20 q^2` is known, so Lemma 5.3 (ii) and (iii) and the count of
section 6 cannot be run on one. In particular no test cycle has the
small eta of Lemma 6.7, under which the clusters are far apart
against their width; that step rests on the written proof and on the
model data for Lemma 6.5. The program checks neither Lemma 11.2 of the
proof of L13505, which the proof cites, nor the ceilings of L14701 (d)
and the bound of L14700 (b); the evidence of those claims tests them.
The doubled cycles of item 6 are used by no clause. A passing run does
not replace the reading of the proof.

**What is checked.** Section and lemma numbers are those of the proof
page.

1. **Section 2.** Each of the 80 listed cycles is a cycle of its map
   with an odd least element, has its odd points in `[z, 5z/2]`, and
   has all its elements prime to q. Each satisfies the step identity
   of Lemma 2.1 (ii), the product identity, the sign rule for
   `n ln 2 - K ln 3` and the bound `K |q| / (3z - |q|)` when
   `3z > |q|`. The numbers of listed cycles with K = 1, ..., 12 are
   10, 5, 7, 10, 13, 9, 15, 7, 1, 0, 2 and 1; in quick mode, for
   `|q| <= 100`, there are 20 cycles with K at most 5. Every word
   gives a cycle of `U_q` for `q = 2^n - 3^K` with the exponents of
   the word and one common factor with q at all its odd points, and
   the words of at most 16 exponents give narrow primitive cycles with
   every K from 1 to 16.
2. **Section 3.** On seven pairs `(z, q)` with `z > 4|q|`, the words
   of confined real paths of length k number at most
   `(k + 1) 2^((k + 1)/2)` for `k <= 14`, and the forward and backward
   words of length m at one of 17 points at most `2^ceil(m/2)` for
   `m <= 10`. On every narrow test cycle with `z > 4|q|`, 281 cycles
   in the full run, the exponents are 1 or 2, the odd points have
   distinct words of length `k_0`, and
   `K <= (k_0 + 1) 2^((k_0 + 1)/2)`. The constants of the ceilings
   (3.2) and (3.3) and of Proposition 3.2: the comparison (3.4) fails
   from `h = 33 + L` on, and directly at every integer L up to 8192.
3. **Section 4.** The test cycles are the narrow primitive cycles of
   the words together with the listed cycles: 1228 cycles, of which
   1195 have `z > |q|`. On each of the 1195 the numbers `3y + q t`
   increase along the extended list exactly when there is no tight
   pair. 829 have a tight pair, and these are exactly the ones whose
   ranks do not rotate; each of them has `z < 27 |q|`, which is an
   observation and not a lemma of the proof. On the other 366 the
   ranks advance by `s = n - K`, identity (4.1) holds,
   `gcd(s, K) = 1`, and Lemmas 4.3 and 4.4 hold exactly. In quick mode
   the numbers are 133, 122, 59 and 63.
4. **Section 5.** On the cycles with rotating ranks the endpoint
   identity of Lemma 5.1 holds at the clocks `ceil(log3(2z))` and
   `ceil(log3(4z))`, and at the clock `k_0` the floors and tolls
   determine the starting rank. For four triples `(K, s, M)` the cells
   are at most `3k + 1` intervals, their ending ranks are consecutive
   and their available positions add up to `k M`. The comparisons
   behind `rho < 13/64` and `6^rho < 3/2`, the bound
   `(9/16) 12^(1/2) < 2`, the increase of psi up to `k = 9` and its
   decrease from there on, `psi(9)^2 < 1/256`, and
   `9 * 2^(1/16) < 19/2`.
5. **Section 6.** The test cycles are the narrow test cycles of item
   3 that satisfy `eta < 1/K'` and `eta <= 1/2`, which are 23 cycles,
   6 of them with `gcd(n, K) > 1`, and 50 narrow cycles built from the
   rotations by 19/12 and 84/53, repeated one to four times, with
   tolls 1 chosen at free ranks by a fixed sequence of bits; 39 of the
   50 have `gcd(n, K) > 1`, and each of the 39 has a tight pair. On
   every one of these cycles: `m_i - E_i` is 0 or 1, the normalized
   points are distinct, each rank has `gcd(n, K)` indices, the ranks
   advance by `n'`, the step identity of Lemma 6.2 (iii) holds, the
   toll 1 occurs at the first `M'` ranks only, and the positions of
   Lemma 6.2 (i) hold exactly; the cells of the clock
   `ceil(log3(4z))` are at most `3k + 1` intervals of ranks with
   consecutive ending ranks; the endpoint identity of Lemma 6.3 holds
   from every index; and in every cell, on at most 40 of its indices,
   two pairs of indices with equal sums of toll strings have sums of
   endpoints that are congruent modulo `3^k`, and equal when
   `2 eta <= 1/K'`. On every cell of at most 40 indices of a cycle
   with `2 eta <= 1/K'`, `(3/8)^b` is at most the proportion of the
   quadruples of endpoints with equal sums. As a control, 7858 pairs
   of unequal sums of toll strings are compared, and none has
   congruent sums of endpoints. The cycle of `U_7` through 5 and 11
   has `K' = 1` and `1/2 < eta < 1`, outside the hypotheses of Lemma
   6.2. On 90 clustered convex lists of integers, with up to 14
   classes of up to 4 points, the quadruples with equal pair sums
   number at most `192 G^3 N'^(5/2)`, the bins satisfy the bound
   `64 N'^(5/2)` of step 2 of Lemma 6.5, and the pairs of pairs in
   equal or adjacent bins number at most three times the sum of the
   `R_v^2`. The comparisons of Lemma 6.1 at `h = 8192`, of Lemmas 6.6
   and 6.7 with the bounds on `ln 2`, the bounds on sigma, the
   constant 816 with the arithmetic of the exponents, and the last
   comparison at `h = 8192`. In quick mode the numbers are 15, 6, 34,
   23 and 1922.
6. **Section 7.** On every narrow test cycle with `z > 4|q|`, every
   pair state `(m, c)` with `|c| <= 2|q|` is followed one step back:
   18721 states in the full run. None has `mu = 2`, and the step of
   the tree, with the tolerance `5|q|/(2z)` that Lemma 7.2 asks, keeps
   the true predecessor with its position. From each of the 587 tight
   pairs of those cycles the true chain of states is followed for
   three laps and found in the tree at every depth. *The certificate:*
   for each of the 1334 offsets with `|q| <= 2000` the tree of pair
   states with the tolerance `2^(-10)` becomes empty; the greatest
   first empty depth is 25, the trees have 517954 nodes, and every
   node has `|c| <= 2|q|`. In quick mode, for the 66 offsets with
   `|q| <= 100`, the numbers are 9 and 1186. *The doubled cycles:* for
   each of the six convergents of the proof page the word with one
   toll 1, at the index below `K'` whose rank is positive, at most
   `w K'` and nearest to `floor(4K'/25)` or to 1 if that is 0, gives a
   narrow primitive cycle with `2K'` odd points and `2n'` elements,
   and the path of its least element returns to it. The number of
   binary digits of `|q|` and `floor(z / |q|)` are the pinned numbers
   of the table, and the last three cycles have `z > 2^12 |q|`. Lemma
   6.2 holds on the five cycles that satisfy its hypotheses, with
   `gcd(n, K) = 2` and tolls that differ at one index below `K'`; the
   hypothesis fails at 65/41. Each cycle has exactly one tight pair,
   and its c satisfies `c (2^(n') + 3^(K')) = q 3^(K'-1)`. The true
   chain of pair states from that pair returns to its first state
   after `2K'` steps, has `5|c| < |q|` for three laps, and is followed
   to that depth by a path of the tree, with the tolerance `2^(-10)`
   on the three cycles with `z > 2^12 |q|` and `5|q|/(2z)` on the
   others. The cycle at 84/53 has the q, z and x printed on the proof
   page. On every narrow test cycle and doubled cycle with `3z > |q|`
   the two bounds for `z / |q|` by `K / |n ln 2 - K ln 3|` hold. In
   quick mode the doubled cycles are the first four.
7. **Section 8.** The comparisons of steps 1 and 2 of Proposition 8.1
   at `L = 11`, which fail at `h = 48` and at `h = 20` and from there
   on. *The certificate:* for each offset the tree of the odd `z'`
   with `4|q| < z' < 2^45 |q|` is walked to depth 64, and its members
   there are the least elements above `4|q|` of the listed cycles and
   of their multiples; direct iteration from every odd `z' <= 4|q|`
   finds the least elements at most `4|q|` of the same cycles and no
   other narrow cycle; each member of a tree at depth 64 is the least
   element of a narrow cycle; and the primitive cycles found are the
   80 listed ones. The last depth at which some tree has another
   member is 53, the widest level has 2052 words, and the trees have
   15921768 words; in quick mode 44, 1161 and 418005. Separately, a
   direct search of the odd `z < 2^14` for every offset finds the same
   narrow cycles and no path that is confined for ever without
   returning, and for `|q| <= 25` the tree below `2^13` agrees with
   direct iteration at every depth up to 64.
8. **Controls.** With `q = -1` and `q = 1` and the range
   `3 <= z' < 2^53` the tree program gives the numbers on file in
   L14721 and L13505: one member, the number 5, from depth 42 with
   widest level 2049 and 9415 words, and an empty tree at depth 41
   with widest level 2048 and 9651 words. The list has the cycle
   through 1 for `q = 2^m - 3` with `1 <= m <= 10` and no other cycle
   with `K = 1`. The word 1, 1, 2, 2, 1, 2, 2, 1, 1, 2, 2, 2 gives for
   `q = -7153` a narrow primitive cycle with least element 1416233; it
   has `z > 4|q|`, no tight pair and rotating ranks. The cycle of
   `U_(-17)` through 73 has the one tight pair `(73, 143)`, its ranks
   do not rotate and `(n, K) = (6, 4)`; its least element is below
   `2^12 * 17`, so Proposition 7.3 does not apply to it. The comparison
   of step 2 does not yet fail at `h = 19`, the last comparison of
   section 6 not at `h = 4096`, and (3.4) not at `L = 0`, `h = 20`.
   The controls on unequal sums and on the cycle of `U_7` are in
   item 5.
