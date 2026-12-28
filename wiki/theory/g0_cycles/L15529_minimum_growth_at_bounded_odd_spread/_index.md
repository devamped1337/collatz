---
name: theory/g0_cycles/L15529_minimum_growth_at_bounded_odd_spread
desc: |
  If the limiting upper ratio of the greatest to the least
  odd site is at most four, the limiting lower exponent of the
  minimum in the least odd period exceeds 2.532. The table
  reaches ratio 4.74. The bounds use the rational Subspace
  Theorem and give no effective period threshold.
tags: []
sources: []
id: L15529
statement: |
  Use the odd return S(x)=(3x+1)/2^(v_2(3x+1)) on positive
  odd integers. Assume the finite-place rational Subspace
  Theorem as stated by Corvaja and Zannier (2005, p. 741).
  For cycles of least period K under S let m and X be the
  minimum and maximum odd sites. For each pair (S_0,beta_0)
  below, every sequence with K tending to infinity and
  limsup X/m <= S_0 satisfies liminf (log m)/(log K) > beta_0.
  The pairs are (4,2.532), (4.01,2.526), (4.05,2.496), (4.10,2.469),
  (4.15,2.443), (4.20,2.418), (4.25,2.391), (4.30,2.362),
  (4.35,2.340), (4.40,2.312), (4.45,2.277), (4.50,2.245),
  (4.55,2.218), (4.60,2.192), (4.65,2.161), (4.70,2.147),
  (4.74,2.138). [map: odd return S]
status: proved
tier: 0
depends_on: [L13712, L14542, L15528]
created: 2026-12-26T11:34:20Z
updated: 2026-12-26T11:34:20Z
---

# theory/g0_cycles/L15529_minimum_growth_at_bounded_odd_spread

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15529_minimum_growth_at_bounded_odd_spread/_proof|_proof]]: Normalize a short interval of ranks on one clock. Project
the integer carry differences onto many subsets of pieces.
Combine a bound on terminal multiplicity with conditional
entropy estimates for letters of lengths one, two, five,
and seven.

[[theory/g0_cycles/L15529_minimum_growth_at_bounded_odd_spread/evidence/_index|evidence/]]: Enumerate four alphabets and their ordered pair residues.
Verify the projection and iteration inequalities for all
seventeen rows using Arb intervals.

***

**If the odd spread has upper limit at most four, the
minimum grows with lower exponent strictly above $2.532$
in the least odd period.**

## Statement

Use $S(x)=(3x+1)/2^{v_2(3x+1)}$ on positive odd integers.
For a cycle of $S$ write $K$ for its least period and $m,X$
for its minimum and maximum. Thus $K$ counts the odd sites
in one least period of the shortcut map. Assume the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]].
For each row, along every sequence of such cycles,
$$
 K\to\infty,\qquad \limsup X/m\le S_0
 \quad\Longrightarrow\quad
 \liminf\frac{\log m}{\log K}>\beta_0 .
$$
The last three columns give parameters for the proof.

| $S_0$ | $\beta_0$ | $u$ | $\nu$ | $k$ |
| ---: | ---: | ---: | ---: | ---: |
| 4 | 2.532 | .775 | .43 | .28 |
| 4.01 | 2.526 | .775 | .43 | .28 |
| 4.05 | 2.496 | .775 | .41 | .28 |
| 4.10 | 2.469 | .780 | .43 | .28 |
| 4.15 | 2.443 | .780 | .41 | .28 |
| 4.20 | 2.418 | .780 | .41 | .28 |
| 4.25 | 2.391 | .780 | .39 | .28 |
| 4.30 | 2.362 | .785 | .39 | .28 |
| 4.35 | 2.340 | .785 | .35 | .20 |
| 4.40 | 2.312 | .790 | .33 | .20 |
| 4.45 | 2.277 | .800 | .33 | .20 |
| 4.50 | 2.245 | .810 | .33 | .16 |
| 4.55 | 2.218 | .820 | .35 | .16 |
| 4.60 | 2.192 | .830 | .39 | .12 |
| 4.65 | 2.161 | .845 | .45 | .12 |
| 4.70 | 2.147 | | | |
| 4.74 | 2.138 | | | |

## What it says

The bound at four allows the spread to approach four from
above. There is no assumption on the frequencies of the
halving exponents and no upper bound on $m$ is required.
For example a subsequence with $\log_K m\to2.532$ cannot
have limiting upper spread four.

The proof compares ordered pairs of short words of marks
on the same clock. Many different projections determine the
same vector of integer carry differences. Its entropy and
the number of pairs giving one terminal difference together
constrain the number of distinct cycle sites.

## What it does not give

The period threshold from the separation argument is
ineffective. A larger minimum is consistent with the bound.
The table neither excludes all cycles in these bands nor
asserts the existence of any nontrivial positive cycle.

## What was on file and what is new

[[theory/g0_cycles/L13712_coupled_ternary_binary_cycle_counts_and_all_alphabet_spread_bounds/_index|L13712(a)]]
counts periodic points and cycles under spread restrictions.
Its proof supplies the separation step here.
[[theory/g0_cycles/L13714_full_window_all_alphabet_spread_and_binary_sixfold_eightfold_exclusions/_index|L13714(a,c)]]
gives strip entropy and exclusions over finite period ranges.
[[theory/g0_cycles/L13716_sixcopy_ab_cycles_superlog_route33_and_valley_sieves/_index|L13716(a2)]]
counts periodic sites with a reverse window of exponents
one and two and spread at most four. Here the only restriction
on the halving exponents comes from the spread condition.
The proof uses the entropy of successive projections of a
single cycle, keeping the dates at which three different
marks are possible.

**The search behind "new".** On 2026-12-26 the ledger,
theory, research, library, and pending changes were searched
for odd spread, odd-site ratio, cycle spread, $X/m$, $X/M$,
$\log_K m$, carry differences, signed differences, $2.532$,
and $4.74$. The search found no match for the table at
these limiting spreads. No outside literature search was
made.

## Standing

Author-recorded at tier 0. One Astra writer developed the
projection and entropy argument. Another Astra writer
combined the multiplicity estimate with the longer letters
and derived the table. A separate Astra reader independent
of those writers and the card author read the working
arguments in full, checked the table, and identified the
range needed for the entropy iteration. The Astra card
author derived the [proof](_proof.md), used (13) only from
$j=120$ onward, and checked the constants afresh by
interval arithmetic. The imported Subspace Theorem was
read in its library statement and used without rederiving
it. No independent verification record is filed.

**Dependency roles.**
[[theory/g0_cycles/L14542_crossings_force_long_odd_gaps/_index|L14542(4)]]
at tier 0 gives coprimality of the shortcut period and odd
count at reduced denominator one.
[[theory/g0_cycles/L13712_coupled_ternary_binary_cycle_counts_and_all_alphabet_spread_bounds/_index|L13712]]
at tier 0 supplies only Lemma 2 of its proof, applied to
the omitted pieces in (5). Its input is the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|rational Subspace Theorem as stated by Corvaja and Zannier (2005, p. 741)]],
held at read status **claims checked**. The places are
infinity, two, and three, with fixed dimension $d+1$ for
$d$ omitted pieces. The first fifteen rows also use
[[theory/g0_cycles/L15528_signed_differences_of_exponential_labels/_index|L15528]]
at tier 0 for the number of pairs giving a nonzero terminal
difference. No estimate for a linear form in logarithms
enters.

## How to verify

Check the guard conditions in (5), then compare the patterns
for single and double chains with the actual rotation step
in Section 3. In (7) check the coefficient $h-1$
before dropping conditioning. In (11) the two projections
are averaged separately. The [finite checks](evidence/_index.md)
verify the alphabets and every numerical comparison for
the table.

## Roadmap

For [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|the exclusion of nontrivial positive cycles]],
these lower bounds would need incompatible upper bounds on
the minimum or another argument at larger heights. The
proof leaves both that range and wider spreads untreated.
