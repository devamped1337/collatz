---
name: theory/models_computation/tao_power_rate/L15459_fractional_bits_and_counted_agreement/evidence
desc: |
  Compare direct counts with the signed rational grid and the
  independent suffix. Check odd return inversion, the ternary
  period, and the fair excess by exact integer arithmetic.
tags: []
sources: []
created: 2026-12-26T08:42:41Z
updated: 2026-12-26T08:42:41Z
---

# theory/models_computation/tao_power_rate/L15459_fractional_bits_and_counted_agreement/evidence

[[theory/models_computation/tao_power_rate/L15459_fractional_bits_and_counted_agreement/_index|..]]

[[theory/models_computation/tao_power_rate/L15459_fractional_bits_and_counted_agreement/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15459_fractional_bits_and_counted_agreement/evidence/main.py
```
or add `--quick`. Both runs take a few seconds or less in the
repository environment. They use integers throughout.

The full run uses $1\le k\le5$ and the quick run $1\le k\le3$.
For each $0\le s\le2k$ enumerate all $3^k2^s$ choices of the
integer residue and the fractional part. Compare the prefix
with iteration on a signed numerator over $3^k$. Check the
change in the site and count on adding one period to the input.
For each signed point the middle site must range over all
residues modulo $2^s$. Compare the entire count histogram with
the binomial convolution, the mean with the unweighted formula,
and the absolute deviation with the sum of the lower cumulative
differences. At $s=2k$ check the full fair law. Count the excess
above $k$ in $2k-s$ fair tosses both directly and by conditioning
on the date of success number $k$.

For the return test put $q=3^k$, $l=\max(1,\lfloor k/2\rfloor)$.
Starting with every odd numerator in $(-q,2q)$, read the date
and site of return $l$ by individual shortcut steps through
date $2k+2$. Independently enumerate odd final numerators and
invert each list of $l$ positive gaps through this cutoff.
The absolute final numerator is at most $3q/2^l$. Each return
divides by at least two and first adds $q/3^i$ at return $i$,
so the bound follows from
$2+\sum_{i\ge1}2^{i-1}/3^i=3$. Compare all triples of initial
numerator, date, and final numerator. Include the path from
$-1/3$ that stops giving odd dates.

These tests cover finite steps of the
[[theory/models_computation/tao_power_rate/L15459_fractional_bits_and_counted_agreement/_proof|argument for the precision threshold]].
They do not test a limit, permanent disagreement, or the
existence of an integer missing one.
