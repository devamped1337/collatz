---
name: theory/g2_divergence/L16190_carry_words_and_one_window/evidence
desc: |
  Check carry words, shifted dates and controls on the shortcut rule.
tags: []
sources: []
created: 2026-12-27T11:49:02Z
updated: 2026-12-27T11:55:10Z
---

# theory/g2_divergence/L16190_carry_words_and_one_window/evidence

[[theory/g2_divergence/L16190_carry_words_and_one_window/_index|..]]

[[theory/g2_divergence/L16190_carry_words_and_one_window/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L16190_carry_words_and_one_window/evidence/main.py
~~~

Allow tens of seconds. The repository checker uses integers,
exact fractions and the shortcut and logarithm routines in L16188.
All seven control groups are embedded. Check odd cycles for the
three alternate adders, the rational starts, the multiplier five
and the ordinary return at one. The other traces include 513
distinct sites from seven under the multiplier five, three edited
laps from 445 and the fixed trap with its 162-step native return.
Also check 216 links, 37 fast chains of 128 steps and six linear
chains of 4096 steps.

For odd starts through 8191 check resolutions 1, 2 and 5 at
lengths 1, 2, 3, 5, 8, 13 and 21. Compare the spread of prefix
errors using ratios. Check all 9746 nonmechanical cases for a
changed suffix. Check both windows through the next odd site
using the thousandth power comparison. Through start 4095
check 24 odd dates at each of thirteen dyadic scales. Count
the overhang and check the covered mass.

With `--quick` use odd starts through 255 in both samples and
retain all controls and window constants. These finite tests
do not prove a language bound, escape or convergence.
