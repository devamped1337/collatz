---
name: theory/models_computation/tao_power_rate/L16150_marks_of_growing_windows/evidence
desc: |
  Test first contractions and the inclusion in several
  translated blocks. Count the actual classes, pairs and
  records in small complete windows.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16150_marks_of_growing_windows/evidence

[[theory/models_computation/tao_power_rate/L16150_marks_of_growing_windows/_index|..]]

[[theory/models_computation/tao_power_rate/L16150_marks_of_growing_windows/evidence/main.py|main.py]]: ...

***

For [[theory/models_computation/tao_power_rate/L16150_marks_of_growing_windows/_index|the counts and marks]], run from
the repository root
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16150_marks_of_growing_windows/evidence/main.py
```
or add `--quick`. Use exact integer arithmetic,
the shared evidence tools and no data files. Allow a
few seconds.

Take $L=4,6,9$ and $x=2^{L+11}+u$ with $u=0,31,173$.
Quick mode omits $L=9$. Take $F=\{1\}$. Every start and
comparison site in these tests hits one within 2048
steps. For each member of each window compute the first
contraction by integer powers. Compare its count and
site with [[theory/models_computation/tao_power_rate/L16150_marks_of_growing_windows/_proof|Sections 1 and 2 of the proof]],
including the floor change from each of the five most
recent possible block origins at or above $L$.

At a first visit to one with date $t$ and count $j$,
the key $2j-t$ determines the permanent class. Indeed
two keys agree exactly when both paths have the same
phase in the cycle of one and the same count at a later
common date, since each two steps on the cycle contribute
one odd departure. Compare the set of keys from original
starts to that obtained from contractions with their
date and count shifts.

Minimize $2^t(T^t y)^{16}$ through the first visit to one,
which suffices since every later date costs more. Count
earlier minima than the contraction and compare the full
shifted records in every remaining case. Here $W=\Lambda$
since $1\in D$. Totalling within-window counts gives
89 classes, 89 pairs and 89 records in full mode, 45 of
each in quick mode. There are no earlier minima in these
samples. The checks do not certify any limiting frequency
or the Brownian averaging argument.
