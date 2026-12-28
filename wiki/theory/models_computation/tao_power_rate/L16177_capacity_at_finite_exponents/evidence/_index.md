---
name: theory/models_computation/tao_power_rate/L16177_capacity_at_finite_exponents/evidence
desc: |
  Test internal graph reduction, unit currents and finite power
  bounds. Enumerate affine collisions and synchronized lifts.
tags: []
sources: []
created: 2026-12-27T10:46:08Z
updated: 2026-12-27T10:55:41Z
---

# theory/models_computation/tao_power_rate/L16177_capacity_at_finite_exponents/evidence

[[theory/models_computation/tao_power_rate/L16177_capacity_at_finite_exponents/_index|..]]

[[theory/models_computation/tao_power_rate/L16177_capacity_at_finite_exponents/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16177_capacity_at_finite_exponents/evidence/main.py
~~~

Allow up to a minute. The program uses the repository checker,
Python integers and fractions, and the shortcut and chain routines
in [[theory/models_computation/tao_power_rate/L16176_growth_of_component_crossings/evidence/_index|the crossing evidence]]
(`util/crossing_paths.py`).

**Finite networks.** Contract internal deterministic edges through
127 for the ordinary map, offsets $-1,5,7$ (fix 1 for offset 7),
the unit lattices at 5 and 17, slope five, both separate changes
at 445, the trap at $10^{12}+3$, and four increasing chains.
These start at 11 for the signed rule and additions 3 and 6, and
at 23 for addition 12. For each chain check the number of changed
rows among 64 steps.

Label each class by its least element. If the nominated terminals
coincide or are disconnected, use the endpoints of the first
nonloop bridge. The tests at 445 and the large trap use proxy
terminals since their modified departures are outside the box.
Eliminate free vertices by weighted averaging and recover the
quadratic voltage in reverse order. On the original bridge list
check divergence, energy and resistance. For $p=5,6,12$ use
the quadratic voltage for an upper trial and the quadratic unit
current for a lower trial. Round the roots up on a grid of step
$2^{-24}$ and verify the bracket by integer powers. For each
graph compare the two pin labels, quadratic capacity and floors
of both trials multiplied by $10^6$ at $p=6$. The upper trial's
floor need not bound the scaled capacity from above.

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
