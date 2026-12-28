---
name: theory/models_computation/tao_power_rate/L15545_cancellation_in_averages_of_affine_sections/evidence
desc: |
  Compare the block variance and midpoint identities with exact
  fair counts. Keep the class and endpoint corrections at each
  finite date.
tags: []
sources: []
created: 2026-12-26T11:50:07Z
updated: 2026-12-26T11:50:07Z
---

# theory/models_computation/tao_power_rate/L15545_cancellation_in_averages_of_affine_sections/evidence

[[theory/models_computation/tao_power_rate/L15545_cancellation_in_averages_of_affine_sections/_index|..]]

[[theory/models_computation/tao_power_rate/L15545_cancellation_in_averages_of_affine_sections/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15545_cancellation_in_averages_of_affine_sections/evidence/main.py
```
or add `--quick`. Both runs take a few seconds or less.

The program uses exact integers and fractions. For $H=1,2,5$
and dates $n=0,\ldots,6$ it enumerates the $2^n$ fair inputs
and both lifts at date $n+1$. It checks Sections 2 and 3 of
the [[theory/models_computation/tao_power_rate/L15545_cancellation_in_averages_of_affine_sections/_proof|proof]] before taking any limit.
The quick run ends at $n=3$.

For each degree $j$ the check compares the longer block at
both parities with its two shorter lists, at every threshold
of the adjusted count. At positive orders it keeps the error
from using only class two modulo three and the correction for
the endpoints on odd inputs. It expands both squared norms
with those corrections and compares their mean to the expression
in (7) with the next order moved to the other side. The orders
are one through three, one through two in quick mode.

At order zero one computation uses pairwise absolute gaps,
the other the three class means and the means of the two
lists after the split. Both comparisons omit the common factor
$1/L$. No run checks a limiting estimate, the decay of a class
error, or the conclusions for integer marks.
