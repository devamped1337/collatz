---
name: theory/g0_cycles/L15536_minima_at_the_first_coefficient_dip/evidence
desc: |
  Enumerate first dips and good rotations. Compare the exact set
  of surviving carries with the independent switches predicted
  by the heights at pair boundaries.
tags: []
sources: []
created: 2026-12-26T11:47:46Z
updated: 2026-12-26T11:47:46Z
---

# theory/g0_cycles/L15536_minima_at_the_first_coefficient_dip/evidence

[[theory/g0_cycles/L15536_minima_at_the_first_coefficient_dip/_index|..]]

[[theory/g0_cycles/L15536_minima_at_the_first_coefficient_dip/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/g0_cycles/L15536_minima_at_the_first_coefficient_dip/evidence/main.py
```
or add `--quick`. Both modes take a few seconds or less and
use integer arithmetic.

The full run enumerates binary words through length 12.
For the 56 first dips of positive weight it verifies the
parities, strict minimum, and return at the unreduced
denominator. For every rising word append one, two, or five
ones and enough zeros to reach the first dip. The 1,521
extensions check the numerator of
[[theory/g0_cycles/L15536_minima_at_the_first_coefficient_dip/_proof|the explicit approximation (2)]]
and the prefix congruence. The quick run stops at length
nine with 14 first dips and 267 extensions.

For the rotation argument in
[[theory/g0_cycles/L15536_minima_at_the_first_coefficient_dip/bridges|the bridge estimates]],
the full run uses all 1,635 words of lengths one through
ten whose reversed increments have positive sum. It checks
that the 5,397 indicated cuts are distinct within each
word and make every rotated partial sum positive.
The quick run stops at seven with 186 words and 485 cuts.

The pair calculation starts with $k$ ones and reserves $B$
terminal zeros. It tests every arrangement of the $t$ extra
ones in the free positions for
$(k,t,B)=(3,4,1),(6,4,2),(3,7,1),(6,6,2),(8,6,3)$.
Group the paths staying above $B-1$ by the pair totals
and any singleton. In each group the actual carries must
equal the set obtained by varying the permitted mixed pairs
from the canonical order $10$, each at its predicted increment.
The groups number $9,13,55,68,68$ respectively. The quick
run uses the first two rows. Both modes include forced and
free mixed pairs. These finite checks do not test the
asymptotic estimates, the limiting set, or escape.
