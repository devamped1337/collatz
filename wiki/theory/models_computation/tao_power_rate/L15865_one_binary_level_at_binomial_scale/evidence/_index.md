---
name: theory/models_computation/tao_power_rate/L15865_one_binary_level_at_binomial_scale/evidence
desc: |
  Check the count of crossings by date, the
  signed first-step defect, and the positive
  entrance sum at rational thresholds.
tags: []
sources: []
created: 2026-12-27T02:29:53Z
updated: 2026-12-27T02:29:53Z
---

# theory/models_computation/tao_power_rate/L15865_one_binary_level_at_binomial_scale/evidence

[[theory/models_computation/tao_power_rate/L15865_one_binary_level_at_binomial_scale/_index|..]]

[[theory/models_computation/tao_power_rate/L15865_one_binary_level_at_binomial_scale/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15865_one_binary_level_at_binomial_scale/evidence/main.py
```
or add `--quick`. Both modes take about a second or less.
The program uses the repository harness, integers, and
exact fractions.

For every $0\le n,k\le9$ (quick mode through 5), use the
four levels $Y=2^k b$ with $b=1,4/3,3/2,5/3$. Test (2) of
[[theory/models_computation/tao_power_rate/L15865_one_binary_level_at_binomial_scale/_index|L15865]] by adding actual
crossings over the dates before $n$, comparing with the
number remaining at or below $Y$. Equality stays in the
latter count. Find each first minimum by comparing
$2^i(T^i x)^{128}$ until $2^i$ reaches the best value.

Compare the defect computed from three values of $R$,
using exact binomial counts, with (6) of the
[[theory/models_computation/tao_power_rate/L15865_one_binary_level_at_binomial_scale/_proof|proof]]. The indicator for
the odd predecessor compares its initial value to the
shifted minimum at its successor. For (14) group starts
by first minimum date, site, and odd count, then apply
the discount and threshold test after that date. Compare
with a direct count using $Z_n$. Only starts through the
respective threshold can pass since $Z_n(x)\ge x$.

Full mode makes 1,200 comparisons and quick mode 432.
These test finite identities only. They do not check
the limiting profile, any uniform error, or escape.
