---
name: theory/g0_cycles/L15883_signed_targets_and_shapes_on_short_arcs/evidence
desc: |
  Test all signs and the two translations on finite
  arcs. Enclose each exponential value by integer
  powers and count the distinct images.
tags: []
sources: []
created: 2026-12-27T02:34:37Z
updated: 2026-12-27T02:34:37Z
---

# theory/g0_cycles/L15883_signed_targets_and_shapes_on_short_arcs/evidence

[[theory/g0_cycles/L15883_signed_targets_and_shapes_on_short_arcs/_index|..]]

[[theory/g0_cycles/L15883_signed_targets_and_shapes_on_short_arcs/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/g0_cycles/L15883_signed_targets_and_shapes_on_short_arcs/evidence/main.py
```
or add `--quick`. Both modes use Python integers and
take a few seconds or less. Quick mode takes $K=32$.
Full mode also includes $K=16,64$.

For the [[theory/g0_cycles/L15883_signed_targets_and_shapes_on_short_arcs/_proof|two strip transfers in L15883]]
use $m=Z=K^3$ and ranks from zero to $K/4$. By integer
bisection against $2^{48K+j}$ compute
$u_j=\lfloor 2^{48}2^{j/K}\rfloor$. Use labels
$\lfloor m u_j/2^{48}\rfloor+(-1)^j(K-1)$, checking
the error against both enclosure endpoints.

For each of the eight sign patterns take the target
from ranks $0,K/4,K/8$ plus $K/2$. Keep all ordered
triples with target error at most $K$. Separately
take all nonnegative offset triples with at least
one starting rank in the arc for which the four
labels are in range and the signed error is at most
$K$. Deduplicate the shapes over starting ranks.
For every integer shift from zero through $K/4-1$
check the signed and shape strips with widths
$9K/m$ and $11K/m$ respectively, allowing for the
enclosure errors, and check the image counts.

| $K$ | Triples across signs | Shapes | Shapes on four distinct ranks |
| --- | ---: | ---: | ---: |
| 16 | 32 | 9 | 0 |
| 32 | 32 | 20 | 2 |
| 64 | 37 | 40 | 6 |

These finite tests concern the translations only.
They do not test the asymptotic arc length, the
analytic inputs, or the final counting exponents.
