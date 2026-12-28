---
name: theory/models_computation/L15446_projective_determinant_cover/evidence
desc: |
  Check common rounding at the prime two and the interpolation
  rows and finite multipliers for ten prime cyclotomic fields.
tags: []
sources: []
created: 2026-12-26T08:27:02Z
updated: 2026-12-26T08:27:02Z
---

# theory/models_computation/L15446_projective_determinant_cover/evidence

[[theory/models_computation/L15446_projective_determinant_cover/_index|..]]

[[theory/models_computation/L15446_projective_determinant_cover/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/L15446_projective_determinant_cover/evidence/main.py
```
or add `--quick`. Both modes took less than a second locally.
The full run passes twelve checks and the quick run five.

At the prime two use the columns $(1,0),(0,1),(1,1),(2,4)$.
In units of $(\ln2)/6$ take all 625 tuples of four weights
from $\{-7,0,1,4,13\}$, or the 81 tuples from $\{-7,0,2\}$
in quick mode. Enumerate all six equally likely common
rounding intervals. The test recomputes the maximizing pairs
by determinants. It checks that every original maximizer
remains one and that the maximum has unchanged expectation.
For the first three columns, rounding $(2,1,4)$ separately
to $(6,0,0)$ changes the unique maximizing pair. This
distinguishes the [[theory/models_computation/L15446_projective_determinant_cover/_proof|common-shift argument]]
from independent rounding.

For each prime from $5$ through $37$ (through $11$ in quick
mode), compute in $\mathbb F_p[T]/(T^{p-1})$ with
$\zeta=1-T$. This models reduction modulo $p$ in the
[[theory/models_computation/L15446_projective_determinant_cover/lower|cyclotomic construction]].
Use all $p-1$ frequencies in generator order. On each
individual Fourier column $b$ check that the coefficients
of degrees below $i$ vanish in interpolation row $i$.
Also check a nonzero term at $i$ for $b\ne0$ and the
identity $z_i=T^i$ in the quotient. All arithmetic is exact.

These checks do not prove the asymptotic bounds, the
probability estimates, or the covering theorem.
