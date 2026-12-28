---
name: theory/models_computation/L16220_displaced_relations_on_two_block_paths
desc: |
  A count using the two ends of a path gives O(H^0.694)
  visits in Subbarao's selection. Its roots lie high in
  every sufficiently late row.
tags: []
sources: []
id: L16220
statement: |
  Use the 9/8 paths of L16218. For a horizon H let j>=1 be
  least with H<=2^(32j). In Section 11.4 of Subbarao's
  companion the number of selected pairs of a row m and a
  root r is O(H^0.820). Their visits at depths 3m-2 and
  heights below 64^m, and their total weight from that
  section, are O(H^0.694). The criterion of L16218 holds
  with these pairs discarded on row m at horizon H=m.
  It also holds under the relaxed selection with t,s,D>=0,
  d,q>=1, D+log d=o(m) uniformly, |c|<=9^s q/2, with
  s=2(m+ceil(t/35))-D and d R^(s+t)(r)+c=9^s q for
  R(x)=floor((9x+1)/8). [map: 9/8 paths, positive shortcut T]
status: proved
tier: 0
depends_on:
- L16218
created: 2026-12-28T02:49:54Z
updated: 2026-12-28T02:49:54Z
---

# theory/models_computation/L16220_displaced_relations_on_two_block_paths

[[theory/models_computation/_index|..]]

[[theory/models_computation/L16220_displaced_relations_on_two_block_paths/_proof|_proof]]: Separate multipliers by their powers of two. Independent
of the count, the displaced equality forces a large root.

[[theory/models_computation/L16220_displaced_relations_on_two_block_paths/evidence/_index|evidence/]]: Check the variable depth, legal residue count, and growth
of the unrestricted map.

***

**A relation at a displaced height restricts the row and
forces a large root.** The latter restriction suffices by
itself for the maximum over chains.

## Statement

A height $h\ge3$ may advance when $8h'=9h+b$ with
$b\in\{0,1\}$. A root has no allowed predecessor.
Put $R(h)=\lfloor(9h+1)/8\rfloor$ on all heights.
For an integer $H\ge1$ let $j$ be the least positive
integer with $H\le2^{32j}$. Take Muralidhara Subbarao's
[[../library/subbarao_2026_collatz_companion/section_11_4|selection rule]]
on pairs $42\le m\le H$, $3\le r<64^m$ a root. It requires
integers
$$
 \begin{gathered}
 0\le t\le3m,\quad u=m+\lceil t/35\rceil,\quad
 0\le D<2^j,\quad s=2u-D\ge0,\quad y=R^{s+t}(r),\\
 dy+c=9^s q,\qquad 1\le d\le 2^{4j},\quad
 |c|\le 2^{4j},\quad 1\le q\le2^{7j}.
 \end{gathered}
$$
The first $t$ steps must be allowed, as must $13j+2$ steps
from $y$. The intervening $s$ steps need not be allowed.

For $A=2,8$ put
$$
                 E(A)=\frac13+\frac{8+8\log_9 A}{32}.
$$
A visit for $(m,r)$ is a site on the allowed chain of $r$
below $64^m$ admitting $3m-2$ steps.

1. There are $O(H^{E(8)})$ selected pairs. Only $O(H^{E(2)})$
   of them supply a visit. The total visits and the total
   selected weight of §11.4 are $O(H^{E(2)+1/32})$, with
   $E(2)+1/32<0.694$ and $E(8)<0.820$.
2. Drop the chains selected for row $m$ at horizon $H=m$.
   The longest-chain alternative of
   [[theory/models_computation/L16218_longest_chains_of_two_blocks/_index|L16218]]
   still holds with $B=64,n_m=3m-2$. This remains true if
   the selection requires only the two displayed equations
   defining $u,s$, the equation for $y$ and the relation
   $dy+c=9^s q$, with
   $t,s,D\ge0$, $d,q\ge1$, $|c|\le9^s q/2$,
   and $D+\log d=o(m)$ uniformly over selected pairs.
   No admissibility assumption is needed for these tests.

## What it says

The total number of discarded visits is smaller in order
than the number of rows. This uses both the position of
the root and the number of possible residues at the two
ends of a path. The second assertion needs no count of
discarded chains and no separate bound on $t$. The
conditions themselves force $t=o(m)$.

## What it does not give

These are estimates for the discarded terms. A bound on
the remaining maximum, or a contradiction to its proposed
rounding formula, would still be needed for exclusion.
The two assertions use different horizons for selection.

## What was on file and what is new

Subbarao records each terminal height to the same depth
and obtains $2^{29j+4}$ pairs. We retain shorter records
when the multiplier has fewer factors of two. We also
bound the number of reduced fractions from the possible
residues after the intervening steps. The proof of
the second assertion uses only the size of the relation.

## Standing

Proved, tier 0. L16218 is used only for the conclusion
about the longest retained chain.

## How to verify

Check the valuation for the difference of two powers of
81, the reconstruction from a root, and the upper growth
bound on the unrestricted map. See the
[[theory/models_computation/L16220_displaced_relations_on_two_block_paths/evidence/_index|finite checks]].
An independent mathematical reader (GPT-6) rederived the estimates
for pairs and weights, and checked both residue counts and the
numerical exponents.

## Roadmap

A proof that the remaining rows violate the rounding formula
arbitrarily late would settle the two-block exclusion.
