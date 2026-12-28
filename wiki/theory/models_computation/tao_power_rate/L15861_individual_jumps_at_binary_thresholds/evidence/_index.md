---
name: theory/models_computation/tao_power_rate/L15861_individual_jumps_at_binary_thresholds/evidence
desc: |
  Count exact jumps from both inverse branches, then
  compare individual cell differences with the endpoint
  weights of the finite forward sum on two grids.
tags: []
sources: []
created: 2026-12-27T02:29:53Z
updated: 2026-12-27T02:29:53Z
---

# theory/models_computation/tao_power_rate/L15861_individual_jumps_at_binary_thresholds/evidence

[[theory/models_computation/tao_power_rate/L15861_individual_jumps_at_binary_thresholds/_index|..]]

[[theory/models_computation/tao_power_rate/L15861_individual_jumps_at_binary_thresholds/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15861_individual_jumps_at_binary_thresholds/evidence/main.py
```
or add `--quick`. Both modes take about a second or less
and use the repository harness and exact rational arithmetic.

For [[theory/models_computation/tao_power_rate/L15861_individual_jumps_at_binary_thresholds/_index|L15861 (1)]]
let $N_{n,j}(v)$ count inverse paths of length $n$ and odd
count $j$ from endpoint $v$. Take both predecessor branches,
allowing the odd one exactly at $v\equiv2\bmod3$. Compute
the difference of the two $B$ arrays by summing over
$2^dy$, $d\ge0$. Compare it with the signed sum at odd
departures directly,
$$
 \frac{3^j}{2^ny}
 \left(N_{n,j}(y)-
   \sum_{\substack{i\ge1\\2^iy\equiv1\bmod3}}
              2^{-i}N_{n,j-1}((2^iy-1)/3)\right).
$$
The second term counts closing endpoints and is zero for
$j=0$. By induction in the inverse recurrence, $N_{n,j}$
only uses its argument modulo $3^j$. Hence in all geometric
sums the coefficients of the powers of $1/2$ repeat with
period $2\cdot3^j$ by Euler's theorem, including the
divisibility test when $j>0$.

Full mode uses $0\le n\le4$, $0\le j\le n+1$, and odd
$1\le y\le13$ subject to reduction, giving 110 comparisons.
Quick mode uses $n\le3$ and $y\le7$. For (4), enumerate
the forward intervals at every $4\le n\le9$ (through seven
in quick mode) and $1\le x<2^{n-2}$. On both grids check
that distinct endpoint phases have distinct cells. For
every occupied cell compute $F_n$ at both boundaries
directly. The signed jump minus the grid difference must
lie in $[0,n/m]$, since the smooth decrease in the multiplier
coordinate costs at most $\sum_{x<2^{n-2}}1/(mx)\le n/m$.

Full mode makes 328 checks and quick mode 104. These finite
tests do not check the asymptotic tail, the uniform bounds,
or the consequences of an escaping orbit. No positive
escaping integer is known.
