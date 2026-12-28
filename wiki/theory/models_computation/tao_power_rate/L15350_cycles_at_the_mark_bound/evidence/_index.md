---
name: theory/models_computation/tao_power_rate/L15350_cycles_at_the_mark_bound/evidence
desc: |
  Check the two minimum searches, three bounds on total
  logarithmic correction, four determinant comparisons
  and the 511 inequalities for equal sums of residues.
tags: []
sources: []
created: 2026-12-26T07:17:36Z
updated: 2026-12-26T09:29:59Z
---

# theory/models_computation/tao_power_rate/L15350_cycles_at_the_mark_bound/evidence

[[theory/models_computation/tao_power_rate/L15350_cycles_at_the_mark_bound/_index|..]]

[[theory/models_computation/tao_power_rate/L15350_cycles_at_the_mark_bound/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15350_cycles_at_the_mark_bound/evidence/main.py
```

The [program](main.py) uses only `tools` and exact standard
library arithmetic. Allow a few minutes for a full run.
Quick mode with `--quick` takes a few seconds. Neither
mode uses external inputs.

Both modes check a complete residue period for the pair
maps, adjacent exchanges through twelve letters and two
constructions of the past through ternary depth 22. The
[minimum calculation](util/minimum.py) runs the smaller
search at cut 156 in both coordinates. Full mode also
runs the two large searches at cut 275, one for each
translation, to check the minima in the [first part](../_proof.md).
It compares the numbers of keys, leaves and candidates,
the number of keys inspected and the longest continuations.
A survivor through 64 further steps fails the run.

The [sum calculation](util/period.py) uses the final minimum
bounds. Full mode recomputes the fourteen spacing pairs at
ternary depth 44. Quick mode takes those spacings and the
large exclusions as premises. Both modes check binomial
totals, all three weighted sums, the logarithm enclosures,
the multipliers modulo eleven and the four determinant
comparisons of the [period proof](../period.md).

The [energy calculation](util/energy.py) checks the finite
certificate and the logarithmic inequality in both modes.
It constructs the 511 states, forms the 2190 terms, produces
the integer vector and checks each row against it. The
[induction](../energy.md) and [projection proof](../projection.md)
are mathematical arguments. Neither mode decides whether
an infinite path exists or proves the implication from
mark equality at unbounded lengths.

Both modes also exercise the two orders for choosing a basis on
1024 ordered lists of five nonzero vectors in three dimensions.
They check the exact changes of center and radius for all three
prefixes of a block in the [sample estimate](../samples.md)
at five rational steps and two translations. These are examples
of the argument, with no numerical bound on the onset of its
asymptotic conclusion.
