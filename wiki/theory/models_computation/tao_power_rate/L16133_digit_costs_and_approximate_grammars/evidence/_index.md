---
name: theory/models_computation/tao_power_rate/L16133_digit_costs_and_approximate_grammars/evidence
desc: |
  Enumerate two small digit cuts and check each residue
  update. Compare pairs generated from independent signs
  with the pairs obtained by actual shortcut iteration.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16133_digit_costs_and_approximate_grammars/evidence

[[theory/models_computation/tao_power_rate/L16133_digit_costs_and_approximate_grammars/_index|..]]

[[theory/models_computation/tao_power_rate/L16133_digit_costs_and_approximate_grammars/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16133_digit_costs_and_approximate_grammars/evidence/main.py
```

Allow a few seconds. The full test uses all padded words
of lengths $10,6,5$ in bases $2,3,6$, respectively.
It compares successive low-end states and two high-end
lookups with direct iteration. It also compares the exact
joint parity laws for every pair of offsets $0$ through $5$
at depth six, including equal offsets. The two independent
sign sequences are enumerated separately from the shared
input bits. With `--quick` the word lengths are $7,4,3$ and
the parity depth is four. Computations use integers only.
The checks test the identities before discarding states or
entries. No asymptotic probability, complexity bound, or
instance of the Subspace Theorem is tested.
