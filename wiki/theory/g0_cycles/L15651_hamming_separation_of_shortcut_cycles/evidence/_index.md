---
name: theory/g0_cycles/L15651_hamming_separation_of_shortcut_cycles/evidence
desc: |
  Exact rate comparisons and finite phase partitions testing
  the conversion of marks into integer letters.
tags: []
sources: []
created: 2026-12-26T23:08:19Z
updated: 2026-12-26T23:08:19Z
---

# theory/g0_cycles/L15651_hamming_separation_of_shortcut_cycles/evidence

[[theory/g0_cycles/L15651_hamming_separation_of_shortcut_cycles/_index|..]]

[[theory/g0_cycles/L15651_hamming_separation_of_shortcut_cycles/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/g0_cycles/L15651_hamming_separation_of_shortcut_cycles/evidence/main.py
```
or add `--quick`. The full run passes 30 checks and the
quick run passes 25. Both use integer and rational
arithmetic and take a few seconds or less.

Both modes check the strict rate comparisons in Sections
4–6 of the [proof](../_proof.md), the cap inequalities
$s<d<2s<r$ and the eleven final comparisons in Section 8.
For a logarithm first extract a power of two, leaving
$1\le y\le2$. Enclose $\frac12\ln y$ by summing
$z^k/k$ for odd $k$ through 47 at $z=(y-1)/(y+1)$
and adding $z^{49}/(49(1-z^2))$ for the upper bound.
The finite inputs to the two columns in Section 8 are
checked separately in the
[[theory/g0_cycles/L15649_repeated_differences_above_cubic_height/evidence/_index|strip certificate]]
and the
[[theory/g0_cycles/L15650_signed_records_with_unequal_letter_weights/evidence/_index|record certificate]].

The full run tests two synthetic rational clocks $84/53$
and $1054/665$ at both caps. The quick run uses $84/53$
only. For each clock $A/K$ the program checks (4) at all
$K$ ranks with $h=\pm1,\pm A/2$ and $z=\pm1,\pm2$,
using the mark $2^{\lfloor j/K\rfloor+((j\bmod K)\bmod4)}$
at rank $j$. It compares the recovered target mark against
direct lifting. Next take the exceptional interval
of phases $k/K<\log_2(S_0/4)-A/(2K)$. For every phase the
program checks the partition into blocks of length two,
three and five. It enumerates every allowed list of marks
in each block. It evaluates the forcing sum from the
original weights with the endpoint terms zeroed and
compares that value to the scalar letter. The ratio must
be positive and constant within each block. The three
letter counts must be 3, 8 and 30.

The clocks supply examples of the finite calculation.
These tests make no assertion that such cycles exist
and do not establish the asymptotic rank or entropy
arguments.
