---
name: theory/models_computation/tao_power_rate/L15312_binary_concentration_and_escape/evidence
desc: |
  Replay two common root replacements and all their
  neighboring starts, including a pair with equal clocks
  and another pair whose two-unit spacing is lost.
tags: []
sources: []
created: 2026-12-25T05:53:34Z
updated: 2026-12-25T05:53:40Z
---

# theory/models_computation/tao_power_rate/L15312_binary_concentration_and_escape/evidence

[[theory/models_computation/tao_power_rate/L15312_binary_concentration_and_escape/_index|..]]

[[theory/models_computation/tao_power_rate/L15312_binary_concentration_and_escape/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15312_binary_concentration_and_escape/evidence/main.py
~~~

Both the default and `--quick` replay the same examples in a few
seconds. The [program](main.py) uses Python integers and the
repository checker.

Use Sections 4 and 6 of the
[[theory/models_computation/tao_power_rate/L15312_binary_concentration_and_escape/_proof|proof of L15312]] on finite paths
with the markers at depths $n$ through $6n$ and origins at most
$2^n$. In place of an escaping orbit, take two small roots
that reach one. For the free integer $v$, the table gives
witnesses found by trying consecutive integers from $19^{40n}$.
Here $p$ counts steps after the first $h+n$ and the last column
counts steps after that merger until the first visit to one.

| $n$ | Root | Marked origins | $v$ | $p$ | Remaining steps |
| ---: | ---: | --- | ---: | ---: | ---: |
| 4 | 5 | 7, 9, 15 | $19^{160}+9$ | 672 | 3013 |
| 6 | 11 | 39, 57, 59 | $19^{240}+1$ | 1268 | 3630 |

The program recovers the marked sites and both clocks by odd
iteration. It checks the root replacement and residues, then
tests every shift from $-2^n$ through $2^n$ by shortcut iteration.
It compares the adjusted counts across the entire family and
the actual counts within each interval. The two lifts of 57 and
59 retain their spacing, while those of 7 and 9 lose it.

The first visit and the exclusion of early sites for missing
odd left neighbors are tested through the indicated deadline,
including all 24 and 95 such neighbors in the respective
examples. The protected sites exceed two, so the future
cycle cannot visit them. These are finite tests of the formulas.
They do not test an escaping orbit, the asymptotic boundary
bound, or the uniform existence theorem used in Section 4.
