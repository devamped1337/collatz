---
name: theory/models_computation/tao_power_rate/L15667_time_frequencies_at_fixed_ternary_precision/evidence
desc: |
  Enumerate short words and check the grid, both weights,
  and the real interval by exact arithmetic. Recover rational
  cycles from repeated residues of positive starts.
tags: []
sources: []
created: 2026-12-26T23:18:03Z
updated: 2026-12-26T23:18:03Z
---

# theory/models_computation/tao_power_rate/L15667_time_frequencies_at_fixed_ternary_precision/evidence

[[theory/models_computation/tao_power_rate/L15667_time_frequencies_at_fixed_ternary_precision/_index|..]]

[[theory/models_computation/tao_power_rate/L15667_time_frequencies_at_fixed_ternary_precision/evidence/main.py|main.py]]: ...

***

Run from the repository root with

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15667_time_frequencies_at_fixed_ternary_precision/evidence/main.py
```

Add `--quick` for the smaller ranges. Both modes take about
a second or less. The program uses the repository harness,
integers, and rational arithmetic.

For each binary word through length 12, or 7 in quick
mode, compute the least positive representative, recover
the start, and check its forward orbit and product. Test
the grid at every length including zero. For $r=3/5$
check both sides of the scaled weight and the interval
argument in [[theory/models_computation/tao_power_rate/L15667_time_frequencies_at_fixed_ternary_precision/_proof|the proof, (2)]]
by taking fifth powers of positive quantities. Count
words passing the trit restriction at $k=3$, including
those with fewer than three ones, and the subset passing
$I=(1,8)$.

For each nonzero binary word of length at most $D=5$,
or 3 in quick mode, form its rational periodic point.
The denominator is prime to six. Lift the point to a
positive integer modulo $2^{2D+1}3^{3D+5}$ and run
$2D+1$ shortcut steps. At every window of $D+1$ sites
check each repeated pair modulo $3^{3D+5}$ by (4)
of the proof against the actual rational path, including
the parity and height bounds. The rational cycles may
be negative. The positive lifts follow them only for
the finite tests.

| Cases | Full | Quick |
| --- | ---: | ---: |
| Binary words | 8191 | 255 |
| Passing the trit restriction | 7132 | 179 |
| Passing it with fewer than three ones | 170 | 31 |
| Passing it and the interval test | 213 | 23 |
| Words defining rational loops | 57 | 11 |
| Repeated pairs tested | 1197 | 140 |
| Pairs with a nonempty preceding segment | 630 | 55 |

These checks do not test the limiting energy estimates
or decide whether any positive start misses one.
