---
name: theory/models_computation/tao_power_rate/L15567_polynomial_identities_through_first_descent/evidence
desc: |
  Test progressions, short intervals for the roots, nearby
  dates and examples at the offset threshold.
tags: []
sources: []
created: 2026-12-26T19:01:37Z
updated: 2026-12-26T19:03:16Z
---

# theory/models_computation/tao_power_rate/L15567_polynomial_identities_through_first_descent/evidence

[[theory/models_computation/tao_power_rate/L15567_polynomial_identities_through_first_descent/_index|..]]

[[theory/models_computation/tao_power_rate/L15567_polynomial_identities_through_first_descent/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15567_polynomial_identities_through_first_descent/evidence/main.py
```

The [program](main.py) uses the shared tools and the Python
standard library. It needs no input files. Both modes use
exact arithmetic and take a few seconds or less. Pass
`--quick` for the smaller tests.

Both modes use signed odd offsets and count residue classes
of the input progressions. They test root bounds for small
moduli, grouping with rounded lengths and two obstructions
at the height threshold. Full mode uses word lengths through
nine and larger root tables. Quick mode stops at six.

These are finite checks of steps and examples. The
[proof](../_proof.md) is the basis for the uniform estimates.
