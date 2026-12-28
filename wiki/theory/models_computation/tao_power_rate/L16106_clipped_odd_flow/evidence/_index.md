---
name: theory/models_computation/tao_power_rate/L16106_clipped_odd_flow/evidence
desc: |
  Check expected product maxima, compare clipping with
  pathwise loss on finite trits, and enumerate separating
  cuts with terminal prices on small odd trees.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16106_clipped_odd_flow/evidence

[[theory/models_computation/tao_power_rate/L16106_clipped_odd_flow/_index|..]]

[[theory/models_computation/tao_power_rate/L16106_clipped_odd_flow/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16106_clipped_odd_flow/evidence/main.py
```

Allow a few seconds. The program uses the repository checker
and exact integers and fractions. Use depth four, or three
with `--quick`.

For [[theory/models_computation/tao_power_rate/L16106_clipped_odd_flow/_index|L16106]], compare successive expected product
maxima with the initial-date contribution. At length $l$ merge
all gaps $g\ge B$ into $B$, where $2^B>3^l$. No such step can
set a record against the initial one. When omitting date zero,
a large gap after the first cannot set a record against the
first product either. For a large first gap the positive-time
peak is below one and scales linearly with $2^{B-g}$, of
conditional mean $2/3$.

Propagate the entire distribution of running peaks through
finite trits from density one. At depth $j$, sum gap weights
exactly by their period $2\cdot3^{j-1}$ modulo $3^j$. Compare
the normalized loss at cap $5/4$ with the pathwise maximum
bound, requiring a strict inequality somewhere.

Use all odd inverse gaps through seven and enumerate the
recursive cut choices, allowing redundant cuts on dead
branches. There are 1,227 choices in full mode and 35 in
quick mode. For each minimizing cut test the continuation
identity and the affine upper bounds from the proof at all
depths and three terminal prices. Here the reference mass is
built from reciprocal unit terminal weights and summed back
to the root. These are finite checks of the mechanisms.
They do not test the asymptotics or the input theorems.
