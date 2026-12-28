---
name: theory/models_computation/tao_power_rate/L16151_sizes_and_dates_of_classes/evidence
desc: |
  Enumerate complete small octaves, count strict arrivals
  within permanent classes and test the entropy bound and
  passage comparison using integers.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16151_sizes_and_dates_of_classes/evidence

[[theory/models_computation/tao_power_rate/L16151_sizes_and_dates_of_classes/_index|..]]

[[theory/models_computation/tao_power_rate/L16151_sizes_and_dates_of_classes/evidence/main.py|main.py]]: ...

***

For [[theory/models_computation/tao_power_rate/L16151_sizes_and_dates_of_classes/_index|the size and date estimates]] run from
the repository root
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16151_sizes_and_dates_of_classes/evidence/main.py
```
or add `--quick`. Both modes use exact integers, the
shared evidence tools and no data files. Allow a few
seconds.

Use $(b,L)=(5,3),(7,4),(9,5)$, omitting the last
in quick mode. Enumerate every anchor in the octave
and every start in its window. In this sample the
first contraction occurs by the first visit to one,
within 2048 steps. For each occupied contraction
date $t\le b$ and count $k$, compare the total over
all anchors and offsets to $2^{b+L-t}\binom tk$.
Check the entropy inequality preceding
[[theory/models_computation/tao_power_rate/L16151_sizes_and_dates_of_classes/_proof|(5) of the proof]] by
$$
          \binom tk k^k(t-k)^{t-k}\le t^t,
$$
taking $0^0=1$.

On the cycle of one the count increases by one per
two steps. Thus agreement of $2J_t-t$ at each path's
first hit of one is equivalent to permanent agreement,
since it fixes the phase at every later common date
as well as the count there. Minimize $2^t(T^t y)^{16}$
through that visit. Compare each common-date class size
to the total at its date. At every strict arrival at
an odd unit $v$ before contraction, check
$$
          2^t(3v-t)\le3^{k+1}y\le3v2^t
$$
from the witness argument. Check each repeated strict
arrival group at fixed $(t,v,k)$ is contained in a
single class. For $R=2^j$, $1\le j<b$, check the
first passage inequalities of Section 4 whenever
$\Lambda\le R$.

Counting within each window gives 18688 starts, 5669
classes and 11125 repeated groups, or 2304, 1040 and
880 in quick mode. These are checks of the finite
identities and inclusions. The octaves here are too
small to test the claimed asymptotic regime. No
transfer beyond the available fair bits is tested.
