---
name: theory/models_computation/tao_power_rate/L15639_parity_at_shifted_record_sites/evidence
desc: |
  Enumerate reflected bridges with the first
  sign and compare decreasing iteration to first
  crossings and terminal powers.
tags: []
sources: []
created: 2026-12-26T23:02:15Z
updated: 2026-12-26T23:02:15Z
---

# theory/models_computation/tao_power_rate/L15639_parity_at_shifted_record_sites/evidence

[[theory/models_computation/tao_power_rate/L15639_parity_at_shifted_record_sites/_index|..]]

[[theory/models_computation/tao_power_rate/L15639_parity_at_shifted_record_sites/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15639_parity_at_shifted_record_sites/evidence/main.py
```
or add `--quick`. Both modes take seconds or less with
the repository tools.

Take every bit word of lengths 1 to 13. For all barrier
distances from 1 to one plus the length, group survivors
by final height. Check both reflected formulas in
[[theory/models_computation/tao_power_rate/L15639_parity_at_shifted_record_sites/_proof|the proof]]
and the bound on the first conditional mean following
(11). Use integer arithmetic after clearing the
denominators.

For all starts through 2048 and allowances from 0 to
24 compute the terminal directly by decreasing iteration.
Independently replay the shortcut trajectory until the
first visit to one, checking entry within 255 steps.
Use the sites before strict excess records, then powers
of two determined by the excess at entry. Compare both
lists. Quick mode replaces the three upper limits by
9, 128 and 12.

| Cases | Full | Quick |
| --- | ---: | ---: |
| Nonempty bridge classes | 762 | 289 |
| Start and allowance pairs | 51200 | 1664 |
| Recorded crossings before entry | 15286 | 461 |
| Checks | 6383 | 1124 |

There is no escaping trajectory in this sample.
The phase integral, uniform asymptotics and control
of small omitted masses require the proof.
