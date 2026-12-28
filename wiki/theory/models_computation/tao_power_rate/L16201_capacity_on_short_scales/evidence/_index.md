---
name: theory/models_computation/tao_power_rate/L16201_capacity_on_short_scales/evidence
desc: |
  Test internal graph reduction, unit currents and finite power
  bounds. Enumerate affine collisions and synchronized lifts.
tags: []
sources: []
created: 2026-12-27T11:48:26Z
updated: 2026-12-27T11:55:10Z
---

# theory/models_computation/tao_power_rate/L16201_capacity_on_short_scales/evidence

[[theory/models_computation/tao_power_rate/L16201_capacity_on_short_scales/_index|..]]

[[theory/models_computation/tao_power_rate/L16201_capacity_on_short_scales/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16201_capacity_on_short_scales/evidence/main.py
~~~

Allow up to a minute. The program uses the repository checker,
Python integers and fractions, and the shortcut and chain routines
in [[theory/models_computation/tao_power_rate/L16200_logarithmic_growth_of_crossings/evidence/_index|the crossing evidence]]
(`util/crossing_paths.py`).

**Finite networks.** Contract internal deterministic edges in
16 graphs. Pair 1 with 445 through 1023 for both changes at 445.
For slope five pair 1 separately with 13 and 17 through 511.
All other graphs use 127. For $3x-1$ use 5 and 17, for $3x+5$
and denominator 5 use 19, for denominator 17 use 25, and for
$3x+7$ fix 1 and use 5. The ordinary map and the trap at
$10^{12}+3$ use the auxiliary pin 31. The four remaining pins
start increasing chains at 11 for the signed rule and additions
3 and 6, and at 23 for addition 12. Check the number of changed
rows in 64 steps.

Label each class by its least element. Check the two directional
masses incident on the class of 1 against its weighted degree.
Only the internal edges enter this calculation. For each pin
pair, augment the residual network and compare the maximum
flow to the cut of the final reachable set.
Eliminate free vertices by weighted averaging and recover the
quadratic voltage in reverse order. On the original bridge list
check divergence, energy and resistance. For $p=5,6,12$ use
the quadratic voltage for an upper trial and the quadratic unit
current for a lower trial. Round the roots up on a grid of step
$2^{-24}$ and verify the bracket by integer powers. For each
graph compare both pin labels, the cut, quadratic capacity and floors
of both trials multiplied by $10^6$ at $p=6$. The currents
are checked internally. If the printed floors are $a,b$, then
$a/10^6\le C_6<(b+1)/10^6$.

**Vertical estimates.** Rebuild the contractions through 60000.
Use the least class label modulo 11 divided by 10 as the voltage.
Check four levels of the binary tree from each eligible start
200 through 599 (through 239 with `--quick`). At slope three,
exclude the affected edited rows for the two descent identities,
odd guards and bridge cost inequality.

**Shared bits.** At depths $t=1$ through 5 (through 3 with
`--quick`), enumerate every low odd slope and every low offset
modulo $2^t$, all $2^t$ slope lifts and every input residue.
Measure the collision probability of the two counts and final
offset, averaged over the lifts. Check the depth maxima and
the bound $(1+t/2)2^{-t}$. Check 5120 synchronized slope lifts
for five offsets, four shift pairs and 64 starting positions.
Test the exponent margins at $p=3,4,5,6,12,100,10000$.

The trials bound the finite minima. They establish neither
separation in the full graph nor the analytic mask estimates,
flow convergence or growth for all fixed finite exponents.
