---
name: theory/models_computation/tao_power_rate/L16067_branch_phases_and_first_hit_counts/evidence
desc: |
  Compare supported residues from phase propagation with a
  kernel calculation. Locate first hits in the projected
  cosets and evaluate the reversed ternary series.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16067_branch_phases_and_first_hit_counts/evidence

[[theory/models_computation/tao_power_rate/L16067_branch_phases_and_first_hit_counts/_index|..]]

[[theory/models_computation/tao_power_rate/L16067_branch_phases_and_first_hit_counts/evidence/main.py|main.py]]: ...

***

Run from the repository root with

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16067_branch_phases_and_first_hit_counts/evidence/main.py
~~~

Add `--quick` for the smaller sample. Both modes use exact integers,
the standard library, and the repository evidence helpers. Allow a
few seconds or less.

For $(d,Q,t)$ equal to $(5,5,4),(-7,35,6),(11,11,10),(1,13,4)$
and in full mode also $(-13,13,12),(23,23,11),(25,25,20),(35,35,12)$,
solve the two finite branch relations for every pair of $t$th
roots of unity by propagation of exponents. Compare the supported
residues to the prediction from the kernel of the map to powers
of two and three. The check includes nonunits and reduction to a
proper factor of $Q$.

For $d=5,-7,25,-35,23$ and all starts of either sign through
absolute value $128$ ($32$ in quick mode), record the first hit
of $\{\pm1,\pm5,\pm7,\pm11\}$ by time $64$ if any. Check all
$1064$ hits ($283$ in quick mode) against the projected cosets
computed by enumerating exponent pairs. Check the combined
obstruction at five. From each odd start compare the actual
site after one, three, and seven returns modulo the corresponding
power of three to the reversed gap formula in the
[proof](../_proof.md).

The checks concern finite identities. They establish no
classification of measurable solutions, limiting law, or
positivity bound.
