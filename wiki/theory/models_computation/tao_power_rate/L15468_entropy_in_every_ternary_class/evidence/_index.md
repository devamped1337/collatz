---
name: theory/models_computation/tao_power_rate/L15468_entropy_in_every_ternary_class/evidence
desc: |
  Exact tests of the slope bracket, the entropy inequality
  for independent bits, and the ternary root and binary
  subtraction formulas for short words.
tags: []
sources: []
created: 2026-12-26T08:05:44Z
updated: 2026-12-26T08:29:50Z
---

# theory/models_computation/tao_power_rate/L15468_entropy_in_every_ternary_class/evidence

[[theory/models_computation/tao_power_rate/L15468_entropy_in_every_ternary_class/_index|..]]

[[theory/models_computation/tao_power_rate/L15468_entropy_in_every_ternary_class/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15468_entropy_in_every_ternary_class/evidence/main.py
```
or add `--quick`. Both runs take a few seconds or less.
All comparisons use integers or rational numbers.

The slope bracket follows by raising $p3^p$ at the two
endpoints to the power $10000$.

For the [[theory/models_computation/tao_power_rate/L15468_entropy_in_every_ternary_class/_proof|binary comparison in Section 2]]
test independent bits with both probabilities on the whole
grid of denominator $q=16$, or $8$ in quick mode. Use
$$
       (p,\lambda)=(1/3,4/7),\ (1/2,1),\ (8/15,7/8).
$$
The program checks $\theta p\le\lambda\le1-A$ by clearing
exponents. It tests (3) with $1-\lambda$ in place of $A$.
This is the relaxation used for marking. For a probability
$j/q$ and reference $p$, two raised to $q$ times the
relative entropy is
$$
             \left(\frac{j}{qp}\right)^j
             \left(\frac{q-j}{q(1-p)}\right)^{q-j}.
$$
Use reference $1/2$ for the deficits from one bit. For
$\lambda=r/s$, exponentiate the whole inequality after
multiplication by $sq^2$ to include the XOR distribution.
The comparison at $p=8/15$ must fail for $\lambda=1$ on
the deterministic majority input with the other bit fixed.

For every binary word of lengths one through eight, or
through five in quick mode, enumerate all roots modulo
$3^k$ and check (2) by applying the inverse moves. At
each length $d$ also test all $4^d$ pairs of words and
$d$-bit integers. Reconstruct the next subtraction bit
from the two prefixes, the total count, and the new bits.
Check the quotient and borrow in Section 4 against ordinary
integer subtraction.

These tests cover finite identities and comparisons only.
They give no estimate of the asymptotic separation threshold,
conditional entropy rate, or either dimension.
