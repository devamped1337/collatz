---
name: theory/models_computation/tao_power_rate/L16146_moving_counts_and_times/evidence
desc: |
  Iterate through the delay on all words in a short period.
  Check agreement of both clocks on ensuing hits and recover
  the tilted and target records from a common earlier site.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16146_moving_counts_and_times/evidence

[[theory/models_computation/tao_power_rate/L16146_moving_counts_and_times/_index|..]]

[[theory/models_computation/tao_power_rate/L16146_moving_counts_and_times/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16146_moving_counts_and_times/evidence/main.py
```

Append `--quick` for the smaller ranges. Both runs use integers
and take a few seconds or less.

In the entrance comparison of [Section 2](../_proof.md) use
$j=0,1,3$ and every $v$ from $128\cdot2^{s+r}$ through
$129\cdot2^{s+r}-1$. In the terminal comparison (7) take
$d=1,2,3$, every $v$ from $128\cdot2^r$ through $129\cdot2^r-1$
and all intercepts $0,\ldots,3^d-1$. Check the first time and
odd count at one by direct iteration on every pair agreeing
with the adjusted counts after the delay. The starting heights
exclude any earlier hit of one. The table gives numbers of
agreeing pairs.

| Mode | First hold $s$ | Delay $r$ | Entrance | Terminal | Residual test through |
| --- | --- | --- | --- | --- | --- |
| Quick | 4 | 5 | 273 | 62 | 128 |
| Full | 6 | 7 | 4002 | 294 | 1024 |

For each positive integer through the final column, minimize
$2^t(T^t x)^{16}$ up to the first visit to one. Later values
are strictly larger than the value at that visit. Find the
earliest site which minimizes its own tilted path and compare
the dates. For targets $\{1\},\{2\},\{5,32\}$ check the signed
delay and avoidance rule by starting again at the first site
in $D\cup F$. All three signs occur. The runs require arrival
at one within 1024 steps for each evaluated orbit.

These are finite tests of the clock and label identities.
They give no bound on the limiting transfer errors.
