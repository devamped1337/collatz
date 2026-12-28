---
name: theory/models_computation/tao_power_rate/L15866_cumulative_and_relative_binary_losses/evidence
desc: |
  Compare binary sums and their shifts at the
  minimum one. Check the ternary kernel and its
  reciprocal rotation at rational phases.
tags: []
sources: []
created: 2026-12-27T02:29:53Z
updated: 2026-12-27T02:29:53Z
---

# theory/models_computation/tao_power_rate/L15866_cumulative_and_relative_binary_losses/evidence

[[theory/models_computation/tao_power_rate/L15866_cumulative_and_relative_binary_losses/_index|..]]

[[theory/models_computation/tao_power_rate/L15866_cumulative_and_relative_binary_losses/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15866_cumulative_and_relative_binary_losses/evidence/main.py
```
or add `--quick`. Both modes take about a second or less.
The program uses the repository harness and exact
integer and rational arithmetic.

For each date $0\le n\le10$ (quick mode through 6)
test (5) and (6) of the
[[theory/models_computation/tao_power_rate/L15866_cumulative_and_relative_binary_losses/_proof|proof of L15866]] restricted
to minimum site one, at $2^s=1,4/3,3/2,5/3$.
All starts reaching one at $t$ are at most $2^t$.
Compare $2^i(T^i x)^{128}$ with $2^t$ at earlier dates
to keep the first minimum. Later dates have larger
tilted value. The check includes the boundary row at $n+1$.

Sum the geometric tails directly over starts and compare
with the shifted kernels grouped by entrance date and
count. Check the nonpositive age difference and the
rotation identity using the odd predecessor correction
for the signed source. Multiplication of the phase
parameter $2^s$ by three rotates by $\theta$.

For the same ages $n$ and every $1\le z\le48$ (quick
mode through 12), compare the geometric formula for
$g_n(z,\xi)$ with its mantissa formula. Check
$g_{n+1}(z,\xi)\le g_n(z,\xi+\delta)$, using multiplication
by two on $3^\xi$. Take $3^\xi$ equal to $1$, $2$, $4/3$,
$T^n z$, and $T^{n+1}z$, including ties.

Full mode makes 5,412 comparisons and quick mode 924.
These test finite identities and inequalities. They do
not certify discrepancy rates, limits, or escape.
