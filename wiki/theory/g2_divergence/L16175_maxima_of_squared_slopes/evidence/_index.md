---
name: theory/g2_divergence/L16175_maxima_of_squared_slopes/evidence
desc: |
  Compare exact squared-slope masses through depth 46, test
  the truncation at 85 and bound every rival to one through
  depth 123 by first-hit counts.
tags: []
sources: []
created: 2026-12-27T10:46:58Z
updated: 2026-12-27T10:55:41Z
---

# theory/g2_divergence/L16175_maxima_of_squared_slopes/evidence

[[theory/g2_divergence/L16175_maxima_of_squared_slopes/_index|..]]

[[theory/g2_divergence/L16175_maxima_of_squared_slopes/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L16175_maxima_of_squared_slopes/evidence/main.py
~~~

The full computation takes several minutes and uses a 512 MiB cache
on platforms with four-byte unsigned integers. Allow additional memory
for Python and the tables. The program uses integers and exact fractions,
the repository checker and the maps in `scripts/collatz_controls.py`.
With `--quick` allow a few seconds for the two smaller checks below.
Only the full computation certifies the comparison through depth 123.

**Direct sums.** For all odd starts through 8191 and depths one through
46, group by current endpoint $y$ and sum $9^m/(4^G y^2)$, where $G$
is elapsed shortcut time. The leader must be one through depth 13,
the iterate of 27 at depths 14 through 40, and one again through 46.
Its partial lead must exceed $1/16382$. Separately use the odd starts
through 32767 at depth 85 and check that 53 beats every other endpoint
in this truncated sum.

**Small census.** For odd starts below $2^{17}$, compare direct
iteration to one with the jump and cache method. Check the number of
distinct records, counts by first odd date, total mass at each first
date and the portion passing through 53, including starts at 53.

**Full census.** Take every odd start through $C=2^{28}-1$ in increasing
order. Stop at a smaller odd label and append its stored record, using
the zero record at one. Below $2^{16}$ use ordinary odd steps.
For larger labels the low 16 bits determine a jump of at most 15
shortcut steps before removing any remaining factors of two. The
jump stops before an odd departure with slope below one. This prevents
an unrecorded interior visit to one or 53. The stored record uses
16 bits for duration, 15 for first odd date and one for passage through
53. Exceeding the field limits stops the check.

Check the 134217728 starts, 6169 distinct records, maximum first date
359 and largest count 2363547 at one date. For each depth $41\le m\le123$
compare the partial mass at one with the largest bound over remaining
lags and the allowance for omitted starts. Separate the routes through
53 at lags two and three. Check the nine outward roundings and lags of
the [[theory/g2_divergence/L16175_maxima_of_squared_slopes/_proof|comparison table]]
and the minimum lead at depth 123. In trillionths, the omitted allowance
has ceiling 1432 and the smallest remaining lead has floor 145.
Every comparison precedes rounding.

The proof supplies the bounds for starts beyond the cutoff. At depth
85 the full comparison gives one, despite the truncated leader 53.
The computation gives no winner after 123 and does not require or
establish convergence of all positive starts.
