---
name: theory/g2_divergence/L15340_rank_at_a_first_peak/evidence
desc: |
  Rational bounds for two tests at a first peak.
  Additional small determinants check the exposure formula
  and illustrate why the pivot must be chosen carefully.
tags: []
sources: []
created: 2026-12-26T02:57:51Z
updated: 2026-12-26T05:02:01Z
---

# theory/g2_divergence/L15340_rank_at_a_first_peak/evidence

[[theory/g2_divergence/L15340_rank_at_a_first_peak/_index|..]]

[[theory/g2_divergence/L15340_rank_at_a_first_peak/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/g2_divergence/L15340_rank_at_a_first_peak/evidence/main.py
```
or add `--quick`. Both runs take a few seconds or less.

The numerical steps of the [[theory/g2_divergence/L15340_rank_at_a_first_peak/_proof|proof]] run in both modes.
Both use exact fractions, a series for the logarithms and
tangent bounds on closed intervals. The eight rows in
Section 5 give 79 parts after passing to reciprocals. The
additional inner circle requires 237 cells. The last
interval reaches $z=0$ with a vanishing moment coefficient.
The margin before the error exceeds $1/1000$.

The late peak calculation in Section 6 has three circle
tests with 7, 8 and 22 cells. Its final margin before the
error exceeds $1393/10^6$. The program tests the parameter
ranges, rounding loss, integer factors and error budgets.
The proof supplies the analytic inequalities, the pivot
choice and the induction from the smallest allowed order.

Separate controls test the valuation at the maximum of the
untilted list on every ratio word with list length three
through nine, 508 lists in all. The quick run stops at seven.
For coefficients $(9,3,1)$ all weighted valuations tie. The
middle shifted minor of order two is singular while the first
one has determinant 81. These controls illustrate the proof
and do not check a growth law. Another control runs the first
15 shortcuts from odd starts below 160 with slope $8/17$
on the odd list and $8/25$ on the shortcut list. It checks
that the minima correspond and compares valuations both
before and after multiplying by the actual sites where both leading squares fit and the larger
order is at most seven.
