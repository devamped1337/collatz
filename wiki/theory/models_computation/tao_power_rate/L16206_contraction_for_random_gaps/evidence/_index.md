---
name: theory/models_computation/tao_power_rate/L16206_contraction_for_random_gaps/evidence
desc: |
  Check the geometric rows, their extremal shifts and the two
  contraction coefficients at small ternary precisions.
tags: []
sources: []
created: 2026-12-27T11:49:47Z
updated: 2026-12-27T11:55:10Z
---

# theory/models_computation/tao_power_rate/L16206_contraction_for_random_gaps/evidence

[[theory/models_computation/tao_power_rate/L16206_contraction_for_random_gaps/_index|..]]

[[theory/models_computation/tao_power_rate/L16206_contraction_for_random_gaps/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16206_contraction_for_random_gaps/evidence/main.py
~~~

The program uses Python integers and exact fractions, the repository
checker and `evidence/util/gap_records.py` in L16206.
Allow a few seconds. At each precision $k$ from one through seven
(`--quick` stops at three), enumerate the phases of repeated halving
modulo $3^k$. With $m=3^{k-1}$, the injections from the $m$ input
classes must cover the odd phases exactly once. Precision one has a
single input.

For every nonzero relative shift $2h$ with $1\le h<m$, compute the
numerator $(4^h-1)(4^{m-h}-1)$. Check the two maximizing indices
and strict ordering of the coefficients. Through precision five also
construct the integer rows of mass $4^m-1$, check the two likelihood
ratios and verify both products entering the binary optimization.
Compare both fractions at moduli nine and 27 with the [proof](../_proof.md)
formulas. At 27 the expected values are $28985/29127$ and $28985/29241$.

These finite identities do not optimize over all input laws or
establish contraction for a deterministic trajectory.
