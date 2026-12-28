---
name: theory/models_computation/tao_power_rate/L16029_explicit_horizons_for_parity_windows/evidence
desc: |
  Enclose four horizon bounds and all inequalities for
  the pair and matching estimates. Check the partitions
  and the limiting case of zero late gain.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16029_explicit_horizons_for_parity_windows/evidence

[[theory/models_computation/tao_power_rate/L16029_explicit_horizons_for_parity_windows/_index|..]]

[[theory/models_computation/tao_power_rate/L16029_explicit_horizons_for_parity_windows/evidence/main.py|main.py]]: ...

***

Run from the repository root in its environment.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16029_explicit_horizons_for_parity_windows/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16029_explicit_horizons_for_parity_windows/evidence/main.py --quick
~~~

Both modes take about a second. They enclose all four parameter
rows of the [[theory/models_computation/tao_power_rate/L16029_explicit_horizons_for_parity_windows/_proof|proof]] using 256-bit Arb arithmetic.
The two integer roundings for the horizon require a unique answer
throughout the enclosure. The program checks (1) on logarithms
without constructing the long interval. It tests both window
budgets, the separation and propagation margins, the signs in
(8), the mesh conditions, the gain bounds, the positive derivative
and the strict final upper bounds. In the last row the upper
bound for $\Phi(u)$ is below $0.906310164$. The exact difference
$1-s-g$ for $g=0.093689$ is checked in ten-millionths.

The second partition exercise varies every even $k'$ through
$960$ in full mode or $96$ in quick mode. At every integer
$0\le n'<k'/24$ it checks nonnegative counts, divisibility,
and the three observed sizes at $L=r$ and $e=0$, including
$n'=0$. The general identities and all projection arguments
are proved in Section 6.

The local integer certificates are inputs from L14098. These
checks do not rerun them, verify the Subspace Theorem or count
images at the indicated lengths.
