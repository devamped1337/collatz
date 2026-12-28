---
name: theory/models_computation/tao_power_rate/L15640_reflected_counts_with_an_odd_budget/evidence
desc: |
  Recompute all eight lower bounds, the two rational tail
  bounds, and the upper tables through distance 24. Only
  the full run checks the upper tables.
tags: []
sources: []
created: 2026-12-26T23:04:21Z
updated: 2026-12-26T23:04:21Z
---

# theory/models_computation/tao_power_rate/L15640_reflected_counts_with_an_odd_budget/evidence

[[theory/models_computation/tao_power_rate/L15640_reflected_counts_with_an_odd_budget/_index|..]]

[[theory/models_computation/tao_power_rate/L15640_reflected_counts_with_an_odd_budget/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15640_reflected_counts_with_an_odd_budget/evidence/main.py
```
or add `--quick`. Both runs took less than a second locally.

Both modes use the exact lower table modulo $3^7$ through
distance 38 with allowances zero through 23. Each gap chooses
the smallest continuation among all lifts of its child.
The eight live minima in order are $268,866,1283,2795,2804,
19429,62601,437223$. Python integers and fractions check the
spacing sums and the geometric bounds above 13 and 17.

The full mode also computes the exact budgets zero through six
and the upper table modulo $3^{13}$ through distance 24. It
uses increasing valuation in (8) of the
[[theory/models_computation/tao_power_rate/L15640_reflected_counts_with_an_odd_budget/_proof|proof]].
It checks the sign at the root for distances two through 24,
the cost of repeating residue zero, and the terminal maximum
over **every** table entry. The terminal maximum is $-35$
and minimum $-107009$. The high-budget root is $-26456$.

The arrays use signed 64-bit NumPy integers. Each completed
table is checked to have entries of magnitude below $10^7$.
The lower recurrence adds at most seven entries. For the upper
recurrence a single substitution chain uses at most fourteen
previous upper entries and seven previous exact entries, plus
the fixed adjustments. These bounds exclude overflow by induction.
Full mode passed 1022 checks and quick mode passed 948.

The tables are finite parts of the proof. Spacing, the charge
for all larger thresholds, correctness of the bound at residue
zero for arbitrary valuations, and propagation beyond distance
24 require the mathematical argument.
