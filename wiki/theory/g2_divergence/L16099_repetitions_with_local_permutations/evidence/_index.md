---
name: theory/g2_divergence/L16099_repetitions_with_local_permutations/evidence
desc: |
  Test the partial sums at block boundaries for signed
  numerators, including common terminals. Check the
  trimming argument on finite binary words.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g2_divergence/L16099_repetitions_with_local_permutations/evidence

[[theory/g2_divergence/L16099_repetitions_with_local_permutations/_index|..]]

[[theory/g2_divergence/L16099_repetitions_with_local_permutations/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L16099_repetitions_with_local_permutations/evidence/main.py
uv run --no-sync python wiki/theory/g2_divergence/L16099_repetitions_with_local_permutations/evidence/main.py --quick
~~~

Allow a few seconds per mode. The [program](main.py) uses
Python integers and the repository harness. At each of
$Q=1,3,5$ the signed starts run from $-2^{l-1}$ through
$2^{l-1}-1$. Compare every unordered pair with the same
odd count and different respective departure numerators
at every date. Cut whenever their odd counts agree, using
each excursion as a permuted interval. Check the bias bound,
the partial sums against the actual numerators, and the last
step at a common terminal.

* Quick mode uses $l=4$ with respectively $25,19,26$ pairs,
  of which $2,3,2$ have a common terminal.
* Full mode uses $l=7$ with $1582,1414,1590$ pairs, of
  which $21,40,19$ have a common terminal.

The program also takes every binary word of length seven
in quick mode or ten in full mode. For every interval with
a strictly earlier occurrence and every earliest representative,
it checks disjointness after trimming both ends of the former
by the width of the latter. There are 346 and 10176 such
tests with nonempty interiors, respectively.

These calculations check finite steps of the proof. They do
not test an infinite trajectory, the Subspace Theorem, or
any asymptotic bound. The numerical contradiction for the
two profiles is the separate
[[theory/g2_divergence/L15470_two_scales_for_first_repetitions/evidence/_index|rational calculation in L15470]].
