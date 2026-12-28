---
name: theory/g2_divergence/L16189_sum_over_initial_rays/evidence
desc: |
  Check descent, period floors and the first power budget.
tags: []
sources: []
created: 2026-12-27T11:49:02Z
updated: 2026-12-27T11:55:10Z
---

# theory/g2_divergence/L16189_sum_over_initial_rays/evidence

[[theory/g2_divergence/L16189_sum_over_initial_rays/_index|..]]

[[theory/g2_divergence/L16189_sum_over_initial_rays/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L16189_sum_over_initial_rays/evidence/main.py
~~~

Allow several minutes in full mode. The repository checker uses
integer arithmetic, exact fractions, ceiling square roots and the
shortcut and logarithm routines in L16188.

Below 65536 check odd starts by direct descent. Up to the exclusive
bound 25769803776 combine 22 prefix bits with 15 continuation bits,
retaining five possible classes modulo nine. Check the first drop
criterion and finish the surviving cases by 14-step jumps. Compare
the three census counts and verify the determinant and logarithmic
bounds for the two period floors.

For the open and cyclic charges enumerate all odd 20-bit inputs,
form 1460 pairs of window envelopes, and count the middle words
and nine-bit continuations. The program checks the four clocks,
the initial credit inequality and the five upward rounded charges
for octaves 33 to 52, 53 to 145, 146 to 154, 155 to 500 and the
remaining tail. Their sum in trillionths is 275038819861.
Strictness uses the analytic tail estimate. This computation gives
no numerical bound for raw component sums or fractional powers.

With `--quick` use 14 and 11 bits for descent below 1048576,
retain the period arithmetic conditional on the full cutoff, and
use only octave 50 in the envelope stage. Keep all later octaves
from 146 and the geometric tail. Allow a few seconds. Only full
mode checks the claimed census and total.
