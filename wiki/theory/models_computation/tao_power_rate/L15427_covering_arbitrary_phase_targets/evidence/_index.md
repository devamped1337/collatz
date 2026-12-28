---
name: theory/models_computation/tao_power_rate/L15427_covering_arbitrary_phase_targets/evidence
desc: |
  Check predictor overlaps and terminal intervals with rational
  arithmetic. Verify the reverse identity for integer walks.
tags: []
sources: []
created: 2026-12-26T08:10:39Z
updated: 2026-12-26T08:20:03Z
---

# theory/models_computation/tao_power_rate/L15427_covering_arbitrary_phase_targets/evidence

[[theory/models_computation/tao_power_rate/L15427_covering_arbitrary_phase_targets/_index|..]]

[[theory/models_computation/tao_power_rate/L15427_covering_arbitrary_phase_targets/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15427_covering_arbitrary_phase_targets/evidence/main.py
```
or add `--quick`. Both runs use the standard library and the shared
checker and take a few seconds or less.

Use 18 dates in bases $2$ and $3/2$ with $\epsilon=\rho/32$.
Test three sequences of targets, two shifted power sequences and
one quadratic sequence modulo one. The full run uses 91 equally
spaced rational points of $[0,\rho]$ including both endpoints for
each sequence. The quick run uses 13. The base two test concerns
the finite cover, which does not need the summability hypothesis.

The program intersects closed target intervals to find the least
predictor with the longest run. It checks the charged marks, the
terminal interval length and containment, and consistency of each
description across points with that description. It checks the
scaled distance and common tolerance bounds on overlapping
same-parity predictions in the [proof](../_proof.md). The full
run sees 43 such pairs at base two and one at three halves.
The quick run sees one and two respectively.

For positive walks from one with $2x'=3x+a$, $|a|\le2$, keep a
witness at each endpoint and length. Check the cleared reverse
identity including three dates beyond the path length and the
whole integer range through $\lfloor(3/2)^K\rfloor$ after at
most $K$ steps. The full run reaches 139 distinct endpoints at
lengths through ten. The quick run reaches 17 through five.

Both modes passed three checks. They test neither the asymptotic
constants nor the probability and integration arguments.
