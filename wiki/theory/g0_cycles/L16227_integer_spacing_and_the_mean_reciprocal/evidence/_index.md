---
name: theory/g0_cycles/L16227_integer_spacing_and_the_mean_reciprocal/evidence
desc: |
  Test the strict inequalities in the count and
  group sample windows by gaps and final height.
tags: []
sources: []
created: 2026-12-28T02:49:54Z
updated: 2026-12-28T02:49:54Z
---

# theory/g0_cycles/L16227_integer_spacing_and_the_mean_reciprocal/evidence

[[theory/g0_cycles/L16227_integer_spacing_and_the_mean_reciprocal/_index|..]]

[[theory/g0_cycles/L16227_integer_spacing_and_the_mean_reciprocal/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L16227_integer_spacing_and_the_mean_reciprocal/evidence/main.py
~~~

Allow one second. Rational comparisons cover the two
endpoints, the chord average, and the exponent margin.
At four choices of the lower bound the program checks
the possible carries, the terminal residues, and the
maximum number of distinct terminals per path.

The limits require the [[theory/g0_cycles/L16227_integer_spacing_and_the_mean_reciprocal/_proof|proof]].
