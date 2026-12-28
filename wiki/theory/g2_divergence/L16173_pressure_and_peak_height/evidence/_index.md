---
name: theory/g2_divergence/L16173_pressure_and_peak_height/evidence
desc: |
  Compare periodic rows with direct arrivals, enumerate reverse
  competitors and check the clock and height calculations on
  ordinary and edited paths.
tags: []
sources: []
created: 2026-12-27T10:46:58Z
updated: 2026-12-27T10:55:41Z
---

# theory/g2_divergence/L16173_pressure_and_peak_height/evidence

[[theory/g2_divergence/L16173_pressure_and_peak_height/_index|..]]

[[theory/g2_divergence/L16173_pressure_and_peak_height/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L16173_pressure_and_peak_height/evidence/main.py
~~~

Allow a few seconds. The program uses Python integers and fractions,
the repository checker and the maps in `scripts/collatz_controls.py`.
The smaller ranges below apply with `--quick`.

**Rows and costs.** Compute the first five rows (three in quick mode).
From $d=3^{m-1}$ residues to $3d$, sum one period of $2d$ gaps and
include all repetitions by the geometric series. Check the row sum and
the projection to each old class. For every odd start through 8191,
compare the cost from the accumulated offsets with the cost from the
endpoint and with the product of the clock factors. Check the bound
on the endpoint plus one. Count first lifts with total excess zero
through six and compare with the composition counts.

On the odd representatives below $2\cdot3^m$, compare direct arrival
mass with the periodic calculation. The total missing mass on these
representatives must be at most $1/16382$. Test the same enclosure
above thresholds $1,3,7,13,29,61,127$ and check the two bounds obtained
by splitting the capped height sum at each threshold, with caps
$4,32,256$.

**Reverse paths.** For endpoints $1,5,7,11,13,17$, enumerate reverse
words of length $j$ from one through eight with total duration at most
$j+10$. Check each inverse step forward, the backward remainder bounds,
the recursion and the gain product. At each cut group the distinct
labels by endpoint, remaining length and duration, and each possible
suffix of the incoming gaps, including the empty suffix. For a suffix
of length $k$ check the spacing modulo $2\cdot3^k$ and compare the
number of larger labels with the remainder bound. These comparisons
use the enumerated groups only.

**Gap coefficients and heights.** For $1\le m\le64$ (through 16
in quick mode) and $0\le e\le2m$, check the two bounds for the
probability of total excess $e$ using the coefficient of
$(3/(4-z))^m$. The zero case uses the constant term. Check binomial
normalization through 80 trials, the fourth moment of $3J-2n$ for
$J$ binomial with parameters $n,2/3$ through 64 trials, and the
unique residue with exact valuation $g$ modulo $2^{g+1}$ for
$1\le g\le15$. The moment example uses an auxiliary rational bias.

**Control paths.** Check primitive laps, durations, residuals
$2^g y-3x$ and clock contraction. In addition to the return at one,
test the seven families below.

- For $3x-1$ use the laps from $1,5,17$.
- For $3x+5$ use the lap from 19.
- For $3x+7$ use the lap from 5.
- For rational inputs use $1/17,19/5$ and clear the fixed denominators.
- For $5x+1$ use the laps from $1,13,17$ and 512 odd steps from 7.
- From 445 use the three routes through $167,83,41$, with the step
  from 167 to 125 on the first route.
- Fix $M=10^{12}+3$ at one site and compare with the ordinary rule
  there and at five other inputs. Check the ordinary first visits
  to one from $27,445,M$.

**Edited paths.** Take the odd choice between $T(x)$ and $T(x)-1$
from $5,7,11,13,17,19,191$. For the positive edits use $Q=2^d w$,
$0\le d\le7$, $w=3,9,15$ and four initial multipliers
$101,103,107,109$. Test the link to $2^{d+1}\mid x+1$ when needed,
then choose between $T(x)$ and $T(x)+Q$ to preserve that divisibility.
Check 64 departures per path for growth, clock survival and the
residuals. From 101 check 128 signed departures with extra labels
$x+6$.

For 192 departures from 1009 test the slower schedules with
$f(i)=i/8,i/3,i/2,\lfloor\sqrt i\rfloor/2,2\log_2(1+i/16)$.
Power comparisons determine the floors exactly. Check the least unused
admissible labels, the residual bounds, the scaled recurrence and a
lower bound for the clock. Matching total excess does not match the
law of the gaps. Six positive gaps summing to eight give 21 words,
six containing a three. The scheduled gaps are at most two.

No positive escape is known. The checks establish neither an escape
nor the limiting pressure slopes, a positive competitor probability
or the asymptotic bound for simple histories.
