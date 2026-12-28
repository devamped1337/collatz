---
name: theory/models_computation/tao_power_rate/L15859_tilted_records_and_logarithmic_stopping/evidence
desc: |
  Compare endpoint groups with the decomposition by
  first visit, reconstruct balanced prefixes in both
  directions, and test strict arrivals at slope 1/16.
tags: []
sources: []
created: 2026-12-27T02:24:20Z
updated: 2026-12-27T02:24:20Z
---

# theory/models_computation/tao_power_rate/L15859_tilted_records_and_logarithmic_stopping/evidence

[[theory/models_computation/tao_power_rate/L15859_tilted_records_and_logarithmic_stopping/_index|..]]

[[theory/models_computation/tao_power_rate/L15859_tilted_records_and_logarithmic_stopping/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15859_tilted_records_and_logarithmic_stopping/evidence/main.py
```
or add `--quick`. The program uses Python integers
and the shared evidence tools. Allow a few seconds.

For [[theory/models_computation/tao_power_rate/L15859_tilted_records_and_logarithmic_stopping/_index|L15859]]
take $5\le H\le65$ or $50$ in quick mode. Enumerate
all starts through each $X\in\mathcal X_H$ at count
$k_H$. Compare direct groups with first visits above
two and the cycle formula in
[[theory/models_computation/tao_power_rate/L15859_tilted_records_and_logarithmic_stopping/_proof|the proof, Section 4]]
at one and two. Include the case $\tau=H+1$. Also
compare counts of paths with all sites distinct
through $H$ with counts of first visits to the
endpoint. In the table each start at each duration
is counted once across the nested cutoffs.

For $z\in\{7,11,25,31,41,82\}$ and $20\le H\le35$ or
$23$ in quick mode, take the first date $h\le H$
when the excess reaches $2k_H-H>0$ before or at
the first visit to one, when such a date exists.
At $r=H-h$ compare the inverse tree at count $r/2$
with direct iteration through $2^r z/3^{r/2}$. Check
the final endpoint and count of every concatenation.
These small examples test the count identity without
requiring the rounded cutoff to lie in $\mathcal X_H$.

For $2\le H\le15$ or $10$ in quick mode, take odd
starts below $2^H$ prime to three with odd endpoint
and $2J_H\ge H$. At $s=1/16$ test that (4) implies
the inverse height inequalities. Take sixteenth powers
to compare exactly. The converse fails on the grid.

| Cases | Full | Quick |
| --- | ---: | ---: |
| Duration and cutoff pairs | 328 | 195 |
| Repeated endpoints one or two | 209 | 47 |
| First visits to one at $H+1$ on the selected row | 67 | 7 |
| Paths with distinct sites on the selected row | 847 | 29 |
| Prepended paths | 215 | 27 |
| Strict arrivals | 761 | 28 |
| Tilted records without strict arrival | 7 | 5 |

These tests do not verify imported estimates, the
asymptotic class rate, decay of the maxima, or any
assertion about infinite orbits.
