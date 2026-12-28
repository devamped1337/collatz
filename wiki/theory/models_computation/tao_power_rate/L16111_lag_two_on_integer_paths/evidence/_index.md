---
name: theory/models_computation/tao_power_rate/L16111_lag_two_on_integer_paths/evidence
desc: |
  Exhaust every odd part below the cutoff, the crossing
  calculation, and the eight-bit test. Check contact gaps and
  clipped intervals on finite samples.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16111_lag_two_on_integer_paths/evidence

[[theory/models_computation/tao_power_rate/L16111_lag_two_on_integer_paths/_index|..]]

[[theory/models_computation/tao_power_rate/L16111_lag_two_on_integer_paths/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16111_lag_two_on_integer_paths/evidence/main.py
```

Allow a few seconds. Both modes use exact Python integers and
the shared evidence tools. For the reductions in
[[theory/models_computation/tao_power_rate/L16111_lag_two_on_integer_paths/_proof|the proof of L16111]] both modes perform
the following checks.

- Iterate all 16,384 positive odd starts below 32,768 for
  at most 113 odd departures. Each must reach one within
  the bound. The start 26,623 takes all 113.
- Test each possible integer in the first five crossing
  lists. Check the two power inequalities giving the rational
  bounds on $r,c$.
- Generate the eleven live eight-bit words. Compare every
  ordered pair from these and the zero word. Verify detection,
  uniqueness of the live word against zero, and the three
  possible sparse failures. Iterate both five-product
  ambiguity examples and check their first arrivals.

The extra checks enumerate ordered live contact gaps with
lengths five through 23, or through 13 with `--quick`.
Check both count identities and the minimum length for
a negative term. The respective totals are 370 and 22
gaps, with 334 and six containing negatives. Some live word
pairs may have no arithmetic realization. Finally compare
actual lift paths for $(x,x+1)$ and $(x,3x+17)$ with
$1\le x\le256$, or $1\le x\le24$ in quick mode. Check the
sandwich at dates zero through 117 and the first estimate
of (2) on a full and three clipped intervals per pair.

The finite tests do not prove the general contact bounds,
the limiting examples, or the imported occupation estimate.
