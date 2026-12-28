---
name: theory/models_computation/tao_power_rate/L15521_balanced_harmonic_sums_for_signed_offsets/evidence
desc: |
  Compare the expansion at each count and terminal site to
  direct rational sums. Check the reflected representatives
  of all balanced words at small even lengths.
tags: []
sources: []
created: 2026-12-26T11:32:34Z
updated: 2026-12-26T11:32:34Z
---

# theory/models_computation/tao_power_rate/L15521_balanced_harmonic_sums_for_signed_offsets/evidence

[[theory/models_computation/tao_power_rate/L15521_balanced_harmonic_sums_for_signed_offsets/_index|..]]

[[theory/models_computation/tao_power_rate/L15521_balanced_harmonic_sums_for_signed_offsets/evidence/main.py|main.py]]: ...

***

Run from the repository root with the repository environment.
~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15521_balanced_harmonic_sums_for_signed_offsets/evidence/main.py
~~~
Add `--quick` for the reduced range. Both runs take about a
second or less. They use exact integers and rational numbers.

For the [[theory/models_computation/tao_power_rate/L15521_balanced_harmonic_sums_for_signed_offsets/_index|identity (1)]]
the full run uses $q=1,5,7,25$, $0\le N\le7$, all counts
$0\le K\le N$, and $X=1/2,3/2,13,2^N$. This gives $576$
count rows. The quick run uses $q=1,7$ and $0\le N\le4$,
giving $120$ rows. One evaluation starts at each nonzero
signed integer in the interval. The other adds the harmonic
term and the predecessor corrections, indexed by the number
of odd choices before a correction. Both keep the exact
terminal site. Agreement therefore checks all terminal
tests on each table.

To bound the correction sum at cutoff $Y$ it suffices to
take $2|y|\le\lfloor2Y\rfloor+q$. The program keeps both
boundaries, $|2y-q|\le\lfloor2Y\rfloor$ in the odd term
and $2|y|\le\lfloor2Y\rfloor$ in the subtracted term.

For each even $2\le n\le14$ ($n\le8$ in quick mode) the
program also compares the words from $x$ at offset one
and $2^n-x$ at offset minus one whenever the first word
is balanced. It checks that these include all $\binom n{n/2}$
balanced words. The computations do not test the uniform
tail bounds, densities, or asymptotic formulas.
