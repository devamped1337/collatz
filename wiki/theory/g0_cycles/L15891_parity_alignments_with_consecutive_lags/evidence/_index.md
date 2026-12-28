---
name: theory/g0_cycles/L15891_parity_alignments_with_consecutive_lags/evidence
desc: |
  Rational covers for the two lag counts, three sphere
  comparisons, and direct tests of the shifted marks.
tags: []
sources: []
created: 2026-12-27T02:33:04Z
updated: 2026-12-27T02:33:04Z
---

# theory/g0_cycles/L15891_parity_alignments_with_consecutive_lags/evidence

[[theory/g0_cycles/L15891_parity_alignments_with_consecutive_lags/_index|..]]

[[theory/g0_cycles/L15891_parity_alignments_with_consecutive_lags/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/g0_cycles/L15891_parity_alignments_with_consecutive_lags/evidence/main.py
```
or add `--quick`. Both modes use exact integer and rational
arithmetic and take a few seconds or less. The full run
passes 44 checks and the quick run passes 40.

Both modes check the complete covers in Section 2 of the
[proof](../_proof.md). On each interval evaluate the
upper bound on (3) over all types. Bisect at the midpoint
if it exceeds one, failing on an unresolved interval at
depth 12. Check adjacency, endpoints, and the 6 and 41
leaf counts. For each possible zero displacement test
both competing cost bounds using $-4\le l-l_*\le4$.

Both modes also test all three sphere comparisons for
$q=2,3,8$ and the smaller-gap inequalities in Sections
3 and 4. For logarithms reduce by powers of two to
$1\le y\le2$. At $z=(y-1)/(y+1)$ sum $z^i/i$ for odd
$i$ through 47 and add at most $z^{49}/(49(1-z^2))$
to enclose $\frac12\ln y$. The upper exponents in the
last column of the table are inputs from
[[theory/g0_cycles/L15649_repeated_differences_above_cubic_height/_index|L15649]].

For (1) take synthetic clocks $(K,A)=(12,19),(41,65),(53,84)$.
Use exponents $d_i$ of $B_i/2$, with $d_0=2$ and
$d_i=\max((i+1)^2\bmod3,d_{i-1}+1-f_{i-1})$ through
$i=K-1$, with $f_i=\lfloor(i+1)A/K\rfloor-\lfloor iA/K\rfloor$.
Take $E_i=\lfloor iA/K\rfloor+d_{i\bmod K}-2$ and check
positive gaps. At source date $j$ take $b=\lfloor j/4\rfloor\bmod3$.
For each $1\le c\le A-3$ and recording index
$r_*=\lceil cK/A\rceil$, test every match from $j$ to
$j+r_*+z$ with $|z|\le2$. At $i=j+z$ compare the exponent
in (1) to direct unwrapping for each $b_*=0,1,2$. The
full run checks 360, 4806, and 8121 identities for the
three clocks. The quick run uses just the first clock.

The synthetic lists test a conversion of marks. They give
no long cycles. The finite checks do not establish the
asymptotic entropy bounds or the drift on growing runs.
