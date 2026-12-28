---
name: theory/models_computation/tao_power_rate/L16078_tame_descent_windows/evidence
desc: |
  Trace periodic orbits with fixed common denominator,
  compare both junctions with the pure blocks, and test
  finite growing paths by lifting their binary prefixes
  and computing the ternary and real coordinates.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16078_tame_descent_windows/evidence

[[theory/models_computation/tao_power_rate/L16078_tame_descent_windows/_index|..]]

[[theory/models_computation/tao_power_rate/L16078_tame_descent_windows/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16078_tame_descent_windows/evidence/main.py
```
or add `--quick`. Both modes use Python integers and the
repository evidence tools. Allow a few seconds.

Take the following parameters in the
[[theory/models_computation/tao_power_rate/L16078_tame_descent_windows/_proof|block construction for L16078]].
Every prime set also includes two and three.

| Forcing word | Further primes | $m$ | $a$ | $b$ |
| --- | --- | --- | --- | --- |
| Empty | None | 16 | 1 | 5 |
| $1$ | $5$ | 19 | 1 | 16 |
| $11$ | None | 46 | 1 | 6 |
| $1$ | $5$ | 31 | 5 | 32 |
| $110$ | $5,7$ | 58 | 1 | 12 |

For each row form $u,v$ and $w=u^a v^b$. Check the
congruences on $u,a,b$, the opposite slopes, and the
positive denominator $2^{|w|}-3^{J(w)}$ prime to the
specified primes. Trace the complete cycle at this
denominator and check every parity, bound (3), return,
and occurrence of $r$ in each cyclic window of length
$|u|+|v|$. For a run $Y^j$ compare its first site with
$X(Y)$ modulo $2^{j|Y|}$ and its endpoint with $X(Y)$
modulo $3^{jJ(Y)}$.

For the growing path use the first $1\le j_0\le200$
for which the round has slope greater than one and
test six rounds. Solve for the initial binary residue
from the affine composition, then replay every parity.
Start the real coordinate at one and check strict
growth at round boundaries, the full affine formula,
and the cumulative discrepancy in the number of ones.
Starting at zero modulo $3^{J(v)+J(u)}$, check the
ternary value $g_u(X(v))$ modulo that power at each
round end. This finite residue test does not require
the irrational initial point used for injectivity.

Quick mode uses the first two rows and two rounds.
These are examples of the constructions. No finite
test verifies the definability assumptions, uniform
avoidance of arbitrary centres, or the exclusions.
