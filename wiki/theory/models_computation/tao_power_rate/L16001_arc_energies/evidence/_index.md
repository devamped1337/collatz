---
name: theory/models_computation/tao_power_rate/L16001_arc_energies/evidence
desc: |
  Check arc minorants, lag and record identities, edited paths,
  reflected first hits, cyclic inverses and masked positive rows.
tags: []
sources: []
created: 2026-12-27T06:31:52Z
updated: 2026-12-27T06:31:52Z
---

# theory/models_computation/tao_power_rate/L16001_arc_energies/evidence

[[theory/models_computation/tao_power_rate/L16001_arc_energies/_index|..]]

[[theory/models_computation/tao_power_rate/L16001_arc_energies/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16001_arc_energies/evidence/main.py
```

The [program](main.py) uses the shared tools and the Python standard
library. It uses integers and exact fractions with no input files.
Allow a few seconds. Pass `--quick` for smaller samples.

## Reflected first hits and poles

Both modes iterate every positive odd start through 20000 under the odd
return of $3x-1$ up to the first hit of 1, 5 or 17. The counts must be
3258, 3238 and 3504 with largest hitting time 110. For 5 and 17 the
program checks the two radius brackets by integer powers, reconstructs
the scaled coefficient lists in the [proof](../_proof.md) and solves
the cyclic systems over the rationals. It tests the inverse norm bound
of 3, the error product bound of $1/5$ and the strict relative bound
for the other terminals on each lap. The proof supplies the passage
from these finite checks to noncancellation.

Both modes compare the positive and signed inverse paths at 29 choices
of offset, label and order $n$, with total duration at most $5n$.
They check the two input masks, diagonal coefficients and normalized
residue identities on seven laps.

## Finite examples

Both modes test ten circuits, the two relaxed loops through 445 and
their union, a single edited trap, and 200 odd returns of $5x+1$
from 7. Rational elimination compares open determinants and exit
columns on edited paths. The program checks the half-circle lower
bound $52652/10^6$ at cut $2p$ for the ten starts
$7,27,31,41,73,97,129,171,231,313$, together with three radial
weights, lag and fourth-moment identities, and seven edited tails.

The full run checks all parity words through length 11, grid estimates
for $2\le k\le65$, record cuts on starts 257 through 4352, ten fair
octaves, 64 taper lengths and 128 backward expansions. Quick mode
uses length 7, $k$ through 8, starts 257 through 512, five octaves,
eight lengths and 16 expansions. Both runs also realize four
concatenations to test compression and the determinant valuation.

The finite examples do not test the asymptotic estimates, a genuine
escape or any undiscovered cycle. L526 and L529 remain open.
