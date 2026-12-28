---
name: theory/g0_cycles/L16191_spread_from_eight_sums/evidence
desc: |
  Check the descent floor, ceiling budget and logarithm bounds,
  test aligned sums on small words, and distinguish edited paths
  from integral returns.
tags: []
sources: []
created: 2026-12-27T11:49:38Z
updated: 2026-12-27T11:55:10Z
---

# theory/g0_cycles/L16191_spread_from_eight_sums/evidence

[[theory/g0_cycles/L16191_spread_from_eight_sums/_index|..]]

[[theory/g0_cycles/L16191_spread_from_eight_sums/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L16191_spread_from_eight_sums/evidence/main.py
~~~

Allow a minute. The program uses integers and exact fractions,
the local word routines and the seven groups in
`scripts/collatz_controls.py`. The smaller ranges below apply with
`--quick`. Use full mode for the complete finite certificates.

**Local law.** Solve all rotations of the twenty closed examples
on their supplied rule and on the ordinary rule with the same
gaps. Check each edge error, the accumulated error, twelve
residue digits at two and the odd multiplier, and all incoming
and outgoing gap lengths through one lap. The cases comprise
the ordinary return from one, the offsets $-1,5,7$ with multiplier
three, both rational starts $1/17,19/5$, the multiplier-five
cycles, three loops from 445 and the fixed point imposed at
$10^{12}+3$. Only the ordinary return from one passes all the
positive integer tests. For positive formal returns also check
the height, alignment and delay calculations, and the phase
comparisons on primitive words. For $5x+1$ at seven, 512 odd
steps give a 161-bit endpoint. This does not establish escape.

For $Q=2^k w$ take $0\le k\le8$, $w=3,9,15,75$ and the starts
$5,7,11,13,17,23$. Where $2^{k+1}$ does not divide $x+1$, try
every $T(x)+jQ$ with $0\le j<2^{k+1}$ followed by $k$ ordinary
steps. Exactly one choice gives the required congruence. Check
32 subsequent choices between $T(x)$ and $T(x)+Q$ on each path.
The totals are 216 paths, 172 initial links and 3,261 subsequent
edits. Check 128 signed steps from five with 62 subtractions
of one. Retain the actual terminal label in the error sums.

**Floor and excess.** Iterate odd starts from three below $2^{16}$
to a strict drop with a cap of 1,000 steps. Check the power
comparison for early descent at every length through 20. For
the 27,328 surviving residues $b$ at length 20, take all
$2^{16}\le b+2^{20}u<2^{27}$ (below $2^{21}$ in quick mode).
Advance from the date-20 endpoint using the full 14-step table.
The full count is 3,496,308 starts with at most 26 jumps each.

For the separate budget, check the drift, reciprocal weights
and square-root estimates at $9\cdot2^{15}$. Evaluate all rows
$15\le n\le400$ with $1\le j\le n$ and multiplicities
$\binom{n-1}{j-1}$. Round each scaled row and the geometric
tail upward in trillionths. The rows give 961919560568 units
and the tail gives 41533303.

**Logarithms.** Check the least common multiple induction through
10,000, the prime contents, clearing factors and integral bounds.
Bisect $[0,49]$ until the rational endpoint bound on each cell
raised to power 100 is below $2^{-797}$. This takes 114 final
cells with maximum depth 11. For $\ln2,\ln3$ sum 6,144 odd
series terms rounded down in units of $2^{-12288}$, allowing
6,144 units for rounding and one for the tail. Check the rational
neighbors giving the floor of 15,601 on the reduced odd count.
The two continued fraction endpoints must agree through 3,520
columns. Test both the binomial comparison and the ternary
capacity for each $13\le t<6000$ (through 63 in quick mode).
The least whole quotient for the first is one at $t=14$.
The least bit slack for the second is 176 at $t=13,k=21$.
Also check the constants for the infinite tails and contrast.

**Aligned labels.** Take one least rotation of every binary word
with $1\le p\le8$ ones (through five in quick mode) and length
equal to the bit length of $3^p$. Include repeated words. Check
closure, parity, the height envelope and the date injection.
For every eligible initial segment of the phase grid, test the
aligned recurrence and enumerate unordered sums of eight
initial labels allowing repetitions. The full census has 204
necklaces and 25 alignment tests. These examples do not prove
uniqueness at arbitrary periods. The proof supplies the analytic
reductions from the finite arithmetic to the cycle bounds.
