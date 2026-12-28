---
name: theory/g0_cycles/L14702_three_x_minus_one_cycle_floor
desc: |
  A cycle of the map 3x - 1 on the positive integers has least
  element z with 3z - 1 < 2^53 K^(31/6). Every cycle other than
  the three through 1, 5 and 17 has z > 2^30, so by Legendre's
  criterion it has K = 31867 or K >= 33413 odd elements.
tags: []
sources: []
id: L14702
statement: |
  U(x) = x/2 for even x and (3x - 1)/2 for odd x on the positive
  integers. Let a cycle of U have n elements, K odd elements and
  least element z, and let alpha = log2 3.
  (a) z is odd, 0 < K ln 3 - n ln 2 < K/(3z - 1), and
  3z - 1 < 2^53 K^(31/6). If K <= 2^8192 then
  3z - 1 < 8230 K^2/ln 2, and if K <= 2^48 then
  3z - 1 < 57 K^2/ln 2.
  (b) Every cycle other than the three cycles through 1, 5 and 17
  has z > 2^30.
  (c) Every such cycle has K = 31867 with n = 50508, or
  K >= 33413. In particular K >= 31867.
  The proof uses L14701, L14700 and Corollary 6.2 of the proof of
  L13505, Khinchin's Theorem 19 (Legendre's criterion) as stated,
  and two exact finite computations: a scan of the odd starts
  below 2^30, and the convergents of alpha with denominator below
  33413.
  [map: shortcut 3x-1]
status: proved
tier: 0
depends_on: [L13505, L14700, L14701]
created: 2026-12-24T10:50:53Z
updated: 2026-12-26T12:30:53Z
---

# theory/g0_cycles/L14702_three_x_minus_one_cycle_floor

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L14702_three_x_minus_one_cycle_floor/_proof|_proof]]: Negation carries 3x - 1 to the shortcut map on negative
integers, so L14701 gives the ceiling. A scan of the odd starts
below 2^30 gives the floor, and Legendre's criterion with the
convergents below 33413 turns it into a bound on K.

[[theory/g0_cycles/L14702_three_x_minus_one_cycle_floor/evidence/_index|evidence/]]: A scan of every odd start below 2^30 under 3x - 1, the three
known cycles, and the convergents of log2 3 with denominator
below 33413 that the Legendre window admits.

***

**A cycle of $3x-1$ other than the three known ones has least
element above $2^{30}$ and at least $31867$ odd elements.**

## Statement

On the positive integers let $U(x)=x/2$ for even $x$ and
$U(x)=(3x-1)/2$ for odd $x$. Take a cycle of $U$ with $n$ elements,
$K$ odd elements and least element $z$, and put $\alpha=\log_2 3$.

* **(a)** $z$ is odd,
  $$
   0<K\ln3-n\ln2<\frac K{3z-1},\qquad 3z-1<2^{53}K^{31/6}.
  $$
  If $K\le2^{8192}$ then $3z-1<8230K^2/\ln2$, and if $K\le2^{48}$
  then $3z-1<57K^2/\ln2$.
* **(b)** Every cycle other than the three cycles through $1$, $5$
  and $17$ has $z>2^{30}$.
* **(c)** Every such cycle has $K=31867$ with $n=50508$, or
  $K\ge33413$. In particular $K\ge31867$.

The proof uses
[[theory/g0_cycles/L14701_rational_cycles_of_either_sign/_index|L14701]],
[[theory/g0_cycles/L14700_two_sided_log_bound/_index|L14700]] and
Corollary 6.2 of the
[[theory/g0_cycles/L13505_cycle_spread_five_halves/_proof|proof of L13505]],
Khinchin's Theorem 19 (Legendre's criterion) as stated, and two
exact finite computations that the
[[theory/g0_cycles/L14702_three_x_minus_one_cycle_floor/evidence/_index|evidence]]
reruns.

## What it says

The map $x\mapsto-x$ carries $U$ to the shortcut map $T$ of $3x+1$
on the negative integers, so (a) is L14701 at $c=-1$. The three
known cycles are $\{1\}$, the cycle of $5,7,10$ and the cycle of
eleven elements through $17$, with $(n,K)$ equal to $(1,1)$,
$(3,2)$ and $(11,7)$. Clause (b) is a finite scan: every odd start
below $2^{30}$ other than $1$, $5$ and $17$ reaches a smaller odd
value. Then $3z-1>3\cdot2^{30}-1$, and the window of L14701 (e)
says that for $K\le33412$ the ratio $n/K$ is a convergent of
$\alpha$ from below within $1/(\ln2\,(3\cdot2^{30}-1))$. Only one
convergent with denominator below $33413$ is that close:
$50508/31867$.

## What it does not give

The statement excludes no cycle and constructs none, and it keeps the
case $K=31867$, $n=50508$. Joined with
[[theory/g0_cycles/L15011_closing_word_strip_from_balanced_minimum/_index|L15011]]
(a), that case is excluded: at the cell $(50508,31867)$ the number
$Q$ of L15011 is $1054720842<2^{30}$, so such a cycle would have
least element below $2^{30}$, which (b) forbids. The evidence
computes $Q$ exactly. The range $2^{30}$ is chosen
so that the scan runs in a minute or two; it is not the limit
of the method, and it is not claimed to be the largest range checked
anywhere. The bound on $K$ grows like the square root of the range.

## What was on file and what is new

[[theory/g0_cycles/L3_cycle_product_identity/_index|L3]] (v) records
that on negative cycles of $3x+1$, which are the cycles of $3x-1$,
the product identity has every factor below $3$ and that the
positive bounds do not apply there.
[[theory/g0_cycles/L13573_closing_count_pinning_law/_index|L13573]]
(a) shows that $z$ is odd and at most $\lfloor1/(3-2^{n/K})\rfloor$,
which gives the first inequality of (a), and L15011 (a) bounds $z$ by
a smaller number $Q$.
[[theory/g0_cycles/L905_coarse_negative_cycle_burden/_index|L905]]
classifies negative cycles under an unproved uniform estimate. The
spread remark at the end of the proof of L13505 uses the cycle of
$5$ and $7$. The library's card on
[[../library/wegner_2021_collatz_problem_generalized_3x_k/_index|Wegner (2021)]]
reports, by the paper's account, that every orbit of $3x+1$ from a
start prime to $6$ of absolute value at most $2\cdot10^7$ ended in a
cycle that the paper lists; for negative starts this is the map $U$.
The card on
[[../library/angeltveit_2026_improved_collatz_check_algorithm/_index|Angeltveit (2026)]]
reports a run of his convergence check for $U$ and lists $68$ path
records of $U$, the last at a start above $9\cdot10^{17}$; the range
of that run is not stated. Neither computation is rerun here.
[[theory/g0_cycles/L15019_mixed_christoffel_words/_index|L15019]],
read for $x\mapsto-T(-x)$, which is $U$, excludes every cycle of $U$
whose parity word is a product of lower, or of upper, Christoffel
words with at least two distinct slopes, all on one side of
$\log_3 2$, at any size; it bounds neither $z$ nor $K$, and (b) and (c) exclude no
parity word. New
here are the ceilings of (a), a range for the least element checked
by a program in the repository, and the lower bound on $K$.

**The search behind "new".** A search on 2026-12-24 with `git grep`
of the ledger, the theory and research pages, the library's cards
and the paper's parts for the map $3x-1$ under its several names,
negative cycles, the cycles through $-1$, $-5$ and $-17$, verified
ranges and bounds on the odd count found L3, L6, L112 (which uses the
three negative cycles as germs), L905, L13573, L15010, L15011,
L15014, remarks in research pages and the library's cards on Wegner
and on Angeltveit, and no range checked by a program in the
repository and no lower bound on $K$. No search of the literature
outside the repository was made.

## Standing

Proved, tier 0. The result is author-recorded and no independent
verification record is filed. Clause (a) and a Legendre bound on
$K$ from a smaller scanned range come from a working text by Claude
Opus (versions 5.5 and 5.6). A second reader, a separate
fresh-context session of Claude Opus (versions 5.5 and 5.6) charged
to refute that text, found the argument to hold. The card's author,
a separate session of Claude Opus (versions 5.5 and 5.6) that took
no part in the working text or its check, chose the range $2^{30}$,
wrote and ran the scan and the convergent search, and derived the
bound on $K$. L14701 and Khinchin's Theorem 19 are used as stated.
Before the card was filed, a further separate fresh-context session
of Claude Opus (versions 5.5 and 5.6) rederived each step of the
proof and ran the evidence; that reading is not a review under the
verification rules and confers no tier. Every reader is a language
model in its own context and none is a human reader; the author and
the readers are one model family in separate contexts.

**Dependency roles.** The tier 0
[[theory/g0_cycles/L14701_rational_cycles_of_either_sign/_index|L14701]]
gives (a) through its clauses (b) to (d) at $c=-1$, and the
convergent window (e) used in (c). The tier 0
[[theory/g0_cycles/L14700_two_sided_log_bound/_index|L14700]] and
Corollary 6.2 of the proof of the tier 0
[[theory/g0_cycles/L13505_cycle_spread_five_halves/_index|L13505]]
enter through L14701. Khinchin's Theorem 19 enters through L14701
(e); through L14700 and L13505 the proof also rests on Khinchin's
Theorem 13 and the published bounds on primes.

## How to verify

In the [proof](_proof.md) check the conjugacy with $T$, the
reduction of (b) to a scan of odd starts, and the arithmetic of the
Legendre window. Then run the
[[theory/g0_cycles/L14702_three_x_minus_one_cycle_floor/evidence/_index|evidence program]].
Its scan uses 64-bit integers and stops with a failure if a value
could leave their range; below $2^{16}$ it is repeated with Python
integers on the map $U$ itself.

## Roadmap

A larger scan raises both floors at once: a range $N$ gives
$K\ge\sqrt{(\ln2)(3N-1)/2}$ apart from the convergents that the
window admits. With the join with L15011 (a) above, clause (c) can
be stated as $K\ge33413$; the statement keeps the form that its
second reader checked.

[[theory/g0_cycles/L14721_three_x_minus_one_cycle_spread_five_halves/_index|L14721]]
(tier 0) uses (a), (b) and (c) to prove that a cycle of $U$ other
than $\{1\}$ and $\{5,7,10\}$ has an odd element above $5z/2$.
Clauses (b) and (c) close the range $K\le2^{8192}$ there: its first
count gives $K<2^{71/5}$, below the floor $31867$.
