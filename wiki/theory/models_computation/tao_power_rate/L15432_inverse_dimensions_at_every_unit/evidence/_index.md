---
name: theory/models_computation/tao_power_rate/L15432_inverse_dimensions_at_every_unit/evidence
desc: |
  Rational bounds on the three scalar certificates and direct
  counts of four-point configurations in short parity windows.
tags: []
sources: []
created: 2026-12-26T08:29:50Z
updated: 2026-12-26T08:29:50Z
---

# theory/models_computation/tao_power_rate/L15432_inverse_dimensions_at_every_unit/evidence

[[theory/models_computation/tao_power_rate/L15432_inverse_dimensions_at_every_unit/_index|..]]

[[theory/models_computation/tao_power_rate/L15432_inverse_dimensions_at_every_unit/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15432_inverse_dimensions_at_every_unit/evidence/main.py
```
or add `--quick`. Both modes take about a second or less
with the repository tools.

Both certify every scalar inequality in the [proof](../_proof.md),
including the allowance for the exponential twist. The log series
uses rational arithmetic and explicit tails. Round the base-two
results outwards at $10^{-20}$. Check the affine minorants over
the enlarged interval ending at the upper bound for $1/\theta$,
and check both endpoints around $1/\theta$ for the long windows.
In units of $10^{-12}$ the resulting lower bounds on the least
slack before deducting $\Delta$ are $6281175$, $309002$, and
$3627863$. The order-six cap $6.37675795$ is an input from
[[theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/evidence/_index|the integer checks in L14098]].
Neither mode reruns that computation.

For a separate finite check, split a window of length $B$ after
$\lfloor B/2\rfloor$ letters. At every pair of cell counts
enumerate the allowed residues by iterating the shortcut map.
Check their number and the seventh moment of the
[four-point count](../four_point.md) by integer shifts on
the whole residue ring. For every pair of the three order-seven rational
weights compare the moment times the seventh power of the
four paths' common product weight to the corresponding product
of $V(w)^7$. The full check takes $2\le B\le7$, the quick
check $2\le B\le5$.

These samples test the finite incidence bound. They do not
verify the separation argument, the asymptotic estimates,
or any dimension.
