---
name: theory/g0_cycles/L15893_witness_times_near_the_largest_odd_site/evidence
desc: |
  Check the five localized exponent rows and the
  correspondence between rank gaps and absolute time
  differences for small coprime rotations.
tags: []
sources: []
created: 2026-12-27T02:34:37Z
updated: 2026-12-27T02:34:37Z
---

# theory/g0_cycles/L15893_witness_times_near_the_largest_odd_site/evidence

[[theory/g0_cycles/L15893_witness_times_near_the_largest_odd_site/_index|..]]

[[theory/g0_cycles/L15893_witness_times_near_the_largest_odd_site/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/g0_cycles/L15893_witness_times_near_the_largest_odd_site/evidence/main.py
```
or add `--quick`. Both modes use the repository tools
and Python integer and rational arithmetic. Allow a few
seconds.

For [[theory/g0_cycles/L15893_witness_times_near_the_largest_odd_site/_proof|the localization proof]],
use the nine-place upper bounds on the normalized costs
from [[theory/g0_cycles/L15892_witness_gaps_and_disjoint_translates/evidence/_index|the cost checks of L15892]].
Both modes test the diagonal and first moment at the
largest height exponent and the diameter, translate,
and gap inequalities at both $7/3$ and $3$ in each of
the five rows. The cost derivation stays with L15892.

For $5\le K\le65$, each $1\le A<K$ coprime to $K$,
and $T=\lfloor(K-1)/4\rfloor$, use all distinct pairs
of dates in $[-T,T]$. Rotate by $A$ modulo $K$ and
take the smaller circular gap. Test recovery of the
absolute time difference by the inverse rotation and
the bijection between the gaps and the $2T$ possible
positive differences. Quick mode stops at $K=23$.

The finite rotation tests use a window with $2T<K/2$,
the property required in the proof. No nontrivial
positive cycle is available to test. The program does
not check the analytic input or the asymptotic group
and witness arguments.
