---
name: theory/g0_cycles/L15373_lag_excess_and_denominators/evidence
desc: |
  Test the tied excess, clipped run cost, and lag denominators on signed
  rational laps, with separate examples of cancellation and isolated lifts.
created: 2026-12-27T09:20:15Z
updated: 2026-12-27T09:20:15Z
---

# theory/g0_cycles/L15373_lag_excess_and_denominators/evidence

[[theory/g0_cycles/L15373_lag_excess_and_denominators/_index|..]]

[[theory/g0_cycles/L15373_lag_excess_and_denominators/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L15373_lag_excess_and_denominators/evidence/main.py
uv run --no-sync python wiki/theory/g0_cycles/L15373_lag_excess_and_denominators/evidence/main.py --quick
~~~

Allow a few seconds per mode. The program uses Python integers,
exact fractions, and the shared tools package.

The full test takes one representative of each primitive gap word
up to rotation with $2\le p\le7$ and $p<S<2p$. This gives 357
laps. Quick mode stops at 6 with 112 laps. Both signs and both
coprime and noncoprime totals occur in each mode.

For each lap the program compares the lag sum with the weighted
count of unordered pairs. At every distinct height minus half a
grid step it checks the total incoming gap bound for the high
runs. The full sample includes 14 laps with a direct jump from
the low set to the high set. The quick sample includes two.
At coprime totals it computes the phase counts $R_j$ and
$K=\sum_{0<j<p}(p-j)(p-j-R_j)$, then checks $2pB_*\ge D^2$
and $2312K\ge pD$.

At every origin and every nonzero lag it reduces the rational
difference and compares the odd denominator with the gcd formula.
It groups prime powers by least spacing $t$ and bounds their
product, counting one prime per layer, by $2^{4t}$. For the
mean loss $U$ it checks $U(U+4)\le8Y$. Taking bit lengths of
sixteenth powers bounds the total loss from above and $Y$ from
below. Both modes also check the separate layers 5 and 25 on
the period-21 word with initial gap 7 and twenty unit gaps.

Four native starts $49,179,51,177$ have distinct rows of powers
of two at the cumulative gaps through offsets 0 to 9. The first
two rows sum to the same vector as the last two. The program
checks this cancellation, the size condition, and the equality
of the sums of starting labels. At $p=1009,2003$ it builds a
word using the first available isolated lifts and recovers the
specified heights from the gaps.

## Cyclic repeats and folded coefficients

For Section 9 the checker enumerates cyclic factors of each
primitive gap word in the sample and its binary encoding.
It compares both longest repeat lengths with a calculation
from runs of constant lag sums, including runs across the seam.
If the longest run at a lag has length $r$, it also checks that
every prescribed sum misses at least $p/(r+1)$ starts by testing
the most frequent sum.

For lag $j$, a maximal run from $i$ through $e$ gives $e-i$
matching gaps by subtraction. The matched ones extend left and
right until the first unequal bits in the flanking gaps. This
gives a binary match of length
$$
 A_e-A_i+\min(g_{i-1},g_{i+j-1})-1+\min(g_e,g_{e+j}).
$$
Every binary match containing a one extends to one of these.
Two zero strings in distinct gaps can be aligned at their next
ones. Within one gap the longest possible repeat has length
at most $\max_i g_i-2$, attained in a longest gap.

At coprime totals the checker reduces each monomial of
$(z^{r_j}-1)F$ modulo $z^p-2$ for every nonzero lag.
For each $i$ let $u_i=p h_i\bmod p$ and
$\delta=A_{i+j}-A_i-b_j$. It checks the coefficient at $u_i$
against $2^{\lfloor h_i\rfloor+\delta}-2^{\lfloor h_i\rfloor}$
and checks that the support consists exactly of the marked
residues. This covers 12172 coefficients on 323 laps in full
mode and 1882 on 78 laps in quick mode.

These examples do not test a nontrivial positive integer cycle.
The interpolation argument, the bounds at large periods, and the
count of the whole lifted family require the
[[theory/g0_cycles/L15373_lag_excess_and_denominators/_proof|proof]].
