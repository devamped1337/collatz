---
name: theory/models_computation/tao_power_rate/L16200_logarithmic_growth_of_crossings/evidence
desc: |
  Check the control cycles and edited rows, reciprocal crossing masses,
  parity masks, signed group sums and the rotation polynomial.
tags: []
sources: []
created: 2026-12-27T11:48:26Z
updated: 2026-12-27T11:55:10Z
---

# theory/models_computation/tao_power_rate/L16200_logarithmic_growth_of_crossings/evidence

[[theory/models_computation/tao_power_rate/L16200_logarithmic_growth_of_crossings/_index|..]]

[[theory/models_computation/tao_power_rate/L16200_logarithmic_growth_of_crossings/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16200_logarithmic_growth_of_crossings/evidence/main.py
~~~

Allow a few minutes for a full run. The largest byte array occupies
about 48 MiB. The program uses Python integers and fractions, the
repository checker, `scripts/collatz_controls.py` and the local
`util/crossing_paths.py`. The option `--quick` reduces the crossing
cutoff and the range of integral powers below.

**Controls.** Check all seven control families. Reconstruct the
primitive odd gaps for $3x-1$, $3x+5$, $3x+7$, the numerator
lattices of denominators 5 and 17, and $5x+1$. Multiply the odd
return equations to test the signed lap obstruction. At denominator
17 compare the two disjoint shortcut laps of lengths 7 and 31.
For slope five also trace 200 odd steps from 7. At 445 test the
native return and the two replacements separately. Check the trap
at $10^{12}+3$ and the first native visit to 1. For each of these
two anchors $z$, follow $(z-1)/3$ and $6z+1$ to 1 without touching
$z$, to test the two opposite bridge directions.

**Masses.** Use the complement of the hitting set of 1 for $3x-1$,
$3x+5$ and the signed odd chain from 11. On that chain take the
odd output among $(3x\pm1)/2$ and use the ordinary map off it.
Seed the known laps, then certify each odd start by reaching a
smaller integer, a classified state or a covered chain entry.
The search fails if no certificate is found within the step budget
or a path can reach an unexamined part of the chain.
Check all even departures below $2^k$ for $k=6,12,18,22,24$
(only 6 and 12 with `--quick`), retaining the actual bridge
endpoints outside the departure cutoff.

For every crossing at $x$, add $\lfloor2^{64}/x\rfloor$ to a
lower numerator. Adding the number of crossings gives an upper
numerator. Both endpoints after scaling by $10^6/2^{64}$ must
give the same floor. Check the last octave count, its mass floor
and the cumulative mass floor against the table. Only the full
run compares the ratios at 24 and 12. Separately check both
directional masses through 256 and the unit flow obtained by
wiring each side of that cut.

**Directional counts.** For even departures through 256,
independently follow the two endpoints until 1, a repeated state
or a certified chain entry. Check the two counts and compute
both masses for the ordinary map, the offsets $-1,5,7$ with 1
fixed for offset 7, both numerator lattices, both edits at 445,
the large trap and four increasing chains. The chains use the
signed rule or an addition of 3 or 6 from 11, or an addition of
12 from 23. Check 100 steps on the scaled signed chain as well.
For $5x+1$ stop at height $2^{128}$ and leave unresolved starts
unclassified. The direct masses between the cycle of 1 and
those of 13 and 17 from certified paths are $1/10$ and zero.

**Finite estimates.** On all binary residues at depths 6, 9 and
12, test the equal-count merger mask and lifts at each of
$c=-1,1,5,7,17$. For the same offsets and depths 4, 7 and 9,
use one block of $2^t$ points at spacing $|c|$. Group by count
and endpoint. Compare sums of squares with their signed pair
expansion on three displacements per cell. Use $1000h\le501t$
for odd count $h$ and also $5h\le3t$ as a comparison, with
8616 ordered pairs at the latter cutoff. Regroup the centered
weights over three lifts at depths 2 through 8, giving 210
comparisons on 15240 entries.

Check the scale inequalities and the factorial majorant over
its period of 1260. Bound the rotation polynomial ratio on
2000 intervals. Expand the first four powers with the linear
factor (only the first with `--quick`) to test endpoint
divisibility and the cleared rational parts of the integrals.

These finite calculations give no native component separation,
escape at slope five, asymptotic crossing exponent or effective
onset for the bounds.
