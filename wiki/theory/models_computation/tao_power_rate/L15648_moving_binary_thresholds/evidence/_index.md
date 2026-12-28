---
name: theory/models_computation/tao_power_rate/L15648_moving_binary_thresholds/evidence
desc: |
  Test exact rotation distances and the maximum
  over phases for several height sequences, with
  repetitions and multiple boundary crossings.
tags: []
sources: []
created: 2026-12-26T23:07:29Z
updated: 2026-12-26T23:07:29Z
---

# theory/models_computation/tao_power_rate/L15648_moving_binary_thresholds/evidence

[[theory/models_computation/tao_power_rate/L15648_moving_binary_thresholds/_index|..]]

[[theory/models_computation/tao_power_rate/L15648_moving_binary_thresholds/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15648_moving_binary_thresholds/evidence/main.py
```
or add `--quick`. Both modes take about a second or less.

The [[theory/models_computation/tao_power_rate/L15648_moving_binary_thresholds/_proof|proof of L15648]] uses
a grid of denominator $q$ in (4). Take $p/q$ equal to
$3/2,8/5,19/12,65/41$ (the first two in quick mode).
Check $|q\log_2 3-p|<1/q$ by comparing integer powers.

For each grid take four nondecreasing sequences, including
repeated heights, a factor of sixteen, a narrow interval
of width $2/q^2$ and an empty interval. Let $a,b$ be the
first and last heights. For $0\le j<q$ represent the
rotation by multiplying by $3^j$ and dividing by a power
of two. Compare the sum of reciprocal crossings over the
successive intervals with the sum on $[a,b)$ directly.
Use phase zero and every phase at which a rotated boundary
equals $a$ or $b$. These suffice for the supremum since
the direct sum is right continuous and decreasing between
events wherever it is positive.

Check the upper bound $12/a+3q(1/a-1/b)$. In the proof
the first octave costs at most $4/a$ for the four extra
points. All later octaves together cost at most $8/a$.
The remaining factor uses $2/\ln 2<3$.

Full mode makes 332 checks and quick mode 51. These are
finite comparisons of (4), with no asymptotic inference.
