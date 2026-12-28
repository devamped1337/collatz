---
name: theory/models_computation/tao_power_rate/L15804_first_site_collisions_at_signed_offsets/evidence
desc: |
  Compare the full forward and inverse tables for short
  words and both signs. Check the two leading exponents.
tags: []
sources: []
created: 2026-12-27T00:28:47Z
updated: 2026-12-27T00:35:41Z
---

# theory/models_computation/tao_power_rate/L15804_first_site_collisions_at_signed_offsets/evidence

[[theory/models_computation/tao_power_rate/L15804_first_site_collisions_at_signed_offsets/_index|..]]

[[theory/models_computation/tao_power_rate/L15804_first_site_collisions_at_signed_offsets/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15804_first_site_collisions_at_signed_offsets/evidence/main.py
```

The [program](main.py) uses the shared tools and the Python
standard library. It needs no input files. Both modes use
exact arithmetic and take seconds. Pass
`--quick` for the smaller tests.

Full mode checks 32 tables with starts through 4096
and deadlines of nine steps. Quick mode uses 16 tables
through 1024 and seven steps. Both modes check the
valuation restriction, affine intercepts and the exact
weights of the leading terms in selected finite lists.
The checks do not establish the residue estimate T1.

These are finite checks of steps and examples. The
[proof](../_proof.md) is the basis for the uniform estimates.
