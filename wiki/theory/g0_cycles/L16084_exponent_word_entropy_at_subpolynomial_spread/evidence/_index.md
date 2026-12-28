---
name: theory/g0_cycles/L16084_exponent_word_entropy_at_subpolynomial_spread/evidence
desc: |
  Check modular carries on positive odd paths, the two
  estimates for pairs of graph edges, and concavity of
  word entropy by exact integer products.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g0_cycles/L16084_exponent_word_entropy_at_subpolynomial_spread/evidence

[[theory/g0_cycles/L16084_exponent_word_entropy_at_subpolynomial_spread/_index|..]]

[[theory/g0_cycles/L16084_exponent_word_entropy_at_subpolynomial_spread/evidence/main.py|main.py]]: ...

***

From the repository root run
```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L16084_exponent_word_entropy_at_subpolynomial_spread/evidence/main.py
```
or add `--quick`. Both modes use Python integers and
the repository harness. Allow a few seconds.

For Sections 1 and 3 of the [proof](../_proof.md)
run twelve odd steps from every positive odd start
through $255$, or eight through $63$ in quick mode.
Set the common shift to the path length. For each
nonempty interior piece with at least one date on
either side, compute the integer carry in chronological
order. Compare its contribution and the sum over
all other dates with the terminal label modulo $3^n$.
The clock comes from bit lengths of powers of three.

For Section 4 take every nonempty simple bipartite
graph with $s=3$ vertices on each side ($s=2$ in
quick mode), in both orientations. Give edge $(u,v)$
terminal label $su+v$ with indices starting at zero.
Use left carries $ju$ on pieces $1\le j\le k$,
$k=2,3$. These linear carries make a single difference
determine the list. Test every degree class. Count
pairs sharing a right vertex directly and check the
Cauchy–Schwarz lower bound before dropping the diagonal
term. For the upper bound check both multiplicities
and the combined inequality raised to the $k$th power,
using the actual largest multiplicity of a nonzero
terminal difference on the entire graph.

For Section 5 take every word on $\{1,2\}$ of length
eight (five in quick mode) with the uniform cyclic law.
If the counts of words of length $\ell$ are $c_i$ and
the period used for sampling is $n$, then
$nH_\ell=n\log_2 n-\log_2\prod_i c_i^{c_i}$.
Use the products to check monotonicity and concavity
through length $n$.

These are finite tests of proof steps. No nontrivial
positive integer cycle is known here. The tests do
not establish the two imported estimates, the cubic
ceiling, the asymptotic cardinality bound, or its
entropy consequences.
