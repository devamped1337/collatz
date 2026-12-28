---
name: theory/g0_cycles/L15537_cycle_minima_in_a_prescribed_prefix/evidence
desc: |
  Enumerate suffixes at five integer starts and one formal
  real input. Check strict comparisons, exact displacement,
  and reduced denominators.
tags: []
sources: []
created: 2026-12-26T11:47:46Z
updated: 2026-12-26T11:47:46Z
---

# theory/g0_cycles/L15537_cycle_minima_in_a_prescribed_prefix/evidence

[[theory/g0_cycles/L15537_cycle_minima_in_a_prescribed_prefix/_index|..]]

[[theory/g0_cycles/L15537_cycle_minima_in_a_prescribed_prefix/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/g0_cycles/L15537_cycle_minima_in_a_prescribed_prefix/evidence/main.py
```
or add `--quick`. Both runs use integers and exact fractions
and take a few seconds or less.

Use the true first $k$ parities at
$(x,k)=(1,6),(3,2),(7,3),(27,9),(31,8)$. For each extra
weight $2\le t\le7$, compute the prescribed length by
integer comparisons. Check every suffix of that weight,
using the unreduced denominator to verify the entire
period and every parity. For $r<x$ test strictness through
the old prefix, including the equalities at the start
$x=1$. Compare the return calculation with the
[[theory/g0_cycles/L15537_cycle_minima_in_a_prescribed_prefix/_proof|suffix displacement in Section 5]]
and test its gcd for each integer start.

Among 18,196 suffixes on 30 rows, 599 give a strict minimum
in $(x/2,x)$ and 528 of these have full denominator. The
quick run uses $t\le4$, with counts 682, 49, and 43. The
row $(x,k,t)=(1,6,3)$ has three such minima among 20 words,
two with full denominator. None of the integer rows lies in
the phase range (3) for $\varepsilon=x/2$.

Both runs also use the word $10$ at the formal input $8/17$.
The first branch is prescribed even though the numerator is
even. This prefix passes both comparisons and $t=2$ gives
a phase in the stated range. Two of its ten completions
give strict minima in the interval, both full. These tests
cover finite identities and do not establish an asymptotic
count or the existence of an integer surviving forever.
