---
name: research/g0_cycles/odd_prime_support/evidence
title: Finite checks for the six-site bound
desc: |
  Check the small prime candidates, the eight Pell deficits
  and the bounds for ten corrections on six odd sites.
tags: []
sources: []
created: 2026-12-24T04:33:47Z
updated: 2026-12-24T04:33:47Z
---

# Finite checks for the six-site bound

[[research/g0_cycles/odd_prime_support/_index|..]]

[[research/g0_cycles/odd_prime_support/evidence/main.py|main.py]]: ...

***

Run from the repository root. Both modes take about a second
and use the same exact integer checks.

~~~sh
uv run --no-sync python wiki/research/g0_cycles/odd_prime_support/evidence/main.py
uv run --no-sync python wiki/research/g0_cycles/odd_prime_support/evidence/main.py --quick
~~~

The [[research/g0_cycles/odd_prime_support/six_sites|six-site argument]]
uses the order condition to restrict the primes from $5$ through $23$
that can occur at a new Pell index above one. The program checks
these candidates, recomputes the eight deficit totals and compares
each with the period bound.

The four cumulative gaps run over all four-element subsets of
$\{1,\ldots,38\}$. For each of the $73815$ choices the program
forms all ten corrections. It removes every prime below $128$ from
each correction, counting each prime at least $29$ once. For the
remaining factor $u$, its bit length gives $\lfloor\log_{128}u\rfloor$.
The sum of the ten bounds is at most $s-2$ for gap sum $s$.

For $s\ge39$ the program checks the numerical product comparisons.
The proof supplies the extension to all larger sums and the reduction
from a cycle to these inequalities. The program uses the period
bound from L14485 without repeating its descent checks.
