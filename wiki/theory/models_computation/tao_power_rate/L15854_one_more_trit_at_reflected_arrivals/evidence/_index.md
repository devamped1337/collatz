---
name: theory/models_computation/tao_power_rate/L15854_one_more_trit_at_reflected_arrivals/evidence
desc: |
  Compute both alternating upper tables by valuation.
  Check small budgets, the thirty lift inequalities,
  and the shifted sums at twenty-fourths.
tags: []
sources: []
created: 2026-12-27T02:22:18Z
updated: 2026-12-27T02:22:18Z
---

# theory/models_computation/tao_power_rate/L15854_one_more_trit_at_reflected_arrivals/evidence

[[theory/models_computation/tao_power_rate/L15854_one_more_trit_at_reflected_arrivals/_index|..]]

[[theory/models_computation/tao_power_rate/L15854_one_more_trit_at_reflected_arrivals/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15854_one_more_trit_at_reflected_arrivals/evidence/main.py
```
or add `--quick`. The full run takes a few seconds with
NumPy. Quick mode omits the upper tables.

Both modes enumerate reflected sites for budgets one
through seven and distances zero through four. They
evaluate the thirty tests in (6) of the
[[theory/models_computation/tao_power_rate/L15854_one_more_trit_at_reflected_arrivals/_proof|proof]] with rational arithmetic.
Forward iteration over every start through date seven
in quick mode and fifteen in full mode checks (4)
and the displaced sums at every twenty-fourth. The
cases through seven are required in the proof.

The full run uses signed 64-bit integers for the tables
in (2) and (3). Each completed distance has entries of
absolute value below $10^9$, checked before continuing.
Starting with that bound, an uncorrected low entry adds
at most eleven old entries. A high entry uses at most
thirteen old high entries and one low sum, plus six
copies of a nonnegative charge below $10^9$ at zero.
The test costs at most 500, and the tax, computed by
integer division in Python, is below $10^9$. Thus even
intermediate magnitudes are below $32\cdot10^9$.

| Terminal phase | Last distance | Largest final entry | Peak magnitude |
| --- | ---: | ---: | ---: |
| 0 | 14 | 0 | 187404 |
| 1 | 28 | 0 | 15862684 |

All root entries from distance five through each final
distance are nonpositive. Full mode passed 1601 checks
and quick mode passed 317. The reduction to these tables
and the earlier
[[theory/models_computation/tao_power_rate/L15640_reflected_counts_with_an_odd_budget/_proof|layer bound]]
are mathematical inputs. The finite row checks alone
give no all-date conclusion.
