---
name: theory/models_computation/tao_power_rate/L15543_profile_of_the_meeting_product/evidence
desc: |
  Sweep the interval endpoints in rational coordinates and
  compare the integrals with direct products and power sums.
tags: []
sources: []
created: 2026-12-26T11:36:32Z
updated: 2026-12-26T11:45:48Z
---

# theory/models_computation/tao_power_rate/L15543_profile_of_the_meeting_product/evidence

[[theory/models_computation/tao_power_rate/L15543_profile_of_the_meeting_product/_index|..]]

[[theory/models_computation/tao_power_rate/L15543_profile_of_the_meeting_product/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15543_profile_of_the_meeting_product/evidence/main.py
```
or add `--quick`. Both modes take about a second or less.
The calculation uses integers and rational fractions. The full
run checks (5) of the [[theory/models_computation/tao_power_rate/L15543_profile_of_the_meeting_product/_proof|proof]]
through depth six, the quick run through depth four.

To generate the row at depth $k$, push each predecessor class
$x$ modulo $3^k$ to $(3x+1)/2^g$ modulo $3^{k+1}$ for
$1\le g\le k+3$, keeping the greatest offset on arrival.
Conversely any odd lift of this terminal class reverses to
an odd unit in the given predecessor class. The gap bound
is in [[theory/models_computation/tao_power_rate/L15542_threshold_counts_of_inverse_maxima/_proof|L15542, proof §1]].

Sort the endpoints in the coordinate $e^t$. With multiplicity
$m$ between adjacent values $a,b$, the contribution to the
product is $(b/a)^m$. For $p=1,2$ the power contribution
is $m((1-1/b)^p-(1-1/a)^p)$. Compare these integrals plus
the two extra translates with direct sums and products over
the two lists. Check the factor one half in converting the
sum of offsets to a ternary average.

These checks do not test weak convergence, any component
limit, or the convergence of the translated sums.
