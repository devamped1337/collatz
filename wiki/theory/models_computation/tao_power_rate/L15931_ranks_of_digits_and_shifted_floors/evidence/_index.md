---
name: theory/models_computation/tao_power_rate/L15931_ranks_of_digits_and_shifted_floors/evidence
desc: |
  Check a finite test at base 3/2, rank in an example
  at base 5/2 and the valuation of each offset difference
  among the retained columns.
tags: []
sources: []
created: 2026-12-27T09:59:25Z
updated: 2026-12-27T09:59:25Z
---

# theory/models_computation/tao_power_rate/L15931_ranks_of_digits_and_shifted_floors/evidence

[[theory/models_computation/tao_power_rate/L15931_ranks_of_digits_and_shifted_floors/_index|..]]

[[theory/models_computation/tao_power_rate/L15931_ranks_of_digits_and_shifted_floors/evidence/main.py|main.py]]: ...

***

From the repository root run either command with Python
and the shared tools. Both checks take under a second.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15931_ranks_of_digits_and_shifted_floors/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15931_ranks_of_digits_and_shifted_floors/evidence/main.py --quick
~~~

The examples come from the working text behind
[[theory/models_computation/tao_power_rate/L15931_ranks_of_digits_and_shifted_floors/_index|L15931]].
The program uses integers and exact fractions. A full
column rank calculation modulo the prime 1009 exhibits
a nonzero minor over the rationals.

At base $3/2$ start with $g_0=9850069454682037$ and iterate
the ceiling map through date 136, or 124 in quick mode.
Take $\xi$ equal to the last floor divided by the matching
power of the base. Check every floor and remainder directly.
For $h=101,K=23,M=6$ check (2) by integer powers, both
inequalities (1) on the enlarged width, and rank 23.
The full check also gives rank 55 on the square from the
first 109 digits. These tests use finite prefixes only.

At base $5/2$ use the infinite example in the statement.
Take 14 floors from date eight, or eight in quick mode.
Factor each floor plus one by trial division. The matrix
on all those columns at primes other than two and five
has full column rank. For both shifts zero and one,
check the accumulated offset identity, then (5) of the
[[theory/models_computation/tao_power_rate/L15931_ranks_of_digits_and_shifted_floors/_proof|proof]]
on every pair of retained columns. The example lengths
are fixed separately from the asymptotic choice of $W$.

These computations check the examples and arithmetic
conventions. Neither proof depends on them.
