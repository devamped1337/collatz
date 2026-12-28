---
name: theory/models_computation/tao_power_rate/L15867_moderate_ballot_heights/evidence
desc: |
  Compare strict arrivals in both directions at two
  gap weights and check reflection at every odd count
  on short binary words.
tags: []
sources: []
created: 2026-12-27T02:36:37Z
updated: 2026-12-27T02:36:37Z
---

# theory/models_computation/tao_power_rate/L15867_moderate_ballot_heights/evidence

[[theory/models_computation/tao_power_rate/L15867_moderate_ballot_heights/_index|..]]

[[theory/models_computation/tao_power_rate/L15867_moderate_ballot_heights/evidence/main.py|main.py]]: ...

***

From the repository root run
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15867_moderate_ballot_heights/evidence/main.py
```
or add `--quick`. Both modes use integer and rational
arithmetic and take a few seconds or less.

For the strict lists in
[[theory/models_computation/tao_power_rate/L15867_moderate_ballot_heights/_proof|the proof of L15867]]
record each strict minimum so far at $1,3,7,11$ on every
positive start through 2048 at dates zero through 14.
Compare with legal inverse lists satisfying the strict
inequalities, including the empty list and initial
halvings. Keep the target, date, odd count, and maximum
excess. Use the offset to test the start cutoff and the
reversed minimum for the maximum. For each of $a=1/2$
and $a=3/5$ cancel the weights by the identity just below
(13), before extracting the entropy cost. Quick mode
uses starts through 128 and dates through nine.

Independently enumerate every binary word of length zero
through 15, or through nine in quick mode. Compare the
number never reaching excess one to (16) divided by the
common word probability, at each length and odd count.

| Cases | Full | Quick |
| --- | ---: | ---: |
| Nonempty strict rows | 225 | 64 |
| Strict visits | 390 | 70 |
| Reflection cells | 136 | 55 |

A strict minimum here only compares earlier dates. It
need not be the global minimum. These checks do not
establish (6), the limiting phase, or either density.
