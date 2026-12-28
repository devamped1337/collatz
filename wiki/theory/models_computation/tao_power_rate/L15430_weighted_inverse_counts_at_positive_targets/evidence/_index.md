---
name: theory/models_computation/tao_power_rate/L15430_weighted_inverse_counts_at_positive_targets/evidence
desc: |
  Short words test the integer lift, the height partition
  and the split into a guarded prefix and a constrained tail.
tags: []
sources: []
created: 2026-12-26T08:29:50Z
updated: 2026-12-26T08:29:50Z
---

# theory/models_computation/tao_power_rate/L15430_weighted_inverse_counts_at_positive_targets/evidence

[[theory/models_computation/tao_power_rate/L15430_weighted_inverse_counts_at_positive_targets/_index|..]]

[[theory/models_computation/tao_power_rate/L15430_weighted_inverse_counts_at_positive_targets/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15430_weighted_inverse_counts_at_positive_targets/evidence/main.py
```
or add `--quick`. Both modes use the repository tools and take
about a second or less.

The full check enumerates every word of lengths one through
ten and the quick check stops at seven. Form the offset
numerator over $2^n$, lift the target to its least positive
representative modulo $3^k$ and recover the source.
Trace the shortcut map to test the parities, endpoint,
product formula and offset spacing among words at this
count and address.

For grid spacings $1,3,4$ and slopes $0,1/8$, use integer
comparisons of eighth powers of the tilted multipliers.
Check the local height bounds and the offset or forward
prefix bound used in the [weighted proof](../_proof.md).
At the forward maximum with slope $1/8$, check both
constraints on the two legs and the affine identity for
the residual sites in the [pressure argument](../pressure.md).

These are finite arithmetic tests. They do not test the
asymptotic estimates, the existence of slow visitors, or
which cycle alternative holds.
