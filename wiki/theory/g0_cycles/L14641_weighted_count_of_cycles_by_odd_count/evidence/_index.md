---
name: theory/g0_cycles/L14641_weighted_count_of_cycles_by_odd_count/evidence
desc: |
  Exact checks of the constants 0.688, 8169, 57 and 0.49627, and a test
  of the chain from the margin bounds to the counts on every odd count up
  to 20000.
tags: []
sources: []
created: 2026-12-24T10:01:13Z
updated: 2026-12-24T10:17:23Z
---

# theory/g0_cycles/L14641_weighted_count_of_cycles_by_odd_count/evidence

[[theory/g0_cycles/L14641_weighted_count_of_cycles_by_odd_count/_index|..]]

[[theory/g0_cycles/L14641_weighted_count_of_cycles_by_odd_count/evidence/main.py|main.py]]: ...

***

Run from the repository root.

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L14641_weighted_count_of_cycles_by_odd_count/evidence/main.py
~~~

The full run takes about 6 seconds and `--quick`, which stops the odd
counts at 5000, about 2. Only the repository checker, its exact
logarithm enclosure and the Python standard library are needed.

The program bounds $\ln2$ above by $0.69315$, by a partial sum of the
exponential series that exceeds 2, and checks the products that give
the constants of clauses (a) and (b) of the
[[theory/g0_cycles/L14641_weighted_count_of_cycles_by_odd_count/_proof|proof]].
With an enclosure of $\log_2 3$ of width $2^{-200}$ it checks, for every
odd count $K$ up to 20000, that $\lceil K\log_2 3\rceil$ is the bit
length of $3^K$, that $\eta(K)$ exceeds $1/(8230K)$ and $1/(57K)$, and
that $0.99254$ divided by the least margin up to $X$ is below each of
the three count bounds of clause (b) at every $X$ in the range. As a
control it finds the odd counts in the range with $\eta(K)<1/K$: exactly
1, 3, 5, 17, 41, 306 and 15601, so the linear bounds cannot be improved
in order by this method.

All comparisons use integers and exact fractions. No nontrivial integer
cycle is known, so $N_K$ is not tested. The inputs L13505 (b), its
Corollary 6.2 and L13628 are taken as stated; the program tests the
margin bounds only on small odd counts and does not rerun their
certificates. On those odd counts $\eta(K)$ lies far above
$1/(8230K)$, so the test of that bound would also pass with a much
smaller constant in place of 8230: it is a consistency check of the
chain, not a test of the constant, which comes from Corollary 6.2 of
L13505 over the whole range $K\le2^{8192}$.
