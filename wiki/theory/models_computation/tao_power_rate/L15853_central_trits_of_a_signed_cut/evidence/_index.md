---
name: theory/models_computation/tao_power_rate/L15853_central_trits_of_a_signed_cut/evidence
desc: |
  Compute the twelve-step cover with rational endpoints.
  Compare inverse crossing and loss formulas with forward
  sums at three families of rational cuts.
tags: []
sources: []
created: 2026-12-27T02:22:18Z
updated: 2026-12-27T02:22:18Z
---

# theory/models_computation/tao_power_rate/L15853_central_trits_of_a_signed_cut/evidence

[[theory/models_computation/tao_power_rate/L15853_central_trits_of_a_signed_cut/_index|..]]

[[theory/models_computation/tao_power_rate/L15853_central_trits_of_a_signed_cut/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15853_central_trits_of_a_signed_cut/evidence/main.py
```
or add `--quick`. Both runs take a few seconds or less.

Both modes calculate the entire cover in Section 3 of the
[[theory/models_computation/tao_power_rate/L15853_central_trits_of_a_signed_cut/_proof|proof]] by exact rational arithmetic.
At depth twelve the 58 gaps each have both endpoints
within $10^{-5}$ of a common allowed center. This finite
calculation is part of the proof.

For each date through ten, or six in quick mode, form the
signed atoms by forward iteration over the complete block.
Compare both cumulative sums at every cut $b/d$ in $[0,1]$
for $d=24,27,35$ with formulas (1) and (2), enumerating
the inverse words separately at the required sites.
All comparisons use integers. Full mode passed 1840
checks and quick mode passed 1128.

The finite dates test the identities, including ties.
They do not test the signed history premise or establish
the asymptotic bounds on the signs and denominators.
