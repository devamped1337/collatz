---
name: theory/g0_cycles/L14642_no_cycle_in_a_narrow_strip/evidence
desc: |
  Exact tests of log2(X/z) < Omega and log2(X/z) < W on integer cycles
  of 3x + q and rational cycles of 3x + 1, the constant log2(12/5) > 5/4,
  and controls for 3x - 1 and for a rational cycle in a narrow strip.
tags: []
sources: []
created: 2026-12-24T10:01:13Z
updated: 2026-12-26T04:14:58Z
---

# theory/g0_cycles/L14642_no_cycle_in_a_narrow_strip/evidence

[[theory/g0_cycles/L14642_no_cycle_in_a_narrow_strip/_index|..]]

[[theory/g0_cycles/L14642_no_cycle_in_a_narrow_strip/evidence/main.py|main.py]]: ...

***

Run from the repository root.

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L14642_no_cycle_in_a_narrow_strip/evidence/main.py
~~~

The full run takes under a minute and `--quick` about a second. Only the
repository checker and the Python standard library are needed.

The program follows the odd map $x\mapsto(3x+q)/2^a$ from each
positive odd start below 2000 for positive odd $q<200$, stopping
at a repetition or a value above $10^9$. It also builds the
positive rational cycle of $3x+1$ for every clock word with
$K\le7$, $A\le14$, and $2^A>3^K$. On each cycle found it checks
sections 2 and 3 of the
[[theory/g0_cycles/L14642_no_cycle_in_a_narrow_strip/_proof|proof]]
at the phases of the greatest and least elements. One comparison
covers both clauses, since with the cycle cut at $z$ the bounds
$h_c-h_0+\eta$ and $h_c-h_K$ are the same number. With `--quick` the
ranges are $q<60$, starts below 500, $K\le5$ and $A\le11$.

It checks $(12/5)^4>2^5$. For $3x+1$ it finds only the cycle through
1, whose $\Omega$ is below $11/10$, which is why the trivial cycle is
excluded in the statement. As controls it shows that the $3x-1$ cycles
through 1, 5 and 17 have $\Omega<\log_2(X/z)$, and that the rational
cycle of $3x+1$ with clocks $(2,1,2,1,2)$ has denominator 13, spread
below $12/5$, $\Omega<11/10$ and $W\le5/4$.

Every comparison of a logarithm is decided exactly as a comparison of
$2^r3^s$ with a rational. The program does not test L2439, which is
taken as stated, and it tests no nontrivial integer cycle of $3x+1$,
since none is known.
