---
name: theory/models_computation/tao_power_rate/L15461_entropy_of_ordinary_sites/evidence
desc: |
  Check the reconstruction of all intermediate residues,
  the uniform unread bits and the reversed count formula
  on four affine starts.
tags: []
sources: []
created: 2026-12-26T08:42:41Z
updated: 2026-12-26T08:42:41Z
---

# theory/models_computation/tao_power_rate/L15461_entropy_of_ordinary_sites/evidence

[[theory/models_computation/tao_power_rate/L15461_entropy_of_ordinary_sites/_index|..]]

[[theory/models_computation/tao_power_rate/L15461_entropy_of_ordinary_sites/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15461_entropy_of_ordinary_sites/evidence/main.py
```
or add `--quick`. Each run takes about one second or less
and uses exact integer arithmetic with the standard library
and repository evidence helpers.

Use $(j,c)=(0,1),(1,5),(2,7),(3,2)$. The full check takes
$t=10,M=4$ on all $2^{14}$ inputs, the quick one $t=7,M=3$
on all $2^{10}$. Compare direct ordinary iteration with
the shortcut clock and its possible last odd step. For
each input encode the two extreme residues and two
integer quotients per row. Recover the entire array
modulo $2^M$ by the modular divisions in the
[[theory/models_computation/tao_power_rate/L15461_entropy_of_ordinary_sites/_proof|proof]] and compare with direct iteration.

Group by the prefix through the last clock crossing.
On each such prefix the dates, phases, extreme difference
and lowest bit of the later row must be fixed, and the
other $M-1$ bits must be exactly uniform. For every row
with at least $\Delta>0$ completed odd steps, compare
the reversed odd-position residue modulo $3^\Delta$
with the actual site after the phase adjustment.

The full check uses $247$ stopping prefixes, $21872$
pending odd steps and $42336$ ternary comparisons.
The quick check uses $57$, $1352$ and $1600$, respectively.
These finite counts do not certify the asymptotic collision
estimate or the entropy limits.
