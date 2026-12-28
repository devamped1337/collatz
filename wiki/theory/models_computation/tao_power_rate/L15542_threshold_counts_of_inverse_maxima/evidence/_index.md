---
name: theory/models_computation/tao_power_rate/L15542_threshold_counts_of_inverse_maxima/evidence
desc: |
  Compare gains on actual integer paths with the ternary
  offset recursion. Check strict thresholds, periodic site
  deletion, and the fixed point contribution.
tags: []
sources: []
created: 2026-12-26T11:35:37Z
updated: 2026-12-26T11:45:48Z
---

# theory/models_computation/tao_power_rate/L15542_threshold_counts_of_inverse_maxima/evidence

[[theory/models_computation/tao_power_rate/L15542_threshold_counts_of_inverse_maxima/_index|..]]

[[theory/models_computation/tao_power_rate/L15542_threshold_counts_of_inverse_maxima/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15542_threshold_counts_of_inverse_maxima/evidence/main.py
```
or add `--quick`. The full run takes about a second and
the quick run less than a second. Both use integers and
rational fractions in the repository environment.

At each depth $n$ through six, or four in quick mode,
enumerate paths backwards at every unit through
$65((3/2)^n-1)$. For $k$ returns remaining the search
tries gaps through $k+4$, one more than the bound in the
[[theory/models_computation/tao_power_rate/L15542_threshold_counts_of_inverse_maxima/_proof|proof, §1]].
Multiply the factors on the forward paths and compare
the maximum with the offset recursion on ternary classes.
Enumerate periodic sites separately using the affine
bound for a return of each length.

For $e^t$ equal to $16/15$, $17/16$, $22/21$, $23/22$,
$65/64$, and $4/3$, compare the new active sites in the
list with the crossing test. The smallest threshold gives
the height bound above. At $22/21$ the first cost at
eleven is exactly the cutoff, so eleven is excluded.
At $23/22$ it is included. At $65/64$ the counts of
active sites through six are $5,11,13,17,21,26$.
The nonunit $3$ mapping to $5$ checks the source
restriction.

These tests cover the known cycle. They do not produce an
extra cycle or an escape, or test the eventual slope.
