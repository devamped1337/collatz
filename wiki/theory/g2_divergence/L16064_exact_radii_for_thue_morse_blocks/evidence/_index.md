---
name: theory/g2_divergence/L16064_exact_radii_for_thue_morse_blocks/evidence
desc: |
  Compare exact series at every block phase, propagate admissible
  intervals backwards at level one, and test fixed points, finite
  shortcut parities, and nearest integers.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g2_divergence/L16064_exact_radii_for_thue_morse_blocks/evidence

[[theory/g2_divergence/L16064_exact_radii_for_thue_morse_blocks/_index|..]]

[[theory/g2_divergence/L16064_exact_radii_for_thue_morse_blocks/evidence/main.py|main.py]]: ...

***

Run from the repository root with

```sh
uv run --no-sync python wiki/theory/g2_divergence/L16064_exact_radii_for_thue_morse_blocks/evidence/main.py
```

Both modes use integers and fractions, the standard library, and
the repository helpers. Allow a few seconds. Add `--quick` for
the shorter ranges below.

**Extrema.** Use $r=1/4,1/2,2/3,8/9,19/20$ and all levels
from zero through 7 (quick mode through 4). Form blocks by binary
digit sums and evaluate the series with each choice of first
block and each constant choice of subsequent block. Check every
starting phase against $\rho_k(r)$, including the two stated
attainments. Since blocks have the same length and the weights
are positive, these two tail choices bracket all free tails.
Check the three stated values of $R_k$ separately.

**Alignment.** At each $r$, start with the terminal series value
in $[0,1]$. Prepending a digit $d$ maps an interval $I$ to
$(1-r)d+rI$. Intersect this with the interval of radius
$\rho_1(r)$ centered at $d$ and discard empty results. On every
surviving prefix test the run cap after the initial run and the
common parity of double letters there. There are $1754$ words at
length 16 in full mode and $198$ at length 10 in quick mode, at
each $r$. This allows arbitrary terminal values, without requiring
an infinite continuation satisfying the guard.

**Arithmetic.** At levels 1 through 9 (quick mode through 6),
compute both periodic points from the full block numerators.
Check the reduced denominators, gap numerator, and sum. For each
binary word of length 8 (quick mode 4), solve for the starting
class from the terminal divisibility and use the representative
one modulus above its least residue. Check distinct classes,
all shortcut parities, every block endpoint, and the nearest
integers of the matching real powers on the prefix. For the
series use zeros beyond the prefix. These zeros need not agree
with later digits of the integer follower.

The finite tests do not prove the suffix assertion, identify
the limiting radius, or decide infinite following.
