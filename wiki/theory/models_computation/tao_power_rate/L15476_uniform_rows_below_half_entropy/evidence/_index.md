---
name: theory/models_computation/tao_power_rate/L15476_uniform_rows_below_half_entropy/evidence
desc: |
  Check the rational entropy comparison at spacing 258.
  Compare every leaf class on short words with the affine
  formula and the translation from a string of ones.
tags: []
sources: []
created: 2026-12-26T08:34:46Z
updated: 2026-12-26T08:34:46Z
---

# theory/models_computation/tao_power_rate/L15476_uniform_rows_below_half_entropy/evidence

[[theory/models_computation/tao_power_rate/L15476_uniform_rows_below_half_entropy/_index|..]]

[[theory/models_computation/tao_power_rate/L15476_uniform_rows_below_half_entropy/evidence/main.py|main.py]]: ...

***

Run from the repository root with the repository tools installed.

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15476_uniform_rows_below_half_entropy/evidence/main.py
```

Both modes take a few seconds or less. Both check the rational
comparisons in [[theory/models_computation/tao_power_rate/L15476_uniform_rows_below_half_entropy/_proof|§1 of the proof]]
for $p=1/4$ with exact arithmetic. For each binary word with
$i$ ones and each precision $0\le b\le3$, the program follows
the inverse branches on a full set of positive representatives
modulo $3^{i+b}$. Each source residue modulo $3^b$ must occur
at exactly the root given by the affine formula, which must
also equal the translation from appending $b$ ones.

The full run uses every word of length zero through seven.
Adding `--quick` stops at length four. These finite checks
address the arithmetic of the proof. They do not test the
limiting law, the pressure estimates, or a rate of convergence.
