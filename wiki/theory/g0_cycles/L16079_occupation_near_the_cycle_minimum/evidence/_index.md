---
name: theory/g0_cycles/L16079_occupation_near_the_cycle_minimum/evidence
desc: |
  Certify both occupation rows and the integral bounding
  reciprocal heights. Check the two signs of the level on
  short binary carry lists.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g0_cycles/L16079_occupation_near_the_cycle_minimum/evidence

[[theory/g0_cycles/L16079_occupation_near_the_cycle_minimum/_index|..]]

[[theory/g0_cycles/L16079_occupation_near_the_cycle_minimum/evidence/main.py|main.py]]: ...

***

Run from the repository root in its Python environment.

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L16079_occupation_near_the_cycle_minimum/evidence/main.py
uv run --no-sync python wiki/theory/g0_cycles/L16079_occupation_near_the_cycle_minimum/evidence/main.py --quick
~~~

Allow a few seconds. Both modes use integers and rational
bounds. They check the window size and spacing margins, the
trim constants, the four tests at $\log n=2^{24}$, and the
mean and balanced comparisons. For the four-step integral
see Section 5 of the [proof](../_proof.md). The extra cuts
are $4096$ units of $2^{-64}$ to either side of the cuts
computed with the lower bound on $p$. Each resulting
interval is tested for crossings before using the tighter
bound. This works even if an extra cut misses a jump.

For every carry list through length six, four in quick mode,
sum all permitted signed level paths between zero endpoints
and compare with the geometric bound in Section 2. A negative
level can return only if its magnitude is at most the number
of steps left. Also test paths restricted to nonnegative
levels with the other weight.

The integral and arithmetic checks enter the proof. The short
path checks illustrate the counting step. No nontrivial positive
integer cycle is known to test. Neither mode checks the imported
logarithm estimates or the limiting arguments.
