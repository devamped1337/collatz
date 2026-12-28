---
name: theory/g0_cycles/L15572_repeated_factors_after_unit_displacements/evidence
desc: |
  Check the repeat criterion on all small admissible words,
  recover the signed rational laps and test the constants for
  the logarithmic block, translates and residue classes.
created: 2026-12-26T19:40:52Z
updated: 2026-12-26T19:40:52Z
---

# theory/g0_cycles/L15572_repeated_factors_after_unit_displacements/evidence

[[theory/g0_cycles/L15572_repeated_factors_after_unit_displacements/_index|..]]

[[theory/g0_cycles/L15572_repeated_factors_after_unit_displacements/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L15572_repeated_factors_after_unit_displacements/evidence/main.py
uv run --no-sync python wiki/theory/g0_cycles/L15572_repeated_factors_after_unit_displacements/evidence/main.py --quick
~~~

Allow a few seconds per mode. The program uses Python integers,
fractions and the shared tools package.

For $B=2$, take $5\le p\le10$ in full mode and $5\le p\le8$
in quick mode. For every $p<S<2p$ the program tries every
internal block position and every set of allowed indices.
Before filtering, it checks the spacing criterion and its
size bound from Section 7 for every window length and every
threshold up to the window size. It then discards zero gaps
and nonprimitive lists. At each
$1\le k<p-B$ it groups the lists by the base gaps and the
positions moved. It checks that these data determine the list,
counts their incidences and tests all $0\le r\le k+1$ in
[[theory/g0_cycles/L15572_repeated_factors_after_unit_displacements/_proof|the repeat criterion (2)]].
Full mode retains 1,248 words with 272 successful tests of
the strict hypothesis for the negative sign and 761 for the
positive sign. Quick mode gives 270, 39 and 64 respectively.

Larger examples take $p=2003$ in full mode and $p=1009$ in
quick mode. The two integers $S$ bracketing $p\log_2 3$ give
opposite signs. For each sign the program tests sixteen words.

- Use $B=\lfloor9.7\log_2(2p)\rfloor$ and put the excess
  length of the block in its first gap. Move the first
  $\lfloor p/50\rfloor$ eligible positions with base gap two
  after the block. Use $k=\lfloor7\log_2(2p)\rfloor$.
- Use $B=\lfloor\sqrt p\rfloor$, a balanced initial block and
  $k=\lfloor37B/100\rfloor$. Move $\lfloor5.04995B\rfloor$
  separated triples. Check the incidence bound and list counts
  for zero or one triple. Separately, for each $1\le m\le14$,
  move all positions after the block with base gap two in
  class zero modulo $\lfloor B/m\rfloor$. Check the finite
  list count from Section 5 of the proof.

Both modes also use $S=\lceil p\log_2 3\rceil$ and an initial
block of $B=\lfloor\sqrt p\rfloor$ gaps sorted with ones first.

- At $p=1600$, $k=15$, place $196$ intervals of length four or
  five, starting at the first legal index at or after $41+7j$
  for $0\le j<196$ with separation. The respective denominators
  have $2528$ and $2532$ bits. The first repeated lists each span
  $24$ binary positions. Greedy placement also realizes $208$
  intervals of length four and a mixed example with $167$
  displacements in $40$ intervals.
- At $p=2500$, $k=19$, take triples starting at all eligible
  indices congruent to two modulo five. There are $861$
  displacements, $3962$ denominator bits and a first repeat
  spanning $29$ binary positions. At $p=3600$, $k=16$, take
  pairs starting in class two for $m=15,16$. In all three
  combs the program checks the subset bound for eligible ends
  for each base list. These lengths are finite examples.

For every retained word the program reconstructs the signed
numerators over the reduced denominator $Q$ and checks the
exact gaps, period and discrepancy. It compares later copies
of each factor with the first copy by testing the valuation at two of
the numerator difference. Where a repeat occurs it checks (1)
by rounding $\log_2(Q^6u^{31})$ down. All larger examples have
a repeat at the chosen length.

The entropy inequality, gain, both single-shape thresholds,
six group maxima and the six-slot estimate use exact powers
and fractions. The limiting estimates and the guarantee of
repeats for all sufficiently large periods are proved on paper.
