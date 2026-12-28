---
name: theory/models_computation/tao_power_rate/L16130_small_side_masses_on_prescribed_paths/evidence
desc: |
  Partition finite visitor sets by first minima, check
  the side branches and copied balls, and test ternary
  precision in the lift and the inverse gap recursion.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16130_small_side_masses_on_prescribed_paths/evidence

[[theory/models_computation/tao_power_rate/L16130_small_side_masses_on_prescribed_paths/_index|..]]

[[theory/models_computation/tao_power_rate/L16130_small_side_masses_on_prescribed_paths/evidence/main.py|main.py]]: ...

***

Run from the repository root with

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16130_small_side_masses_on_prescribed_paths/evidence/main.py
~~~

Use the repository tools and integer and rational arithmetic.
Both modes take a few seconds or less.

For starts through $2048$ take the paths to five and group
all three-bit segments with odd terminal strictly before
five by word. Retain the last terminals in each group.
Check disjointness, coverage of the candidates, exact visitor
set differences using the other predecessors and singleton
sites, and the partition by first tilted minima in
[Section 6 of the proof](../_proof.md).
There are $55$ retained paths over the eight groups.
Quick mode uses starts through $512$ and $29$ retained paths.

For $u=31,41,97$ copy marked balls at radii one through
five (through three in quick mode), testing the neighbors,
arrows, and residues. For the repeated words $1$, $1101$,
and $101110$, solve the negative periodic point equation
and check three laps against positive lifts at ternary
precision $q=1,3,5$ (one only in quick mode). Check
presence and exact trit valuation at the side predecessors.
Sum the geometric weights by full residue periods for
$R_j$ through four trits (three in quick mode). Test the
split at the last shortcut step and consistency of the
cylinder means.

These finite paths and counts test steps of the argument
for [[theory/models_computation/tao_power_rate/L16130_small_side_masses_on_prescribed_paths/_index|the visitor laws]].
The checks give no asymptotic densities or probability
limits and supply no escaping integer orbit.
