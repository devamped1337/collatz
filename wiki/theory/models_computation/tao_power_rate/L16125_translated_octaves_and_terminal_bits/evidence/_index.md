---
name: theory/models_computation/tao_power_rate/L16125_translated_octaves_and_terminal_bits/evidence
desc: |
  List all six crossing tests and check the common endpoint
  at seven steps. Compare the bits and lost signs, and
  integrate a finite model of the local second difference.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16125_translated_octaves_and_terminal_bits/evidence

[[theory/models_computation/tao_power_rate/L16125_translated_octaves_and_terminal_bits/_index|..]]

[[theory/models_computation/tao_power_rate/L16125_translated_octaves_and_terminal_bits/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16125_translated_octaves_and_terminal_bits/evidence/main.py
```
or add `--quick`. Allow a few seconds with exact Python
integers, fractions, and the shared evidence tools.

For [[theory/models_computation/tao_power_rate/L16125_translated_octaves_and_terminal_bits/_index|L16125]] check the crossing lists,
the collision at seven steps, and every unordered pair
of five-bit bins as a formal table. Compare the floor
identities, two bits, and loss formula for $x,x+1$ at
dates three through 20, with $1\le x\le1024$ or through
64 in quick mode. Use $l=4,5,9$. Check the lost negative
sign at $x=27$, $n=5$. The bin table does not establish
that its negative entry can occur on adjacent starts.

For the second difference, use one model with cycle mass
$1/3$, cycle bit mean $5/12$, cyclic lag-two mean $1/4$,
and four marks of mass $1/12$ each, with products
$1,999/1000,99/100,15/16$. Put $2^a=32/27$, $2^c=4/3$,
and $2^\delta=9/8$. Partition the integral over $[z,2z]$
at the multiplicative cuts of both rotated bits, then
sum the covariance on the resulting intervals. Compare
four second differences against the positive-part formula
in [Section 4](../_proof.md). The finite model and sample
test no limit, imported input, or instance of escape or
an extra cycle.
