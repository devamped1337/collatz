---
name: theory/models_computation/tao_power_rate/L15518_high_moments_on_two_frequency_samples/evidence
desc: |
  Compute a fourth moment by matching inverse frequencies
  and by balancing products. An example separates real
  frequencies from the lattice.
tags: []
sources: []
created: 2026-12-26T11:41:25Z
updated: 2026-12-26T11:41:25Z
---

# theory/models_computation/tao_power_rate/L15518_high_moments_on_two_frequency_samples/evidence

[[theory/models_computation/tao_power_rate/L15518_high_moments_on_two_frequency_samples/_index|..]]

[[theory/models_computation/tao_power_rate/L15518_high_moments_on_two_frequency_samples/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15518_high_moments_on_two_frequency_samples/evidence/main.py
```
or add `--quick`. Both modes take about a second or less.

Use exact rational arithmetic on odd starts through $31$
at depths one through seven, or through $15$ at depths
one through four in quick mode. Test both choices about
endpoint one, each list, and their union. Expand the
squared norm using ratios of path corrections and then
match opposite frequencies. Independently take products
of two input monomials at each ordered pair of endpoints,
and group by the prime exponents before squaring. Carry
out both calculations with and without the prime two.

For example at depth two with starts $1,3$ and endpoint
one included, the modulus is
$$
 |1-(3/4)^{\mathrm i t}|\ |1+(3/2)^{\mathrm i t}/3|.
$$
On the line the two log frequencies are rationally
independent, so the fourth-power mean is
$6(1+4/9+1/81)=236/27$. On the lattice the two phases
coincide. The polynomial $(1-z)^2(1+z/3)^2$ has squared
coefficient sum $82/27$.

This tests the constant terms of
[[theory/models_computation/tao_power_rate/L15518_high_moments_on_two_frequency_samples/_proof|the frequency comparison]] at $p=2$.
It gives no rate for averaging, no estimate for growing
orders, and no evidence of an escaping component.
