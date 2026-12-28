---
name: theory/g0_cycles/L16053_regular_lags_at_a_minimum/evidence
desc: |
  Test each rate by rational bounds, check pair sums for
  local families under two choices of alignment, and
  reconstruct a difference from its forward marks.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g0_cycles/L16053_regular_lags_at_a_minimum/evidence

[[theory/g0_cycles/L16053_regular_lags_at_a_minimum/_index|..]]

[[theory/g0_cycles/L16053_regular_lags_at_a_minimum/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/g0_cycles/L16053_regular_lags_at_a_minimum/evidence/main.py
```
or add `--quick`. Both modes take a few seconds with the
repository tools, Python integers, and fractions.

Both modes check the spherical bounds in
[Section 3](../_proof.md) using the odd series through
degree 159, the tail comparison at alphabet size eleven,
and the example exponent.

For each odd start below 8192, test centers at dates
4 through 13 with radii 2 through 4 satisfying the
minimum and distinctness hypotheses. Use all offsets
whose totals have range at most one from the left edge
to the center. Test both the minimum and the maximum
of each list of totals as the aligning integer. At the
center check the bound on the labels and uniqueness of
all unordered pair sums. The 2242 families of size at
least two have maximum size five. Quick mode uses starts
below 1024, giving 282 such families of size at most four.
This part tests only the past needed in Section 1.

Both modes also take the path starting at 6471, centered
at date four with radius two. For offsets zero and one,
test the full width condition, the block cost, and the
forward difference congruence of Section 2. No check
tests the asymptotic estimate or a nontrivial cycle.
