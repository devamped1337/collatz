---
name: theory/models_computation/tao_power_rate/L15712_moving_trits_and_sparse_lists/evidence
desc: |
  Test the signed multiplier and record cuts for short
  words. Compare conditional transition weights on a
  finite stationary process after gap probabilities cancel.
tags: []
sources: []
created: 2026-12-27T09:59:25Z
updated: 2026-12-27T09:59:25Z
---

# theory/models_computation/tao_power_rate/L15712_moving_trits_and_sparse_lists/evidence

[[theory/models_computation/tao_power_rate/L15712_moving_trits_and_sparse_lists/_index|..]]

[[theory/models_computation/tao_power_rate/L15712_moving_trits_and_sparse_lists/evidence/main.py|main.py]]: ...

***

Run at the repository root with Python and the shared tools.
Allow a few seconds for the full calculation.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15712_moving_trits_and_sparse_lists/evidence/main.py
~~~

Use `--quick` for length five instead of eight. For every
word on gaps one through three test the signed character
at positions $1,\lfloor n/2\rfloor,n$ with coefficients
$-2,1,3$. At every interior cut reconstruct the upper
digits using the translation from the lower piece.

For the prediction argument take independent uniform
gaps one through four at precision two in quick mode
and four in full mode. Enumerate all transitions using
one extra gap. Check stationarity and divide the
transition weights by their respective gap probabilities.
For each initial state and resulting word through the
precision, the resulting mass summed over terminal
states is at most one. Check all initial records by
direct evaluation.

| Quantity | Quick | Full |
| --- | ---: | ---: |
| Characters | 243 | 6,561 |
| Cuts | 972 | 45,927 |
| States | 6 | 54 |
| Compatible words | 16 | 256 |

These identities support the
[[theory/models_computation/tao_power_rate/L15712_moving_trits_and_sparse_lists/_proof|proof]].
They do not test asymptotic normality or the required
tower of depths.
