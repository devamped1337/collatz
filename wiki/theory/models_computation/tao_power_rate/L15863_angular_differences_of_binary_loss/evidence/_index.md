---
name: theory/models_computation/tao_power_rate/L15863_angular_differences_of_binary_loss/evidence
desc: |
  Compare angular differences before and after grouping
  strict arrivals by odd count. Include both endpoints
  of crossing intervals and the outer binomial indices.
tags: []
sources: []
created: 2026-12-27T02:29:53Z
updated: 2026-12-27T02:29:53Z
---

# theory/models_computation/tao_power_rate/L15863_angular_differences_of_binary_loss/evidence

[[theory/models_computation/tao_power_rate/L15863_angular_differences_of_binary_loss/_index|..]]

[[theory/models_computation/tao_power_rate/L15863_angular_differences_of_binary_loss/evidence/main.py|main.py]]: ...

***

From the repository root run
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15863_angular_differences_of_binary_loss/evidence/main.py
```
or add `--quick`. Both modes take about a second or less.
The driver uses the repository tools, integers, and rational numbers.

For each positive odd $z\le13$ and duration $0\le h\le8$,
list the strict arrivals by reversing the shortcut branches.
Require $y^{128}>2^r z^{128}$ at every earlier site $y$
at distance $r$ from the endpoint. This gives 183 arrivals
including duration zero. The smaller ranges $z\le7$ and
$h\le4$ give 27. The test of a row is local to the arrival
path, so it works without checking the future head condition.

For each row, take zero, one, and four further steps. Compare
the direct difference at phase multipliers $3b$ and $b$
with the weighted sum of crossings from $z$ in
[[theory/models_computation/tao_power_rate/L15863_angular_differences_of_binary_loss/_proof|the regrouping of the arrival rows]].
Take $b=1,4/3,9/8,3/2,z,z+1/3$. The last two include the
left and right boundary of the first crossing at $z$.
The binomial difference identity is tested separately
through row 23 (quick mode through row 7), including both
outer indices. These checks do not test the infinite
bounds or the existence of an escaping orbit.
