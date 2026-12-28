---
name: theory/models_computation/tao_power_rate/L15523_adjacent_dyadic_grids/evidence
desc: |
  Test the prefix counts at every grid depth, the pole
  convention, and two finite harmonic identities exactly.
tags: []
sources: []
created: 2026-12-26T11:19:58Z
updated: 2026-12-26T11:32:34Z
---

# theory/models_computation/tao_power_rate/L15523_adjacent_dyadic_grids/evidence

[[theory/models_computation/tao_power_rate/L15523_adjacent_dyadic_grids/_index|..]]

[[theory/models_computation/tao_power_rate/L15523_adjacent_dyadic_grids/evidence/main.py|main.py]]: ...

***

Run from the repository root with

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15523_adjacent_dyadic_grids/evidence/main.py
```

Add `--quick` for smaller ranges. Both modes take a few seconds
or less and use only integer arithmetic.

For every even $n$ from two through ten (six in quick mode),
generate the balanced representatives from the affine numerator
of each word. At every depth $0\le i\le n$, compare their counts
in each class modulo $2^{n-i}$ with the binomial completion
counts from forward iteration. Check that the zero class is
present exactly for $i\ge n/2$.

Use radii $R=1,3$. In
[[theory/models_computation/tao_power_rate/L15523_adjacent_dyadic_grids/_proof|the proof, (7)]]
keep the finite sums, replacing the logarithm by the corresponding
difference of harmonic sums. Compare at every point of the grid
of mesh $2^{-n}$, including the poles, by partitioning that grid
into translates. For (8) compare the direct sum of the signed
weights through $3BR$ in every class with the two kernel tables.
Use $B=2^j$ for $0\le j\le9$ (through five in quick mode).
Clearing the denominators by a least common multiple is exact.
In the odd part $2y-1=3x$ with $|x|\le2BR$.

The checks cover finite identities only. They do not test
the uniform tails, limiting profile, or value of $d_1$.
