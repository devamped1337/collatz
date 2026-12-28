---
name: theory/models_computation/tao_power_rate/L15665_even_starts_in_exceptional_inverse_rows/evidence
desc: |
  Compare single-step inversion at every target lift with
  reflected first visits and prefix tables. Also compare
  both totals with the corresponding binomial sums.
tags: []
sources: []
created: 2026-12-26T23:04:20Z
updated: 2026-12-26T23:12:45Z
---

# theory/models_computation/tao_power_rate/L15665_even_starts_in_exceptional_inverse_rows/evidence

[[theory/models_computation/tao_power_rate/L15665_even_starts_in_exceptional_inverse_rows/_index|..]]

[[theory/models_computation/tao_power_rate/L15665_even_starts_in_exceptional_inverse_rows/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15665_even_starts_in_exceptional_inverse_rows/evidence/main.py
```
or add `--quick`. Both modes take a few seconds or less.
The program uses integers and the repository evidence harness.

For each $(r,\ell)$ listed below take $B=2r$, $N=B-\ell$
and $q=r-\ell$. For each $v\bmod3^q$, invert the shortcut
one step at a time from the least positive representative
of the target class. Count all starts and all even starts
in the row.

Separately simulate the reflected map from odd starts
through $2^r$, stopping at the first visit to one or upon
exceeding either budget. Only $h\le N-q=r$ is needed, so
the bound $a(4/3)^{d(a)}\le2^h$ in the
[[theory/models_computation/tao_power_rate/L15665_even_starts_in_exceptional_inverse_rows/_proof|proof]] makes this search exhaustive.
Use the correction in (4) for prefix counts and assemble
the two sums in (6). They must agree with direct inversion
at every lift. Their totals must also agree with the
binomial sums, using $\binom{N-h-i}q$ for each retained
reflected start for $i=0,1$.

| $r$ | $\ell$ | Lifts | All starts | Even starts |
|---:|---:|---:|---:|---:|
| 4 | 1 | 27 | 46 | 24 |
| 6 | 2 | 81 | 302 | 167 |
| 7 | 3 | 81 | 518 | 302 |
| 9 | 4 | 243 | 3361 | 1990 |

Quick mode uses the first two rows. The checks concern the
finite identities, which are valid for these choices of
$\ell$. They do not test the limiting law or the estimates
borrowed from other claims.
