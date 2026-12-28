---
name: theory/models_computation/tao_power_rate/L16149_blocks_of_contraction_times/evidence
desc: |
  Compare states from every birth with their lifts at
  the common observation date. Check the exact shifted
  dates and counts for a finite target.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16149_blocks_of_contraction_times/evidence

[[theory/models_computation/tao_power_rate/L16149_blocks_of_contraction_times/_index|..]]

[[theory/models_computation/tao_power_rate/L16149_blocks_of_contraction_times/evidence/main.py|main.py]]: ...

***

For [[theory/models_computation/tao_power_rate/L16149_blocks_of_contraction_times/_index|the block comparison]], run from the
repository root
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16149_blocks_of_contraction_times/evidence/main.py
```
or add `--quick`. Both modes use exact integers, the
shared evidence tools and no data files. Allow a few
seconds.

For $m=3,5,7$ take every low residue $R$ modulo
$P=2^{m+2}$ and put $V=2048P+R$. For each $0\le r\le m$
in (1) use $c_r=\lfloor r/\theta\rfloor$ computed by
integer powers, $i=0,1$ and $j=-1,0,1$. Observe at
$m+2$. Check that the adjusted count $a$ is unchanged
on substituting $R$ or $V+5P$ for $V$, and the site
changes by $-2048\cdot3^a$ or $5\cdot3^a$ respectively,
as in [[theory/models_computation/tao_power_rate/L16149_blocks_of_contraction_times/_proof|Section 1 of the proof]].

Take $F=\{1\}$. In this sample every birth and observed
site visits one within the finite search. Minimize
$2^t(T^t x)^{16}$ exactly through this first visit,
since no later date can improve it. Check that no
minimum was earlier than the observation and that the
minimum and hit triples computed from birth agree
exactly with the shifted triples from observation.

The three block lengths give 768, 4608 and 24576 births
and 502, 3354 and 19147 repetitions of observed pairs,
counting repeats within each residue. Quick mode uses
the first two lengths. The checks test neither the tail
bounds nor the limiting Brownian law.
