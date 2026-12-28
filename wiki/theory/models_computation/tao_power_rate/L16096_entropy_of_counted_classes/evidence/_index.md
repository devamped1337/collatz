---
name: theory/models_computation/tao_power_rate/L16096_entropy_of_counted_classes/evidence
desc: |
  Check the extra trit determining the starting residue and
  the bounds on sites, multiplicities, and first contractions
  in small and large translates.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16096_entropy_of_counted_classes/evidence

[[theory/models_computation/tao_power_rate/L16096_entropy_of_counted_classes/_index|..]]

[[theory/models_computation/tao_power_rate/L16096_entropy_of_counted_classes/evidence/main.py|main.py]]: ...

***

From the repository root run the following in the project environment.
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16096_entropy_of_counted_classes/evidence/main.py
```
Append `--quick` for the smaller ranges. Both modes use integers
and take a few seconds or less.

For each length $d$ from one through the digit cutoff, run
$1\le y\le3\cdot2^d$. Check parity word coverage on the first
period, form the reversed numerator, and verify the site identity
and recovery of $y\bmod3$ in [Section 4](../_proof.md). Vary
the last trit at fixed lower residue and check the resulting
three input classes.

For each base $a$ and width $w$, take each anchor from $a$
through $a+w-1$ and iterate every member of its window through
the stated date. Use power comparisons for the width threshold.
Bound the offset before and at the first crossing as in
[Section 1](../_proof.md) and at each strict record low as in
(4). Check each class size against the number of possible
parity words at that count. The totals include all occurrences
across overlapping windows. Record lows exclude the initial date.

| Mode | Digits | Base | Width | Last date | First crossings | Record lows |
| --- | --- | --- | --- | --- | --- | --- |
| Quick | 6 | 1 | 8 | 9 | 36 | 182 |
| Quick | 6 | $2^{71}+5$ | 8 | 9 | 35 | 269 |
| Full | 10 | 1 | 32 | 20 | 845 | 5582 |
| Full | 10 | $2^{71}+5$ | 32 | 20 | 831 | 9001 |

These tests cover finite identities and bounds. They do not
verify the input theorems, entropy rates, or deviation limits.
