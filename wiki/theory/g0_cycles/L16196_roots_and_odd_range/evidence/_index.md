---
name: theory/g0_cycles/L16196_roots_and_odd_range/evidence
desc: |
  Check the finite descent, date sum, rotated words and edited paths.
tags: []
sources: []
created: 2026-12-27T11:48:46Z
updated: 2026-12-27T11:55:10Z
---

# theory/g0_cycles/L16196_roots_and_odd_range/evidence

[[theory/g0_cycles/L16196_roots_and_odd_range/_index|..]]

[[theory/g0_cycles/L16196_roots_and_odd_range/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L16196_roots_and_odd_range/evidence/main.py
~~~

Allow a few seconds. The program uses Python integers and exact
fractions, the repository checker, `scripts/collatz_controls.py` and
`util/cycle_words.py` in the evidence for L16194.

**Ceiling.** Every odd start from 3 through 294911 must drop below
itself in at most 1000 shortcut steps. The maximum first drop time
is 164. The code also checks the date width from 9 onward. With
`--quick` this scan stops at 4095. Both modes use the full threshold
$9\cdot2^{15}$ in the subsequent arithmetic. Only full mode checks
descent over the entire range needed for that threshold.

Rounding the binomial sums upward separately for dates 15 through 400
gives 961919560568 trillionths. The geometric tail contributes at most
41533303 more. The program checks the drift, tilt and logarithm
inequalities used in this estimate.

**Controls.** Both modes verify the seven groups of control data and
include the ordinary singleton and supplemental affine examples.
Across 103 closed rotations the code checks the primitive edge errors,
the affine sum, the denominator, the phase computations and the
radial bounds. It includes the rational returns, all three edited
routes from 445, and a modified fixed point whose ordinary trajectory
first hits one at step 162. From 7 under $5x+1$, the first 513 odd
sites are distinct.

The edited rule uses starts $5,7,11,13,17,23$. Six paths with a negative
edit parameter and 216 positive link choices with $0\le s\le8$ and
$w=3,9,15,75$ give 222 paths of length 64. The code checks link
uniqueness, readiness, growth and the nonzero error on each path.

The separate mask sweep is in the evidence for L16195. These checks
do not locate roots in a shrinking disk, certify infinite escape or
exclude every nontrivial positive cycle.
