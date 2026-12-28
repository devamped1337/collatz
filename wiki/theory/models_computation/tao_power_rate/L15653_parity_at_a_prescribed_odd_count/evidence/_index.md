---
name: theory/models_computation/tao_power_rate/L15653_parity_at_a_prescribed_odd_count/evidence
desc: |
  Compare the integer numerators of the sampling and
  reflection identities with signed divisibility counts.
  Replay the two lowest degrees on actual shortcut starts.
tags: []
sources: []
created: 2026-12-26T23:13:35Z
updated: 2026-12-26T23:13:35Z
---

# theory/models_computation/tao_power_rate/L15653_parity_at_a_prescribed_odd_count/evidence

[[theory/models_computation/tao_power_rate/L15653_parity_at_a_prescribed_odd_count/_index|..]]

[[theory/models_computation/tao_power_rate/L15653_parity_at_a_prescribed_odd_count/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15653_parity_at_a_prescribed_odd_count/evidence/main.py
```
or add `--quick`. Both runs take about a second or less
and use exact integer arithmetic.

Check [[theory/models_computation/tao_power_rate/L15653_parity_at_a_prescribed_odd_count/_proof|L15653 (5) and (6)]]
after clearing denominators on the full parity lattice of
heights at each duration $1\le q\le100$. Use all degrees
$0\le d\le\min(q,8)$ for (5) and all nonnegative terminal
heights for (6) starting at $q=2$. In quick mode use
$q\le20$, $d\le\min(q,4)$. Separately take every positive
start through $2^q$ for $2\le q\le15$, or through $q=9$
in quick mode, and group its shortcut trajectory by final
height. Compare the parity sum, signed second difference
and signed ballot sum with the three predicted integer counts.

| Cases | Full | Quick |
| --- | ---: | ---: |
| Sampling identities | 46238 | 1134 |
| Reflected identities | 2599 | 119 |
| Starts with multiplicity | 65532 | 1020 |

These full periods of input residues check the kernels.
They give no estimate of cancellation for incomplete
periods and do not test the asymptotic criterion.
