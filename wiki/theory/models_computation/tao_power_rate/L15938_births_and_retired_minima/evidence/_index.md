---
name: theory/models_computation/tao_power_rate/L15938_births_and_retired_minima/evidence
desc: |
  Compare the matching with forward exits and cycles.
  Count specified valuations over full periods.
tags: []
sources: []
created: 2026-12-27T07:43:02Z
updated: 2026-12-27T07:43:02Z
---

# theory/models_computation/tao_power_rate/L15938_births_and_retired_minima/evidence

[[theory/models_computation/tao_power_rate/L15938_births_and_retired_minima/_index|..]]

[[theory/models_computation/tao_power_rate/L15938_births_and_retired_minima/evidence/main.py|main.py]]: ...

***

Run with Python and the shared tools from the repository
root. The full check takes a few seconds.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15938_births_and_retired_minima/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15938_births_and_retired_minima/evidence/main.py --quick
~~~

The integer comparisons follow the
[[theory/models_computation/tao_power_rate/L15938_births_and_retired_minima/_proof|proof]].
Insert units in order, finding lower neighbors by direct
application of $T$. Track component minima, compare the
residue tests and check the matching at each peak,
including (1) and (2). At every cut through 64 and every
power of two through the height limit, follow all starts
in the full integer graph. Group by exit or internal
cycle, restrict to units and compare with insertion.
Remove the path from each minimum and check that the
remaining births are permuted.

Count histories of $r$ half-peak outputs with valuations
in $\{2,3,4\}$ from $7\bmod36$ through one period
$9\cdot2^{2+5r}$. A step with valuation $k$ consumes
$k+1$ binary places in computing the half-height, so
two places remain even in the longest division.
Compare with the specified list frequencies in (d).
Separately take the smallest positive solution of the
two congruences for each length through 32 and compare
the forward iterates with the chain formula.

| Comparison | Quick | Full |
| --- | ---: | ---: |
| Height limit | 2,048 | 16,384 |
| Processed arrows | 228 | 1,821 |
| Appends | 20 | 161 |
| Outputs equal to half the peak | 18 | 151 |
| Length for frequency tests | 2 | 3 |
| Starting residues | 1,024 | 32,768 |
| Valuation lists | 9 | 27 |

The checks do not address persistence of a minimum at
all heights or limit frequencies on a single path.
