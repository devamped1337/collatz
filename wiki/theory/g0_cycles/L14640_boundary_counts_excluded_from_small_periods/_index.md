---
name: theory/g0_cycles/L14640_boundary_counts_excluded_from_small_periods
desc: |
  For a nontrivial cycle of coprime length A and odd count K, the
  boundary count d exceeds 5 at any length, 13 from K = 2^16, 14 from
  K = 2^18, and 20 from K = 2^19. Under the hypothesis that every start below
  2^68 reaches 1, it cannot have d <= 356. The argument of L2986 is rerun
  with the minimum bound of L13505 (b) and the margin of L13628 (1a). It
  gives nothing for cycles with a large boundary count.
tags: []
sources: []
id: L14640
statement: |
  Use the shortcut map T(x) = x/2 for even x and T(x) = (3x + 1)/2 for
  odd x on the positive integers. Let x_0, ..., x_(A-1) be a cycle of T
  other than {1, 2} in orbit order, with least period A and K odd
  elements, and suppose gcd(A, K) = 1. Put b_i = 1 when x_i is odd and
  b_i = 0 otherwise, J = {-K i mod A : b_i = 1}, and let the boundary
  count d be the number of r in Z/A such that exactly one of r and r + 1
  lies in J. Equivalently d is the number of i in Z/A with
  b_i != b_(i + ell), where ell K = 1 mod A. The count d is even and at
  least 2. Then:
  (a) d <= 5 is impossible;
  (b) if K >= 2^16, then d <= 13 is impossible;
  (c) if K >= 2^18, then d <= 14 is impossible;
  (d) if K >= 2^19, then d <= 20 is impossible;
  (e) under the hypothesis (H68) that every positive integer below 2^68
  reaches 1 under T, d <= 356 is impossible.
  The proof uses L13505 (b), which rests on Dusart's published bound
  theta(x) - x < x/36260 for the sum of ln p over the primes p <= x and
  on Khinchin's Theorems 13 and 19 on continued fractions, each used as
  stated.
  [map: shortcut T]
status: proved
tier: 0
depends_on:
  - L46
  - L13505
  - L13628
created: 2026-12-24T10:01:13Z
updated: 2026-12-26T04:14:58Z
---

# theory/g0_cycles/L14640_boundary_counts_excluded_from_small_periods

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L14640_boundary_counts_excluded_from_small_periods/_proof|_proof]]: A q-block of the rotation by K/A meets each arc of J within three of
its share, so k_i stays near i K/A. With the least element below
(2^53/3) K^(31/6) every element has a short binary length, and two
phases with one window would coincide. A finite criterion per row,
doubled across dyadic brackets, gives the table.

[[theory/g0_cycles/L14640_boundary_counts_excluded_from_small_periods/evidence/_index|evidence/]]: Exact decisions of the criterion for the five rows, failing controls
just past two of them, and tests of the discrepancy, window and height
lemmas on every word and rational cycle of length at most 14.

***

**A cycle whose length and odd count are coprime cannot have a small
boundary count: none has d <= 5, none with K >= 2^18 has d <= 14, none
with K >= 2^19 has d <= 20, and under (H68) none has d <= 356.**

## Statement

Let $T(x)=x/2$ for even $x$ and $T(x)=(3x+1)/2$ for odd $x$. Take a
cycle $x_0,\dots,x_{A-1}$ of $T$ other than $\{1,2\}$, in orbit order,
with least period $A$, $K$ odd elements and $\gcd(A,K)=1$. Let $b_i$ be
the parity of $x_i$, put $J=\{-Ki \bmod A : b_i=1\}\subset\mathbb Z/A$,
and let the boundary count $d$ be the number of $r\in\mathbb Z/A$ with
exactly one of $r$ and $r+1$ in $J$. With $\ell K\equiv1 \pmod A$ this
is the number of $i$ with $b_i\ne b_{i+\ell}$, and it is even and at
least 2. No such cycle has a boundary count in the following ranges.

| Odd count | Excluded boundary counts | Fraction used |
| --- | --- | --- |
| every $K$ | $d\le5$ | $41/65$ |
| $K\ge2^{16}$ | $d\le13$ | $306/485$ |
| $K\ge2^{18}$ | $d\le14$ | $306/485$ |
| $K\ge2^{19}$ | $d\le20$ | $665/1054$ |
| every $K$, under (H68) | $d\le356$ | $190537/301994$ |

Here (H68) is the hypothesis that every positive integer below $2^{68}$
reaches 1. The proof uses
[[theory/g0_cycles/L13505_cycle_spread_five_halves/_index|L13505 (b)]],
which rests on Dusart's published bound for the sum of $\ln p$ over the
primes and on Khinchin's Theorems 13 and 19 on continued fractions.

## What it says

The boundary count measures how far the parity word is from a rotation
word. It is 2 exactly when $J$ is one arc, that is, when $b_i$ codes the
rotation by $-K/A$ through one interval of length $K/A$. Each row
excludes every parity word whose set $J$ is a union of at most $d/2$
arcs. Because $d$ is even, the first two rows exclude $d\le4$ and
$d\le12$.

Every nontrivial cycle has $K\ge12276$ by
[[theory/g0_cycles/L13628_unconditional_cycle_margin_and_union_upgrade/_index|L13628 (1a)]],
so the first row holds at every length.
[[theory/g0_cycles/unit_support/L14485_twenty_odd_primes/_index|L14485]]
has the larger floor $K\ge10781274$, from its own computation that
every start below $2^{40}$ reaches 1. With that floor the fourth row
holds at every length: no nontrivial cycle with $\gcd(A,K)=1$ has
$d\le20$. The rows themselves do not use that computation. Under (H68)
every nontrivial cycle has $K\ge72057431991$ by
[[theory/g0_cycles/L46_records_are_rungs/_index|L46 (T7)]], so the
last row holds at every length too.

## What it does not give

The rows need $\gcd(A,K)=1$, so that the rotation by $K$ orders the
phases. For each row the boundary count is fixed while $K$ grows. A
generic parity word has a boundary count that grows with $K$, and
nothing on file bounds $d$ for a hypothetical cycle, so these rows do
not exclude cycles in general.

For the map $3x-1$ the cycles with $K=1$, 2 and 7 are far too short
for the window count of the proof. The rows separate $3x+1$ from $3x-1$
only through the finite computation behind $K\ge12276$, not through the
sign of $A\ln2-K\ln3$: a two-sided bound on that form would bound the
least element of a $3x-1$ cycle in the same way.

## What was on file and what is new

[[theory/g0_cycles/L2986_fixed_boundary_cycle_exclusion/_index|L2986]]
proves the window argument under the premise that the least element is
below $(2^{18433}/3)K^{17/3}$, with the bound $K+1$ on $e^{\Lambda}$. Its
table starts with $d\le13$ from $K\ge2^{22}$ and $d\le20$ from
$K\ge2^{24}$, and reaches $d\le356$ from $K\ge2^{41}$, all under that
premise.
[[theory/g0_cycles/L2978_bounded_boundary_large_cycle_exclusion/_index|L2978]]
gives $d\le14$ from $K\ge2^{24}$ under the minimum premise that
[[theory/g0_cycles/L2921_uniform_sector_cycle_minimum/_index|L2921]]
supplies. That premise, which L2986 uses too, follows from L2921 and
also from L13505 (b), since $2^{53}K^{31/6}\le2^{18433}K^{17/3}$; so
the rows of L2986 and L2978 hold for every such cycle at their own
thresholds. With the floor $K\ge10781274>2^{23}$ of L14485 the row
$d\le13$ of L2986 then holds at every length. The interval and grid
discrepancy is the mechanism of
[[theory/g0_cycles/L2977_rotation_discrepancy_cycle_exclusion/_index|L2977]].

Part of row (a) is on file by other arguments. When $d=2$ the set $J$ is
one arc and the parity word is mechanical, and
[[theory/g0_cycles/L2551_balanced_word_conductor/_index|L2551]]
shows that a mechanical word with coprime counts has numerator prime to
$2^A-3^K$, so it gives no nontrivial integer cycle at any length.
[[theory/g0_cycles/L1094_two_arc_coprime_shell/_index|L1094]]
excludes, at every coprime pair with $K<A<2K$, each word made from the
mechanical word by moving by one place the odd steps whose residues
modulo $K$ fill at most two arcs. Those words include some with $d=4$
and some with larger $d$, but not every word with $d=4$.
[[theory/g0_cycles/L15014_two_units_of_displacement/_index|L15014 (iii)]]
excludes, at coprime counts, the positive words made from the
mechanical word by moving its odd steps by one or two places in total.
Some words with $d=4$ are of this kind, but not all of them.
[[theory/g0_cycles/L15019_mixed_christoffel_words/_index|L15019]], the
theorem of Subbarao in the manuscript's section on cycles, excludes at
every $K$, with no condition on $\gcd(A,K)$, the cycles whose parity
word is a product of lower Christoffel blocks, or of upper ones, with at
least two distinct slopes all on one side of $\log_3 2$. Neither result
contains the other: such products can have boundary counts far above
these rows, and a word with $d\le5$ need not be such a product (at the
coprime pairs with $K\le8$ and $A=\lceil K\log_23\rceil$, no word with
$d=4$ is one).

[[theory/g0_cycles/L15013_sums_of_consecutive_gaps/_index|L15013]]
bounds another count from below. For $h$ with $hA\equiv1\pmod K$ and
$b=(hA-1)/K$ let $J_h$ be the number of odd steps from which the next
$h$ gaps between odd steps do not sum to $b$; an integer cycle with
coprime counts has $J_h\ge\sqrt{K\log_23}-O(\log K)$. Since
$bK\equiv-1\pmod A$, $d$ is the number of $i$ with $b_i\ne b_{i+b}$,
and half of these have $b_i=1$ and $b_{i+b}=0$, so $d\le2J_h$. A lower
bound for $J_h$ therefore gives none for $d$.

What is new is the same argument with the much smaller bound
$z<(2^{53}/3)K^{31/6}$ of L13505 (b) and the margin $A-K\log_2
3<0.99254$ of L13628 (1a). The part of the window length that does not
depend on $d$ drops from $18435+7\lceil\log_2(K+1)\rceil$ bits to at
most $55+(31/6)\log_2K$. The thresholds fall to the rows above, and
with the floor $K\ge12276$ the first row needs no lower bound on $K$.
The last row combines the margin of L13628 (1b) and the floor of L46
(T7). So rows (b), (c) and (d) are stronger than the rows $d\le13$ from
$K\ge2^{22}$, $d\le14$ from $K\ge2^{24}$ and $d\le20$ from $K\ge2^{24}$
of L2986 and L2978; under (H68), row (e) extends their row $d\le356$,
which starts at $K\ge2^{41}$, to every $K$; and row (a) has no
counterpart among their rows, and is new for the words with $d=4$ that
neither L1094 nor L15014 reaches. Rows (a) to (d) rest on the
computations behind L13628 and not on the one behind L14485. If that
one is used as well, L2986 already excludes $d\le13$ at every length,
and these rows add only the counts $14\le d\le20$ for $10781274\le
K<2^{24}$.

**The search behind "new".** Run on 2026-12-24 over the ledger, the
research pages, the theory pages and the library, by fixed strings:
`boundary count`, `cyclic boundaries`, `rotation discrepancy`, `17/3`,
`J={-K i`, `(2^53/3)`, `K^(31/6)`, `d<=14`, `d<=13`, `2^16`,
`mechanical word` and `interval component`. The ledger rows found that
concern this boundary count are those of L2977, L2978, L2980 and L2986;
`K^(31/6)` is on the row of L13505, and `(2^53/3)` on the rows and
pages that use its bound. The research hits that concern it are the
pages of the sketches that cite L2977, L2978 and L2986; the other hits
there and in the library concern boundaries of other objects. The
ledger rows on mechanical words and on interval components were read as
well, and lead to L2551 and L1094, above; the claims on displaced and
balanced words lead to L15013 and L15014, above. No other row or page
has a table of boundary counts for cycles below $K=2^{22}$, or one that
uses the bound of L13505 (b). No search of the literature was run. This
comparison makes no priority claim.

## Standing

Author-recorded, tier 0. No independent verification record is filed.
The rows and their argument come from a working text written in a
session of Claude Fable 5.2. A second reader, a separate fresh-context
session of Claude Opus charged to refute the text, checked the argument
of L2986 line by line, rederived the five rows and found that they
hold. The card's author, a separate session of Claude Opus that took no
part in the working text or its check, derived the proof on the [proof
page](_proof.md), wrote the evidence program and checked every row by
exact arithmetic; the discrepancy step, which L2986 cites from L2977,
is written out in full. A further separate fresh-context session of
Claude Opus rederived each step of the card's proof and ran its
evidence before the card was filed; that reading is not a review under
the verification rules and confers no tier. The sessions of Claude Opus
ran versions 5.5 and 5.6. Every reader is a language model
in its own context, and none is a human reader. The readers are a
different model from the writer of the working text; the card's author
and the readers are one model family, in separate contexts.

The proofs of L13505 (b), L13628 and L46, and the certificates behind
them, were not derived for this card; they are used as stated.

**Dependency roles.**
[[theory/g0_cycles/L13505_cycle_spread_five_halves/_index|L13505 (b) bounds the least element of the cycle by (2^53/3) K^(31/6)]],
which fixes the window length in every row. It is tier 0 and rests on
[[../library/dusart_2010_estimates_some_functions_over_primes_without_r_h/proposition_5_1|Dusart's Proposition 5.1]],
used in its Lemma 4.1 for the size of $\mathrm{lcm}(1,\dots,h)$, and on
[[../library/khinchin_continued_fractions/theorem_13|Khinchin's Theorem 13]]
and
[[../library/khinchin_continued_fractions/theorem_19|Khinchin's Theorem 19]],
used in its Lemma 6.1. The library holds these at read status *claims
checked*.
[[theory/g0_cycles/L13628_unconditional_cycle_margin_and_union_upgrade/_index|L13628 (1a) gives the margin A - K log2 3 < 0.99254 and the floor K >= 12276]],
and its clause (1b) gives the margin below 0.15091 under (H68). L13628
is tier 0; its clause 1 uses the tier 1 claim L13496.
[[theory/g0_cycles/L46_records_are_rungs/_index|L46 (T7) gives K >= 72057431991 and A >= 114208327604 under (H68)]],
in the last row only. L46 states its hypothesis as convergence of every
positive integer up to $2^{68}$; the endpoint is a power of 2, so (H68)
implies it. L46 is tier 0. L14485 (tier 0) is cited for comparison
only: no row uses it.

## How to verify

Check the discrepancy count and the window count in sections 2 and 4 of
the proof, then the reduction of each row to the finite criterion of
section 5. The
[[theory/g0_cycles/L14640_boundary_counts_excluded_from_small_periods/evidence/_index|exact checks]]
decide the criterion for each row, show that it fails just past the
first and third rows, and test the counting lemmas on every short word.

## Roadmap

For larger $d$ and $K$, one can test the same criterion with later
convergents of $\log_3 2$, as in the conditional table of L2986.
The criterion needs a fraction $u/q$ with $q$ above about $2.4d^2$
and below about $\sqrt A$. To reach a fixed small multiple of
$K^{1/4}$ one needs suitable denominators comparable to $\sqrt A$.
Even with such denominators, the argument would still need an upper
bound on the boundary count and a treatment of noncoprime totals.
