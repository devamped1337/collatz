---
name: theory/models_computation/tao_power_rate/L15869_parent_sizes_on_escaping_records/evidence
desc: |
  Check the halved cutoff for earlier records, the first
  return parent, and the exact ternary progression before
  replacing its endpoints.
tags: []
sources: []
created: 2026-12-27T02:36:37Z
updated: 2026-12-27T02:36:37Z
---

# theory/models_computation/tao_power_rate/L15869_parent_sizes_on_escaping_records/evidence

[[theory/models_computation/tao_power_rate/L15869_parent_sizes_on_escaping_records/_index|..]]

[[theory/models_computation/tao_power_rate/L15869_parent_sizes_on_escaping_records/evidence/main.py|main.py]]: ...

***

Run from the repository root with
~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15869_parent_sizes_on_escaping_records/evidence/main.py
~~~
or add `--quick`. Both modes use the repository tools with
integer and rational arithmetic and take a few seconds or less.

Use all 21 strict record departures on the path of 27 before
one. Compare the finite subtraction (4) with direct visits
from the other parents for all 210 ordered pairs $i<j$.
Compare the first return sites of even starts having odd
terminals with the parents found by descent. The cutoffs
on starts are 511, 4096, and 8191. The respective numbers
of positive pairs are 6, 51, and 64. Quick mode uses 511 only.

For each length $l=1,\ldots,8$ (through 5 in quick mode),
compare the full table of input class modulo 27, excess,
maximum, and endpoint through $2^{2l}+1$ with the affine
progressions of
[[theory/models_computation/tao_power_rate/L15869_parent_sizes_on_escaping_records/_proof|Section 1 of the proof]].
This tests the exact table before the asymptotic comparison.

The finite path from 27 supplies no example of escape.
The checks do not prove a limit or the decay rate in (1).
