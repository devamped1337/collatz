---
name: theory/models_computation/tao_power_rate/L16049_offsets_chosen_after_the_bits/evidence
desc: |
  Compare the complete offset search with inverse
  enumeration. Check every crossing level and record
  simultaneous excursions over the small grid.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16049_offsets_chosen_after_the_bits/evidence

[[theory/models_computation/tao_power_rate/L16049_offsets_chosen_after_the_bits/_index|..]]

[[theory/models_computation/tao_power_rate/L16049_offsets_chosen_after_the_bits/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16049_offsets_chosen_after_the_bits/evidence/main.py
```

The [program](main.py) uses exact integers and the repository
tools. It needs no external files. Allow a few seconds.
Full mode uses $n=7$ and `--quick` uses $n=5$. Both check
the hole at exponent two for $x=263,t=7,u=2$.

For each residue and deadline, the forward calculation
tries every $0\le a\le t$ and $|b|\le2^t$. A second
calculation starts from the terminal site on another lift
of the same residue. It takes all inverse steps, reducing
the available count for every odd parent. The two resulting
sets of $(a,b)$ must agree exactly. Filtering by budget
gives 18403 successful tuples of residue, deadline, budget,
exponent, and offset in full mode, 1808 in quick mode.

For each successful offset at a given residue, date, and
exponent, the program checks the first crossing and the
displacement in [Section 3](../_proof.md) at every allowed
level, counting a level once across budgets. This gives
2677 levels including 873 with $g<0$ in full mode, or
333 including 79 with $g<0$ in quick mode. It also checks
the halving construction whenever its shift fits the budget.

Here are the counts of residues in the event of (2) at
$h=1,\ldots,n$, followed by the counts of successes for the
specified offset at $a=2$ and $h=1,2,3,4$.

| Bits | Simultaneous excursions | Specified offset |
| --- | --- | --- |
| 5 | 32, 26, 8, 3, 1 | 9, 1, 1, 0 |
| 7 | 128, 114, 55, 28, 9, 2, 1 | 43, 12, 8, 0 |

The excursion counts vanish for $n<h\le2n$ in both grids.
These checks test the events and constructions. They
do not establish the uniform probability bounds, their
constant ranges, or either limiting law.
