---
name: theory/models_computation/tao_power_rate/L16005_crossing_energy_rotation/evidence
desc: |
  Check the rotation polynomial, finite crossing sums, merger
  masks and exact conductances on fourteen internal graphs.
tags: []
sources: []
created: 2026-12-27T06:33:02Z
updated: 2026-12-27T06:33:02Z
---

# theory/models_computation/tao_power_rate/L16005_crossing_energy_rotation/evidence

[[theory/models_computation/tao_power_rate/L16005_crossing_energy_rotation/_index|..]]

[[theory/models_computation/tao_power_rate/L16005_crossing_energy_rotation/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16005_crossing_energy_rotation/evidence/main.py
```

The [program](main.py) uses the shared tools and Python's integer and
rational arithmetic. It needs no data files. Allow tens of seconds
for a full run. Pass `--quick` for the smaller ranges below.

## Crossing sums

The three cuts separate starts hitting 1 from those missing it for
$3x-1$, $3x+5$ and the signed chain from 11. The program follows
odd starts to a verified lap, a point on the growing chain or an
already classified start. It checks that the generated chain extends
past every unresolved departure. It fails on an unresolved path.

For each crossing at $x$ the program adds $\lfloor 2^{64}/x\rfloor$.
Adding the number of crossings gives an upper numerator. Both
endpoints must give the same floor in millionths. The full run
checks the count and mass in the last octave and the total mass at
$N=2^k-1$ for $k=12,16,20,22$. Quick mode uses $k=12$. Both runs
compute both orientation sums through 256 and verify a unit flow.

## Rotation and finite controls

Both runs check all 200 interval bounds for the rotation polynomial.
They find a unique largest upper bound $441045/127848448$ at index
364. They check the endpoint weights and the rational parts of both
integrals through power 64, or 8 in quick mode.

Both runs reconstruct the control laps, the two separate edits at
445, the large trap and the opposite crossings, along with four
64-step chains and their quadratic transport corrections. The
$5x+1$ probe from 7 ends after 200 odd steps. It certifies no escape.

The program contracts dynamical edges inside $[1,127]$ and checks
all fourteen conductances by elimination, then recovers voltages
and unit currents on the bridge list. Classes are named by their
least vertices. For $5x+1$ the class of 13 is unreachable from 1
in this box, so the conductance $1/2$ uses the classes of 1 and 7.
The edits at 445 and the large trap lie outside this box.

The full run uses a second box through 60000 and starts 200 through
599 for four levels of binary averaging and 5073 guarded slope-three
comparisons. Quick mode uses a box through 16000 and starts 200
through 207. Equal-count merger masks use all residues at depths
6, 9 and 12, with depth 12 omitted in quick mode. Both runs
integrate three depth-three masks over a common period and check
dyadic orthogonality for a stopped average on 64 paths.

These finite examples test steps of the [proof](../_proof.md).
They cannot test the eventual bounds or establish the existence
of distinct full native components. Both the cycle question
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]]
and the escape question
[[theory/spine_potential/L529_no_divergent_orbit/_index|L529]]
remain open.
