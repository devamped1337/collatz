---
name: theory/models_computation/tao_power_rate/L16129_walsh_bounds_for_counted_disagreement/evidence
desc: |
  Compare direct refresh by flips and weighted Walsh
  coefficients on every low block and pattern. Check
  the support of neighboring length increments.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16129_walsh_bounds_for_counted_disagreement/evidence

[[theory/models_computation/tao_power_rate/L16129_walsh_bounds_for_counted_disagreement/_index|..]]

[[theory/models_computation/tao_power_rate/L16129_walsh_bounds_for_counted_disagreement/evidence/main.py|main.py]]: ...

***

Run from the repository root with
~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16129_walsh_bounds_for_counted_disagreement/evidence/main.py
~~~
or append `--quick`. Both modes take a few seconds or less.
The only dependency beyond the standard library is the
repository evidence harness.

Use $n=9$ in full mode and $6$ in quick mode. Take $r=n-1$
to expose longer blocks. On all $2^n$ starts, compare the
records after $r$ steps and the length increments from $r$
through $2r$, including the neighbor past the octave.
Test each contrast and the survival indicator on every nonempty
block in the first $r$ bits and every pattern on that block.

For $p=1/20$, refresh flips a bit with probability $1/40$.
Enumerate the flips with integer weights and compare the
signed refresh product with the independently transformed
Walsh sum, clearing the denominator $2^{2n}40^{v-u}$.
Also check monotonicity for nested blocks starting at zero.
The two calculations exercise the support and projection
steps of the [[theory/models_computation/tao_power_rate/L16129_walsh_bounds_for_counted_disagreement/_proof|proof]].
They do not test the wedge estimate or a limit.
