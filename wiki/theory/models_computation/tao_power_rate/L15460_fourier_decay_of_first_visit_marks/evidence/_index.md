---
name: theory/models_computation/tao_power_rate/L15460_fourier_decay_of_first_visit_marks/evidence
desc: |
  Recover all equal-count collisions from a single residue
  period and compare suffix profiles at two first-visit targets.
tags: []
sources: []
created: 2026-12-26T08:28:47Z
updated: 2026-12-26T08:28:47Z
---

# theory/models_computation/tao_power_rate/L15460_fourier_decay_of_first_visit_marks/evidence

[[theory/models_computation/tao_power_rate/L15460_fourier_decay_of_first_visit_marks/_index|..]]

[[theory/models_computation/tao_power_rate/L15460_fourier_decay_of_first_visit_marks/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15460_fourier_decay_of_first_visit_marks/evidence/main.py
```
or add `--quick`. Both modes take a few seconds or less.
The checks use exact integers and fractions with the standard
library and the repository's `tools` package.

At each depth $d$ take starts in $[2^d,4\cdot2^d)$.
Compute all endpoints, counts, and affine offsets. Grouping
by endpoint and count supplies the coincident pairs directly.
The other enumeration takes the first period of left endpoints,
uses the gap bound $0<l<2^{d-j}$ at count $j$, and extends
each collision to its whole progression as in the
[[theory/models_computation/tao_power_rate/L15460_fourier_decay_of_first_visit_marks/logarithms|logarithmic sum]]. It includes all odd
counts. At the full maximum depth $12$ both methods find
$26070$ pairs. Quick mode uses depths $4$ through $7$ and
finds $273$ pairs at depth $7$. The full run starts at $4$.

For targets $5$ and $7$, discard visits through the observation
date. Check each remaining visit time and mark coefficient
against the suffix formula in the [[theory/models_computation/tao_power_rate/L15460_fourier_decay_of_first_visit_marks/_proof|profile argument]].
On this sample a miss is certified by reaching one, whose cycle
omits both targets. The code fails on exhausting the 1024-step
budget. It does not verify the asymptotic cancellation, the
density bounds, or the almost-everywhere discrepancy estimate.
