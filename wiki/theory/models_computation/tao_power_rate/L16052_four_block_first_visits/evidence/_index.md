---
name: theory/models_computation/tao_power_rate/L16052_four_block_first_visits/evidence
desc: |
  Recompute both routing passes in integer units, checking
  clock and deficit bounds for every row. Certify rational
  inequalities for the delay and the two time limits.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16052_four_block_first_visits/evidence

[[theory/models_computation/tao_power_rate/L16052_four_block_first_visits/_index|..]]

[[theory/models_computation/tao_power_rate/L16052_four_block_first_visits/evidence/main.py|main.py]]: ...

***

From the repository root run
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16052_four_block_first_visits/evidence/main.py
```
or add `--quick`. Both modes use Python integers and fractions
and take a few seconds or less.

For the [[theory/models_computation/tao_power_rate/L16052_four_block_first_visits/_proof|two passes in Section 5 of the proof]],
store the deficit in units of $10^{-8}$. The program computes
the start precision from the four prefix lengths, takes
integer square roots for each rounded bound, checks the
adaptive clock or fixed width, and tests the sign of every
deficit gain and its upward ratio. The following totals
include all blocks through the indicated pass.

| Pass | Blocks | Precision | Total gap | Scaled deficit |
| --- | ---: | ---: | ---: | ---: |
| Upward | 455 | 231365 | 161253903 | 67712250 |
| Both | 2650 | 5233065 | 2633674092 | 93076167547934 |

Both modes check the numerical bounds for prefix selection,
the score, the route, the mass window, and the deadlines.
The exponential checks use positive Taylor sums for lower
bounds and a geometric tail after degree twelve at arguments
below $1/10$ for upper bounds. Fractional power comparisons
are raised to positive integer powers.

Full mode also takes odd starts from 3 to 4095 meeting
5 at an odd date from 1 through 13. Repeatedly replace the
start by four times itself plus one while the result stays
below 16385. The program checks first visits to 5 and then
one, and that each adjusted start comes from a single date
with distinct original totals. There are 325 adjusted starts
with maximum multiplicity six.

The tests do not recheck the estimates, coefficient bounds,
or transition certificate imported from L13795. The finite
example tests the adjustment only. The full count and density
bound require the proof.
