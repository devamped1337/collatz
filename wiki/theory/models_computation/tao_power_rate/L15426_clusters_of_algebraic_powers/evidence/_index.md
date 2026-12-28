---
name: theory/models_computation/tao_power_rate/L15426_clusters_of_algebraic_powers/evidence
desc: |
  Check distances at the critical quadratic base and the lag
  cover and polynomial shift for three rational bases.
tags: []
sources: []
created: 2026-12-26T08:10:39Z
updated: 2026-12-26T08:20:03Z
---

# theory/models_computation/tao_power_rate/L15426_clusters_of_algebraic_powers/evidence

[[theory/models_computation/tao_power_rate/L15426_clusters_of_algebraic_powers/_index|..]]

[[theory/models_computation/tao_power_rate/L15426_clusters_of_algebraic_powers/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15426_clusters_of_algebraic_powers/evidence/main.py
```
or add `--quick`. Both runs use the standard library and the shared
checker and take a few seconds or less.

The [proof](../_proof.md) uses a finite implication from recurrence
failures to large distances. For $\beta=\sqrt2$ and $u=1$ the
program checks the nearest integers by integer square roots and
the threshold $1/3$ by squared comparisons. On 384 dates it finds
68 large distances and 101 recurrence failures. The quick run
uses 96 dates, with 17 and 20 respectively.

At bases $3/2,5/2,9/8$ use the same lengths. The full run takes
starts $a/17$ for $1\le a\le12$, the quick run through three.
Both add $-1/2$ and $q^{N/2}/(p+q)$, the latter giving alternating
errors for the first half of the dates. Exact rational arithmetic
checks the unshifted implication and the three differences after
subtracting $(i^2-7i+1)/41$.

For the lag take the first 128 terms of the positive series for
$H_*$ as a lower bound, subtract $1/100$ for the threshold and
choose a sufficient lag using that lower bound. This gives 16,
8 and 64 respectively. Remove intervals of widths 0, 3 and 11
greedily from left to right at the first uncovered bad date.
A longest legal prefix partition checks that at most $2b$ pieces
of period $2^b$ suffice per remaining component. Taking a longer
valid prefix can only shorten or discard later valid pieces.
The program checks the lag approximation error and that initial
dates, enlarged intervals and joins cover every lag recurrence
failure. Both modes passed 10 checks.

These finite examples do not test interpolation, the height estimates,
the growth rate or the Fourier bounds.
