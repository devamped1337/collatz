---
name: theory/models_computation/tao_power_rate/L15492_heat_kernel_and_reflected_limit/evidence
desc: |
  Check exact return and renewal identities, terminal
  charges, discounted crossing counts, and energy inequalities,
  with and without the arrow from five to eight.
tags: []
sources: []
created: 2026-12-26T08:46:59Z
updated: 2026-12-26T08:46:59Z
---

# theory/models_computation/tao_power_rate/L15492_heat_kernel_and_reflected_limit/evidence

[[theory/models_computation/tao_power_rate/L15492_heat_kernel_and_reflected_limit/_index|..]]

[[theory/models_computation/tao_power_rate/L15492_heat_kernel_and_reflected_limit/evidence/main.py|main.py]]: ...

***

Run at the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15492_heat_kernel_and_reflected_limit/evidence/main.py
```
or add `--quick`. Both modes take a few seconds or less and
use the repository harness and FLINT rational matrices.

The walk on $[1,64]$ replaces missing moves by holds. Build
the matrix by listing neighbors at each site, including both
incoming and outgoing arrows. Test both the intact graph and
the deletion of $5\to8$. Verify detailed balance, the hold
bound, decrease of the diagonal, and renewal from one through
date $48$ by iterating an ordinary row and a row killed on
return. The quick mode stops after eight dates.

For lower sites through $4$ and upper sites from $32$,
compute the successful-departure probabilities by solving
the two-terminal equations. At killing rates $1/128$ and
$3/32$, solve separately for the discounted counts from each
site and the potential pinned at one. The discounted count
vector for success probabilities $q$ solves
$$
 (I-P/(1+\lambda))v=q.
$$
Compare its entry at one with the boundary sum of the
potential from [[theory/models_computation/tao_power_rate/L15492_heat_kernel_and_reflected_limit/crossings|equation (10)]]
for each direction. The quick mode uses only the first rate.
Both modes check the edge-power bound in the proof of (8)
through power four. These tests concern finite normalizations.
They do not test the limiting distribution, recurrence on
an infinite graph, or existence of other components.
