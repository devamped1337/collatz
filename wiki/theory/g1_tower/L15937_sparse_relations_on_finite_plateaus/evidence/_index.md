---
name: theory/g1_tower/L15937_sparse_relations_on_finite_plateaus/evidence
desc: |
  Compare the window formula to actual integer paths.
  Count vanishing pairs, test several lengths on one
  longer path and realize both initial blocks to powers
  of two.
tags: []
sources: []
created: 2026-12-27T07:43:02Z
updated: 2026-12-27T07:43:02Z
---

# theory/g1_tower/L15937_sparse_relations_on_finite_plateaus/evidence

[[theory/g1_tower/L15937_sparse_relations_on_finite_plateaus/_index|..]]

[[theory/g1_tower/L15937_sparse_relations_on_finite_plateaus/evidence/main.py|main.py]]: ...

***

Run from the repository root with Python and the shared
tools. Both modes use exact integers and take a few seconds.

~~~sh
uv run --no-sync python wiki/theory/g1_tower/L15937_sparse_relations_on_finite_plateaus/evidence/main.py
uv run --no-sync python wiki/theory/g1_tower/L15937_sparse_relations_on_finite_plateaus/evidence/main.py --quick
~~~

For every letter word at depth nine (eight in quick
mode), lift the seed one binary digit at a time and
check its actual shortcut steps through the next odd
run and first even departure. Compare the heads with
(3) in the
[[theory/g1_tower/L15937_sparse_relations_on_finite_plateaus/_proof|proof]]
for every window length admitting two endpoints.
At every pair count the vanishing sums with first
weight in $\{1,3,3^{d-1}\}$ and second in
$\{-1,-3,2,-3^{d-1}\}$. Check the upper probability
bound and equality for opposite weights.

| Check | Quick | Full |
| --- | ---: | ---: |
| Words | 16 | 256 |
| Length, pair and weights | 120 | 1,008 |
| Vanishing sums across words | 186 | 16,890 |

Both modes also use one path through depths six to
twelve, with all letters zero before twelve and the
parity of the number of set bits of the letter index
at twelve. At that depth test (2) with $p=2$, $H=3$
for all lengths satisfying (1). There are 128,520
tests up to simultaneous sign change.

These path checks only verify finite prefixes. To
test completion separately, take both possible first
blocks at depth six followed by seven odd departures
and an even one. Solve the exponent congruence by
successive lifting modulo powers of three, compute
the positive seed and follow its prescribed steps
to the predicted power of two. The general existence
and asymptotic estimates use the proof.
