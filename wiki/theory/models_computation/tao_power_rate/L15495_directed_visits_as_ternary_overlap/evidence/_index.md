---
name: theory/models_computation/tao_power_rate/L15495_directed_visits_as_ternary_overlap/evidence
desc: |
  Test prefix recovery with the integer quotient retained,
  construct synchronized words for signed shifts, and check
  reversed words and exact masses at three pairs of centers.
tags: []
sources: []
created: 2026-12-26T08:46:59Z
updated: 2026-12-26T08:46:59Z
---

# theory/models_computation/tao_power_rate/L15495_directed_visits_as_ternary_overlap/evidence

[[theory/models_computation/tao_power_rate/L15495_directed_visits_as_ternary_overlap/_index|..]]

[[theory/models_computation/tao_power_rate/L15495_directed_visits_as_ternary_overlap/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15495_directed_visits_as_ternary_overlap/evidence/main.py
```

Add `--quick` for the smaller grids. Both modes take about
a second or less. The program uses the shared checker, integers,
and exact fractions.

## Recovering the word

Evaluate the prefix numerator from the defining sum and
keep only its quotient by $3^n$, the trit residue of the
address, and the duration. Recover the numerator, then
read the gaps by valuations as in
[[theory/models_computation/tao_power_rate/L15495_directed_visits_as_ternary_overlap/_proof|Section 1]].
Full mode tests all $5460$ words of lengths one through six
on gaps one through four. Quick mode uses lengths one
through four, giving $340$ words.

The words $(3,3,1)$ and $(1,4,2)$ have duration seven and
numerators $31$ and $85$. These agree modulo $27$, but
their quotients by $27$ differ. Omitting the quotient can
lose information.

## Synchronizing the two starts

Take every $0\le e\le8$ and $-200\le b\le200$ with $2^e+b$
odd in full mode, or $0\le e\le4$ and $-32\le b\le32$
in quick mode. These give $1801$ and $161$ pairs.
At each stage the ordered triple of count difference,
indicator of a zero offset, and absolute offset must
decrease lexicographically until the two states and
counts agree.

Recompute the odd paths directly on a positive lift and
compare both the terminal values and the coefficients in
(6). The words must be distinct except at the identity.
Separate checks use the two signed examples on the
[[theory/models_computation/tao_power_rate/L15495_directed_visits_as_ternary_overlap/_index|card]]
and the empty path from $1$ to itself. They test the order
of the gaps, the numerator identity, and the prefix mass.

These checks do not test conditional entropy, mutual
singularity of infinite laws, or visits from arbitrary
starts.
