---
name: theory/models_computation/tao_power_rate/L15405_balanced_merging_times_in_general_bases/evidence
desc: |
  Compare direct integer paths with the pair transition and
  the last-departure formula. Check certificates on six maps,
  including signed residues and a composite base.
tags: []
sources: []
created: 2026-12-26T08:23:12Z
updated: 2026-12-26T08:23:12Z
---

# theory/models_computation/tao_power_rate/L15405_balanced_merging_times_in_general_bases/evidence

[[theory/models_computation/tao_power_rate/L15405_balanced_merging_times_in_general_bases/_index|..]]

[[theory/models_computation/tao_power_rate/L15405_balanced_merging_times_in_general_bases/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15405_balanced_merging_times_in_general_bases/evidence/main.py
```
or add `--quick`. Both modes take a few seconds or less. The
program uses the repository tools, integers, and exact fractions.

For each row enumerate all $0\le x<\ell^t$ with $y=m^d x+b$.
The canonical offsets are the least nonnegative representatives.
The other two systems list $r_0,r_1,r_2$ in order.

| $\ell$ | $m$ | Offsets | $D$ | $(d,b)$ | Quick $t$ | Full $t$ |
| --- | --- | --- | --- | --- | --- | --- |
| 2 | 3 | canonical | 1 | $(0,3)$ | 6 | 12 |
| 3 | 5 | canonical | 1 | $(0,2)$ | 4 | 8 |
| 3 | 5 | $(0,-2,8)$ | 2 | $(0,8)$ | 4 | 8 |
| 3 | 5 | $(0,-2,8)$ | 2 | $(2,-6)$ | 4 | 8 |
| 3 | 5 | $(0,-2,2)$ | 4 | $(1,-2)$ | 4 | 8 |
| 3 | 5 | $(0,-2,2)$ | 4 | $(1,0)$ | 4 | 8 |
| 5 | 2 | canonical | 1 | $(0,1)$ | 3 | 6 |
| 12 | 5 | canonical | 1 | $(0,6)$ | 2 | 4 |

The direct calculation records $K_t$, the integer
$m^{\max(-K_t,0)}T^t y-m^{\max(K_t,0)}T^t x$, and the move count
$Q_t$. Compare their joint histogram with propagation by the
residue transition (1) of the [[theory/models_computation/tao_power_rate/L15405_balanced_merging_times_in_general_bases/_proof|proof]].
Check that each final state has the initial compatibility status.
The two rows with $D=4$ test both sides with $m-1$ a nonunit
modulo $D$. The last row has a shift sharing a factor with the
base without being divisible by it.

Direct iteration also counts every departure from zero by the
number of preceding moves. Check that the mean absolute gap equals
$d$ plus the mean departure count. For each $0\le v\le t+1$
check the finite identity for $\mathbb E F_v(K_t,Q_t)$ in
Section 5, computing walk survival independently from reflected
binomial counts. This includes the term at $j=v$.

Both modes check admissibility, the obstruction modulus, and the
finite certificates on the six maps. Each listed start and length
is a witness for one positive test shift. The program checks both
orders of each pair, including coverage of the whole required
range. For $D=4$ the test range contains no nonzero multiple.
At base five it checks the five first steps of the direct
absorption example separately.

These tests do not certify the limiting constant, the uniform
time estimate, or reachability for arbitrary residues.
