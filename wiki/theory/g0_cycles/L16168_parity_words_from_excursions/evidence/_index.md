---
name: theory/g0_cycles/L16168_parity_words_from_excursions/evidence
desc: |
  Test excursions up to a first drop, count the missing
  phase orders on marked parity words, and check a separate
  finite comparison of the excess with one.
tags: []
sources: []
created: 2026-12-27T10:45:09Z
updated: 2026-12-27T10:55:41Z
---

# theory/g0_cycles/L16168_parity_words_from_excursions/evidence

[[theory/g0_cycles/L16168_parity_words_from_excursions/_index|..]]

[[theory/g0_cycles/L16168_parity_words_from_excursions/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L16168_parity_words_from_excursions/evidence/main.py
~~~

Allow a few seconds. The program uses Python integers and
fractions and the shared gap arithmetic in
[[theory/g0_cycles/L16167_radial_gap_polynomial/evidence/_index|the radial polynomial checks]].
Smaller ranges below apply with `--quick`.

**Excursions.** For every odd $3\le x\le511$ (through 63 in
quick mode), stop at the first strict drop below $x$. At each
power of two above $x$ and no larger than the peak, count the
odd departures before the first crossing and the even departures
after landing below that level for the last time. For a level
$2^t$, compare the counts with the actual length-$t$ parity
words on these two disjoint arcs. Check the last halving and
the ascent bound with the exact correction factor
$2^i T^i x/(3^a x)$ at the first crossing date $i$ with $a$
odd departures. This uses ordinary paths with distinct sites.
It does not supply a nontrivial cycle.

**Phases.** Use all marked words of lengths 1 through 12
(through 8 in quick mode) with the first departure odd.
Divide every occupied exponent's indicator polynomial by
each cyclotomic polynomial of order dividing $d$. Check
the product of the homogeneous components and divisibility
of the numerator at each missing order. If $d$ is a prime
power greater than one and order $d$ is missing, test the
forced repetition. Multiply the smallest occupied support
size by the sum of the totients of the active orders and
compare with $d$. The full count is 166 missing orders
over 4,095 words. This checks the finite phase inequality,
not the near-minimum count on an actual long lap.

**Separate ceiling comparison.** Check the first strict drop
for odd starts from 3 below $9\cdot2^{15}$ (below 4,096 in
quick mode) with a guard of 1,000 steps. The full maximum
must be 164. Check the change of the octave index at the
odd step for starts at least nine. With $N=9\cdot2^{15}$,
test the short drift, reciprocal weight, and square-root
bounds. For $15\le n\le400$ put
$z=1000\cdot2^n/(1001\cdot3^j)$. Weight the positive
parts of $45-12z$, $45-36z$, and $45-20z$ by $266,195,195$
respectively and sum with multiplicities $\binom{n-1}{j-1}$
for $1\le j\le n$. Divide by $1260\cdot2^n$. Multiply each
row and the tail $90(966/1000)^{401}/(1-966/1000)$ by
$10^8/(2079441\cdot2899)$ and round upward in trillionths.
The rows give 961919560568 units and the tail gives 41533303.
Both modes check this arithmetic. This separate calculation
does not verify the analytic reduction to these weights or
the complete ceiling proof.
