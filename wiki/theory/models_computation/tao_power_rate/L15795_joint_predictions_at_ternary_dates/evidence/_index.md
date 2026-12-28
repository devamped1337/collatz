---
name: theory/models_computation/tao_power_rate/L15795_joint_predictions_at_ternary_dates/evidence
desc: |
  Check phase lifts, ternary numerator transport, arrival
  parity, and dependence of the counted partition on the
  uniform word. Count a three-row agreement event by
  local shifts and by shared signs.
tags: []
sources: []
created: 2026-12-27T03:30:54Z
updated: 2026-12-27T03:30:54Z
---

# theory/models_computation/tao_power_rate/L15795_joint_predictions_at_ternary_dates/evidence

[[theory/models_computation/tao_power_rate/L15795_joint_predictions_at_ternary_dates/_index|..]]

[[theory/models_computation/tao_power_rate/L15795_joint_predictions_at_ternary_dates/evidence/main.py|main.py]]: ...

***

Run from the repository root with Python and the shared tools.
Allow a few seconds. All arithmetic is integral.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15795_joint_predictions_at_ternary_dates/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15795_joint_predictions_at_ternary_dates/evidence/main.py --quick
~~~

These are finite checks of the
[[theory/models_computation/tao_power_rate/L15795_joint_predictions_at_ternary_dates/_proof|proof]].
They do not establish the covering, separation, mixing,
or limiting estimates, or any outcome after the first
integer.

## Lifts and dates

For $1\le e\le6$ take both signs of every ternary unit
of magnitude below $3^e$. Use
$-\lceil e/2\rceil\le q\le e$ and $1\le i\le e$.
Check the centered carry recursion, digit bounds, and
first digit. When $s=e-q-i$ lies in $[0,2e]$, clear
denominators and test the phase identity of Section 2
with the least positive lift modulo $4^{2e}$.

For every grid point through depth seven compute the
first integer and date in two ways. Hold the original
denominator fixed and stop on divisibility, or reduce
the initial fraction and remove one trit per odd step.
Check numerator transport at every step and the parity
relation for every nonintegral start. At depth seven
the shifts zero and one give 154 date ties, 133 with
different first integers. Agreement is asymptotic.

For every $2d$-bit word through $d=6$ compare rows at
shifts zero and $b$ for the distinct choices
$b\in\{1,3^{d-1},3^d-1\}$. Check the affine slopes and
counted partition on adding $4^d$ to the base. Equal
counts can occur without equal sites.

## Separate exact observations

Take $d=5$, $h=2$, $s=5$, shifts $(0,1,2)$, and starting
dates $(-2,1,0)$. For each actual common numerator
compute the absolute dates and then use the local
experiment in (b). Test equality of the three residues
$(D_i'+W_i'+A_0)\bmod3$. Compare the number of successes
over all shift triples to the sum using independent
sign tables on the two edges of the path. This tests the
finite sign identity without requiring an asymptotic cut
at these depths.

Quick mode uses depths through four in the first three
tests and $d=3$ in the last, omitting the depth-seven
tie count.

| Enumeration | Quick | Full |
| --- | ---: | ---: |
| Lifted phases | 2,444 | 50,072 |
| Centered carries | 3,780 | 76,680 |
| Grid points | 120 | 3,279 |
| Nonintegral starts | 116 | 3,272 |
| Paired lifts | 1,016 | 16,376 |
| Local shift triples with their bases | 3,375 | 30,375 |
| Equal output triples with their bases | 391 | 3,328 |
