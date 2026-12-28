---
name: theory/models_computation/L14628_odd_base_automatic_invariants_are_constant/evidence
desc: |
  Complete enumeration of the binary offsets through level 10 for six
  multipliers and both signs, the periodic invariant of offset 5, and
  364 pairwise different ternary sections of one basin of 3x-1.
tags: []
sources: []
created: 2026-12-24T09:52:49Z
updated: 2026-12-24T09:55:28Z
---

# theory/models_computation/L14628_odd_base_automatic_invariants_are_constant/evidence

[[theory/models_computation/L14628_odd_base_automatic_invariants_are_constant/_index|..]]

[[theory/models_computation/L14628_odd_base_automatic_invariants_are_constant/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/L14628_odd_base_automatic_invariants_are_constant/evidence/main.py
~~~

Allow ten seconds. With `--quick` the binary level stops at 7 and the
ternary level at 4. The program uses Python integers and the
repository checker and needs no external data. It checks:

* clause (a) at every $0\le s<2^a$, $a\le10$, for the multipliers
  3, 5, 7, 9, 15 and 21, both signs and four values of $n$, by
  following the orbits;
* the control at multiplier 3 and offset 5: divisibility by 5 is
  invariant, it has five ternary sections, and the bound $r<p^k$
  fails;
* the control at $3x-1$: the indicator of the starts that enter the
  cycle of 5 is invariant on the range used, and its 364 ternary
  sections of level at most 5 already differ on $0\le n<1000$.

The last check is a lower bound for a kernel that clause (b) says is
infinite. It does not prove that, and no check tests Cobham's theorem
or L5052. No nonconstant invariant of $3x+1$ is known, so clause (b)
is not tested on that map.
