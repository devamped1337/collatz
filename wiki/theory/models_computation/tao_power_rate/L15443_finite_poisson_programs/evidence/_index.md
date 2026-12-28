---
name: theory/models_computation/tao_power_rate/L15443_finite_poisson_programs/evidence
desc: |
  Test the two residual pairings and all corrections across
  the cutoff. Check tail bounds, the index digit and the
  constants in the entry estimate by exact arithmetic.
tags: []
sources: []
created: 2026-12-26T08:36:06Z
updated: 2026-12-26T08:36:06Z
---

# theory/models_computation/tao_power_rate/L15443_finite_poisson_programs/evidence

[[theory/models_computation/tao_power_rate/L15443_finite_poisson_programs/_index|..]]

[[theory/models_computation/tao_power_rate/L15443_finite_poisson_programs/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15443_finite_poisson_programs/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15443_finite_poisson_programs/evidence/main.py --quick
```
The full run takes about two seconds and the quick one
less than a second. The program uses the repository tools,
integers and exact fractions.

## Two successive rows

Take $2\le n\le7$, through four with `--quick`, and both
choices of $\rho$ from the [[theory/models_computation/tao_power_rate/L15443_finite_poisson_programs/_index|statement]].
For each, test a feasible pair and an arbitrary signed pair
without the constraints. Compute $k_j$ directly from the
integer endpoints on a full period. Form the residuals by
modular division and sum to check (16) in the
[[theory/models_computation/tao_power_rate/L15443_finite_poisson_programs/_proof|proof]].

Independently compute $G$ on $[1,M]$ by moving mass along
the integer edges. Check the equality of the retained terms
in (16) with the pairing against $G$ plus both corrections
in Section 5, including the incoming term with its sign.

For each class at depths zero through seven, through four
in quick mode, compute the maximal source from $(q,3q]$
by setting all its $f_x$ to one. Adding the integral bound
beyond $3q$ must give at most the integral bound beyond $q$.
The latter must fit the separate parity bounds in (12).

## The numerical constant

In the [entry estimate](../entry_bound.md) take
$t=3,\ldots,8$, through five in quick mode, $m=1,3,9$
and $1\le i\le9$. Use $u_0=0$ and every index of the block.
At counts $j\ge t/3$, compute the gap numerator, the lift
and the index modulo three determined by the next digit.
Check this against the original index with a correction of
$-2^t$ at a wrap. Each tested time has a wrap. Check the
bound on its location and the total count against the
binomial law.

The remaining checks use rational lower or upper bounds
on the square roots and logarithms and integer powers in
the comparisons of ratios. They test the rounding in
Sections 1 to 4.

These checks do not prove the asymptotic estimates, compute
the finite maxima or test existence of a miss.
