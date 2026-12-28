---
name: theory/models_computation/tao_power_rate/L15524_recovering_the_slope_distribution/evidence
desc: |
  Invert the observations coefficient by coefficient
  and compare every recovered weight with a direct
  enumeration over odd inverse images.
tags: []
sources: []
created: 2026-12-26T11:22:53Z
updated: 2026-12-26T11:32:34Z
---

# theory/models_computation/tao_power_rate/L15524_recovering_the_slope_distribution/evidence

[[theory/models_computation/tao_power_rate/L15524_recovering_the_slope_distribution/_index|..]]

[[theory/models_computation/tao_power_rate/L15524_recovering_the_slope_distribution/evidence/main.py|main.py]]: ...

***

Run from the repository root with

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15524_recovering_the_slope_distribution/evidence/main.py
```

Add `--quick` for smaller ranges. Both modes take a few seconds
or less. The full run takes $1\le j\le7$ and the quick run
$1\le j\le4$, with every depth required for exact inversion.

Use formal integer coefficients for the $2B$ values
$K(r/(2B))$ and $\ln3$, where $B=2^j$. For $n=i+j+1$,
[[theory/models_computation/tao_power_rate/L15523_adjacent_dyadic_grids/_proof|the prefix formula (9)]]
writes $2^i B b_i D_{j,i}(F)$ as the sum over the balanced
representatives $x$ of
$$
    K(x/(2B))-K(x/B)-\ln3.
$$
Enumerate those $x$ by forward iteration through $n$ steps.
After clearing $2^i$ the triangular matrix has diagonal one.
Eliminate successively to find the coefficients of $B\lambda v_d$.
For comparison, enumerate odd $u$ modulo $2B$, compute its
image $r$ modulo $B$, and group the coefficients of
$K(u/(2B))-K(r/B)-2\ln3$ using the count from $r$.

This tests the exact inversion in
[[theory/models_computation/tao_power_rate/L15524_recovering_the_slope_distribution/_proof|the proof]]
without using floating point values. It does not test weak
convergence, binomial asymptotics, or the distribution of slopes.
