---
name: theory/models_computation/tao_power_rate/L15409_permanent_disagreement_at_all_shifts/evidence
desc: |
  Exhaust low words for four-row affine families. Recover the
  terminal vectors from numerator lifts and compare them with
  direct iteration even for shared factors and negative intercepts.
tags: []
sources: []
created: 2026-12-26T08:18:26Z
updated: 2026-12-26T08:18:26Z
---

# theory/models_computation/tao_power_rate/L15409_permanent_disagreement_at_all_shifts/evidence

[[theory/models_computation/tao_power_rate/L15409_permanent_disagreement_at_all_shifts/_index|..]]

[[theory/models_computation/tao_power_rate/L15409_permanent_disagreement_at_all_shifts/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15409_permanent_disagreement_at_all_shifts/evidence/main.py
```
or add `--quick`. The full run takes about a second and the
quick run less than a second. Both use exact integers and the
repository evidence harness.

For the rows $(y,y+1,y+2,y+3)$ and
$(y,3y-112,5y+2^{84}+9,15y-11)$ enumerate every low word of
length one through eight with odd moduli $9,15,25,45$.
Quick mode stops at depth five and uses $9,15$. For each word
of length $n$ and modulus $Q$ compare all $Q$ inputs in
$[0,2^nQ)$ having that word. Their true terminal vectors come
from direct iteration. The identity row ends in $[0,3^jQ)$
when its count is $j$. Indeed subtracting $2^nQ$ from the
input subtracts $3^jQ$ at the endpoint and negative integers
remain negative.

The [[theory/models_computation/tao_power_rate/L15409_permanent_disagreement_at_all_shifts/trits|numerator reconstruction]]
uses the counts, signed floors and one numerator modulo the
maximal slope times $Q$. It must give the true vector at each
prescribed input class. Holding a class fixed and varying the
numerator over all lifts must give exactly the whole set of
vectors. The check includes ties for the maximal slope, different
maximizing rows, negative floors and common factors with $Q$.

This tests the exact decoding after the Fourier projection.
It gives no estimate of Fourier cancellation, survival probability,
limiting label frequencies or the count of qualifying shifts.
