---
name: theory/models_computation/tao_power_rate/L15638_ballot_weights_on_exact_terminal_labels/evidence
desc: |
  Check the reflected prefix with fixed final bits
  and the identity for all later dates in a finite
  grid of actual terminal classes.
tags: []
sources: []
created: 2026-12-26T23:02:15Z
updated: 2026-12-26T23:02:15Z
---

# theory/models_computation/tao_power_rate/L15638_ballot_weights_on_exact_terminal_labels/evidence

[[theory/models_computation/tao_power_rate/L15638_ballot_weights_on_exact_terminal_labels/_index|..]]

[[theory/models_computation/tao_power_rate/L15638_ballot_weights_on_exact_terminal_labels/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15638_ballot_weights_on_exact_terminal_labels/evidence/main.py
```
or add `--quick`. Both modes take seconds or less with
the repository tools.

Enumerate every word of each length 6 through 15, or
through 10 in quick mode. Keep the last two bits fixed,
total height above four and both reversed scale increments
summed from the end above $\log_2(5/4)$. Test the last
condition by integer comparisons. Within each retained
height and suffix, check the prefix multiplicity, the
mean height after two bits and the reflection identity
preceding (8) in [[theory/models_computation/tao_power_rate/L15638_ballot_weights_on_exact_terminal_labels/_proof|the proof]].

On all positive starts through 1024, group by the exact
joint label at $m=4,12,30,60$. For every date from
$m$ through 120, compare direct summation of the signed
error in (2) with the formula using just the surviving
count, the signed count and the continuation from the
label. In quick mode use 128 starts through date 90.
All calculations use integers.

| Cases | Full | Quick |
| --- | ---: | ---: |
| Height and suffix classes | 60 | 17 |
| Terminal classes | 1410 | 193 |
| Both survival statuses in the class | 268 | 46 |
| Checks | 1592 | 246 |

The checks verify finite identities. They do not
estimate the errors from trit replacement or removing
the reverse truncation, or verify any limit.
