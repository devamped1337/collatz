---
name: theory/models_computation/tao_power_rate/L15977_competitors_for_permanent_odd_winners/evidence
desc: |
  Test rival transitions, construct prescribed suffixes,
  and compare all three lists with direct enumeration.
  Bound the entropy exponent by rational arithmetic.
tags: []
sources: []
created: 2026-12-27T07:43:02Z
updated: 2026-12-27T07:43:02Z
---

# theory/models_computation/tao_power_rate/L15977_competitors_for_permanent_odd_winners/evidence

[[theory/models_computation/tao_power_rate/L15977_competitors_for_permanent_odd_winners/_index|..]]

[[theory/models_computation/tao_power_rate/L15977_competitors_for_permanent_odd_winners/evidence/main.py|main.py]]: ...

***

Run from the repository root with Python and the shared tools.
Allow several seconds. Append --quick for smaller ranges.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15977_competitors_for_permanent_odd_winners/evidence/main.py
~~~

[The program](main.py) checks 33 transitions, including
final gaps one through twelve. It verifies the weight
sum, the loss for $u=32441$ and the score margin. At
the minimum allowed $N$ it constructs the empty suffix
and all words of length at most two over gaps one through
four, with a further gap one. Quick mode stops at length
one. It tests the triple and extra distinctness in each
case.

For every bit length $m$ from two through ten, or seven
in quick mode, take $X=2^m-1$ and $d=B_m+2$ using the
integer budget from the
[[theory/models_computation/tao_power_rate/L15977_competitors_for_permanent_odd_winners/_proof|proof]].
Check the budget on each unit. Compare the sorted lists
of winners with both middle flags, using direct iteration
over sources as the control. Both methods use the same
adjacent-depth minimization. The comparison checks the
endpoint search and duplicate removal.

Finally the log series with an upper remainder verifies
$H_2(1/\log_2 3)<0.949956$ and integers verify
$2(49/50)^{40}<1$. The examples do not test an infinite
intersection or the ineffective output estimates.
