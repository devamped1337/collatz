---
name: theory/models_computation/tao_power_rate/L15645_joint_first_crossings_of_a_high_level/evidence
desc: |
  Reconstruct first crossings by affine progressions.
  Check parity and overshoot factors on finite walks.
tags: []
sources: []
created: 2026-12-26T23:06:17Z
updated: 2026-12-26T23:06:17Z
---

# theory/models_computation/tao_power_rate/L15645_joint_first_crossings_of_a_high_level/evidence

[[theory/models_computation/tao_power_rate/L15645_joint_first_crossings_of_a_high_level/_index|..]]

[[theory/models_computation/tao_power_rate/L15645_joint_first_crossings_of_a_high_level/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15645_joint_first_crossings_of_a_high_level/evidence/main.py
```
or add `--quick`. Both modes use exact Python integer
and rational arithmetic with the shared evidence tools.
Allow a few seconds per run.

For [[theory/models_computation/tao_power_rate/L15645_joint_first_crossings_of_a_high_level/_index|L15645]] compare all first crossings from $1\le x<Y$
at times from $m$ through $d$ by forward iteration and
by the progression of the state after $m$ steps in
[[theory/models_computation/tao_power_rate/L15645_joint_first_crossings_of_a_high_level/_proof|the proof, §3]]. For each $1\le r\le2^m$
enumerate lifts $x=r+2^m u$, $u\ge0$, subject to
$$
         T^i r+3^{J_i(r)}2^{m-i}u<Y \qquad(0\le i<m).
$$
Continue from the lifted endpoint at $m$ and compare both
$1/x$ and $(-1)^xY/x^2$ totals on every label of time,
count, and site. Take $4\le Y\le96$, $1\le m\le5$, and
$d=24$. Quick mode uses $Y\le32$ and $d=12$.

On fair binary walks of length nine, or six in quick
mode, take every attained slope maximum $v>1$. Compare
the probability of a crossing by the last date multiplied
by $v$ with the sum of inverse overshoot factors weighted
by crossing-word probabilities under odd bias $3/4$.
Compare the signed number of avoiding words with the
number of one-step shorter words having slope maximum
in $[2v/3,2v)$. This checks ties in the first-bit split.

| Cases | Full | Quick |
| --- | ---: | ---: |
| Level and prefix pairs | 465 | 145 |
| Nonempty first-crossing cells | 3213 | 343 |
| Walk levels | 21 | 11 |

The finite tests retain the affine offsets. They do not
test the residue removal, a limiting overshoot law, or
any asymptotic assertion about escape.
