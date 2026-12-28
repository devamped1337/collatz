---
name: theory/models_computation/tao_power_rate/L16114_critical_weight_and_basin_projection/evidence
desc: |
  At a rational critical weight compare iterated columns
  with their limit from the first hit. Check the projection
  estimate and the residuals of truncated eigenvectors.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16114_critical_weight_and_basin_projection/evidence

[[theory/models_computation/tao_power_rate/L16114_critical_weight_and_basin_projection/_index|..]]

[[theory/models_computation/tao_power_rate/L16114_critical_weight_and_basin_projection/evidence/main.py|main.py]]: ...

***

Run from the repository root with

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16114_critical_weight_and_basin_projection/evidence/main.py
```

or append `--quick`. Use Python integers, rational arithmetic,
and the shared checker. Allow a few seconds.

For [[theory/models_computation/tao_power_rate/L16114_critical_weight_and_basin_projection/_index|L16114]]
take $u=1/9$, hence $a=2$ and $r=1/4$. Use starts
$1\le n\le1024$ and normalized powers $0\le t\le24$,
or through $128$ and $8$ respectively in quick mode.
Compute the first visit to one and the candidate $f_+$
from the parity counts, also for the immediate successor.
Failure to reach one in $500$ steps in this sample is
a failed check. Test the coefficient recurrence and
growth bound.

From the parity of the visit time determine which of
the two cycle sites receives the limit column. Iterate
$3M$ twice per power, then compare the weighted norm
with formula (2) of
[[theory/models_computation/tao_power_rate/L16114_critical_weight_and_basin_projection/_proof|the proof]].
Test the projection error before and after entry and
the exact stabilized vector after the first hit of one.
The finite starts include paths still outside the cycle
at the last tested power.

At $\lambda=1/5$ take $m=2,5,\ldots,32$ in the kernel
construction of §2. For every truncation degree $d$
up to the power cutoff, apply $45M-9I$ to
$\sum_{j=0}^d5^{d-j}R^j v$ for the kernel vector $v$.
Only $-9R^d v$ should remain.

The sample supplies no escaping component or additional
positive cycle. The spectral claims, asymptotic root
rate, and polynomial uniqueness rely on the proof.
