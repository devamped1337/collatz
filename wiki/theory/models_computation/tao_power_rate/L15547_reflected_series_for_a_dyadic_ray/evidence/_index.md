---
name: theory/models_computation/tao_power_rate/L15547_reflected_series_for_a_dyadic_ray/evidence
desc: |
  Compare complete reflected rows with padded inverse lists
  and check the two-branch recursion by exact geometric sums.
tags: []
sources: []
created: 2026-12-26T11:36:13Z
updated: 2026-12-26T11:46:42Z
---

# theory/models_computation/tao_power_rate/L15547_reflected_series_for_a_dyadic_ray/evidence

[[theory/models_computation/tao_power_rate/L15547_reflected_series_for_a_dyadic_ray/_index|..]]

[[theory/models_computation/tao_power_rate/L15547_reflected_series_for_a_dyadic_ray/evidence/main.py|main.py]]: ...

***

Run from the repository root with

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15547_reflected_series_for_a_dyadic_ray/evidence/main.py
~~~

or add `--quick`. Both modes take about a second or less.

For $C=3,5,7,9,21$ the full check takes all $0\le n,t\le16$.
It enumerates the admitted inverse lists at $C(3/2)^n-1$
of length $n$ and duration $n+t$. Independently it runs $U$
from odd starts below $2^{16}$ and counts even and odd
departures through first arrival at one. The cutoff follows
from (7) of the [[theory/models_computation/tao_power_rate/L15547_reflected_series_for_a_dyadic_ray/_proof|proof]].
A current magnitude times two to the number of even departures
so far cannot decrease. Once it exceeds $2^{16}$ there is no
arrival in range. The comparison checks every endpoint with
multiplicity in (3). The row sizes in order are
$$
 1,0,1,0,1,1,2,2,5,7,10,14,22,36,54,70,105 .
$$

A second check computes $R_m$ at every residue modulo $3^m$
for $1\le m\le5$. The period $2\cdot3^{m-1}$ of the powers
of two modulo $3^m$ preserves admission and the child modulo
$3^{m-1}$. Summing the remaining geometric factor exactly
checks (6) and the mean one of each row. The arithmetic uses
integers and rational numbers.

The quick check replaces $16$ by $10$ and $5$ by $3$ in the
two cutoffs, keeping all five choices of $C$. Neither mode
checks the pointwise limit, the row exponent, or convergence
of the height series.
