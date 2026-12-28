---
name: theory/models_computation/tao_power_rate/L15878_fixed_ballot_heights_at_the_critical_size/evidence
desc: |
  Compare forward and reversed counts through first
  crossing. Rebuild the ballot counts from the signed
  errors and the stopped rows with exact rational cutoffs.
tags: []
sources: []
created: 2026-12-27T02:26:09Z
updated: 2026-12-27T02:26:09Z
---

# theory/models_computation/tao_power_rate/L15878_fixed_ballot_heights_at_the_critical_size/evidence

[[theory/models_computation/tao_power_rate/L15878_fixed_ballot_heights_at_the_critical_size/_index|..]]

[[theory/models_computation/tao_power_rate/L15878_fixed_ballot_heights_at_the_critical_size/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15878_fixed_ballot_heights_at_the_critical_size/evidence/main.py
```
or add `--quick`. Both modes use exact integers and
fractions and take a few seconds or less.

For $a=61,62$ choose $L=11$ and
$\rho=12-\gamma a+\theta/2$ so the cell $(a,1)$ has
$V=0$. Use dates $p=a+1,a+5,a+9$, omitting the last
in quick mode. On this parity the cutoff at $(s,H)$
is $2^{12+s-a}3^{(a+1-s-H)/2}$. Compare the number
of surviving forward paths at each reached cell to a
backward recursion with the transformed probabilities
in [[theory/models_computation/tao_power_rate/L15878_fixed_ballot_heights_at_the_critical_size/_proof|L15878 §2]].
Check the stopping strip including $V=-2$. There are
33 cells and 12 stops per parity counting multiplicity
in full mode, 16 and 6 in quick mode.

For every cell, enumerate the positive inputs through
its cutoff and keep all heights allowed by the barrier.
Use both the full endpoint set and $\{1,4,5,7\}$.
Compare (4), including the signed errors, with the direct
count at the root for every height. This tests finite
identities only. It gives no discrepancy estimate,
limit, or decision on convergence of the series.
