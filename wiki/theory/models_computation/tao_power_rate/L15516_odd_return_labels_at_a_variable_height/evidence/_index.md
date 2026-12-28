---
name: theory/models_computation/tao_power_rate/L15516_odd_return_labels_at_a_variable_height/evidence
desc: |
  Compare the first visit to each target against all
  concatenations at strict cuts. Check the contribution
  of initial halvings and the integer inequalities.
tags: []
sources: []
created: 2026-12-26T11:41:25Z
updated: 2026-12-26T11:41:25Z
---

# theory/models_computation/tao_power_rate/L15516_odd_return_labels_at_a_variable_height/evidence

[[theory/models_computation/tao_power_rate/L15516_odd_return_labels_at_a_variable_height/_index|..]]

[[theory/models_computation/tao_power_rate/L15516_odd_return_labels_at_a_variable_height/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15516_odd_return_labels_at_a_variable_height/evidence/main.py
```
or add `--quick`. Both runs take about a second or less.
The program uses integers. Raising the path values to
power sixteen makes every comparison of tilted heights
exact.

The full run follows all starts through $512$, the quick
run through $64$, up to the first repetition. The repeated
site is checked to be on the ordinary cycle. Set aside the
two cycle starts. Enumerate every strict prefix to a
nonperiodic site and attach its weak suffix, stopping the
weak test before cycle entry. The resulting targets must
occur exactly once with their direct first dates and odd
counts. Also compare the positive-count strict prefixes
before and after an initial halving.

There are $18552$ first visits, $15038$ cuts distinct from
the target, and $2619$ even cuts in the full run. The
quick counts are $1220$, $957$, and $234$. Both runs check
the entropy, image, and offset inequalities of the
[[theory/models_computation/tao_power_rate/L15516_odd_return_labels_at_a_variable_height/_proof|proof]] by integer powers. Neither checks
an escaping path, an extra cycle, the uniform tails,
or convergence of any profile.
