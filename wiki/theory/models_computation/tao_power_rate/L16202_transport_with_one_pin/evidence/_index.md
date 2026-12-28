---
name: theory/models_computation/tao_power_rate/L16202_transport_with_one_pin/evidence
desc: |
  Check one-pin capacity, gradient energy on four edited chains and
  the record split used to bound concentration away from zero.
tags: []
sources: []
created: 2026-12-27T11:48:26Z
updated: 2026-12-27T11:55:10Z
---

# theory/models_computation/tao_power_rate/L16202_transport_with_one_pin/evidence

[[theory/models_computation/tao_power_rate/L16202_transport_with_one_pin/_index|..]]

[[theory/models_computation/tao_power_rate/L16202_transport_with_one_pin/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16202_transport_with_one_pin/evidence/main.py
~~~

Allow up to a minute. This uses Python integers and fractions,
the repository checker and `util/crossing_paths.py` from
[[theory/models_computation/tao_power_rate/L16200_logarithmic_growth_of_crossings/evidence/_index|the crossing evidence]].

**Transport.** From 11 use the signed odd choice and the class
preserving additions 3 and 6. From 23 use the addition 12.
Check 64 steps per chain. Verify the unit
condition, growth by at least $4/3$ and the retained congruence
for each positive addition. Starting with $u=1$ at $z$, update
$v=3xu/(2y)$ at $x\mapsto y$. Check $yv=z(3/2)^j$ after $j$
steps. At every prefix compare the sum of $x(v-u)^2$ with
the sum of $u^2/(9x)$ plus the correction obtained from
$(2y-3x)^2$.

**One pin.** In the box through 127, propagate the amplitude
along each component to an exit or a forced zero on a cycle.
Set the amplitude at the chain start to 1. Retain every internal
even bridge row, including those whose endpoints belong to one
component. Solve the quadratic normal equations by elimination,
setting free coordinates after reduction to zero. Check all
transpose equations and the reciprocal primal and dual energies.

**Records.** Use the unedited rules with $c=-1,1,5,7,17$ on all
starts from 16384 through 20479 (through 16447 with `--quick`).
For bias $1/d$, take $d=2048$ and also $d=16$ for comparison.
Rank the exact ratios $2^{(d-1)t}/3^{dJ_t}$ for each time $t$
through 14 and odd count $J_t$. For each strict record take the
last minimizer of $2^{(2d-1)j}/3^{2d(J_t-J_{t-j})}$ among suffix
lengths $j$ from $\lceil t/2\rceil$ through $t$. Check the
length bound, the strict comparison for every longer suffix,
and the original record test on all nonempty suffixes of the
selected segment. Verify the amplitude ratio by multiplying
the odd updates and splitting at the selected site. Full
coverage at $d=16$ gives 94802 record splits.

The finite checks address the transport algebra and record
selection. They do not prove the infinite product bounds, the
limiting gradient coefficient, the concentration estimate or
the existence of an ordinary escaping component.
