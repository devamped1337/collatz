---
name: theory/models_computation/tao_power_rate/L15474_two_factor_inverse_rows/evidence
desc: |
  Enumerate a periodic split, check its two expectations,
  and recover each source residue modulo nine from the
  translated offset. Certify one choice of large block sizes.
tags: []
sources: []
created: 2026-12-26T08:34:46Z
updated: 2026-12-26T08:34:46Z
---

# theory/models_computation/tao_power_rate/L15474_two_factor_inverse_rows/evidence

[[theory/models_computation/tao_power_rate/L15474_two_factor_inverse_rows/_index|..]]

[[theory/models_computation/tao_power_rate/L15474_two_factor_inverse_rows/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15474_two_factor_inverse_rows/evidence/main.py
```
or add `--quick`. Both runs take about a second or less and
use repository tools, integers, and exact fractions.

The program checks the offset decomposition and product balance
on all twelve-bit words with two phases of biases $1/10,2/9$
and four-bit subblocks. It sums the two expectations in
[[theory/models_computation/tao_power_rate/L15474_two_factor_inverse_rows/_proof|the proof, (2)]]
and checks the squared upper bounds. It also checks that the
upper bound drops below one at $\ell=512$, $m=64$ by an exact
integer comparison, without enumerating the large words.

For every six-bit prefix the program appends four ones, translates
the offset as in (6), and inverts the original prefix to test all
nine source residues. The quick run uses eight-bit words and
four-bit prefixes. Neither run checks the conditional moment
theorem, the infinite Fourier estimates, or convergence.
