---
name: theory/models_computation/tao_power_rate/L15557_cost_of_crossing_a_cutoff/evidence
desc: |
  Check the first-norm contraction and the signed crossing
  integral exactly on finite paths after deleting the arrow
  out of five. Check the mean square of parity averages on
  complete blocks.
tags: []
sources: []
created: 2026-12-26T11:48:49Z
updated: 2026-12-26T11:48:49Z
---

# theory/models_computation/tao_power_rate/L15557_cost_of_crossing_a_cutoff/evidence

[[theory/models_computation/tao_power_rate/L15557_cost_of_crossing_a_cutoff/_index|..]]

[[theory/models_computation/tao_power_rate/L15557_cost_of_crossing_a_cutoff/evidence/main.py|main.py]]: ...

***

From the repository root run
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15557_cost_of_crossing_a_cutoff/evidence/main.py
```
or add `--quick`. Both modes use integers and rationals and take
a second or less.

Send weights $-2,-1$ from $212,208$ to five, and $2,1$
from $170,341$ to one. All paths avoid $5\to8$. Below $170$
the divergence is $3(\delta_5-\delta_1)$. The four exterior
sources stay beyond every tested cutoff. For each integer
$5\le n<170$ compute the residual by truncation and separately
from the crossing edges. Check the pairing $-6$ with the
component sign and the signed crossing sum with the additional
height sign from the [[theory/models_computation/tao_power_rate/L15557_cost_of_crossing_a_cutoff/_proof|proof]].

The residual is constant on each $[n,n+1)$. Exponentiating
the integral against $dX/X$ turns each signed count $k$ into
the rational factor $((n+1)/n)^k$. Compare the product with
the one from the individual edge lengths clipped to the same
range. Also check the pairing after translating the test or
the residual, and check first-norm contraction at widths
$1,2,7,19$, with strict contraction somewhere.

On the $2^k$ consecutive integers starting at $85$, check
all parity words and the mean square $1/k$ of the averaged
signs for $1\le k\le12$. Quick mode stops the integral at
$96$, uses widths $1,2$, and takes $k$ through six.

The finite paths have additional sources outside the band.
They check identities used in the proof. They do not test
attainment at infinity, the coalescence estimate, or any
separation on the full graph.
