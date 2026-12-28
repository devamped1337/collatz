---
name: theory/g1_tower/L15339_rank_in_arbitrary_plateau_windows/evidence
desc: |
  Exact checks of finite power rectangles, complementary
  minors, the determinant alternative and numerical margins.
tags: []
sources: []
created: 2026-12-26T02:28:05Z
updated: 2026-12-26T05:02:01Z
---

# theory/g1_tower/L15339_rank_in_arbitrary_plateau_windows/evidence

[[theory/g1_tower/L15339_rank_in_arbitrary_plateau_windows/_index|..]]

[[theory/g1_tower/L15339_rank_in_arbitrary_plateau_windows/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/g1_tower/L15339_rank_in_arbitrary_plateau_windows/evidence/main.py
```
or add `--quick`. Both runs use only integer and rational arithmetic.

The program constructs actual followers of short words at fixed
depth, checks the parity word under the shortcut map and computes
ranks and determinants exactly. It compares the central rank
with all other shapes, tests the extremal permutation bound
and checks the divisibility of the mixed determinant by its
predicted power of two. For full-rank prefixes it checks both
possibilities in the common-center alternative. Separate integer
checks bound the constants used in the [[theory/g1_tower/L15339_rank_in_arbitrary_plateau_windows/_proof|proof]].

For the formula on odd departures both modes also generate
all five-block words at depths four and six. Starting with
the actual head, they list the powers by recording each odd
date. They compare the ranks in all 1600 shapes with the
formula and test both possible rank losses under differencing.
The same words give 1664 shapes on scaled sites, including
the final return. In this sample every scaled list gains one in its maximum
rank. The formula determines the change from the smaller
matrices in general.

Section 8 also uses the exact period of the five factorial
weights, checks of the denominator and power margins, and the
circle comparison. The real interval bounds are checked on
4900 hundredths, 65 of them with the extra lower inequality.
These checks run in both modes.

The full run uses all bit words of length eleven at depth six
and the quick run uses length nine at depth four. These finite checks do not test the
asymptotic quantifiers or exclude an unrestricted schedule.
