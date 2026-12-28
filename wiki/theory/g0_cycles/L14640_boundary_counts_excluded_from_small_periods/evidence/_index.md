---
name: theory/g0_cycles/L14640_boundary_counts_excluded_from_small_periods/evidence
desc: |
  Exact decisions of the criterion for the five rows, failing controls
  just past two of them, and tests of the discrepancy, window and height
  lemmas on every word and rational cycle of length at most 14.
tags: []
sources: []
created: 2026-12-24T10:01:13Z
updated: 2026-12-24T10:17:23Z
---

# theory/g0_cycles/L14640_boundary_counts_excluded_from_small_periods/evidence

[[theory/g0_cycles/L14640_boundary_counts_excluded_from_small_periods/_index|..]]

[[theory/g0_cycles/L14640_boundary_counts_excluded_from_small_periods/evidence/main.py|main.py]]: ...

***

Run from the repository root.

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L14640_boundary_counts_excluded_from_small_periods/evidence/main.py
~~~

The full run takes about a minute and `--quick` about 10 seconds. Only the
repository checker, its exact logarithm enclosure and the Python
standard library are needed.

The program encloses $\log_2 3$ in an interval of width $2^{-200}$ with
rational ends and computes the least totals $A_0$ of the five rows. For
each row it decides the finite criterion of section 5 of the
[[theory/g0_cycles/L14640_boundary_counts_excluded_from_small_periods/_proof|proof]]:
the approximation condition at both ends of the interval for $K/A$, the
inequality on the first dyadic bracket and the condition that makes the
propagation work. It shows that the criterion fails for $d=6$ at
$K_0=12276$ and for $d=14$ at $K_0=2^{17}$, and that a fraction not in
lowest terms is refused.

On every binary word of length at most 14 with $\gcd(A,K)=1$ it checks
the two forms of the boundary count, that the count is even and at least
2, the bound of Lemma 1 for every admissible fraction with $q\le A$ and
every start, and the count of window changes for lengths 1, 2, 3 and 5.
On every rational cycle of a word of length at most 14 with $2^A>3^K$ it
checks the height bound of section 3 from the least element, and that
equality occurs at some phase. With `--quick` these tests stop at
length 12.

All comparisons use integers and exact fractions. No nontrivial integer
cycle is known, so the exclusion itself is not tested. The inputs
L13505 (b), L13628 and L46 are taken as stated, and their computations
are not rerun. The tests of Lemma 1 on short words are consistency
checks: on those words the bound would also hold with half its
discrepancy term, so they confirm the lemma there but do not show that
its constant is needed. The rows rest on the written proof of the
lemma, not on these tests.
