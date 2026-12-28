---
name: theory/models_computation/tao_power_rate/L15978_duration_deficit_at_unit_targets/evidence
desc: |
  Compute optimal unit sources by forward tests at each possible
  duration. Check the shifted prefix identity, a decrease in
  duration, and repeated pairs in the equality classes.
tags: []
sources: []
created: 2026-12-27T07:37:41Z
updated: 2026-12-27T07:43:02Z
---

# theory/models_computation/tao_power_rate/L15978_duration_deficit_at_unit_targets/evidence

[[theory/models_computation/tao_power_rate/L15978_duration_deficit_at_unit_targets/_index|..]]

[[theory/models_computation/tao_power_rate/L15978_duration_deficit_at_unit_targets/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15978_duration_deficit_at_unit_targets/evidence/main.py
```
or add `--quick`. Expect seconds or less in either mode.
The program uses the project checker, integers, and exact fractions.

Take all units $1<y<120$ through depth sixteen, or $1<y<30$
through depth eight in quick mode. Add the least positive odd
representative of the equality class of
[[theory/models_computation/tao_power_rate/L14166_duration_of_an_optimal_inverse_path/_index|L14166]]
at depth $8+2k$ for $0\le k\le8$, through $k=2$ in quick mode.

Given a winner $z$ with duration $h$, the next winner $x$ at
depth $i$ has duration $i\le d\le h+4$. The comparison
$0<2^{d-h}z-3x\le1$ gives at most one candidate per duration,
$$
 x=\left\lfloor\frac{2^d z-1}{3\cdot2^h}\right\rfloor .
$$
Indeed $x$ is the largest integer strictly below $2^{d-h}z/3$.
Test the unit condition and compute the terminal site and
duration directly. Minimize $x2^{-d}$ over the survivors.
Check the depth-two choice at $11$ and the decrease from ten
steps to eight at target $19$.

For every $j\ge1$ with $2j$ within the row, test (4) of the
[[theory/models_computation/tao_power_rate/L15978_duration_deficit_at_unit_targets/_proof|proof]]
at every prefix and verify cancellation
on each consecutive pair of changes $2,3$. On the extra rows
test equality and the complete block identity (3).
The comparison used to enumerate winners is an input. These
tests do not establish the potential inequalities, the count
of admissible scales, or the asymptotic bounds.
