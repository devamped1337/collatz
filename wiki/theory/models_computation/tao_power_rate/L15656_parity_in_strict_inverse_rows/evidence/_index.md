---
name: theory/models_computation/tao_power_rate/L15656_parity_in_strict_inverse_rows/evidence
desc: |
  Enumerate inverse lists with strict tests at one root
  or using its future minimum. Rebuild each suffix at its
  last minimum and check duration weights and unit endings.
tags: []
sources: []
created: 2026-12-26T23:09:15Z
updated: 2026-12-26T23:09:15Z
---

# theory/models_computation/tao_power_rate/L15656_parity_in_strict_inverse_rows/evidence

[[theory/models_computation/tao_power_rate/L15656_parity_in_strict_inverse_rows/_index|..]]

[[theory/models_computation/tao_power_rate/L15656_parity_in_strict_inverse_rows/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15656_parity_in_strict_inverse_rows/evidence/main.py
```
or add `--quick`. Both modes take less than a second.
All tests use integers and fractions. Equation numbers
refer to the [[theory/models_computation/tao_power_rate/L15656_parity_in_strict_inverse_rows/_proof|proof]].

Use all odd roots $1\le y\le21$, lengths $2\le n\le5$,
and budgets $t=3n,3n+1$. Quick mode uses $y\le9$ and
$n\le3$. Use both $y^{128}$ and $A(y)^{128}$ in the
strict tests raised to power 128. In the second choice
search the forward orbit through $128$ times the bit
length of $y$. Any later date alone makes the tilted
score exceed the initial one.

For each cut $1\le s<n$, group the paths by their
prefix up to the last minimizing index on $[s,n]$.
Compare every observed group of suffixes with a fresh
enumeration from the new root at the remaining budget.
This checks the conditioning used in (22) for the
two root tests, before any average. For each full row
check the sign by removing one spare step. Evaluate
the product weight and (17) on all paths with
$b=2/5,3/5$.

For (18) also use $b=1/2$. For $1\le N\le T\le24$
through all three parameters, compare the unsigned,
zero-spare, and signed kernels with sums over positive
compositions grouped by spare. Quick mode uses $T\le10$.
In both modes test the two appended gaps in Section 5
for both lengths $38,40$ and all odd units $v\le54$.
Check uniqueness of the final gap, integrality, the
output class modulo three, and both strict inequalities.

| Cases | Full | Quick |
| --- | ---: | ---: |
| Rows | 176 | 40 |
| Paths | 870 | 56 |
| Prefix groups | 1,435 | 74 |
| Tilted weights | 1,740 | 112 |
| Kernel triples | 900 | 165 |
| Unit endings | 36 | 36 |

Both runs passed. These checks cover identities on the
stated finite sets. They do not estimate the trit error,
the losses over successive cuts, or the constants in
the asymptotic statements.
