---
name: theory/models_computation/tao_power_rate/L15483_harmonic_endpoint_energy_on_an_arc/evidence
desc: |
  Compare affine period words with direct returns, test
  earlier visit surpluses across cycle entry, and compute
  the two finite reciprocal formulas by different routes.
tags: []
sources: []
created: 2026-12-26T08:31:40Z
updated: 2026-12-26T08:31:40Z
---

# theory/models_computation/tao_power_rate/L15483_harmonic_endpoint_energy_on_an_arc/evidence

[[theory/models_computation/tao_power_rate/L15483_harmonic_endpoint_energy_on_an_arc/_index|..]]

[[theory/models_computation/tao_power_rate/L15483_harmonic_endpoint_energy_on_an_arc/evidence/main.py|main.py]]: ...

***

From the repository root run
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15483_harmonic_endpoint_energy_on_an_arc/evidence/main.py
```
or add `--quick`. The program uses the project harness
and standard library with exact integers and fractions.
Both modes take a few seconds or less.

For $1\le k\le8$ compare the sites obtained from the
$2^k$ affine return equations with all direct returns
through $3^k$. This bound suffices because the positive
additive numerator is at most $3^k-2^k$, attained by
the all-odd word, and a positive denominator is at least
one. The quick run stops at five.

For block lengths $1\le N\le16$, test the positive
surplus and the deletion of fitted frequencies in every
model with transient length zero through $2N$ and period
one through $2N$. These are paths in abstract finite graphs.
Use the actual shortcut path from $2^{N+1}$ to check the
large surplus of the opposite sign. The quick run stops
at six.

For $N=1,2$, compute the signed rows before taking the
positive parts in [the escape formulas](../escape.md) by
forward enumeration using the common output cutoff, and
independently by inversion. Check both signs at $N=1$.
Test the sorted partial sum by summing the excess above
the last retained entry and adding its value times the
number of retained entries. The quick run uses $N=1$.

The checks do not test asymptotic errors, the analytic
interpolation, or the existence of an escaping or
nonordinary periodic orbit.
