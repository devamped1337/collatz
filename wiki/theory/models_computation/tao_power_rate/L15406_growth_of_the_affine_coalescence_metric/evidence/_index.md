---
name: theory/models_computation/tao_power_rate/L15406_growth_of_the_affine_coalescence_metric/evidence
desc: |
  Enumerate prefix pairs of both degree signs. Check the
  departure drift, the parity lift, and reverse decoding of
  translations including negative terminal gaps.
tags: []
sources: []
created: 2026-12-26T08:18:26Z
updated: 2026-12-26T08:18:26Z
---

# theory/models_computation/tao_power_rate/L15406_growth_of_the_affine_coalescence_metric/evidence

[[theory/models_computation/tao_power_rate/L15406_growth_of_the_affine_coalescence_metric/_index|..]]

[[theory/models_computation/tao_power_rate/L15406_growth_of_the_affine_coalescence_metric/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15406_growth_of_the_affine_coalescence_metric/evidence/main.py
```

The full run takes about a second. Add `--quick` for a smaller
grid taking less than a second. Both use integer and exact
rational arithmetic.

At depth $n=9$ in full mode or $6$ in quick mode, enumerate every
binary prefix with degrees $-2,0,1$ and translations $q=u/v$,
$u\in\{-8,-1,1,12\},\ v\in\{1,9\}$. This gives $12288$ or
$1536$ records respectively. Check that the absolute gap drift
summed over each set of residues equals the number of departures.
Lifting $q$ to the least nonnegative residue preserves every
parity. The separate pair $0,2^n$ shows why one cannot infer
terminal equality from those words alone.

Independently form local word numerators from positions of ones.
Check injectivity at fixed count. Starting from the actual
terminal signed intercept, undo inactive intervals and decode
the active intervals backwards as in
[[theory/models_computation/tao_power_rate/L15406_growth_of_the_affine_coalescence_metric/_proof|Section 5 of the proof]].
Check the residue class of each numerator using the fractional
part of the translation, and recover the original translation.
The grid includes resumption after ties and both signs of final
gap. These are finite identities. The checks do not estimate a
distance or a growth rate.
