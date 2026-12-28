---
name: theory/g0_cycles/L15610_coprime_divisors_at_a_prescribed_ratio/evidence
desc: |
  Compare the signed-sum collision and translation formulas with
  direct enumeration.
tags: []
sources: []
created: 2026-12-26T22:58:47Z
updated: 2026-12-26T23:10:20Z
---

# theory/g0_cycles/L15610_coprime_divisors_at_a_prescribed_ratio/evidence

[[theory/g0_cycles/L15610_coprime_divisors_at_a_prescribed_ratio/_index|..]]

[[theory/g0_cycles/L15610_coprime_divisors_at_a_prescribed_ratio/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/g0_cycles/L15610_coprime_divisors_at_a_prescribed_ratio/evidence/main.py
```
Add `--quick` for the smaller sample. Both modes use exact integers.
Allow a second.

Use all $330$ sets of four indices from $2$ through $12$, or the
$15$ subsets from $2$ through $7$ in quick mode. Count
representations by ternary signs by convolution. Sum the squares of
the counts and compare with the weighted count of zero differences.
Test the translation by $49-46$ for targets from $-4$ to $4$ by
enumerating all sign vectors.

These checks test finite steps in
[[theory/g0_cycles/L15610_coprime_divisors_at_a_prescribed_ratio/_proof|the proof]].
No test samples primes or certifies convergence in probability.
