---
name: theory/g0_cycles/L16121_short_windows_on_odd_paths/evidence
desc: |
  Rebuild the two transfers by congruence classes of the
  differences. Verify a common positive column on 25 states
  and the strict numerical inequalities for the window count.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g0_cycles/L16121_short_windows_on_odd_paths/evidence

[[theory/g0_cycles/L16121_short_windows_on_odd_paths/_index|..]]

[[theory/g0_cycles/L16121_short_windows_on_odd_paths/evidence/main.py|main.py]]: ...

***

From the repository root run
```sh
uv run --no-sync python wiki/theory/g0_cycles/L16121_short_windows_on_odd_paths/evidence/main.py
```
or append `--quick`. Either mode uses exact integers and
fractions with the standard library and repository evidence
helpers, taking a few seconds or less.

For $r=2,3$ enumerate all strings of length $2r+1$ on
$\{0,1,2\}$ satisfying (2) of the [proof](../_proof.md)
on $2(12)^r$. There must be 30 and 112, respectively.
Compute every offset by its defining sum and count ordered
pair differences, with multiplicities. For each of the 25
source states, fix a first difference, then use (5) to look
up the admissible residue classes for the other two modulo
$3^{2r+1}$. Iterate every pair of differences from those
classes and weight each triple by its multiplicity.

The positive integer column `COLUMN` is a witness from the
working transfer calculation. Its order is lexicographic on
the pairs $(i,j)$ with $0\le i\le j$ and $i+j\le8$. Use the
entry for the sorted gaps of the new triple, or the first
entry if its span exceeds eight. Compare each weighted sum
with the source entry times the price. Full mode also checks
that the exact returns to zero from zero, before the span
cut, have total weight $\sum_d H(d)^3$ for each tile.

Integer powers enclose $\log_2 3$ and the two log prices.
Rational arithmetic checks the bounds for (4), the mask
budget using $e<3$, the separation margin, the exponent
$0.497$, and the conversion to $0.999$.

These checks certify the finite inequalities. They do not
test large cycles, justify phase separation, or establish
any bound on the irrationality exponent.
