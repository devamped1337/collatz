---
name: theory/models_computation/tao_power_rate/L15452_local_mass_of_first_visit_marks/evidence
desc: |
  Check both orders of the minimum and the first visit.
  Translate both coordinates of the output at the octave seam.
tags: []
sources: []
created: 2026-12-26T08:28:47Z
updated: 2026-12-26T08:28:47Z
---

# theory/models_computation/tao_power_rate/L15452_local_mass_of_first_visit_marks/evidence

[[theory/models_computation/tao_power_rate/L15452_local_mass_of_first_visit_marks/_index|..]]

[[theory/models_computation/tao_power_rate/L15452_local_mass_of_first_visit_marks/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15452_local_mass_of_first_visit_marks/evidence/main.py
```
or add `--quick`. Both modes take a few seconds or less.
The checks use exact integers and fractions with the standard
library and the repository's `tools` package.

The targets are $1,2,3,5,7,16,41$. For every positive start
through $4096$ the full run checks the first minimum on the
stopped suffix and the product law for the two orders of
the dates. It compares $2^t(T^tx)^{16}$ up to the first
repetition, since a repeated site has strictly larger cost.
All paths in the sample repeat inside the 1024-step budget.
There are $9155$ visits before the minimum, $4096$ at it, and
one after it. Quick mode uses starts through $256$ and finds
$565,256,1$ respectively.

For the [[theory/models_computation/tao_power_rate/L15452_local_mass_of_first_visit_marks/cover|cover calculation]] use exact
$2^s=j/8$ for $8\le j\le15$, perturbations $-1,0,1$, and shifts
$-5,-1,1,4$ of $q$. Compare the starting integer, both output
coordinates, and the continuous mark computed two ways. At
height $10$ and $|q|\le9$ there are $1462$ hits and $1730$
omissions. Quick mode at height $7$ and $|q|\le3$ gives
$538$ and $638$. These finite identities do not check the
limiting length or mass distributions.
