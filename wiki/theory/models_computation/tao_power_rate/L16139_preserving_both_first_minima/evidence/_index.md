---
name: theory/models_computation/tao_power_rate/L16139_preserving_both_first_minima/evidence
desc: |
  Enumerate both minimum records, check stopped classes
  against direct searches, and test the pairs at date 5b.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16139_preserving_both_first_minima/evidence

[[theory/models_computation/tao_power_rate/L16139_preserving_both_first_minima/_index|..]]

[[theory/models_computation/tao_power_rate/L16139_preserving_both_first_minima/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16139_preserving_both_first_minima/evidence/main.py
```
or add `--quick`. Both modes use integer arithmetic and
the shared checking tools. Allow a few seconds.

For [[theory/models_computation/tao_power_rate/L16139_preserving_both_first_minima/_index|L16139]]
enumerate eligible starts at $b=8,10,12$ (quick 8,10).
Use $r=\lfloor b/8\rfloor$ and an extra cut $r=b/2$
so some starts are excluded even in these small octaves.
Each sampled path reaches one by direct iteration, which
certifies the first global minimum and its date and count.

Let $E$ be the eligible starts and $L$ the number of distinct
ordered records $H$ on $E$. Check that at most $|E|/2$
starts have their total class size below $N_t/(2L)$ at
**any** length $t$. For the stopping rule, read past the
first $r$ bits to the first bit agreeing with the parity
of the sum of the two recorded odd counts, stopping by
$b$. At the resulting length $t$, compare the sorted
class with a direct scan of its residue. Check for each
$H$ that at most $|E|/(2b)$ of its starts have a rank
from either end below $N_t/(4b)$.

The table gives the counts failing the size threshold,
the largest count failing the rank threshold for a single
record, and the points covered by consecutive disjoint
pairing when both dates are at most $5b$. Check both
site-count pairs by direct iteration to $5b$.

| $b$ | $r$ | Eligible | $L$ | Size | Max rank failures | Covered |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 8 | 1 | 256 | 172 | 0 | 4 | 28 |
| 8 | 4 | 208 | 162 | 0 | 0 | 0 |
| 10 | 1 | 1024 | 467 | 272 | 20 | 202 |
| 10 | 5 | 768 | 452 | 0 | 0 | 4 |
| 12 | 1 | 4096 | 1138 | 490 | 66 | 1082 |
| 12 | 6 | 2944 | 1128 | 493 | 0 | 68 |

These counts test the finite partition argument. They
do not bound the number of likely records at large $b$
or validate the conditional first-minimum law.
