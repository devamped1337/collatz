---
name: theory/models_computation/tao_power_rate/L15546_gaussian_correlations_of_block_differences/evidence
desc: |
  Compare inner products from adjusted count thresholds and
  pair distances. Test binary lifts and visits to five away
  from the defect.
tags: []
sources: []
created: 2026-12-26T11:50:07Z
updated: 2026-12-26T11:50:07Z
---

# theory/models_computation/tao_power_rate/L15546_gaussian_correlations_of_block_differences/evidence

[[theory/models_computation/tao_power_rate/L15546_gaussian_correlations_of_block_differences/_index|..]]

[[theory/models_computation/tao_power_rate/L15546_gaussian_correlations_of_block_differences/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15546_gaussian_correlations_of_block_differences/evidence/main.py
```
or add `--quick`. Both runs take a few seconds or less.

The program uses exact integers and fractions. For dates zero
through six, lengths $H=1,2,5$, and degrees zero through four,
it forms each first difference on all fair inputs at all
adjusted count thresholds. It compares every pair of first
differences, including the diagonal, with polarization by the
finite mean gaps of the affine maps carrying one row to the
other. It also compares each sum over consecutive degrees with
the distance formula for the two block means. The common
factor $1/L$ is omitted. Quick mode stops at date and degree
three.

For each depth $h=1,\ldots,8$ the second check takes every
residue $0\le r<2^h$ and $6\le x\le21$. It compares the site
and count from $2^h x+r$ with the affine lift in Section 4 of
the [[theory/models_computation/tao_power_rate/L15546_gaussian_correlations_of_block_differences/_proof|proof]], checks the intercept
range, and compares the visits to five from the two sites.
These starts stay above the defect during the prefix. The
separate pair $5,8$ checks a change at the defect. The program
fails if it cannot decide a sampled visit within its step
bound. Quick mode stops at depth five.

Neither run tests convergence of a kernel, a lower limit on a
miss, or any other asymptotic.
