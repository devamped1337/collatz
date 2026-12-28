---
name: theory/models_computation/tao_power_rate/L16094_critical_syracuse_characters/evidence
desc: |
  Toggle occupied positions and recompute the exact phase.
  Test both reverse paths on exhaustive short count tails,
  including a binary tie and a ternary valuation of one.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16094_critical_syracuse_characters/evidence

[[theory/models_computation/tao_power_rate/L16094_critical_syracuse_characters/_index|..]]

[[theory/models_computation/tao_power_rate/L16094_critical_syracuse_characters/evidence/main.py|main.py]]: ...

***

Run from the repository root with the project environment.
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16094_critical_syracuse_characters/evidence/main.py
```
Append `--quick` for the smaller ranges. Both modes use integer
arithmetic and take a few seconds or less.

For each bit string ending in one, change each eligible pair of
bits or pair of gaps as in [Section 1](../_proof.md) and compare
the recomputed offset change with the predicted residue at $h=1$.
All complete two-bit positions and six-bit tests are used.

| Mode | Bits | Strings | Bit swaps | Gap swaps | Tail length |
| --- | --- | --- | --- | --- | --- |
| Quick | 9 | 256 | 512 | 24 | 3 |
| Full | 13 | 4096 | 12288 | 768 | 5 |

For each tail of counts in $\{0,1,2\}$ append it to 24 counts of
two. In family I take both initial exponents and terminal numerators
$\pm1,\pm2$. In II multiply the same numerators by $3^v$ for
every $0\le v<r_{j-1}$. Solve for the initial parameter and
compute each earlier centered representative directly. Compare it
to the reversed representative after clearing denominators as in
[Section 3](../_proof.md), starting at reverse step two in I
and one in II. These checks cover finite identities only. They
do not establish the power estimates or the duration tails.
