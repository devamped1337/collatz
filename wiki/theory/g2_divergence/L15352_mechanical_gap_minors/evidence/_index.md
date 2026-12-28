---
name: theory/g2_divergence/L15352_mechanical_gap_minors/evidence
desc: |
  Exact minors on rational grids, a finite slope test, rotation
  spacings, and the first failure of balance on ordinary odd starts.
created: 2026-12-26T05:03:22Z
updated: 2026-12-26T05:03:22Z
---

# theory/g2_divergence/L15352_mechanical_gap_minors/evidence

[[theory/g2_divergence/L15352_mechanical_gap_minors/_index|..]]

[[theory/g2_divergence/L15352_mechanical_gap_minors/evidence/main.py|main.py]]: ...

***

Run from the repository root.

```sh
uv run --no-sync python wiki/theory/g2_divergence/L15352_mechanical_gap_minors/evidence/main.py
uv run --no-sync python wiki/theory/g2_divergence/L15352_mechanical_gap_minors/evidence/main.py --quick
```

Allow a few seconds of CPU time in full mode and about one
second in quick mode. Both use the repository evidence harness,
Python integers, and exact fractions. They check the following
finite parts of [[theory/g2_divergence/L15352_mechanical_gap_minors/_proof|the proof]].

* Expand 68,250 determinants by permutations. Use order 1
  through 4, row and column subsets of $0,\ldots,4$,
  $(a,b)=(1,1),(3,2),(2,4)$, and all pairs of slopes and
  phases with common grid denominator 1 through 6.
* Compare the two-row determinants with the slope interval
  and reconstruct the floor representation for increments
  in $\{0,1,2\}$ through length 7.
* Test the three spacing bounds on reduced rational rotations
  of denominator 3 through 64 before the first zero remainder.
  Compare the growth and ratio constants by integer arithmetic.

The ordinary scan recomputes the first offending prefix length
at every odd integer from 3 through 999999, or through 9999
with `--quick`. As each new gap arrives, the program compares
the newest sum at each width against the extremes of all
earlier sums of that width. It checks the cutoff separately
at each start and compares the successive strict records to
those in the working note. In full mode there are 14 records.
The maximum first failure is at gap 24, first attained by
559785. The common theorem bound in this range is 97 gaps.

The finite checks do not establish the all-order formula,
the general witness bound, or the infinite rotation argument.
Those conclusions use the proof alone.
