---
name: theory/g0_cycles/L15562_counting_lengths_of_sparse_mixed_words/evidence
desc: |
  Compare direct factor enumeration with counts of multiples
  in the scaled divisor windows. Test the exact discard sets
  and the recovered pair of periods on each surviving product.
tags: []
sources: []
created: 2026-12-26T12:08:24Z
updated: 2026-12-26T12:08:24Z
---

# theory/g0_cycles/L15562_counting_lengths_of_sparse_mixed_words/evidence

[[theory/g0_cycles/L15562_counting_lengths_of_sparse_mixed_words/_index|..]]

[[theory/g0_cycles/L15562_counting_lengths_of_sparse_mixed_words/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/g0_cycles/L15562_counting_lengths_of_sparse_mixed_words/evidence/main.py
```
or add `--quick`. Both modes use exact integers and take
about a second or less.

For Section 3 of the
[[theory/g0_cycles/L15562_counting_lengths_of_sparse_mixed_words/_proof|proof]]
take $x=64,256,513,1024,2025,4097$, the three multipliers
$A=16,30,48$, and widths $\lfloor x/2\rfloor,\lfloor x/7\rfloor$.
Quick mode takes only the first three heights.
List products in the interval by their smaller factor and
test $\sqrt x<u\le\sqrt{Ax}$ by squaring. Compare with the
set of multiples obtained by ranging over the divisor
window, using integer square roots.

For $D=1,2,3$ compare all products discarded by the pair
test with the union from rescaling by $d^2$ for every
$d>D$ through $\sqrt x$, before any interval enlargement.
Check that no squarefree product is removed. For each
surviving pair test the two proposed divisors and their
least common multiple. Scaling the distinct products by
$A$ must retain their number and land in the target
interval. The tests require repeated products, equality
at the upper divisor endpoint, discarded products, and
retained common factors to occur.

These finite sets test the operations on divisors and
lengths. They do not test Ford's theorems or the
asymptotic interval bounds.
