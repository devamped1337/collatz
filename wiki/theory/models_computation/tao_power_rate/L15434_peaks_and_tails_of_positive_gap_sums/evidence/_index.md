---
name: theory/models_computation/tao_power_rate/L15434_peaks_and_tails_of_positive_gap_sums/evidence
desc: |
  Compare the first two positive lifts with their forward paths,
  the loss on each endpoint with its departure expansion, and the
  two branch recursion with finite ternary tables.
tags: []
sources: []
created: 2026-12-26T08:29:50Z
updated: 2026-12-26T08:29:50Z
---

# theory/models_computation/tao_power_rate/L15434_peaks_and_tails_of_positive_gap_sums/evidence

[[theory/models_computation/tao_power_rate/L15434_peaks_and_tails_of_positive_gap_sums/_index|..]]

[[theory/models_computation/tao_power_rate/L15434_peaks_and_tails_of_positive_gap_sums/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15434_peaks_and_tails_of_positive_gap_sums/evidence/main.py
```
or add `--quick`. Both runs took under two seconds. All
calculations use integers or exact fractions.

## Positive inverses and loss

At $n=1,2,3,4$ use all $\binom{8n}n$ tuples of cumulative
gap totals through $8n$. This gives $8,120,2024,35960$ words.
The quick run stops at $n=3$. For each word invert the gap
steps at $r$ and $r+2\cdot3^n$, including $r=1$. Check
positivity, the forward orbit with the gaps in reverse
order, the affine formula, the product $q_n$, and the rational
charge in [[theory/models_computation/tao_power_rate/L15434_peaks_and_tails_of_positive_gap_sums/_proof|equations (1) and (2)]].

For the loss expansion in (4), restrict both sides to the
same odd sources through $255$ and depths one through $16$,
or through $63$ and depth $8$ in the quick run. Accumulate
$(1-q_n)/x$ at each endpoint. Separately group the mass
$3^j 2^{-H_j(x)}/(u(3u+1))$ at $u=S^jx$, using the actual
duration up to $u$. Follow these groups for each positive
remaining depth and compare the two tables, including the
endpoint one before its deletion.

## Finite ternary tables

Through bit length $t=7$, or $5$ in the quick run, use every
residue modulo $3^t$ and every word. Give every legal word
weight $B_w$ with terminal density one and real offset $Y_w$.
Compare the two direct sums of weights and weighted offsets
with the branch formulas for mass and first moment from the
preceding length. These are the finite expansions in the
[[theory/models_computation/tao_power_rate/L15434_peaks_and_tails_of_positive_gap_sums/haar_tail|Haar calculation]] with terminal
mass one and terminal moment zero. The two tables have
means $1$ and $t/4$. Clearing $2^t$ and $4^t$ respectively
retains the shift on the odd branch.

These tests do not estimate any asymptotic errors or test
for a missed orbit.
