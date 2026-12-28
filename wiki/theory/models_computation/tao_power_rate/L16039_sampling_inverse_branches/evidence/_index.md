---
name: theory/models_computation/tao_power_rate/L16039_sampling_inverse_branches/evidence
desc: |
  Fold the geometric law by its ternary periods, then
  test conditional gap probabilities, likelihoods on
  integer paths, strict arrivals, and the trit split.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16039_sampling_inverse_branches/evidence

[[theory/models_computation/tao_power_rate/L16039_sampling_inverse_branches/_index|..]]

[[theory/models_computation/tao_power_rate/L16039_sampling_inverse_branches/evidence/main.py|main.py]]: ...

***

From the repository root run
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16039_sampling_inverse_branches/evidence/main.py
```
or add `--quick`. The driver uses the repository tools,
integers, and rational numbers. Allow a few seconds.

Compute $R_d$ through $d=5$ (three in quick mode) by
applying the forward affine maps and recording the
first gap modulo $2\cdot3^{d-1}$. Folding is exact by
Euler's theorem and geometric summation. Check the
projection to the preceding level, the support, and
each conditional first-gap probability from (1) for
$d\ge2$, grouped by the same period.

Use the schedule $2,2,3,3,4,5$ through five edges, or
its first four entries through three edges in quick mode.
Include every unit path from one with gaps through ten
(seven in quick mode). Remove exactly the gap-two loop
at the root. Compare the product of estimator increments
in [[theory/models_computation/tao_power_rate/L16039_sampling_inverse_branches/_proof|equation (14) of the proof]]
with direct sampling probabilities, including the root
normalization in the initial factor.

At targets $1,5,7,9$ take every legal list of four
gaps (two in quick mode) under the same gap caps. Compare
the odd height tests with all individual shortcut tests
and check the correction product in (4). Separately
condition each independent gap to be at most four and
test both inequalities of (2) through five gaps and
seven trits (three gaps and five trits in quick mode)
at every allowed split. These inequalities use only
independence and identical laws. The truncated test
does not estimate the decay rate for unbounded gaps.

These calculations check finite parts of the argument.
They do not certify convergence of the path measures,
absolute continuity, or singularity.
