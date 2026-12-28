---
name: theory/g0_cycles/L15513_balanced_edits_and_small_denominators/evidence
desc: |
  Reconstruct the two families and test least period,
  joint and separate fixed points, and divisibility.
  A separate calculation minimizes the edit cost over
  rotations and all target lengths in four small cases.
tags: []
sources: []
created: 2026-12-26T11:42:40Z
updated: 2026-12-26T11:42:40Z
---

# theory/g0_cycles/L15513_balanced_edits_and_small_denominators/evidence

[[theory/g0_cycles/L15513_balanced_edits_and_small_denominators/_index|..]]

[[theory/g0_cycles/L15513_balanced_edits_and_small_denominators/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/g0_cycles/L15513_balanced_edits_and_small_denominators/evidence/main.py
```
or add `--quick`. The program uses integer and rational arithmetic.
Both modes take about a second or less.

Follow the [[theory/g0_cycles/L15513_balanced_edits_and_small_denominators/_proof|slot construction]]
for each majority bit with $L=4s+10$ and periods $3,5$ or
$3,5,7$. Use the mixed words $01,101,0011,1110$ with
$m=2\ell+4$ and period pairs $(3,5),(5,7),(11,13)$.
For the additional edit tests use $01,10,001,110$ with
$(2,3)$. The full run has 20 words through length 6864.
The quick run keeps both constant families, the pair
$(3,5)$ for each of the four mixed words, and the first
two edit tests.

For each word the program checks the counts in each block,
the least cyclic period, and the first return by iterating
on the reduced numerator with its denominator held fixed.
It compares the resulting fixed point with the sum from
the separate patterns and tests the least common multiple
bound.

For $(2,3)$ the edit minima are $14,16,29,26$ in the order
above. The program tries every rotation. After each input
letter it keeps the minimum cost for each target length
modulo $\ell$, allowing deletion or emission of a matching
or substituted letter, then insertions. Fewer than $\ell$
consecutive insertions suffice, since a whole extra period
costs more without changing the phase. Phase zero at the
end includes every power of the target. This tests the
edit bounds on the specified small words only. No finite
calculation certifies the orders of growth.
