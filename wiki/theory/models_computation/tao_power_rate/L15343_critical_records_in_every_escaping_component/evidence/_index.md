---
name: theory/models_computation/tao_power_rate/L15343_critical_records_in_every_escaping_component/evidence
desc: |
  Check both finite tests, the separating pair at 101 and the
  integer bounds in the elementary occupation estimate.
tags: []
sources: []
created: 2026-12-26T02:28:05Z
updated: 2026-12-26T05:02:01Z
---

# theory/models_computation/tao_power_rate/L15343_critical_records_in_every_escaping_component/evidence

[[theory/models_computation/tao_power_rate/L15343_critical_records_in_every_escaping_component/_index|..]]

[[theory/models_computation/tao_power_rate/L15343_critical_records_in_every_escaping_component/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15343_critical_records_in_every_escaping_component/evidence/main.py
```
or add `--quick`. Both runs take a few seconds or less.

At each depth one multiplier calculation uses shortest
durations from residues modulo powers of three. The other runs all
sources up to an explicit ceiling and compares multipliers directly,
including the empty path. A positive-length challenger beating one
starts below the target, since the affine offset is positive. The
ceiling follows by iterating $Su+1\le3(u+1)/2$.

The full run checks the $1024$ units up to $3072$ at depths one
through eight. The passing counts are $512,384,256,192,136,104,87,72$.
The quick run uses $128$ units up to $384$ through depth six and
gets $64,48,32,24,18,14$. Both check the two paths into $101$ and
the integer inequalities in the [[theory/models_computation/tao_power_rate/L15343_critical_records_in_every_escaping_component/_proof|proof]]. The value test
is checked by minimizing the pair (start, date) at each target and
separately scanning earlier arrivals in order of start. On these
samples its decisions agree with the multiplier test.

A separate 22-return tie distinguishes the tests. Enumerate from
the target back to depth 22, keeping cumulative duration minus
depth at most 12. This excess never decreases along an inverse
path. At any of the possible depths $k\le22$, a multiplier at
least $3^{22}/2^{34}$ requires excess at most
$12-(22-k)(\log_2 3-1)$. The enumeration recovers both tied
units and no other competitor at that multiplier or above.

These computations
do not test escape or convergence of the band count.
