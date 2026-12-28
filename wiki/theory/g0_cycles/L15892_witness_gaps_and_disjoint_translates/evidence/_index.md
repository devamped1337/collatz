---
name: theory/g0_cycles/L15892_witness_gaps_and_disjoint_translates/evidence
desc: |
  Enumerate marks and triple differences, test the
  scalar on alternating vectors, and certify the
  kernel costs and gap and translate exponents.
tags: []
sources: []
created: 2026-12-27T02:34:37Z
updated: 2026-12-27T02:34:37Z
---

# theory/g0_cycles/L15892_witness_gaps_and_disjoint_translates/evidence

[[theory/g0_cycles/L15892_witness_gaps_and_disjoint_translates/_index|..]]

[[theory/g0_cycles/L15892_witness_gaps_and_disjoint_translates/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/g0_cycles/L15892_witness_gaps_and_disjoint_translates/evidence/main.py
```
or add `--quick`. Both modes use the repository tools
and Python integer and rational arithmetic. Allow a few
seconds.

For the [[theory/g0_cycles/L15892_witness_gaps_and_disjoint_translates/_proof|proof of L15892]],
both modes test the following finite steps.

* Enumerate the raw marks on a triple with outgoing
  clocks $(2,1,2)$. Halve the carry and check the
  resulting eight letters, all 40 nonzero signed
  differences, and recovery of the mark differences.
* Count the incoming and outgoing degrees in all ten
  edge classes. Check positivity of the matrices and
  the row sums of the probability matrix. Enumerate
  the $3^4$ ordered choices of normalized marks at a
  mismatch, testing the opposite positions whenever
  their signed sum is a nonzero multiple of three.
* Evaluate the triple costs at both endpoints of the
  type bound and all nine combined cost rows of Section 5.
  Use the geometric series enclosure there and directed
  bounds on logarithms and square roots. Evaluate both
  ordinary block costs using the actual interpolated
  parameters. The six rows of the statement are checked
  at $\beta=7/3,3$ for the two affine gap tests and the
  two shape tests, and at three for the diagonal, first
  moment, and rectangle comparisons.

For (9) take $b=1,c=3$ on the binary slice of weight
$a$ for $2\le n\le12$, $1\le a\le\lfloor n/2\rfloor$,
$0\le j\le a$. Evaluate the action on the vector of
$j$ alternating pairs at a support where it is one by
summing directly over all words of weight $a$. Compare
to (9). Quick mode stops at $n=6$.

There is no known nontrivial positive cycle to test.
The program does not establish the kernel bounds,
the asymptotic counts, or the analytic hypothesis.
