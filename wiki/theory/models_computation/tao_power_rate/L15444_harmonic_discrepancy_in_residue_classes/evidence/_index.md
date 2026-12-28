---
name: theory/models_computation/tao_power_rate/L15444_harmonic_discrepancy_in_residue_classes/evidence
desc: |
  Check the projection of a class discrepancy onto binary
  residues, the residual square by primitive frequencies,
  and the affine identity after removing a prefix.
tags: []
sources: []
created: 2026-12-26T08:36:06Z
updated: 2026-12-26T08:36:06Z
---

# theory/models_computation/tao_power_rate/L15444_harmonic_discrepancy_in_residue_classes/evidence

[[theory/models_computation/tao_power_rate/L15444_harmonic_discrepancy_in_residue_classes/_index|..]]

[[theory/models_computation/tao_power_rate/L15444_harmonic_discrepancy_in_residue_classes/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15444_harmonic_discrepancy_in_residue_classes/evidence/main.py
```
or add `--quick`. Both runs take a few seconds or less
and use only Python integer arithmetic and the shared
evidence harness.

For $D\in\{1,2,3,4,6,12\}$, $1\le a\le D$ and
$1\le q\le24$ use the block
$2Dq+1<x\le4Dq+1$ with $f(x)=1/(x+1)$.
Multiply the weights by a common multiple of all
$x$ and $x+1$ there. Each product $x(x+1)$ divides
this multiple by coprimality. The ordinary sum telescopes.
For $s_q=2^{v_2(q)}$ compare direct sums on classes
modulo $Ds_q$ with averages over $r\bmod s_q$ of the
class discrepancies modulo $Dq$.

Compute the residual square independently from the
correlations of the weights on $x=a+Dn$. For denominator
$s$ and shift $k$ the sum of primitive characters equals
$s1_{\{s\mid k\}}$ minus the sums at proper divisors.
Count positive shifts twice. Retain $s\mid q$ with
$s\nmid s_q$. The direct sum of squared residuals equals
$q$ times this spectral sum, and vanishes on the sample
exactly at powers of two. The quick run uses $q\le8$.

Also for $1\le D\le32$, $1\le a\le2D$, $0\le n\le32$
and $h=v_2(D)$ compare the site and count at $a+Dn$
after $h$ steps with
$$
         \big(T^h a+3^{J_h(a)}(D/2^h)n,J_h(a)\big).
$$
The quick limits on $D,n$ are both eight.
These are finite checks of identities in the
[[theory/models_computation/tao_power_rate/L15444_harmonic_discrepancy_in_residue_classes/_proof|proof, §§2–3]] and the
[[theory/models_computation/tao_power_rate/L15444_harmonic_discrepancy_in_residue_classes/products|product argument, §1]].
They give no estimate for a limiting law.
