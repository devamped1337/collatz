---
name: theory/g2_divergence/L16197_reverse_competition_and_path_length/evidence
desc: |
  Check local competitor counts, tilt increments, inverse rows,
  entropy constants and ordinary and edited paths.
tags: []
sources: []
created: 2026-12-27T11:49:53Z
updated: 2026-12-27T11:55:10Z
---

# theory/g2_divergence/L16197_reverse_competition_and_path_length/evidence

[[theory/g2_divergence/L16197_reverse_competition_and_path_length/_index|..]]

[[theory/g2_divergence/L16197_reverse_competition_and_path_length/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L16197_reverse_competition_and_path_length/evidence/main.py
~~~

Allow a few seconds. The program uses Python integers and fractions,
the repository checker and the maps in `scripts/collatz_controls.py`.
The smaller ranges below apply with `--quick`.

**Reverse competitors.** Take seven odd departures from every odd start
through 599 (99 in quick mode). Check the offset, the product of the
clock factors and the backward reward against their endpoint formulas.
For every window of one to four departures taking at most ten steps,
enumerate odd starts of the same duration and endpoint. At the left
end count larger starts in the same class modulo $2\cdot3^k$ for
$k=0,1,2$. Compare each count with the reward bound. The full run checks
18,975 such counts, including 247 positive counts.

**One-step rows.** For each residue modulo $3^h$ through $h=7$ (4 in
quick mode), sum the compatible terms $3/2^g$ through $g=14$ and check
the bound for its class modulo three. For every odd unit through 399
(99 in quick mode), check the first nine parents against forward
iteration and the squared weight formula. Check the geometric factor
giving $15/17$.

**Tilt and constants.** From all odd starts through 63, test 14 updates
at $q=1$ with a separate unit atom. For each individual mass at date
$i$ with duration $G$ and site $y$, compare the updated weight with
$9^i/(4^G y)$. Compare the final total with the initial total times
the product of the increments. This finite example does not extend
the infinite tilt range. Check the affine remainder through nine
shortcut steps from each odd start through 99. Clear powers to test the
bounds for the logarithms, binary entropy and the four-block polynomial
at $83/50$.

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
