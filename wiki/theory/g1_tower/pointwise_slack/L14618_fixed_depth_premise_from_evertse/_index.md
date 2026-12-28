---
name: theory/g1_tower/pointwise_slack/L14618_fixed_depth_premise_from_evertse
desc: |
  Evertse's Theorem 2 supplies the fixed-depth premise of
  L8846 exactly, with a constant depending only on the depth.
  Under that theorem the lower-profile supplier is equivalent
  to path exclusion with no other premise. Exclusion itself
  stays open.
tags: []
sources:
  - "J.-H. Evertse, On sums of S-units and linear recurrences, Compositio Mathematica 53 (1984), no. 2, 225-244, Theorem 2, display (14) (p. 228)"
id: L14618
statement: |
  Assume Evertse (1984), Theorem 2, display (14), over Q with
  S={infinity,2,3} and T={2}, read with C>0. Fix h>=2 and use the
  path class and notation of L8846: positive integer paths from one
  M prime to six, banks and tolls prime to six, D_i,K_i>=h,
  2^K_i m_(i+1)=3^D_i m_i+C_i, log2 C_i<=.951K_i and
  log2 m_j-log2 M<=(log2 3-1)B_j+c with c>=0, B_j=sum_(i<j)K_i.
  (1) For each depth r>=1 there is a finite c_r depending only on r
  such that every r-edge path from M prime to six with banks and
  tolls prime to six and positive integer clocks D_i,K_i obeys N<=log2 M+sum_(i<r)log2 C_i+.01log2 X+c_r,
  where N=B_r and X=2^N m_r. No condition on h, the toll ceiling or
  the envelope is used.
  (2) Hence the premise of L8846 holds, and its three statements
  are equivalent: G_h; finiteness of every finite-prefix tree with
  K_i>=phi(i) for nondecreasing integer phi(i)>=h tending to
  infinity; and one A_h>=0 with Lambda<=.01log2 X+A_h H_D+B_(M,c,phi)
  on every prefix of each such tree. [map: shortcut T path model]
status: proved
tier: 0
depends_on: [L8846]
created: 2026-12-24T10:50:12Z
updated: 2026-12-24T22:16:56Z
---

# theory/g1_tower/pointwise_slack/L14618_fixed_depth_premise_from_evertse

[[theory/g1_tower/pointwise_slack/_index|..]]

[[theory/g1_tower/pointwise_slack/L14618_fixed_depth_premise_from_evertse/_proof|_proof]]: Telescope an r-edge path into r+1 positive integers whose
sum is 2^N m_r. Their S-parts multiply to M times the tolls,
the largest dyadic norm is one and the sum has dyadic norm
2^(-N). Display (14) gives the premise of L8846.

***

**Evertse's Theorem 2 supplies the fixed-depth premise of L8846, so its
equivalence between the profile supplier and path exclusion holds under
that published theorem alone.**

## Statement

Assume Evertse (1984), Theorem 2, display (14), over $\mathbb Q$ with
$S=\{\infty,2,3\}$ and $T=\{2\}$, read with $C>0$. Fix $h\ge2$ and use
the path class and notation of
[[theory/g1_tower/pointwise_slack/L8846_profile_supplier_equivalence/_index|L8846]]:
positive integer paths from one $M$ prime to six, with banks $m_i$ and
tolls $C_i$ prime to six, $D_i,K_i\ge h$,
$$
  2^{K_i}m_{i+1}=3^{D_i}m_i+C_i,\qquad \log_2C_i\le.951K_i,
$$
and $\log_2m_j-\log_2M\le(\log_23-1)B_j+c$ with $c\ge0$ and
$B_j=\sum_{i<j}K_i$.

1. For each depth $r\ge1$ there is a finite $c_r$, depending only on
   $r$, such that every $r$-edge path from $M$ prime to six with banks
   and tolls prime to six and positive integer clocks $D_i,K_i$
   satisfies
   $$
     N\le\log_2M+\sum_{i<r}\log_2C_i+.01\log_2X+c_r,
     \qquad N=B_r,\ X=2^Nm_r.
   $$
   No condition on $h$, the toll ceiling or the envelope is used.
2. Hence the premise of L8846 holds, and its three statements are
   equivalent: the exclusion $G_h$ of infinite paths with $K_i\to\infty$,
   for any $M$ and $c$; finiteness of every finite-prefix tree with
   $K_i\ge\phi(i)$ for nondecreasing integers $\phi(i)\ge h$ tending to
   infinity; and one $A_h\ge0$ such that each such tree has a finite
   $B_{M,c,\phi}$ with $\Lambda\le.01\log_2X+A_hH_D+B_{M,c,\phi}$ on every
   prefix.

[map: shortcut T path model]

## What it says

The premise of L8846 is the display of clause 1 with a constant that
does not depend on the source, the envelope or the path. Evertse's
constant depends only on $\epsilon$, $S$, the field and the dimension,
which is the requirement.

## What it does not give

The statement proves neither $G_h$ nor the supplier. It links two open
statements. The constants $c_r$ are not effective and have no bound
uniform in $r$. The direction from the supplier to $G_h$ was already
proved in L8846 without the premise.

## What was on file and what is new

The [[theory/g1_tower/pointwise_slack/L8846_profile_supplier_equivalence/_proof|proof of L8846]]
names the positive-sum application of Evertse's theorem as one proposed
source of its premise and stays conditional on the premise.
[[theory/g1_tower/pointwise_slack/L8837_subexponential_path_clocks/_index|L8837]]
applies the same display to the windows of a path after division by a
common divisor. Before the toll ceiling enters, that step of its proof
is the inequality of clause 1 with any factor $\delta>0$ on $\log_2X$.
L8837 draws a different conclusion from it. The
[[research/spine_potential/pointwise_slack/trees|research page on subtotal trees]]
applies display (14) at each node of a tree as a conditional deduction;
at a single node whose children are the source term and the toll terms,
its display (2) is the inequality of clause 1 with the gcd term dropped.
[[theory/g1_tower/L1452_fixed_term_run_concentration/_index|L1452]] makes
the same use of display (14) for anchored orbit chains, as
[[theory/g1_tower/L3802_fixed_length_floor_cycle_bound/_index|L3802]]
does for cycles of fixed length, and
[[theory/g1_tower/pointwise_slack/L8863_fixed_length_clock_threshold/_index|L8863]]
proves a fixed-depth bound of this shape from Theorem 4 only when every
clock exceeds a threshold. The
[[research/spine_potential/pointwise_slack/_index|research sketch]] and
its page on profiles state the equivalence under the premise. New here
are only the statement of that inequality as a claim, in exactly the
form L8846 uses, and with it clause 2.

**The search behind "new".** The search on 2026-12-24 covered the
ledger, the research and theory pages, the library's cards and the
paper, for L8846 with Evertse, fixed-depth, the phrase "one proposed
source" and display (14) with the path model. It found the proof of
L8846, the chapter index, the research pages on subtotal trees and
joins, L1452, L3802, L8837 and L8863, none of which states the premise
for paths as a claim. No search of the literature outside the repository
was made.

## Standing

Author-recorded at tier 0. No independent verification record is filed.
Every session named here is a session of Claude Opus (versions 5.5 and
5.6). The join comes from a working text written by one session. A
second reader, a separate session in a fresh context charged to refute
that text, checked the application of display (14). No third reader is
recorded. The card's author, a separate session that took no part in the
working text or its check, derived the proof for the card. A further
session in a fresh context rederived each step of the proof before the
card was filed. That reading is not a review under the verification
rules and confers no tier. Every reader is a language model in its own
context, and none is a human reader. The author and the readers are of
one model family, in separate contexts.

**Dependency roles.**
[[../library/evertse_1984_sums_of_s_units/theorem_2|Evertse (1984), Theorem 2]]
supplies display (14) in clause 1, over $\mathbb Q$ with
$S=\{\infty,2,3\}$, $T=\{2\}$, $\epsilon=.01$ and $n=r$. The library
holds it at the read status claims checked, proof not verified, and the
reading with $C>0$ is recorded there.
[[theory/g1_tower/pointwise_slack/L8846_profile_supplier_equivalence/_index|L8846]]
(tier 0) supplies the equivalences of clause 2 once its premise holds.

## How to verify

Read the [proof](_proof.md). Check the telescoped sum, the three local
norms of each term and the 2-adic norm of the sum.

## Roadmap

$G_h$ remains open. The equivalence reduces it to the profile supplier;
the [[research/spine_potential/pointwise_slack/_index|research sketch]]
records what that supplier needs.
