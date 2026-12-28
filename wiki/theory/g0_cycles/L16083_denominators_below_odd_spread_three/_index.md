---
name: theory/g0_cycles/L16083_denominators_below_odd_spread_three
desc: |
  On rational cycles of either sign and sufficiently large
  least shortcut period A, odd spread at most 3 minus
  A^(-1/20000) forces the reduced denominator above A^(8/5).
  The argument allows repeated ranks and gives no explicit
  period threshold.
tags: []
sources: []
id: L16083
statement: |
  On rationals of odd denominator take T(x)=x/2 when the
  reduced numerator is even and T(x)=(3x+1)/2 otherwise.
  For all sufficiently large integers A, every nonzero
  cycle of least period A of either sign, with common
  reduced denominator b and absolute odd sites of minimum
  M and maximum X, satisfies
  X <= (3-A^(-1/20000)) M  implies  b > A^(8/5).
  This uses L14700(a) with its prime bound, continued
  fraction inputs, and finite computations.
  [map: rational shortcut T]
status: proved
tier: 0
depends_on: [L14700]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g0_cycles/L16083_denominators_below_odd_spread_three

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L16083_denominators_below_odd_spread_three/_proof|_proof]]: A count of gaps gives a small logarithmic error.
Four sums on different ranks then give a restriction
on binary words. A signed fourth moment handles the
words at a common rank.

[[theory/g0_cycles/L16083_denominators_below_odd_spread_three/evidence/_index|evidence/]]: Enclose both signed inequalities at the endpoints of
every parameter row. Test zero propagation in rotation
runs and signed support counts on a small binary cube.

***

**A rational cycle of either sign confined below a specified
odd spread approaching three needs a denominator larger
than the shortcut period to the power $8/5$.**

## Statement

On reduced rationals of odd denominator, take $T(x)=x/2$
for even numerator and $T(x)=(3x+1)/2$ otherwise.
Consider a nonzero cycle of least period $A$, with common
reduced denominator $b$. Let $M$ and $X$ be the minimum
and maximum of its absolute odd sites. For every sufficiently
large $A$, uniformly in the sign and number of odd sites,
$$
 X\le(3-A^{-1/20000})M\quad\Longrightarrow\quad b>A^{8/5}.
$$

## What it says

The conclusion applies to each fixed odd spread below
three once the period is sufficiently large. It also
allows a shrinking deficit. To see the role of the sign,
multiply the absolute sites by $b$. At odd numerators the
resulting map has additive term $+b$ or $-b$ before
halving.

When the mean gap reduces to a fraction with small
denominator, many sites can lie at each rank of the
associated rotation. The proof separates sums involving
different ranks and counts the contribution of repeated
ranks by a signed fourth moment.

## What it does not give

The estimate is eventual. There is no numerical period
cutoff here, no conclusion at spread three, and no
exclusion of general integer cycles.

## What was on file and what is new

For either sign and spread through $5/2$,
[[theory/g0_cycles/L14722_three_x_plus_q_cycle_spread_five_halves/_index|L14722]]
gives explicit period bounds in the offset and a finite
classification for small offsets. For positive rational
cycles of least odd period $K\ge2$,
[[theory/g0_cycles/L15499_fixed_distance_bounds_for_odd_spread/_index|L15499(A)]]
gives a denominator above $K^{1/65536}$ through spread
$3.12725$ with its finite exclusion and logarithm inputs.
The present range stops below three and allows much
larger denominators in the exclusion. The rank test of
[[theory/g0_cycles/L15485_all_period_odd_spread_above_three/_index|L15485]]
uses triple sums. Here the test uses four summands with
distinct rank labels and separates out coincidences of
labels before counting representations.

**The search behind "new".** The comparison covered the
ledger, theory, research, and library cards for narrow
rational cycles, denominator bounds, odd spread, and
the power $8/5$. It concerns the indicated claims.
No literature priority search was made.

## Standing

Author-recorded, tier 0. Working arguments supplied the
two counts, the comparison of lifts, and the signed test.
The GPT-6 card author read the argument and derived the
proof and the finite inequalities. No independent
verification record is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.**
[[theory/g0_cycles/L14700_two_sided_log_bound/_index|L14700(a)]]
bounds the height in the reduced period. It is taken as
stated with its prime estimate, continued fraction results,
and finite computations through L13505. Those inputs
were not rederived here. The other claims are comparisons.

## How to verify

In the [proof](_proof.md), check the count of branches
separately for each sign. In the comparison of sums keep
all lifts when the ranks run through a lap. In the fourth
moment bound take absolute values after averaging each
intersection of label equalities. The [finite checks](evidence/_index.md)
include rational enclosures of both final inequalities.

## Roadmap

The proof needs a positive interval of offsets with the
same fixed mark outside the active dates. At spread three
the interval used here disappears. A test at that endpoint
would have to handle the extra choices of mark.
