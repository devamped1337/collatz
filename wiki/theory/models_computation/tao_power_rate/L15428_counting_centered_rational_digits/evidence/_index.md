---
name: theory/models_computation/tao_power_rate/L15428_counting_centered_rational_digits/evidence
desc: |
  Compare backward integer tails and forward modular reduction
  for centered digits. Check exact counts and balanced shortcut
  displacements.
tags: []
sources: []
created: 2026-12-26T08:10:40Z
updated: 2026-12-26T08:20:03Z
---

# theory/models_computation/tao_power_rate/L15428_counting_centered_rational_digits/evidence

[[theory/models_computation/tao_power_rate/L15428_counting_centered_rational_digits/_index|..]]

[[theory/models_computation/tao_power_rate/L15428_counting_centered_rational_digits/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15428_counting_centered_rational_digits/evidence/main.py
```
or add `--quick`. Both runs use the standard library and the shared
checker and take a few seconds or less.

The [proof](../_proof.md) gives a finite enumeration of all
integer tails of each weight. The program runs it through three
marks with exact half-open rational intervals. In base $4/3$ it
compares the endpoints of the one- and two-mark intervals with
their formulas.

At each exponent $B$ use all $A^B$ residues to generate prefixes
and append every legal tail within a total budget of three. Check
uniqueness, recover every word independently by modular inversion
and compare the counts with the prefix terms. In base $4/3$ also
check the formulas for $K=1,2$. The base $5/4$ tests odd numerator
and composite denominator. At a centered tie the shifts $-2/3$
and $2/3$ must give words $(-2)$ and $(-2,3)$ respectively.
In base $5/4$ the shift $1/2$ must give the one-digit word $(2)$.

| Base | Mode | Exponents | Counts for 0, 1, 2, 3 marks at last exponent |
| --- | --- | --- | --- |
| $4/3$ | Full | 0–7 | 1, 21, 191, 984 |
| $4/3$ | Quick | 0–4 | 1, 12, 56, 132 |
| $5/4$ | Full | 0–4 | 1, 16, 98, 278 |
| $5/4$ | Quick | 0–2 | 1, 8, 18, 6 |

For shifts $-2,5,-8/9,13/27$ and all $x$ modulo $4^i$ check
the paired paths through $2i$ steps. Count exactly $\binom{2i}i$
balanced words per shift and verify their final displacements.
The full run goes through $i=4$, the quick run through $i=2$.

The runs passed 31 and 23 checks respectively. They give no
asymptotic error bound or independent test of the general
polynomial threshold.
