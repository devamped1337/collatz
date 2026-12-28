---
name: theory/models_computation/tao_power_rate/L15554_interval_moments_of_inverse_weights/evidence
desc: |
  Check the residue classes of gap words, squared weights
  on two progressions, and stopped products on a full
  ternary period. Count distinct sites and pairs of stops
  after restricting all prefixes.
tags: []
sources: []
created: 2026-12-26T11:43:38Z
updated: 2026-12-26T11:53:14Z
---

# theory/models_computation/tao_power_rate/L15554_interval_moments_of_inverse_weights/evidence

[[theory/models_computation/tao_power_rate/L15554_interval_moments_of_inverse_weights/_index|..]]

[[theory/models_computation/tao_power_rate/L15554_interval_moments_of_inverse_weights/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15554_interval_moments_of_inverse_weights/evidence/main.py
```
or add `--quick`. Both modes take a few seconds or less.
The program uses integer and rational arithmetic and the
repository evidence harness.

For every word of one through five gaps from $\{1,2,3,4\}$,
direct inverse steps on a full period must agree with the
two residues in (8) of the [[theory/models_computation/tao_power_rate/L15554_interval_moments_of_inverse_weights/_proof|proof]].
The quick run stops at three gaps.

For $B=2,5\bmod90$ take fixed prefixes $(1,2)$ and $(3,2)$
respectively. Sum squared fair weights at each depth $j$ from
two through the same limit over $1\le y\le10\cdot3^{j+1}$
in the specified progression. Each word contributes at two
sites. For prefix product $W_0$, summing over the free gaps
in $\{1,2,3,4\}$ predicts
$$
             2W_0^2\big(3(1-4^{-4})\big)^{j-2}.
$$
The program compares this with the sum from the actual sites.

For the stopping test take the first product $3^j/2^H$
at least two by depth $n$, where $H$ is the sum of $j$
gaps. Count all such words by total duration, then enumerate
admissible stops over $1\le y\le3^{n+1}$. Each word at depth
$j$ has $2\cdot3^{n-j}$ incidences. The duration at any
stop satisfies $2^{H+1}\le3^n$, so the truncation is exact.
A partial product that fails to reach two even with all
remaining gaps one cannot cross before the cutoff either.

At $n=9$ the $153$ stopped words have $6490$ incidences and
at most three occur at one site, with equality attained.
The quick run at $n=6$ gives $10$, $212$, and two respectively.
Both compare total weight with the sum under gap probabilities
$3/4^e$ after division by the stopped product and multiplication
by $2\cdot3^n$.

Finally use $M=2$, $J=1$, $r=2$ in Section 6 with
$(u,v)=(1/2,3/2)$ and $(13/37,60/37)$. In both cases $A=1$.
At every prefix use $V_i=N/3^i$ from the numerator in (8)
to impose (11). For each retained word count all lifts with
an integral inverse, and test the unit condition by direct
steps. The total with a unit at the end must be two thirds
of the total without that restriction. For each intersecting
pair of integral classes take the lift count of the longer
word. The program sums these counts over ordered pairs,
including the diagonal, and compares with the sum of the
squares of the actual multiplicities.

At depth nine, $61$ retained words for the fair weights give
$6006$ unit incidences at $5770$ distinct sites. The second
pair of weights gives $40$ retained words and $5904$ unit
incidences at $5730$ sites. At depth six the numbers of
distinct sites are $202$ and $208$ respectively.

These checks concern finite identities. They do not test
pointwise convergence, the visit estimates, or the uniform
lower bounds on growing intervals.
