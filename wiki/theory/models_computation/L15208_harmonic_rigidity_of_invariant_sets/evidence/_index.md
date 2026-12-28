---
name: theory/models_computation/L15208_harmonic_rigidity_of_invariant_sets/evidence
desc: |
  Exact checks of the cells, the drops, the dilation bound on the
  basins of 3x-1, 3x+5, 3x+7 and 3x+23, block sums of losses for
  3x-1, the periodic instances, the identity behind clause (c), and
  the examples.
tags: []
sources: []
created: 2026-12-24T23:38:08Z
updated: 2026-12-24T23:38:08Z
---

# theory/models_computation/L15208_harmonic_rigidity_of_invariant_sets/evidence

[[theory/models_computation/L15208_harmonic_rigidity_of_invariant_sets/_index|..]]

[[theory/models_computation/L15208_harmonic_rigidity_of_invariant_sets/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/L15208_harmonic_rigidity_of_invariant_sets/evidence/main.py
~~~

Allow one minute. With `--quick` the ranges are shorter and the run
takes a few seconds. The checks use Python integers and fractions.
Floating point is used only to print block sums of losses; no check
reads the printed values.

**Cells and offsets.** At seeded random rational points, for
$q\in\{1,3,5,7,23\}$, both signs and five multipliers, each cell splits
into the cells of $2y$ and $2y+\varepsilon q$ as in display (2) of the
[[theory/models_computation/L15208_harmonic_rigidity_of_invariant_sets/_proof|proof]].
The translation by $q2^{-h}$ moves the cell of $y$ to that of $y+q$, as
in display (6). The dilation by $a$ has the offsets $0\le k<a$ of
display (7), and each of them occurs.

**Basins.** For $3x+d$ with $d\in\{-1,5,7,23\}$ every start of the
table is followed to its cycle; no label is guessed. The program checks
the list of cycles, the relations (A1) and (A2), and, for each basin,
the pointwise bound (8) with the exact path in place of the range of
$j$, for every $k$ and every $y$ with $4q+4\le y<2^{16}$. The indicator of
$\{1,2,4\}$ modulo 7, which breaks (A2) for $a=3$, breaks the bound.
For the basins of 1 under $3x-1$ and $3x+5$ the falling half cells of
one level are counted and equal the losses.

**Block sums for $3x-1$.** For each of the basins of 1, 5 and 17 and
$12\le h\le15$ the sum of $1/n$ over the $n\in[2^h,2^{h+1})$ in the
basin with $2n-1$ outside it is strictly between $3/50$ and $2/25$.
Both modes check this with integer bounds: each $2^{64}/n$ is rounded
down for the lower bound and up for the upper bound.

**Periodic instances.** For seven moduli $q$, the multipliers
$3,5,6,7,9,10,12$ prime to $q$, both signs, five values of $s$ and
every odd period below 100, a union-find computes the periodic
functions with (A1), (A2) and no loss. For a function of odd period
$P$ a finite loss sum means no loss at all, since whether $n$ is a loss
depends only on $n$ modulo $P$. Then
$n\mapsto2n+\varepsilon q$ maps its support in $\mathbb Z/P$ into
itself, so onto itself. The program
finds in each case exactly the functions of $n\bmod\gcd(P,q)$ that are
constant on the orbits of 2 and $a$, as (a) and (b) require.

**Clause (c).** For periodic and seeded random labels with (A1) the
difference of the two sums is compared, in fractions, with
$-2(S(2X)-S(X))$ and with the error terms of the proof.

**Examples.** Both examples of (d) are checked on a finite range, with
the count of losses and of changes at distance $q$ in each block. For a
power of 2 as multiplier a block has at most $q$ losses and at most
$2q$ changes. For the powers of 2 each block $[2^h,2^{h+1})$ with
$h\ge1$ has one loss and two changes. The function that is 1
on the integers prime to 3 satisfies (A1) and (A2) for $a=5$, $q=1$,
$s=4$, and its losses are the class of 1 modulo 3. So (A1) and (A2)
alone do not give (a).

**Not checked.** The convergence along the scales, the irrational
rotation and the density statements of (a) and (e) are limits. No
finite run tests them, and they rest on the proof.
