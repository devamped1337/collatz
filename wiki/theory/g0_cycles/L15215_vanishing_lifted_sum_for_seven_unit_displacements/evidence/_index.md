---
name: theory/g0_cycles/L15215_vanishing_lifted_sum_for_seven_unit_displacements/evidence
desc: |
  Recompute the vanishing gap integer at (11,18) and along the
  family (8+3n,13+5n), find every list with q=1 among the lists
  with entries in {-1,0,1} to k=18 and with three unit changes to
  k=30, and sweep every gap directly in the smaller ranges.
tags: []
sources: []
created: 2026-12-24T23:38:08Z
updated: 2026-12-24T23:38:08Z
---

# theory/g0_cycles/L15215_vanishing_lifted_sum_for_seven_unit_displacements/evidence

[[theory/g0_cycles/L15215_vanishing_lifted_sum_for_seven_unit_displacements/_index|..]]

[[theory/g0_cycles/L15215_vanishing_lifted_sum_for_seven_unit_displacements/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
nice -n 19 uv run --no-sync python \
    wiki/theory/g0_cycles/L15215_vanishing_lifted_sum_for_seven_unit_displacements/evidence/main.py
```

The full run takes about half a minute of processor time and the
`--quick` run a few seconds; a loaded machine takes longer. The
program uses the standard library and the shared checker, with Python
integers and `fractions.Fraction` throughout.
It computes $B_t$, the marks and $M$ from the definitions of
[[theory/g0_cycles/L15013_sums_of_consecutive_gaps/_index|L15013]],
with $c=4$ and $h\ell\equiv1\pmod k$.

What is checked:

- At $(11,18)$: $D$, $h$, $b$, $\nu$, every $B_t$, every intermark
  distance with its $M$ as a multiple of $D$, the nine-term sum of
  the [proof](../_proof.md), the gaps, the orbit of $8$, $q=1$, and
  that the size test of L15013 (i) fails at every distance.

- For $1\le n\le60$ ($n\le20$ with `--quick`): each formula of the
  proof of part 1, namely coprimality, $h=k-3$, the floors
  $\lceil5t/3\rceil-1$, the coefficient list, the exponents at the
  largest gap, the vanishing at exactly that gap, the gap list, the
  orbit and the number of zero gaps.

- For the same $n$, each companion list: that it is the shifted list
  of section 7 of the proof, that its gap list is a rotation of the
  one of part 1, and that its orbit closes at $x_0=4$.

- The census of part 3 for $k\le18$ ($k\le14$ with `--quick`). It
  finds every list with entries in $\{-1,0,1\}$ and $q=1$ by
  matching residues of the two halves of the numerator modulo
  $|D|$, compares the count at each pair with the pinned counts,
  and evaluates $M$ at every distance of those lists. The set of
  vanishing distances must equal the six of part 3.

- In both modes, the same census at the single pair $(19,31)$, which
  is outside the statement. Exactly three lists have a vanishing
  $M$, each at one distance $G=11$, and their orbits are rotations of
  one cyclic sequence, twice $8,25,19,29,11,17,13,5$ and once
  $4,13,5$.

- The census of part 4 for $3\le k\le30$ ($k\le16$ with `--quick`):
  every list with three entries $\pm1$, its count against
  $8\binom k3$ per pair, the ten lists with $q=1$ with their gaps and
  returns, and $M$ at every distance of those ten.

- A direct sweep that does not use the reduction by L15013 (i): $M$
  at every distance of every list with entries in $\{-1,0,1\}$ for
  $3\le k\le10$ and at $(11,18)$ (3,856,839 distances), and of every
  list with three unit changes for $5\le k\le16$ (807,024 distances).
  With `--quick` the ranges are $k\le8$ (215,484) and
  $5\le k\le10$ (59,632). The sweep also recounts the lists with
  $q=1$ directly and compares them with the census.

Any change in a coefficient, an exponent, a vanishing distance or a
count turns a check red. The reduction of the censuses to the lists
with $q=1$, the general $n$ of part 1 and of the companion lists, and
the classical identity of the cycle through $-17$ are proved on the
[proof page](../_proof.md); the program tests the formulas for general
$n$ only at the stated $n$.
