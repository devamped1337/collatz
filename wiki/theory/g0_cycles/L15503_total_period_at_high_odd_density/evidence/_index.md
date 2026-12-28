---
name: theory/g0_cycles/L15503_total_period_at_high_odd_density/evidence
desc: |
  Enumerate high-density negative words and compare their
  marked sites, shifted gap windows, and denominator spacing
  with the identities in the proof.
tags: []
sources: []
created: 2026-12-26T08:59:15Z
updated: 2026-12-26T09:02:57Z
---

# theory/g0_cycles/L15503_total_period_at_high_odd_density/evidence

[[theory/g0_cycles/L15503_total_period_at_high_odd_density/_index|..]]

[[theory/g0_cycles/L15503_total_period_at_high_odd_density/evidence/main.py|main.py]]: ...

***

Run from the repository root with its Python environment.

```sh
uv run --no-sync python wiki/theory/g0_cycles/L15503_total_period_at_high_odd_density/evidence/main.py
uv run --no-sync python wiki/theory/g0_cycles/L15503_total_period_at_high_odd_density/evidence/main.py --quick
```

Allow a few seconds. Both modes use only integers and exact
fractions. With $a=3/4$, enumerate all binary words of odd
density at least $a$ through length fifteen, or ten in quick
mode. Iterate each formal fixed point and check its parities,
sign, denominator, least return, and density. At each length
and weight the distinct marked starts must number the
corresponding binomial coefficient. The tests include proper
powers of nonconstant words and reduced denominators strictly
between one and the unreduced denominator.

On each distinct least lap of $k$ odd sites take $\beta=3/2$,
$\epsilon=1/4$, and $t=4,4k$. For the
[[theory/g0_cycles/L15503_total_period_at_high_odd_density/_proof|gap calculation]],
$A=2$, $s-c(1)=2/3$, and $M-c(1)=1$. Subtract the common
$c(1)$ from all costs, and use $2E_i$ and $3D_i$ to avoid
fractions in the window formulas. For (3) compare with
$2^{E_i}/(3-2\sqrt2)$ by squaring after separating the
radical. Test (4), the last zero, both deficit identities,
and (5). Different shifts must sometimes select a common
site. Group the selected starts by their entire gap word
and check the spacing of consecutive magnitudes using both
the least common multiple and the product of denominators.

These computations test finite steps. They establish neither
the uniform suffix estimate (6) nor the asymptotic orders.
