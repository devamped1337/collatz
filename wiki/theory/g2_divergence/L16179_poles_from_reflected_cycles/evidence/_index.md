---
name: theory/g2_divergence/L16179_poles_from_reflected_cycles/evidence
desc: |
  Check the two descent floors, the three reflected circuits,
  their first-hit certificates and the 665 possible anchors.
tags: []
sources: []
created: 2026-12-27T10:46:21Z
updated: 2026-12-27T10:55:41Z
---

# theory/g2_divergence/L16179_poles_from_reflected_cycles/evidence

[[theory/g2_divergence/L16179_poles_from_reflected_cycles/_index|..]]

[[theory/g2_divergence/L16179_poles_from_reflected_cycles/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L16179_poles_from_reflected_cycles/evidence/main.py
~~~

Allow a few minutes. Use `--quick` for a smaller descent range
that takes seconds. The program uses Python integers, exact
fractions, the repository checker, `util/odd_paths.py` and
`scripts/collatz_controls.py`. All comparisons fail explicitly
on a violated bound, including under optimization.

## Descent for both offsets

The full test certifies every positive start below $2^{30}$.
The quick test stops below $2^{23}$ and cannot certify the
claimed disk. For each sign $s=1,-1$ the program tests all starts
below $2^{15}$ directly. The markers are 1 for the plus rule
and 1, 5, 17 for the minus rule. Above this base, each binary
prefix represents a progression with a common affine iterate.
The program discards a whole progression if the slope is below
one and its first eligible member descends strictly.

At depth 22 each sign retains 93,222 progressions. If
$(2x-s)/3$ is integral, this smaller odd predecessor reaches
$x$ in one step. It exceeds every marker here, so its verified
path covers $x$ by strong induction. On the remaining starts
the program uses tables of 16-step affine iterates until strict
descent. Failure to descend within 128 blocks fails the check.
It accounts for all starts by pruning, predecessors and trials.
The required full counts are

| Offset | Trials | Blocks | Largest number of blocks |
|---|---:|---:|---:|
| $-1$ | 15,909,388 | 28,469,316 | 25 |
| $+1$ | 15,909,421 | 28,467,571 | 24 |

## Pole data

In both modes the program takes all 10,000 positive odd starts
through 20,000 to their first minus marker, checking the ordered
cycles and counts 3258, 3238, 3504. The last first hit is at
odd date 110. At 5 and 17 it brackets the pole radius by consecutive
multiples of $10^{-12}$ and rounds down each weighted term at
the lower endpoint. It checks the cyclic sums by phase class,
solves each circulant system over the rationals and checks the
residual, inverse norm and three error terms. It also checks
the other terminals' relative contribution and the cycle
determinants on the odd sites through 101. The 128 odd starts
through 255 test the forward and exterior coefficients.

The sliding inequality uses the fixed candidate floor $2^{30}$
in both modes. The program reduces $3^j$ into $[1,2)$ by powers
of two for $-664\le j\le664$, checks the two wrap bounds and
sums each of the 665 possible windows. The largest average
occurs with the minimum at index 664 and lies strictly below
$722/1000$. The check compares the resulting radius with the
known radii and with $1-45/10^{11}$.

## Controls

Both modes check the minus, offset five, offset seven, rational,
multiplier five, branching and single-site controls. This includes
ten circuit durations, 200 odd steps from 7 for the multiplier
five, both relaxed laps through 445, their joint determinant
and the native trajectory from $10^{12}+3$ before the edit.
The program tests squared edge defects, weighted lap responses
and feedback determinants with exact elimination.

The additional comparisons use 24 native responses, 18 rays
of 72 steps, congruence links on odd units from 501 through
699, 80 switching blocks from 217 and the two band choices
on the 38 odd units in $(9,121]$. For the signed choice,
injectivity is tested only on the launched rays. The nine
upper pins have distinct exits at cuts 251, 401 and 1001.
The program compares the exit columns with direct matrix
solutions at 251.

These checks supply the finite bounds used in the proof.
They cannot prove analytic continuation, classify all minus
cycles, or decide escape for the positive rule or the controls.
