---
name: theory/g2_divergence/L15470_two_scales_for_first_repetitions/evidence
desc: |
  Exact tests of the inequalities on 93 intervals and
  374 boxes for the first repetition bound. Finite signed
  prefixes test the affine identity and parity coding.
tags: []
sources: []
created: 2026-12-26T08:27:50Z
updated: 2026-12-26T08:27:50Z
---

# theory/g2_divergence/L15470_two_scales_for_first_repetitions/evidence

[[theory/g2_divergence/L15470_two_scales_for_first_repetitions/_index|..]]

[[theory/g2_divergence/L15470_two_scales_for_first_repetitions/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L15470_two_scales_for_first_repetitions/evidence/main.py
uv run --no-sync python wiki/theory/g2_divergence/L15470_two_scales_for_first_repetitions/evidence/main.py --quick
~~~

Allow a few seconds for either command. The [program](main.py)
uses Python integers, exact fractions, and the repository checker.

Both modes check the constants and the numerical reduction in
[[theory/g2_divergence/L15470_two_scales_for_first_repetitions/_proof|Sections 3–7 of the proof]].
For (8) the program covers the entire interval of covered fractions
by bisection. It checks the unfavorable endpoints on each of 93
closed intervals. For Section 7 each leaf is excluded by range
or by failure of all three alternatives on a single scale.
The program splits both coordinates as prescribed and checks the
counts by reason. The 374 leaves consist of 13 range exclusions,
260 on II, and 101 on I. A box still unresolved after 40 levels
causes failure. As a control, each of the six tests admits the
unsplit box.

The full run also starts each numerator from −512 through 512
at every odd denominator from 1 through 15. For eight steps it
tests the inequalities on $2(|x_{i+1}|+Q)$ before taking
logarithms, and the affine formula after clearing powers of two. It checks that equality of the eight parities is
equivalent on this grid to equality modulo 256.

The checks cover no instance of an infinite orbit of distinct
sites. The reduction to the inequalities, the use of T3, and
the passage to uniform and density statements remain mathematical
steps.
