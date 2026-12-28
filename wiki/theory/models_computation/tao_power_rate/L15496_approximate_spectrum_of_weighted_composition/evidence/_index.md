---
name: theory/models_computation/tao_power_rate/L15496_approximate_spectrum_of_weighted_composition/evidence
desc: |
  Compare inverse masses over full trit grids with direct
  forward sums. Check the two ends of three finite approximate
  eigenvectors by exact composition at both signs.
tags: []
sources: []
created: 2026-12-26T08:34:46Z
updated: 2026-12-26T08:34:46Z
---

# theory/models_computation/tao_power_rate/L15496_approximate_spectrum_of_weighted_composition/evidence

[[theory/models_computation/tao_power_rate/L15496_approximate_spectrum_of_weighted_composition/_index|..]]

[[theory/models_computation/tao_power_rate/L15496_approximate_spectrum_of_weighted_composition/evidence/main.py|main.py]]: ...

***

From the repository root run
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15496_approximate_spectrum_of_weighted_composition/evidence/main.py
```
or add `--quick`. Both modes take a few seconds or less and use
integer and rational arithmetic.

At $r=2$ the program computes $4^n$ times the full and unit
masses in §§1–2 of the
[[theory/models_computation/tao_power_rate/L15496_approximate_spectrum_of_weighted_composition/_proof|proof]].
For every target $1\le y\le 3^{n+1}$ it compares an inverse
recursion modulo $3^{n+1}$ with forward enumeration of all
positive starts through $2^n 3^{n+1}$. It checks the full
mean, inequality (3) at unit targets, and the scaled unit minima
$1,1,1,10,10,19,100$ at depths one through seven. The quick run
stops at depth four.

Both modes build (4) at $\lambda=\pm1$ and $(p,s)=(1,2),(2,1)$.
For $(k,M,N)=(3,2,3),(27,4,6),(45,3,5)$, take $y=2^k$.
The last masses $V_{N+1}$ are respectively $181/256$,
$7835/8192$, and $1729/4096$. The program checks the odd path,
separation of supports, norm lower bound, and residual support
and mass by applying the shortcut at every site on these levels.
Outside the levels through $N+1$, neither the vector nor its
image can contribute.

These examples test the finite identities. They establish no
asymptotic estimate, spectral conclusion, or escaping orbit.
