---
name: theory/models_computation/tao_power_rate/L15462_counted_agreement_with_biased_bits/evidence
desc: |
  Direct iteration checks forced prefixes, short tie words,
  hold lengths, and the residue criterion. Rational dilations
  test conditional bias sums including an odd affine change.
tags: []
sources: []
created: 2026-12-26T08:42:41Z
updated: 2026-12-26T08:42:41Z
---

# theory/models_computation/tao_power_rate/L15462_counted_agreement_with_biased_bits/evidence

[[theory/models_computation/tao_power_rate/L15462_counted_agreement_with_biased_bits/_index|..]]

[[theory/models_computation/tao_power_rate/L15462_counted_agreement_with_biased_bits/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15462_counted_agreement_with_biased_bits/evidence/main.py
```
or add `--quick`. Both runs take under a second and use
exact integer arithmetic.

For [[theory/models_computation/tao_power_rate/L15462_counted_agreement_with_biased_bits/_proof|the pair proof]] take $n=10$, or
$n=6$ in quick mode. The program checks tie prescriptions
for every positive difference through $2^n$, then tests
every forced prefix of ones with every remaining word. It
compares two representatives at all $n$-bit residues and
all displacements from $-8$ through $8$. At nonzero gaps
one through ten and intercepts from $-3$ through $3$ it
counts the words with no move through $n$ dates by direct
iteration and compares the count with the linear congruence.

For [[theory/models_computation/tao_power_rate/L15462_counted_agreement_with_biased_bits/dilation|the dilation proof]] use all cells of
a rational subdivision on which both the integer input bits
and the output floor are constant. Four dilations, each
with four prescriptions including the unrestricted case,
test the total mass and invariance of every mean absolute
conditional bias under an odd affine change. The checks
exercise fair, forced, and intermediate cases. They do not
bound rates of convergence or certify the uniform estimates.
