---
name: theory/models_computation/tao_power_rate/L15511_joint_excursions_after_sifting/evidence
desc: |
  Count good cuts with multiplicity, compare their second
  moment with the convolution over two pieces, and check
  the periodic rational log height bounds before taking logs.
tags: []
sources: []
created: 2026-12-26T10:00:24Z
updated: 2026-12-26T10:00:24Z
---

# theory/models_computation/tao_power_rate/L15511_joint_excursions_after_sifting/evidence

[[theory/models_computation/tao_power_rate/L15511_joint_excursions_after_sifting/_index|..]]

[[theory/models_computation/tao_power_rate/L15511_joint_excursions_after_sifting/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15511_joint_excursions_after_sifting/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15511_joint_excursions_after_sifting/evidence/main.py --quick
```
Both modes took less than a second in local tests.

At lengths one through twelve, or one through eight in quick
mode, enumerate every word with positive final height. Count
good cuts by index, including repetitions. Verify
$K(\theta-1)\ge\theta r-m$ and the exact second moment
identity (2) in the [[theory/models_computation/tao_power_rate/L15511_joint_excursions_after_sifting/_proof|proof]] by an
independent convolution of counts of nonnegative pieces.
On every nonnegative word compute the negative rational
fixed point and follow its branches through a whole lap.
Check each parity, the return to the initial site, and both
relative height inequalities of Section 3.

All comparisons use integers after clearing denominators and
exponentiating. The finite checks do not establish tightness,
identify a weak limit, or test the asymptotic transfer.
