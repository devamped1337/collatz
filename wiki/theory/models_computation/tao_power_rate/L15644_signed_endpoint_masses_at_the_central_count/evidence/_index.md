---
name: theory/models_computation/tao_power_rate/L15644_signed_endpoint_masses_at_the_central_count/evidence
desc: |
  Compare exact signed rows with a binomial difference,
  including hits introduced by doubling at time zero.
tags: []
sources: []
created: 2026-12-26T23:06:17Z
updated: 2026-12-26T23:06:17Z
---

# theory/models_computation/tao_power_rate/L15644_signed_endpoint_masses_at_the_central_count/evidence

[[theory/models_computation/tao_power_rate/L15644_signed_endpoint_masses_at_the_central_count/_index|..]]

[[theory/models_computation/tao_power_rate/L15644_signed_endpoint_masses_at_the_central_count/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15644_signed_endpoint_masses_at_the_central_count/evidence/main.py
```
or add `--quick`. Both modes use exact Python integer
and rational arithmetic with the shared evidence tools.
Allow a few seconds per run.

For [[theory/models_computation/tao_power_rate/L15644_signed_endpoint_masses_at_the_central_count/_index|L15644]] check the difference of binomial masses
in [[theory/models_computation/tao_power_rate/L15644_signed_endpoint_masses_at_the_central_count/_proof|the proof, (5)]] at every count $0\le j\le n$
through $1\le n\le64$, or through $16$ in quick mode.

Use the sets $\{1\},\{7\}$, $\{1,2\},\{3,5,7\},\{4,8,9,11\}$, and
$\{7,13,20,26\}$. Enumerate all positive starts through
$2^d\max A$ to depth $d=10$ or $6$ in quick mode.
This bound covers every visit by $T(x)\ge x/2$.
Compare signed all-visit sums with unsigned differences,
and signed first-visit sums with the source convolved
against the difference kernel at every positive duration
and every count. For the latter subtract $1/x$ for each
first visitor $x$ on the preceding row whose double
belongs to $A$. Such a double hits at time zero. This
correction is needed on the finite grid. The proof
excludes it in its limiting range.

| Cases | Full | Quick |
| --- | ---: | ---: |
| Binomial differences | 2144 | 152 |
| Endpoint cells | 975 | 405 |
| Cells with a correction | 3 | 3 |
| Positive central all-visit cells | 29 | 17 |
| Negative central all-visit cells | 22 | 14 |

Both signs occur on the central count. The computation
does not test limiting constants, escaping orbits, or
hypothetical extra cycles.
