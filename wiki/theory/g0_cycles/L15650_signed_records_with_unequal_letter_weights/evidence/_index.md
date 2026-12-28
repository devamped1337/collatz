---
name: theory/g0_cycles/L15650_signed_records_with_unequal_letter_weights/evidence
desc: |
  Exact costs, entropy bounds and multiplicity exponents for
  eleven products of three integer alphabets.
tags: []
sources: []
created: 2026-12-26T23:08:19Z
updated: 2026-12-26T23:08:19Z
---

# theory/g0_cycles/L15650_signed_records_with_unequal_letter_weights/evidence

[[theory/g0_cycles/L15650_signed_records_with_unequal_letter_weights/_index|..]]

[[theory/g0_cycles/L15650_signed_records_with_unequal_letter_weights/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/g0_cycles/L15650_signed_records_with_unequal_letter_weights/evidence/main.py
```
or add `--quick`. Both modes use integer and rational
arithmetic and take a few seconds or less. The full run
passes 24 checks. The quick run passes six checks for
the shared constants and the rows ending at $5.12$ and
$98/19$.

The [proof](../_proof.md) needs a strict comparison for
each of eleven rows. The program constructs the integers
in all three alphabets and counts the 6, 40 and 428
nonzero signed differences. It computes each off-diagonal
cost by rounding down the lower logarithm estimate on a
$10^{-7}$ grid. Fraction-free elimination tests negative
type on the contrast basis by positive pivots with exact
division at every step.

The program uses binary squaring to choose trial integer
multipliers for the rows of $P$. The estimates used in
that search do not enter the certificate. For each trial
it recomputes the changed fraction, checks it lies in
$(0,1/2)$ and checks the actual row entropy by the
rational log enclosures from Section 4. It forms the
rounded probability vectors $r_z$ and computes $A_i$
and $(PP^T)_{ij}$ with integer numerators. For each
possible integer difference it maximizes the upper
bounds of the corresponding terms in (A), including
difference zero. The exponential bound includes the
series remainder and the upper bound for $\ln 2$.
It uses the upper frequencies, the upper bounds for
$D,E$ and the lower bound for $R$.

In every tested row $R-D>.0000055$ and the lower
multiplicity exponent exceeds the displayed decimal
in the statement. The program verifies those parameters.
The positive semidefinite kernels and entropy bound for
arbitrary word lengths are proved in Sections 1–3.
