---
name: theory/g2_divergence/L16203_visibility_of_reflected_phases/evidence
desc: |
  Check the minus floor, pole masses, cyclic supports and edited paths.
tags: []
sources: []
created: 2026-12-27T11:49:49Z
updated: 2026-12-27T11:55:10Z
---

# theory/g2_divergence/L16203_visibility_of_reflected_phases/evidence

[[theory/g2_divergence/L16203_visibility_of_reflected_phases/_index|..]]

[[theory/g2_divergence/L16203_visibility_of_reflected_phases/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L16203_visibility_of_reflected_phases/evidence/main.py
~~~

Allow a few minutes. Use `--quick` for a smaller descent range
that takes seconds. The program uses Python integers, exact
fractions, the repository checker, `util/odd_paths.py` and
`scripts/collatz_controls.py`. All comparisons fail explicitly
on a violated bound, including under optimization.

## Reflected descent

For the minus rule, full mode covers every positive integer
below $3\cdot2^{33}$. Quick mode stops below $3\cdot2^{22}$.
Only full mode certifies the floor used in the radius.
Both modes take all odd starts below $2^{16}$ to the
markers 1, 5 or 17. Even starts decrease. For larger odd
starts the smaller predecessors $(2x+1)/3$ and $(8x+5)/9$
cover every case where either is integral. The remaining
residues modulo nine are 0, 2, 3, 6 and 8.

The program discards each binary prefix as soon as its
slope is below one, since the additive offset is nonpositive.
It retains 93,222 prefixes at depth 22 and translates the
high coordinate by the offset times the inverse slope
numerator modulo $2^{15}$. It tests the next 15 bits using
a table for each numerator and selects the allowed translated
rows by binary search. Of 100,770,069 full-range survivors,
270 lie below the base. For the other 100,769,799 the
37-step image must decrease strictly or a further sequence
of 14-step blocks must give strict descent before the
128-block guard expires. No bound on intermediate heights
is imposed.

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

The sliding inequality uses the fixed candidate floor $3\cdot2^{33}$
in both modes. The program reduces $3^j$ into $[1,2)$ by powers
of two for $-664\le j\le664$, checks the two wrap bounds and
sums each of the 665 possible windows. The largest average
lies strictly below
$722/1000$. The check compares the resulting radius with the
known radii and with $1-187/10^{13}$. The program also checks the covering
inequality for cyclic shifts of all 2036 nonempty supports
on groups of orders one through ten. This finite illustration
cannot decide phase loss on an unknown cycle.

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
solutions at 251. On six edited rays and the switch from
217, the first 192 bits repeat at lag three. With the native
loss at each edited source, the squared norm after a lag-three
difference is at most six on these samples.

These checks supply the finite bounds used in the proof.
They cannot prove analytic continuation, classify all minus
cycles, or decide escape for the positive rule or the controls.
