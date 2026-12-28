---
name: theory/g0_cycles/L15965_cosine_peaks_near_rational_anchors/evidence
desc: |
  Check the continued fraction witness at the exact
  ratio, the rectangular count and the positive sum.
  Decode small translated residues and pool two centers.
tags: []
sources: []
created: 2026-12-27T09:20:15Z
updated: 2026-12-27T09:20:15Z
---

# theory/g0_cycles/L15965_cosine_peaks_near_rational_anchors/evidence

[[theory/g0_cycles/L15965_cosine_peaks_near_rational_anchors/_index|..]]

[[theory/g0_cycles/L15965_cosine_peaks_near_rational_anchors/evidence/main.py|main.py]]: ...

***

Run from the repository root with the shared tools.
Allow a few seconds for the full check.

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L15965_cosine_peaks_near_rational_anchors/evidence/main.py
uv run --no-sync python wiki/theory/g0_cycles/L15965_cosine_peaks_near_rational_anchors/evidence/main.py --quick
~~~

## Large certificate

Both modes verify the integer inputs to Section 5 of the
[[theory/g0_cycles/L15965_cosine_peaks_near_rational_anchors/_proof|proof]].
Only the proposal uses a truncated quotient. The gcd,
denominator size and error are tested against $3^p$
and $D$ themselves. The determinant estimate and both
clearing budgets are checked separately. The rectangle
has 11 one-count boxes and eight zero-count boxes.
The layer check uses integer powers to bound leakage.
The pad bound and core count use (7) and (8).
This proves the numerical inequalities used there
without enumerating the large family.

## Checks of the argument

For $(S,p)=(8,5)$ and, in full mode, $(10,6)$,
enumerate all words of the given weight and all $D$
targets. Compute the centered errors in units of $1/D$.
Check the sparse correction rule, distinct target
records per word, the equivalence between no bad date
and a hit, and recovery of every bit from a minimum cut.
All 56 words at $(8,5)$ also test the free change
against the last run. The four equal-sum witnesses
include two simultaneous waivers at position seven.

For $(p,n)=(48,2),(61,3),(77,5)$ take $S$ equal to
the bit length of $3^p$, and pool centers one and $5/3$.
Use no prefix or the prefix $10$, then ones, a
length-14 core of weight eight and zeros, with pad
lengths determined by the totals. Use all 3003 cores
per center. Quick mode takes just the first pair and
the 70 cores beginning with $111100$.

In this test write the centers as $c/3$ and use
$K=2^{2n}$. The common denominator lets us use
$|Uc-Vc'|\le5K$ in (5). Compare
$2K|3N-cT|$ against the minimum distance of $vT$
from a multiple of $D$ for $1\le v\le5K$.
Check primitivity, a complete rotation and absence
of any duplicated triple of residue and count boxes.
These small checks do not establish asymptotic estimates
or test the logarithm theorem.
