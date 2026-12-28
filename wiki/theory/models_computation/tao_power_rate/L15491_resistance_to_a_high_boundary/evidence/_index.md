---
name: theory/models_computation/tao_power_rate/L15491_resistance_to_a_high_boundary/evidence
desc: |
  Compute three capacities on a 64-site graph by rational
  elimination. Compare the two currents with the edge cost
  and check the analogous equalities with killing.
tags: []
sources: []
created: 2026-12-26T08:46:59Z
updated: 2026-12-26T08:46:59Z
---

# theory/models_computation/tao_power_rate/L15491_resistance_to_a_high_boundary/evidence

[[theory/models_computation/tao_power_rate/L15491_resistance_to_a_high_boundary/_index|..]]

[[theory/models_computation/tao_power_rate/L15491_resistance_to_a_high_boundary/evidence/main.py|main.py]]: ...

***

Run at the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15491_resistance_to_a_high_boundary/evidence/main.py
```
or add `--quick`. Both modes take a few seconds or less and
use the repository harness and FLINT rational matrices.

Keep both directions of the parallel pair between one and two.
Retain all arrows inside $[1,64]$. Ground sites from $32$ up
and fix value one through $A$. Every crossing arrow into the
interior from the upper terminal is present since doubling
a site below $32$ stays in the box and $Ty\le2y$. Hence the
strip calculation retains the conductances from the full graph
for these boundaries. Sum over all pieces between the two wires.
The exact capacities are
$$
\begin{array}{c|c}
 A&\text{capacity}\\ \hline
 4&541289130577/92020974863040\\
 8&3835391669/302116617600\\
 12&744528709381/47195579249280
\end{array}
$$
The program sets up harmonic equations and compares the edge
energy with each terminal current and the displayed fraction.

On the same finite graph remove both wires and pin site one.
For killing rates $1/128$ and $3/32$ solve the interior equations.
The source current equals the total current to ground, the
energy including killing, and the mixed cost against the
$A=4$ strip voltage. Only this finite reflected network
is tested for killing. The quick run uses $A=4$ and rate
$1/128$. The tests cover normalizations in the
[[theory/models_computation/tao_power_rate/L15491_resistance_to_a_high_boundary/_proof|capacity argument]].
They neither estimate the limiting constants nor test any
assertion about a hypothetical second component.
