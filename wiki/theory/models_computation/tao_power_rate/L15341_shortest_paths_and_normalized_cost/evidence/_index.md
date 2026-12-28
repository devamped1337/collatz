---
name: theory/models_computation/tao_power_rate/L15341_shortest_paths_and_normalized_cost/evidence
desc: |
  Exact checks of the finite rows and repeats, inverse witnesses,
  negative branch cutoffs and all suffix costs of the phase example.
tags: []
sources: []
created: 2026-12-26T02:28:46Z
updated: 2026-12-26T05:02:01Z
---

# theory/models_computation/tao_power_rate/L15341_shortest_paths_and_normalized_cost/evidence

[[theory/models_computation/tao_power_rate/L15341_shortest_paths_and_normalized_cost/_index|..]]

[[theory/models_computation/tao_power_rate/L15341_shortest_paths_and_normalized_cost/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15341_shortest_paths_and_normalized_cost/evidence/main.py
```
The program uses the repository environment and Python integer
and rational arithmetic. A full run takes a few seconds or less.
The quick option skips the checks on the three lifted targets.

The input triples come from inverse-path searches. The numbers
themselves are in Section 7 of the [[theory/models_computation/tao_power_rate/L15341_shortest_paths_and_normalized_cost/_proof|proof]] and in the
program. Replaying their discovery is unnecessary. For every row
in Section 5 the program checks absence of contact, the end size
and exclusion of new entries. For repeats it compares the exact
sets after scaling. The seven maximum populations were
$213,278,659,434,338,518,46862$. The last sizes were
$0,0,0,0,23,9,17$. Omitting the entry congruence in the last
calculation admits a spurious contact at 21. Omitting the two-step
predecessor test instead admits one at 30.

The backward grid in Section 2 checks all eleven lower
bounds and the two possible exceptional transitions. For
Section 9 the program works directly from the six gap
strings. It checks one period of the scaled majorant and the
normalized sets before the final word for the first five
repeat counts. It compares the last two sets for equality
and tests for terminal contact after the final word in each
run. Repetition to arbitrary depth uses the proof.

The full run passed 79 checks. They include exhaustion of the
negative branches, forward and reverse computations at each
base and cutoff, the phase comparisons against all competitive
gaps, and rejection of the more expensive tied source. The
induction from repeats, the restriction to these finite trees
and the extension to every larger depth require the proof.
