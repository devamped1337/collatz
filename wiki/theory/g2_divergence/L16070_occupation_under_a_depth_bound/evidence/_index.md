---
name: theory/g2_divergence/L16070_occupation_under_a_depth_bound/evidence
desc: |
  Check the four exponent witnesses, the reciprocal sums
  with a geometric tail, and the two integer bases for the
  dip bounds. Compare short words with actual trajectories.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g2_divergence/L16070_occupation_under_a_depth_bound/evidence

[[theory/g2_divergence/L16070_occupation_under_a_depth_bound/_index|..]]

[[theory/g2_divergence/L16070_occupation_under_a_depth_bound/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L16070_occupation_under_a_depth_bound/evidence/main.py
~~~

Both modes take a few seconds or less and use the repository
tools, integers, and exact fractions. Adding `--quick` reduces
only the short trajectory check.

For each depth from two through five and word length $m$
from one through twelve (seven in quick mode), take every
start from 1 through $2^m$. Check that the words are distinct
and that their counts by weight after the run restriction
equal the recurrence. For each $0\le d\le\min(3,m-1)$ use
$V=\max(x,2^{m-d})$ whenever $V<2^{m-d+1}$. Test the
necessary inequality (1) in the
[[theory/g2_divergence/L16070_occupation_under_a_depth_bound/_proof|proof]]
for all three choices of $\lambda$, also using the second
representative $x+2^m$ with the endpoint shifted by $3^k$
when it is in range.

Both modes check all four pairs $y,r$ and their constants.
They compute the depth-two word counts through length 162,
sum the four-length minima over $F\le j<160$ in (6), and
include the certified geometric remainder. They bound the
logarithms using 48 terms with the remainder in Section 2,
verify both determinants and the signed errors in Section 5,
and print both pairs of thresholds.

These are the finite comparisons used by the proof and a
test of its short-word steps. The program tests no divergent
orbit or extra cycle and reruns no convergence computation.
The uniform count, entropy identity, and reductions to
finite inequalities are proved on the proof page.
