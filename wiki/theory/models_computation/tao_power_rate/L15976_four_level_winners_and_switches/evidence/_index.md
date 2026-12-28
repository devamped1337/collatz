---
name: theory/models_computation/tao_power_rate/L15976_four_level_winners_and_switches/evidence
desc: |
  Check the two potentials, all 72 residue candidates and
  the exact minima with and without the four-level filter.
tags: []
sources: []
created: 2026-12-27T07:43:02Z
updated: 2026-12-27T07:43:02Z
---

# theory/models_computation/tao_power_rate/L15976_four_level_winners_and_switches/evidence

[[theory/models_computation/tao_power_rate/L15976_four_level_winners_and_switches/_index|..]]

[[theory/models_computation/tao_power_rate/L15976_four_level_winners_and_switches/evidence/main.py|main.py]]: ...

***

From the repository root run either command with Python
and the shared tools. Allow several minutes for the full
scan and a few seconds for quick mode.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15976_four_level_winners_and_switches/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15976_four_level_winners_and_switches/evidence/main.py --quick
~~~

Both modes use integers and exact fractions throughout.
The finite comparisons in the
[[theory/models_computation/tao_power_rate/L15976_four_level_winners_and_switches/_proof|proof]]
test the next direct gap following each switch through
size five using every odd source modulo 32 and every
eligible remainder. The program also checks both potential
inequalities on the larger allowed transition list,
recovers all thirteen marks, compares the direct and
switched formulas on all 72 residue candidates, and tests
the example at 1153 and the common finite witness through
depth 17.

The full search checks every eligible $q$ through
$12\,500\,000$ in order, using the persistence of a
strict loss. For negative increment $-t$ only
$\lfloor z/2^t\rfloor=3x$ with $x$ a unit is possible.
The prefix must be 3 or 15 modulo 18, so it has at least
two bits. This explains the search cap in the program.
A forward check enforces the exact target and duration.
At a new record the candidate must also pass the
distinctness requirement at the last successful depth.
For the filtered search it must pass the additional
fourth-source test there too. Nesting then proves equality
of minima across the versions in each column.

Quick mode scans through $10\,000$ and still checks the
positive witnesses at the last depth of every row below.
It does not verify minimality above its cutoff. Neither
mode tests permanent success.

## Record tables

Depth ranges in each column are inclusive and independent.
The left table gives the minimum of $C_d,E_d$. The right
table gives the minimum after applying the 41-class table
with or without the fourth-source test.

| Original depths | Minimum | Filtered depths | Minimum |
|---|---:|---|---:|
| 2 | 13 | 2 | 13 |
| 3 | 25 | 3 to 6 | 37 |
| 4 to 6 | 37 | 7 | 49 |
| 7 | 49 | 8 to 40 | 109 |
| 8 to 40 | 109 | 41 | 145 |
| 41 | 145 | 42 to 44 | 685 |
| 42 | 193 | 45 | 913 |
| 43 to 44 | 685 | 46 to 48 | 1081 |
| 45 | 913 | 49 | 1441 |
| 46 to 52 | 937 | 50 to 54 | 6661 |
| 53 | 1249 | 55 to 65 | 9853 |
| 54 | 6661 | 66 to 68 | 11677 |
| 55 | 8881 | 69 to 72 | 36901 |
| 56 to 65 | 9853 | 73 to 83 | 60169 |
| 66 to 68 | 11677 | 84 to 95 | 67753 |
| 69 to 72 | 36901 | 96 | 90337 |
| 73 | 49201 | 97 to 99 | 107065 |
| 74 to 95 | 60073 | 100 to 101 | 243901 |
| 96 | 90337 | 102 to 103 | 300025 |
| 97 to 99 | 107065 | 104 | 400033 |
| 100 to 109 | 118825 | 105 to 116 | 570349 |
| 110 to 115 | 333817 | 117 | 760465 |
| 116 | 570349 | 118 | 1013953 |
| 117 | 760465 | 119 to 145 | 2298025 |
| 118 | 1013953 | 146 | 4745017 |
| 119 to 145 | 2298025 | 147 | 6326689 |
| 146 | 3064033 | 148 to 161 | 7436965 |
| 147 | 4085377 |  |  |
| 148 to 161 | 7436965 |  |  |
| 162 to 167 | 7532665 |  |  |
| 168 to 173 | 12374185 |  |  |

The first unresolved depths within the common cap are
174 and 162 respectively.
