---
name: theory/models_computation/L14630_generating_series_of_invariants_are_not_mahler/evidence
desc: |
  Exact linear algebra excludes every Mahler equation of order at most
  3 and degree at most 100 in bases 2 and 3 for the three basins of
  3x-1. The Thue-Morse series and a constant invariant are controls.
tags: []
sources: []
created: 2026-12-24T09:54:55Z
updated: 2026-12-24T09:55:28Z
---

# theory/models_computation/L14630_generating_series_of_invariants_are_not_mahler/evidence

[[theory/models_computation/L14630_generating_series_of_invariants_are_not_mahler/_index|..]]

[[theory/models_computation/L14630_generating_series_of_invariants_are_not_mahler/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/L14630_generating_series_of_invariants_are_not_mahler/evidence/main.py
~~~

Allow ten seconds. With `--quick` the order is at most 2, the degree
at most 40 and the series are cut at 8192. The program uses Python
integers and the repository checker and needs no external data. It
checks:

* that every start below 32768 under $3x-1$ enters the cycle of 1, 5
  or 17, and that the three indicators are invariant on this range;
* for each indicator series $F$ and each base $b=2,3$, that no
  polynomials $Q,P_0,\ldots,P_3$ of degree at most 100, not all zero,
  over any field of characteristic zero satisfy
  $Q(z)+\sum_iP_i(z)F(z^{b^i})=0$. The coefficients below 32768 of the
  505 series $z^j$ and $z^jF(z^{b^i})$ form an integer matrix. Its
  rank modulo 2 is 505, so it has an odd maximal minor and full rank
  in characteristic zero;
* the controls: the Thue-Morse series satisfies an inhomogeneous
  equation in base 2 and the homogeneous equation that the proof makes
  from it on all coefficients below 32768. The rank modulo 2 is not
  full for this series in base 2 or for $z/(1-z)$ in either base.

This tests clauses (a), (b) and (d) for equations of small order and
degree only. The claim excludes all orders and degrees through
published theorems, which the program does not test. No nonempty
invariant set of $3x+1$ that misses 1 is known, so clause (c) has no
instance to test.
