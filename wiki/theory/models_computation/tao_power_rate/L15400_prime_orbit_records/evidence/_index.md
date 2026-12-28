---
name: theory/models_computation/tao_power_rate/L15400_prime_orbit_records/evidence
desc: |
  Enumerate every cell word at fixed lengths in bases two,
  three, and four. Compare a direct resampling sum with the
  squared norms of coordinate projections for a count test.
tags: []
sources: []
created: 2026-12-26T08:23:12Z
updated: 2026-12-26T08:23:12Z
---

# theory/models_computation/tao_power_rate/L15400_prime_orbit_records/evidence

[[theory/models_computation/tao_power_rate/L15400_prime_orbit_records/_index|..]]

[[theory/models_computation/tao_power_rate/L15400_prime_orbit_records/evidence/main.py|main.py]]: ...

***

Run from the repository root with

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15400_prime_orbit_records/evidence/main.py
```

Add `--quick` for the smaller cases. Both modes use integer
arithmetic and take about a second or less.

## Cell words

Test (14) of the [[theory/models_computation/tao_power_rate/L15400_prime_orbit_records/_proof|proof]]
with cell length $\ell$, $q=\ell^\ell$ and $M$ cells. Use $t=\ell$,
buffer $\ell-1$, and start $q(w+q^M)+r$ for every $0\le w<q^M$
and $r=0,q-1$. For each $r$ compare every cell with the interval
test on the start reduced modulo the corresponding period. Check
that the tuples run once through all $q^M$ possibilities. For each
base some cell changes if the fraction $r/q$ is dropped.

| $\ell$ | $m$ | Quick $M$ | Full $M$ |
| --- | --- | --- | --- |
| 2 | 3 | 3 | 5 |
| 3 | 5 | 2 | 3 |
| 4 | 3 | skipped | 2 |

## Resampling

For the binary cases use (12) successively on the cells, starting
at centered count zero with buffer $2M$. Test whether the final
centered count is positive. Check the number of successful tuples
against the binomial law. For every tuple, every cell and every
replacement word, count changes in this test. The two totals are

| $M$ | Successful tuples | Changes |
| --- | --- | --- |
| 3 | 22 | 180 |
| 5 | 386 | 3780 |

Independently form each coordinate projection, multiplying each
averaging or centering operator by $q$ to clear denominators.
Check pointwise reconstruction, the resampling identity of
Section 6 and a nonzero contribution from degrees above $M^{3/4}$.

These tests concern the finite algebra. They do not test the
limiting approximation, the prime estimate, or total variation
of the orbit laws.
