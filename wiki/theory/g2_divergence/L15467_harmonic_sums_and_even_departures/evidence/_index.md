---
name: theory/g2_divergence/L15467_harmonic_sums_and_even_departures/evidence
desc: |
  Exact margins for the two local cover estimates, parity
  histograms, packing and the transfer to rounded defects.
tags: []
sources: []
created: 2026-12-26T08:29:50Z
updated: 2026-12-26T08:29:50Z
---

# theory/g2_divergence/L15467_harmonic_sums_and_even_departures/evidence

[[theory/g2_divergence/L15467_harmonic_sums_and_even_departures/_index|..]]

[[theory/g2_divergence/L15467_harmonic_sums_and_even_departures/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/g2_divergence/L15467_harmonic_sums_and_even_departures/evidence/main.py
```
or add `--quick`. Both runs take a few seconds or less.

The check encloses $\log_2 3$ and the logarithms in the
elementary coefficient using rational arithmetic. On
$1\le x\le2$ put $t=(x-1)/(x+1)$. The remainder after the
first twenty terms of $2\sum_{j\ge0}t^{2j+1}/(2j+1)$
is at most $2t^{41}/(41(1-t^2))$. The endpoint inequalities
give all the margins used to perturb the quadratic parameters
in the [cover proof](../covers.md).

For every $1\le n\le11$ and every $2^n\le x<2^{n+1}$,
check the prefix offset and endpoint estimates at $\rho=3/5$,
the shifted identity after $n$ steps and the rounded defect
cover. For $1\le d\le4$, compare a greedy cover with a
maximum packing by dynamic programming, and count the
histogram of even dates sampled every $d$ steps against
the exact binomial law. The quick run stops at $n=7$.

These tests do not prove either asymptotic estimate or
repeat the kernel certificate in L13719(a).
