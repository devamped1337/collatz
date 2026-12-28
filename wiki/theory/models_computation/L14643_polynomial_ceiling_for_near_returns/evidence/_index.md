---
name: theory/models_computation/L14643_polynomial_ceiling_for_near_returns/evidence
desc: |
  A scan showing that 3x + 1 has no near-return with 2 <= m < 10^6, and
  exact tests of the steps of the ceiling on the near-returns of 3x + q.
tags: []
sources: []
created: 2026-12-24T10:01:13Z
updated: 2026-12-24T10:17:23Z
---

# theory/models_computation/L14643_polynomial_ceiling_for_near_returns/evidence

[[theory/models_computation/L14643_polynomial_ceiling_for_near_returns/_index|..]]

[[theory/models_computation/L14643_polynomial_ceiling_for_near_returns/evidence/main.py|main.py]]: ...

***

Run from the repository root.

~~~sh
uv run --no-sync python wiki/theory/models_computation/L14643_polynomial_ceiling_for_near_returns/evidence/main.py
~~~

The full run takes about 4 seconds and `--quick` about 1. Only the
repository checker, its coefficient stopping time helper and the Python
standard library are needed.

For every start below $10^6$ the program computes $\chi(m)$, checks that
every iterate before $\chi(m)$ exceeds $m$, and finds no near-return
other than the start 1; its $\chi$ agrees with the repository helper
below $10^4$. For odd $q$ from 3 to 99 the map $3x+q$ has near-returns,
and on each one found from a start below 20000 coprime to $q$ the
program checks the steps of section 2 of the
[[theory/models_computation/L14643_polynomial_ceiling_for_near_returns/_proof|proof]]
with $1/(3m)$ replaced by $q/(3m)$: the iterates before $\chi$ exceed
$m$, $a\ge1$, $3^a<2^k$, $2^k(3m)^a\le3^a(3m+q)^a$, and the
resulting ceiling $3^6m^6<q^62^{318}a^{31}$. With `--quick` the ranges
are $10^5$ and 4000.

All comparisons are exact integer or rational comparisons. The
program does not test L13505 (b), which is taken as stated, and the
ceiling is far above every start it reaches, so the scan for $3x+1$ is
a consistency check, not a test of the bound. The test of the ceiling
$3^6m^6<q^62^{318}a^{31}$ on the near-returns of $3x+q$ is a
consistency check too: on the starts it reaches it would also pass with
$2^{18}$ in place of $2^{318}$, so it does not test that constant.
