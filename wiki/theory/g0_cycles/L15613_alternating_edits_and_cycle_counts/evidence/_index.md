---
name: theory/g0_cycles/L15613_alternating_edits_and_cycle_counts/evidence
desc: |
  Check the two phase formulas, least periods and edit witnesses on
  001 and six words containing the required patterns.
tags: []
sources: []
created: 2026-12-26T22:59:40Z
updated: 2026-12-26T23:10:20Z
---

# theory/g0_cycles/L15613_alternating_edits_and_cycle_counts/evidence

[[theory/g0_cycles/L15613_alternating_edits_and_cycle_counts/_index|..]]

[[theory/g0_cycles/L15613_alternating_edits_and_cycle_counts/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/g0_cycles/L15613_alternating_edits_and_cycle_counts/evidence/main.py
```
Add `--quick` for the smaller sample. Both modes use exact integers
and rational numbers. Allow up to a minute.

For $001$ take $j=2,4,6,8$, four pairs of multiplicities and four
placements per pair. Check the exact affine identity, the common
divisor of the plus and minus determinants, the mismatches, cyclic
distance and distinct cycles. For six additional words use $j=2,4,6$
and two multiplicity pairs. Check the formula on both signs,
including patterns across copy boundaries. For these six words the
distance computation is limited to $j=2$. Quick mode uses $j=2$ in
both parts.

These checks test finite steps in
[[theory/g0_cycles/L15613_alternating_edits_and_cycle_counts/_proof|the proof]].
Finite constructions do not prove the lower density or the matching
upper exponent.
