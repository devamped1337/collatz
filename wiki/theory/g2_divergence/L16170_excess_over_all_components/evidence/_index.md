---
name: theory/g2_divergence/L16170_excess_over_all_components/evidence
desc: |
  Verify the finite descent, the weighted octave sums with
  geometric tails, the entry credit and the logarithm bounds.
tags: []
sources: []
created: 2026-12-27T10:46:49Z
updated: 2026-12-27T10:55:41Z
---

# theory/g2_divergence/L16170_excess_over_all_components/evidence

[[theory/g2_divergence/L16170_excess_over_all_components/_index|..]]

[[theory/g2_divergence/L16170_excess_over_all_components/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L16170_excess_over_all_components/evidence/main.py
~~~

Allow several minutes for the full calculation. It uses Python
integers, exact fractions, the repository checker and the local
helper in `util/clock_arithmetic.py`. No input tables are required.

**Descent.** Below $M=9\cdot2^{30}$ the program tests every odd
start from 3 below $2^{16}$ directly, allowing up to 1,000 further
steps after the first. It checks the multiplier bounds through
36 dates and the five classes left modulo nine by the predecessor
tests. The 21-bit prefix and 15-bit suffix tables select 41,224,502
rows from 46,611 prefixes. For each of the 41,224,231 rows starting
at or above $2^{16}$, the program requires a smaller endpoint at
date 36 or after further blocks of 14 steps. Exhausting the guard
of 128 blocks fails the check.

**Charges.** Integer powers check the two exponents, all five
weights, the scale correction through 601 steps and the geometric
rate. Rational logarithm enclosures check the period bounds and
the entropy bracket. The initial credit uses the first 30 dates
with the stated window offsets.

**Summation.** For octaves 30 through 124 the calculation packs
prefix counts in radix $2^{178}$, using eight nested upper
cutoffs through octave 38. It checks the suffix weight envelope
for each of the two intervals and each cutoff. Direct digit sums
check the moment calculation at 30, 39 and 124. Octaves 125
through 600 use binomial multiplicities. After rounding each
octave up and adding the rounded geometric tail, the required
totals in units of $10^{-15}$ are 385966377024633 and
995353122642496 for $1$ and $51/52$ respectively. Each subtotal
is checked separately.

With `--quick`, the program checks small starts, the prefix count,
all scalar bounds and rows 30, 39 and 125. It skips the large
descent enumeration and the two full sums. The proof supplies
the induction, the majorization of the infinite sums and the
argument on merging paths. No escape or additional cycle is
assumed in the computation.
