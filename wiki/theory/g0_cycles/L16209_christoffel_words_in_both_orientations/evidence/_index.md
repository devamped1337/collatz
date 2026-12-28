---
name: theory/g0_cycles/L16209_christoffel_words_in_both_orientations/evidence
desc: |
  Check the length cutoff, all 18,929 starts in the signed
  graph, the parity laps, and the numbers reaching each cycle
  before leaving the interval.
tags: []
sources: []
created: 2026-12-28T02:49:54Z
updated: 2026-12-28T02:49:54Z
---

# theory/g0_cycles/L16209_christoffel_words_in_both_orientations/evidence

[[theory/g0_cycles/L16209_christoffel_words_in_both_orientations/_index|..]]

[[theory/g0_cycles/L16209_christoffel_words_in_both_orientations/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L16209_christoffel_words_in_both_orientations/evidence/main.py
~~~

Allow a second with the standard repository environment. The
program runs [the signed interval check](../../../../../paper/checks/signed.py)
in a separate interpreter. The calculation uses exact integers.
It checks the inequalities at lengths 25 and 26, reads each
of the five laps from its representative, and verifies the
59-step descent or exit condition on all other sites.
It also counts the five basins in the induced graph.

This proves only the finite assertions. The argument reducing
arbitrary products to the graph and the denominator estimates
are on the [[theory/g0_cycles/L16209_christoffel_words_in_both_orientations/_proof|proof page]].
