---
name: theory/models_computation/tao_power_rate/L15661_agreement_along_powers_of_three/evidence
desc: |
  Enumerate binary periods and verify oriented pairs, signed
  gaps and the residual width after the extremes agree.
tags: []
sources: []
created: 2026-12-26T23:11:48Z
updated: 2026-12-26T23:11:48Z
---

# theory/models_computation/tao_power_rate/L15661_agreement_along_powers_of_three/evidence

[[theory/models_computation/tao_power_rate/L15661_agreement_along_powers_of_three/_index|..]]

[[theory/models_computation/tao_power_rate/L15661_agreement_along_powers_of_three/evidence/main.py|main.py]]: ...

***

Run from the repository root with
~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15661_agreement_along_powers_of_three/evidence/main.py
~~~
or add `--quick`. Both modes take a few seconds or less
using integer arithmetic, the standard library and the
repository evidence helpers.

Use dates $3$ through $12$, or through $8$ in quick mode.
For $n=1,5,15$ enumerate a period starting at exponent five.
Compare its residue set with both classes modulo eight.
For exponent and offset pairs $(0,0),(1,0),(1,2),(4,1)$,
compare direct iteration with the three-bit substitution
on every residue. There are $24552$ comparisons in full
mode and $1512$ in quick mode. Also recover all four
oriented gaps and intercepts in the run constant.

On all $2^t$ inputs $1,\ldots,2^t$ at each date $t$, take
the two families $z,z+2,z+1$ and $z,3z+2,9z$. Use the
first and last rows as the original extremes. Check the
exact mean of their signed gap and bound the sum of the
width on their agreement event by the total width minus
the total signed gap. The extreme pair agrees before the
whole family in $2040$ cases, or $119$ in quick mode.

These checks test finite steps of
[[theory/models_computation/tao_power_rate/L15661_agreement_along_powers_of_three/_proof|the proof]]. They do not test convergence
or establish an asymptotic bound.
