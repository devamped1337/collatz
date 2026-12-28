---
name: theory/models_computation/tao_power_rate/L15884_reversed_excursions_and_a_narrow_interval/evidence
desc: |
  Count completions of strictly positive prefixes. Compare
  a direct real and ternary test with the reconstructed odd
  starts, using short words and wider real intervals.
tags: []
sources: []
created: 2026-12-27T02:36:37Z
updated: 2026-12-27T02:36:37Z
---

# theory/models_computation/tao_power_rate/L15884_reversed_excursions_and_a_narrow_interval/evidence

[[theory/models_computation/tao_power_rate/L15884_reversed_excursions_and_a_narrow_interval/_index|..]]

[[theory/models_computation/tao_power_rate/L15884_reversed_excursions_and_a_narrow_interval/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15884_reversed_excursions_and_a_narrow_interval/evidence/main.py
```
or add `--quick`. Both modes take about a second or less
and use exact integers.

For (4) in the [[theory/models_computation/tao_power_rate/L15884_reversed_excursions_and_a_narrow_interval/_proof|proof of L15884]], enumerate strict
excursions at every even length through 16, or 10 in quick
mode. Compare each completable nonempty proper prefix count
with first passage from its final height.

For (5), omit the duration restriction and use
$\omega=\min(1,W)/2$. Test (2) on all strictly positive
reversed prefixes ending in a one through length 11, with
all six-bit tails. Quick mode uses length through seven
and four-bit tails. Separately iterate the shortcut on every
positive odd start below the largest tail offset. Compare
the sets of triples of prefix, tail, and integer part.

| Cases | Full | Quick |
| --- | ---: | ---: |
| Completable prefixes over all lengths | 2974 | 98 |
| Prefix and tail pairs | 17600 | 384 |
| Matches | 11 | 2 |

These finite tests omit the asymptotic gate. They do not
test the density estimate, the existence of an extra cycle,
or either limit bound.
