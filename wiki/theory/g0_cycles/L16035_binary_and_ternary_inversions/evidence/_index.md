---
name: theory/g0_cycles/L16035_binary_and_ternary_inversions/evidence
desc: |
  Test prescribed inversions between two paths and compare
  the lifted orders at every odd offset in a finite range.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g0_cycles/L16035_binary_and_ternary_inversions/evidence

[[theory/g0_cycles/L16035_binary_and_ternary_inversions/_index|..]]

[[theory/g0_cycles/L16035_binary_and_ternary_inversions/evidence/main.py|main.py]]: ...

***

From the repository root run
```sh
uv run --no-sync python wiki/theory/g0_cycles/L16035_binary_and_ternary_inversions/evidence/main.py
```
or add `--quick`. Both modes take a few seconds or less
with integer arithmetic and the repository evidence helpers.

For each length $L$ from 2 through 20 (quick through 6)
and $0\le i<L$, place one inversion at dates $i,L-1-i$
of separate paths. Use $k=2L+(i\bmod3)$, $x=2^{6L}+2i+1$,
and $y=2^k x+2^{k-2}-1$. Build predecessors, iterate both
paths, and recover the unique restricted inversion of (a)
and the only inversion at $x$. The bit length difference
gives the only possible shift by Section 2 of the proof.

For odd $3\le x\le19$, $1\le k\le12$ (quick through 7),
and odd $-3\le t\le2^k+3$, start at $y=2^k x+t$ and
iterate for $k$ steps. Test the two order comparisons
directly, including ties on the output side. Check the
number of reversals against the count of positive odd
$t\le(2^k-2)/3$ for each $x$, summed over the nine choices.

These tests address the local estimates and the translation
step. They use no nontrivial positive integer cycle and do
not prove the uniform bounds or the inverse on a cycle.
