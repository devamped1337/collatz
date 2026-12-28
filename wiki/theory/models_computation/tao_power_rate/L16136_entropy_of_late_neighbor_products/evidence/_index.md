---
name: theory/models_computation/tao_power_rate/L16136_entropy_of_late_neighbor_products/evidence
desc: |
  Exhaust all allowed eleven-bit windows and inspect
  the detector. Compare lifted iterates with counted
  shortcut steps, and test the rational separation
  bound using only integer powers.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16136_entropy_of_late_neighbor_products/evidence

[[theory/models_computation/tao_power_rate/L16136_entropy_of_late_neighbor_products/_index|..]]

[[theory/models_computation/tao_power_rate/L16136_entropy_of_late_neighbor_products/evidence/main.py|main.py]]: ...

***

Run from the repository root with

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16136_entropy_of_late_neighbor_products/evidence/main.py
```

Allow a few seconds. Both modes test all ordered pairs
of admissible high or dead eleven-bit words, the
three-bit identity on high words, and first arrivals
of every odd site below $33$. The full test compares
lifts and shortcut counts through date $24$ on starts
through $1024$ and tests the rational lower bound in
Section 5 at denominators $12,41,53$. With `--quick`
the limits are date eight, start $128$, and denominators
$12,41$. Computations use only integers. These are finite
tests of the local deductions. No escaping integer path
is supplied or assumed by the tests, which give no
asymptotic or entropy certificate.
