---
name: theory/models_computation/tao_power_rate/L15519_large_values_of_limiting_inverse_sums/evidence
desc: |
  Check duration differences until disappearance at one.
  Compare matched products at three small orders with
  the divisor majorant for fixed moments.
tags: []
sources: []
created: 2026-12-26T11:41:25Z
updated: 2026-12-26T11:41:25Z
---

# theory/models_computation/tao_power_rate/L15519_large_values_of_limiting_inverse_sums/evidence

[[theory/models_computation/tao_power_rate/L15519_large_values_of_limiting_inverse_sums/_index|..]]

[[theory/models_computation/tao_power_rate/L15519_large_values_of_limiting_inverse_sums/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15519_large_values_of_limiting_inverse_sums/evidence/main.py
```
or add `--quick`. Both modes use exact integers and rational
numbers and take about a second or less.

On odd starts through $127$ use both date indices and
record the sites and durations at depths $n\ge1$ before
reaching one. Each ordered pair agrees on an interval of
depths ending at deletion, or never agrees. Check that
the duration difference is constant on that interval.
There are $694$ pairs agreeing somewhere, including $422$
pairs of distinct rows agreeing more than once. The quick
check through $31$ gives $82$ and $28$.

For orders $p=1,2,3$ enumerate all ordered tuples of odd
starts through $31$. Group by the product $m$ with powers
of three removed, count both date choices, and sum
absolute weights. Check the square of each such sum
against $3^{2p}d_p(m)^2/m^2$ using the factorization of
$m$. The three counts of products are $11,65,275$.
Quick mode through $15$ gives $5,15,35$.

These are checks of the fixed-order argument in
[[theory/models_computation/tao_power_rate/L15519_large_values_of_limiting_inverse_sums/_proof|Section 2]]. All the sampled paths reach
one. The checks give no instance of a nonzero limiting
tail and no estimate of an asymptotic probability.
