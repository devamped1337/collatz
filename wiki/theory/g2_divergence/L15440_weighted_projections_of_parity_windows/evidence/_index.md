---
name: theory/g2_divergence/L15440_weighted_projections_of_parity_windows/evidence
desc: |
  Rational enclosures for the gain and elimination bounds.
  Finite examples compare weighted and ordinary shift counts,
  separate the two directions of the four-point projection,
  and test translation with corrections and signed odd offsets.
tags: []
sources: []
created: 2026-12-26T08:08:47Z
updated: 2026-12-26T08:37:50Z
---

# theory/g2_divergence/L15440_weighted_projections_of_parity_windows/evidence

[[theory/g2_divergence/L15440_weighted_projections_of_parity_windows/_index|..]]

[[theory/g2_divergence/L15440_weighted_projections_of_parity_windows/evidence/main.py|main.py]]: ...

***

From the repository root run either command.

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L15440_weighted_projections_of_parity_windows/evidence/main.py
uv run --no-sync python wiki/theory/g2_divergence/L15440_weighted_projections_of_parity_windows/evidence/main.py --quick
~~~

Allow a few seconds for the full run. Both modes use the
standard library and the repository's evidence helpers.
Both check the signs, cuts, bundle sizes, ten rational
enclosures and final strict comparison of the
[[theory/g2_divergence/L15440_weighted_projections_of_parity_windows/_proof|proof]]
using the odd logarithm series of Section 6. In particular
they use $0.905947$ in both preliminary gain bounds. The
remaining checks are exact finite examples.

* **Weighted fibers.** For each width $l$ from three to six
  (through four in quick mode), take $D=2^l$. Use the exact
  increment $DT^l x-3^j x$ at fixed odd count $j$ as the
  second symbol coordinate. Enumerate $0\le x<D^2$ and
  $0\le b<D$. Follow $x,x+b$ for two windows of width $l$.
  Require equal odd counts in each window and group by both
  counts and $b$. Sum over distinct two-window shifts, using
  the local conditional weights from all $D$ residues. Every
  sum is at most one. Some groups have multiple shifts. This
  exercises forward summation with the starting integer
  difference prescribed.
* **Corners.** For widths four to eight (through five in
  quick mode), group residues by the odd count and use
  $\lfloor4(DT^l x-3^j x)/3^j\rfloor$ as the rounded
  coordinate. Two horizontal pairs of one full shift give
  a base and a vertical residue shift. Compare their count
  to the residue parallelograms found by enumerating triples.
  Test both inequalities in (8), with cases of strictness
  for each at every tested width.
* **Class translation.** Test (15) at $N=8$ (four in quick
  mode) with $q=-5,-3,1,3,7$, all $0\le r<|q|$ and
  $-2^N\le t<2^N$. Use both signs of a schedule with
  $c_i=(-1)^i(2^{70}+i+1)$ at $i$ divisible by three and
  zero elsewhere. Check the entire parity word and the
  endpoint identity using the exact rational shift.

These examples do not establish the asymptotic bounds or
the Subspace Theorem step. The three large integer vectors
are separate inputs from
[[theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/evidence/_index|L14098]].
