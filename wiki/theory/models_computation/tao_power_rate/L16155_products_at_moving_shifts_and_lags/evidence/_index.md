---
name: theory/models_computation/tao_power_rate/L16155_products_at_moving_shifts_and_lags/evidence
desc: |
  Enumerate circular product means with independent shifted
  rows. Test count agreement, power bounds, and the small
  odd sites by integer iteration.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16155_products_at_moving_shifts_and_lags/evidence

[[theory/models_computation/tao_power_rate/L16155_products_at_moving_shifts_and_lags/_index|..]]

[[theory/models_computation/tao_power_rate/L16155_products_at_moving_shifts_and_lags/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16155_products_at_moving_shifts_and_lags/evidence/main.py
```

Allow a few seconds. Both modes use exact Python integers
and the shared evidence tools.

For the coefficient in [[theory/models_computation/tao_power_rate/L16155_products_at_moving_shifts_and_lags/_index|L16155]]
use $q$ equal cells with an arc of $a$ cells and rotation
by $-a$ cells. The artificial periodic words are $0$,
$10100$, and $101001010010$, each represented by every
starting position. Include three rotation offsets, zero,
one cell, and $\lfloor q/8\rfloor$ cells. Give each phase
and offset one equal share. At each lag from zero through
$q+1$ enumerate all ordered pairs of independent draws at
every common angle. Compare the direct product sum with
the formula for $G$ after clearing the denominators,
including the simplification at two. Require both signs
among the resulting means. These are finite examples of
the coefficient calculation. The words model periodic
readings and have no asserted Collatz realization.

Use $(q,a)=(41,17)$ and in full mode also $(53,22)$ and
$(70,29)$. Check the integer power inequalities in Section
4 of the [[theory/models_computation/tao_power_rate/L16155_products_at_moving_shifts_and_lags/_proof|proof]] and the eight odd starts through
15 by iteration. Compare $R^{J_t(y)}y$ with $2^t T^t y$
at dates zero through 32 on starts $x,x+k$ with
$k=1,5,16,39$. Check equality after counted agreement and
require both meeting and nonmeeting cases within the finite
horizon. Take $x$ from one through 512, or through 32 with
`--quick`.

The tests do not establish the probability limits, the
distribution of escape marks, or uniformity in moving lags.
