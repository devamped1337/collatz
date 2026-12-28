---
name: theory/models_computation/tao_power_rate/L15437_critical_moments_in_two_clocks/evidence
desc: |
  At the fair square exponent test the projection split,
  the signed prefix identity, and the scalar recurrence with
  exact rational arithmetic in both clocks.
tags: []
sources: []
created: 2026-12-26T08:15:36Z
updated: 2026-12-26T08:29:50Z
---

# theory/models_computation/tao_power_rate/L15437_critical_moments_in_two_clocks/evidence

[[theory/models_computation/tao_power_rate/L15437_critical_moments_in_two_clocks/_index|..]]

[[theory/models_computation/tao_power_rate/L15437_critical_moments_in_two_clocks/evidence/main.py|main.py]]: ...

***

Run from the repository root with

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15437_critical_moments_in_two_clocks/evidence/main.py
```

or add `--quick`. Each mode takes about a second or less.

Set $p=1/2$, $r=2$, $\theta=3/4$. Compute the projection
at every root modulo $3^n$ by summing the first geometric
gap over one period $2\cdot3^{n-1}$ of powers of two.
Sum all later periods by the geometric formula. Compare
to the first-bit split and test
[[theory/models_computation/tao_power_rate/L15437_critical_moments_in_two_clocks/_proof|the scalar identity (6)]] through depth five,
or three in quick mode.

In both clocks use the signed source $g(v)=2[v]_3-1$
with least nonnegative residue. At each cost $k$ enumerate
all words arriving at exactly that cost. Work modulo
$3^{k+1}$ with integer rows scaled by $2^k$. Check the
branch recursion, the renewal coefficients in (7), and
[[theory/models_computation/tao_power_rate/L15437_critical_moments_in_two_clocks/distribution|the full prefix expansion (19)]]
at every root. In the last test a prefix of length $H$,
count $d$, and cost $c$ multiplies the scaled residual
term by $3^{2d}4^{c-H}$, including the terminal case.
The full run goes through cost six and the shorter one
through cost four. No asymptotic estimate is tested.
