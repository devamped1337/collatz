---
name: theory/models_computation/tao_power_rate/L16120_one_sided_correction_gaps/evidence
desc: |
  Check the unit created from an adjusted meeting and the
  integer and series recurrences on two inverse paths per start.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16120_one_sided_correction_gaps/evidence

[[theory/models_computation/tao_power_rate/L16120_one_sided_correction_gaps/_index|..]]

[[theory/models_computation/tao_power_rate/L16120_one_sided_correction_gaps/evidence/main.py|main.py]]: ...

***

From the repository root run
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16120_one_sided_correction_gaps/evidence/main.py
```
or append `--quick`. Both modes use the shared evidence tools
and exact Python integers and rational numbers. Allow a few
seconds.

For [L16120](../_index.md) compare each positive unit $m$
below the limit with $3^k m$ for every exponent from one
through the maximum. At a first common endpoint within
64 steps with count difference $k$, check the products
directly. Follow $3\cdot4^k m+1$ for $2k$ more steps than
$m$ and check its endpoint, count, and relative correction.
The pair $209,1881$ is also checked at step 17.

For $m\equiv1\bmod6$ in the same range, start at $4m+1$.
Check its spacing from $m$ at their common odd return.
Take the smallest or the largest admissible unit predecessor
gap through six, consistently along each path. At each
inverse step check the prefix series and recompute the
scaled numerator of the correction difference from the
forward path to test its recurrence.

| Coverage | Full | Quick |
| --- | ---: | ---: |
| Exclusive limit | 4096 | 512 |
| Maximum exponent | 6 | 3 |
| Adjusted meetings by exponent | 363, 140, 92, 48, 31, 20 | 36, 6, 3 |
| Inverse depth | 20 | 9 |
| Nonpositive numerators | 6377 | 301 |
| Positive numerators | 20943 | 1247 |

These are finite identities in the [proof](../_proof.md).
No instance of an escaping component is known. The
accumulation, infinite-path criterion, and factorial
estimate depend on the mathematical argument.
