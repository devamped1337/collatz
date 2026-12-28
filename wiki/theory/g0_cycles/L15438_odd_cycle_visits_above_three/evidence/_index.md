---
name: theory/g0_cycles/L15438_odd_cycle_visits_above_three/evidence
desc: |
  Interval checks of all seven rows of L15438, exact local
  bit counts, and rational tests of the recurrence for small
  constant-weight slices.
tags: []
sources: []
created: 2026-12-26T08:06:51Z
updated: 2026-12-26T08:37:50Z
---

# theory/g0_cycles/L15438_odd_cycle_visits_above_three/evidence

[[theory/g0_cycles/L15438_odd_cycle_visits_above_three/_index|..]]

[[theory/g0_cycles/L15438_odd_cycle_visits_above_three/evidence/main.py|main.py]]: ...

***

Run [the checks](main.py) for [L15438](../_index.md) from the
repository root.

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L15438_odd_cycle_visits_above_three/evidence/main.py
uv run --no-sync python wiki/theory/g0_cycles/L15438_odd_cycle_visits_above_three/evidence/main.py --quick
~~~

Both modes take about a second or less.

## Scope

- Use 160-bit Arb interval arithmetic on the exact decimal
  inputs. Check the distance threshold for the sine window,
  both branches of the signed bound, and the close-pair,
  interval, and single-word inequalities for every row.
- Check the source exponent slack, integer visit margins,
  the rational block costs, the affine bounds for repeated
  residues and the denominator conclusion. The moving row
  uses its limiting
  parameters and the reciprocal inequality for $4.5281$.
- Enumerate the $3^4$ paired symbols and $2^4$ single bits
  in the local probability and minority calculations.
  Count the ten sums in the $3^3$ triples of paired symbols.
- Orthogonalize the intersection polynomials for $h$-subsets
  of $n$ positions with rational arithmetic. Check the
  recurrence coefficients for $2\le n\le16$ and
  $1\le h\le\lfloor n/2\rfloor$. Quick mode stops at $n=8$.

The finite examples test formulas in the
[signed sum estimate](../signed_sums.md). They do not
establish the general identities, the limiting estimates,
the external logarithm inequality, or a period cutoff.
No cycle search is involved.
