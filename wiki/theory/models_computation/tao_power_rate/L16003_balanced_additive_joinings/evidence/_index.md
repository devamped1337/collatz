---
name: theory/models_computation/tao_power_rate/L16003_balanced_additive_joinings/evidence
desc: |
  Check simultaneous balanced equalities of sites and stopped marks,
  signed projections, finite gaps, record cuts and edited edge charges.
tags: []
sources: []
created: 2026-12-27T06:32:34Z
updated: 2026-12-27T06:32:34Z
---

# theory/models_computation/tao_power_rate/L16003_balanced_additive_joinings/evidence

[[theory/models_computation/tao_power_rate/L16003_balanced_additive_joinings/_index|..]]

[[theory/models_computation/tao_power_rate/L16003_balanced_additive_joinings/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16003_balanced_additive_joinings/evidence/main.py
```

The [program](main.py) uses the shared tools and the Python standard
library. All inputs are included. Both modes use integers and exact
fractions and should take seconds.

## Both modes

The four starts in $419+409=421+407$ reach one in 28 steps with
12 odd departures. Each side has mark sum $110008287/67108864$.
The inverse search from 32770 at height 32768 keeps every suffix
of length $t$ and odd count $j$ with $2^{127t}>3^{128j}$ for $t>0$.
At length 48 and count 24 it finds 68 starts. Forward iteration
checks their last record and common height.

The 13 starts congruent to one modulo six give 425 ordered balanced
quadruples, 88 with four distinct sites. One is
$32658697+32658595=32658607+32658685$. The analogous six-site
counts are 31357 and 5976. For each proper nonempty projection up
to permutations within sides, the program counts rows by retained
signed sum and compares with the number of completions.

The edge checks compare clock and slope weights on ten laps for
$3x-1$, $3x+5$, $3x+7$, odd-denominator rationals and $5x+1$.
They also cover 256 odd returns from 7 for $5x+1$, two edited
loops from 445, a single altered site at $10^{12}+3$ and 88
prefixes of 22 departures with 839 changed arrivals. These are
finite tests of the signed correction. The `--quick` run ends
after these controls and the balanced examples.

## Additional full checks

Closing the odd starts prime to three through 16384 under odd
returns up to the stop gives 8716 marks. The program checks all
8715 gap crossings and the ordinary and logarithmic separations
for the 35 gaps of length at least $16/(3\cdot16384)$. The widest
gap begins at $15/16$ in this finite set. The calculation gives
no lower bound on its width in the limiting support.

The program tests two-point factors of this set, ratios among
120 left endpoints, finite translation graphs and all 255 nonempty
leaf sets of a depth-three binary tree. It finds 292 classes of
common duration and odd count admitting distinct balanced pairs.
It also checks stopped paths from 1 through 1024, records in two
bands at height 32768, inverse lifts through length ten for 24
targets, parity words through length eleven, failed comparisons
under translations, signed boundary sums and discrete energies.

The [proof](../_proof.md) supplies the limiting laws, projection
regularity and sparse selection argument. No finite check here
tests a hypothetical escaping component or settles L526 or L529.
