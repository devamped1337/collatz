---
name: theory/models_computation/tao_power_rate/L15664_nearest_exact_inverse/evidence
desc: |
  Compare carries with actual orbits, count all small
  displacements near distance one, and check the first
  integral remainder and two prefixes with common shifts.
tags: []
sources: []
created: 2026-12-26T23:04:20Z
updated: 2026-12-26T23:12:45Z
---

# theory/models_computation/tao_power_rate/L15664_nearest_exact_inverse/evidence

[[theory/models_computation/tao_power_rate/L15664_nearest_exact_inverse/_index|..]]

[[theory/models_computation/tao_power_rate/L15664_nearest_exact_inverse/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15664_nearest_exact_inverse/evidence/main.py
```
or add `--quick`. Both modes take a few seconds or less.
The program uses integers, rational arithmetic and the
repository evidence harness.

For each nonzero parity word through length eleven, compute
the least positive target residue and the inverse predicted
by (6) of the [[theory/models_computation/tao_power_rate/L15664_nearest_exact_inverse/_proof|proof]]. Direct iteration
must recover the word and target. This covers $4083$ words.
The quick limit is seven.

For $1\le r\le9$ enumerate all carries with
$c\le3^r+2^r W$ and compare their residues with (10).
The largest position cannot exceed the binary logarithm of
the bound. Use $W=0,1/5,1/4,1,13/10,4,(3/2)^r$. Check the
two residues below $1/4$ and the four at one for $r\ge2$.
The quick limit is five.

For $1\le r\le7$, all unit residues $u$ and $|k|\le2$,
iterate $k-u/3^r$ to the first integral value. Compare
the complete set of nonpositive outcomes with the triples
$(u,k,-d)$ from words ending in one at time $t$ with
$c+2^t d=u-3^r k<3^{r+1}$ and $d\ge0$. In this enumeration
keep only $3\nmid u$. The quick limit is four.

Finally take $(x,M,\ell)=(37,1,5)$ and $(2660,2,8)$.
On the first $64$ lifts $x+2^{2\ell}i$, check agreement
of the shifts by $\ell$ steps and the endpoint, total odd
count and concatenated carry after six further steps beyond
$2\ell$. Quick mode takes eight lifts and three further steps.

These finite tests do not address the input theorems or
prove the asymptotic frequencies.
