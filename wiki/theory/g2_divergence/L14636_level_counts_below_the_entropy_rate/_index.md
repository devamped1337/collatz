---
name: theory/g2_divergence/L14636_level_counts_below_the_entropy_rate
desc: |
  A shortcut orbit with distinct values visits the block
  [2^j,2^(j+1)) at most 2^j/j^3 times from level j=642 and at most
  2^j/j^4 times from j=862. One level where the bound of L980 meets
  2^j/j^p gives every later level. The counts carry over to any family
  attached injectively to visits. They exclude no divergent orbit.
tags: []
sources: []
id: L14636
statement: |
  Use T(x)=x/2 for even x and T(x)=(3x+1)/2 for odd x on
  the positive integers. Let x_0,x_1,... be a positive
  T-orbit with pairwise distinct values. For integers j>=0
  put B_j=[2^j,2^(j+1)) and V_j=#{t>=0 : x_t in B_j}. Put
  theta=log_3 2, h=-theta log_2(theta)
  -(1-theta)log_2(1-theta)=0.9499555...,
  z=theta/(1-theta) and C*=2z^2/(1-3^(-h))=9.0222.... The
  bound V_j<=C* 2^(h(j+1)) for every j>=0 is clause (b) of
  L980 at height 2^(j+1), and is not a clause of this claim.
  (a) V_j<=2^j/j^3 for every j>=642, V_j<=2^j/j^4 for every
  j>=862 and V_j<=2^(0.9502 j) for every j>=16867.
  (b) For every real p>0 some integer j_0>=1 satisfies
  C* 2^(h(j_0+1))<=2^(j_0)/j_0^p, and for every such j_0 one
  has V_j<=2^j/j^p for all j>=j_0. The least such j_0 is 642
  for p=3 and 862 for p=4.
  (c) If distinct members of a set F have distinct times t
  with x_t in B_j attached to them, then F has at most V_j
  members, so (a) and (b) bound the size of F.
  The claim does not assert that such an orbit exists.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L980]
created: 2026-12-24T09:53:53Z
updated: 2026-12-25T05:33:29Z
---

# theory/g2_divergence/L14636_level_counts_below_the_entropy_rate

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14636_level_counts_below_the_entropy_rate/_proof|_proof]]: Apply L980 (b) at the upper end of the block. The comparison with
2^j/j^p is the sign of a convex function of j that is negative at
j=1, so one level where it holds gives every later level.

[[theory/g2_divergence/L14636_level_counts_below_the_entropy_rate/evidence/_index|evidence/]]: Certify h, C* and the levels 642, 862 and 16867 with rational
enclosures of logarithms, and compare the counts of finite
segments of distinct values with the bound.

***

**A shortcut orbit whose values are all distinct visits the dyadic
block $[2^j,2^{j+1})$ at most $2^j/j^3$ times at every level $j\ge642$
and at most $2^j/j^4$ times at every level $j\ge862$.**

## Statement

On the positive integers let $T(x)=x/2$ for even $x$ and
$T(x)=(3x+1)/2$ for odd $x$. Let $x_0,x_1,\ldots$ be a positive
$T$-orbit with pairwise distinct values. For integers $j\ge0$ put
$$
 B_j=[2^j,2^{j+1}),\qquad V_j=\#\{t\ge0:\ x_t\in B_j\}.
$$
Put $\theta=\log_3 2$, $z=\theta/(1-\theta)$ and
$$
 h=-\theta\log_2\theta-(1-\theta)\log_2(1-\theta)=0.9499555...,\qquad
 C^*=\frac{2z^2}{1-3^{-h}}=9.0222....
$$
The bound $V_j\le C^*2^{h(j+1)}$ for every $j\ge0$ is clause (b) of
[[theory/g2_divergence/L980_divergent_occupation_exponent/_index|L980]]
at height $2^{j+1}$, and is not a clause of this claim.

* **(a)** $V_j\le2^j/j^3$ for every $j\ge642$,
  $V_j\le2^j/j^4$ for every $j\ge862$, and
  $V_j\le2^{0.9502j}$ for every $j\ge16867$.
* **(b)** For every real $p>0$ some integer $j_0\ge1$ satisfies
  $C^*2^{h(j_0+1)}\le2^{j_0}/j_0^p$, and for every such $j_0$ one has
  $V_j\le2^j/j^p$ for all $j\ge j_0$. The least such $j_0$ is $642$
  for $p=3$ and $862$ for $p=4$.
* **(c)** If distinct members of a set $F$ have distinct times $t$ with
  $x_t\in B_j$ attached to them, then $F$ has at most $V_j$ members,
  so (a) and (b) bound the size of $F$.

The claim does not assert that such an orbit exists.

## What it says

An orbit with distinct values tends to infinity, and the statement is
about its whole lifetime. By L980, of the $2^j$ integers in $B_j$ it
uses at most a share $17.43\cdot2^{-(1-h)j}$, which decreases by about
one factor of two in twenty levels. So the share falls below every power
$j^{-p}$, and the claim says from which level on.

Clause (c) is the form in which the bound is used. Runs of odd points
in a block, first visits, and excursions out of a block that are named
by the point where they leave are all attached to visits in this way.
[[theory/g2_divergence/div/L14637_lifetime_window_counts_of_both_exit_types/_index|L14637
applies (c) to the excursions]] that the open claims L537 and L538
count.

Clause (a) also shows that a divergent orbit does not occupy a fixed positive
fraction of a dyadic block at infinitely many levels.
[[research/g2_divergence/ks_mass_closing_composite_l416/routes/plus_side_linear_cone_occupancy/_index|The
page on the linear cone of a strip ride]] asks for this statement and says
what follows from it.

## What it does not give

* For $j\le82$ the bound of L980 exceeds $2^j$, so it says less than
  the trivial $V_j\le2^j$. At the levels below $642$ and $862$ it does not
  give the shapes $2^j/j^3$ and $2^j/j^4$, and the claim does not say
  that they fail there.
* The exponent is not the best on file.
  [[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|L14150
  gives every exponent above $s_0=0.908...$]], and
  [[theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/_index|L14098
  gives one below $0.906311$]] with three computer-assisted bounds. Both
  use the Subspace Theorem and constants that are not effective, so no
  level comes with them.
  [[research/g2_divergence/observing_escape|The page on detecting escape]]
  uses the exponent of L14098 for the visits up to a height. The proof
  of [[theory/models_computation/tao_power_rate/L15073_maximal_visit_sums_in_every_interval/_index|L15073]] counts the visits of such an orbit to any interval of $Y$
  consecutive positive integers by $O(Y^{0.906311})$, from the count of
  images in [[theory/g2_divergence/L15072_translated_images_with_two_orders/_index|L15072]]. That constant is not effective either.
* A family whose members share visits is not covered by (c). Pairs of
  excursions, or excursions counted with a weight, need a bound on the
  multiplicity.
* The count excludes no divergent orbit, and it says nothing about
  cycles. On the cycle $1,2$ the values repeat and $V_0$ and $V_1$ are
  infinite.

## What was on file and what is new

L980 (b) bounds the visits below any height $V$ by $C^*V^{h}$. At
$V=2^{j+1}$ this is the count of one block with the entropy exponent and
an explicit constant, and nothing in that count is new here. L14150 has
the same exponent with constant $10$ for finite segments of distinct
values, and
[[theory/spine_potential/paid_excursion/L12950_entropy_visit_bound/_index|L12950
has every larger exponent for them]]. With the constant $10$ in place of
$C^*$ the comparison of clause (b) holds from $645$ for $p=3$ and from
$866$ for $p=4$, but the page of L14150 draws no level from its bound.
[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000
bounds the values up to $2^k$ in such a segment by $4\cdot2^{39k/40}$]], with
a proof in Lean. At $k=j+1$ this meets $2^j/j^3$ from $j=1370$ and
$2^j/j^4$ from $j=1857$, and its page draws no level either.
[[theory/spine_potential/paid_excursion/L15002_uniform_prices_imply_clock_free_price/_index|L15002
uses the pair $(10,19/20)$ from L14150]] for segments that stay in $[1,X]$,
and
[[theory/g1_tower/L15009_clearance_rate_quadratic_residence/_index|L15009
bounds the longest stretch of consecutive terms at most $X$ under two
hypotheses]]. Neither counts all visits to one block.

Counts of one dyadic block are on file too.
[[theory/g2_divergence/L4706_drop_charged_occupancy/_index|L4706 proves
that an orbit with distinct values visits $B_j$ at most
$(j+3)2^{49j/50}$ times for every $j\ge98$]]. It is at tier 0 with a
proof in Lean, and it does not use L980. L4833 states the same bound. That
bound reaches $2^j/j^3$ at $j=2224$ and $2^j/j^4$ at $j=2873$, and not at
lower levels. L651 bounds the number of runs
of odd points in a block through the visits to the block. Its count of the
visits, $8(j+1)2^{139j/140}$ for $j\ge29$, meets $2^j/j^4$ at $j=9690$ and
not at $j=9689$.

New here is the comparison and not a count: the least levels $642$, $862$
and $16867$ at which the bound of L980 meets the three shapes in (a), and
the passage in (b) from one level to all later ones for every power of
$j$. No page found in the search states one of these shapes for the visits
to a block.

**The search behind "new".** On 2026-12-24 the ledger, the research and
theory pages, the library's cards and the paper were searched for the
claims L980, L4706, L4833 and L651, for "dyadic block", "dyadic shell",
"occupancy", "occupation pair", "visits to [2^" and "entry count", for the
names `V_j` and `N_m`, and for `0.9499`, `17.43`, `9.0222`, `2^j/j^3` and
`2^j/j^4`. The claims found with an explicit count of this kind on such an
orbit are the ones named above. The comparison with the ledger covers the
claims through L15093 (2026-12-25). No search of the literature was run.

## Standing

Proved, tier 0, author-recorded. No independent verification record is
filed.

- **The source.** The statement and its argument come from a working text
  written by Claude Fable 5.2.
- **A second reader**, a separate session of Claude Opus (versions 5.5
  and 5.6) with a fresh context, was charged to refute that text.
- **Derived here.** The card's author, a separate session of Claude Opus
  (versions 5.5 and 5.6) that took no part in the text or its check,
  derived the proof of (a), (b) and (c) for this page.
- **A reading of this page.** A further separate session of Claude Opus
  (versions 5.5 and 5.6) with a fresh context rederived each step of the
  proof and ran the evidence before the card was filed. It is not a review
  under the verification rules.

Every reader named here is a language model working in its own context,
and none is a human reader. The working text is from Claude Fable 5.2 and
its readers are a different model. The card's author, the second reader and
the reader of this page are one model family in separate contexts. The
readings confer no tier.

**Dependency roles.**
[[theory/g2_divergence/L980_divergent_occupation_exponent/_index|L980 (tier 0)
supplies clause (b), the bound $A(V)\le C^*V^h$ on the visits up to
$V$, used at $V=2^{j+1}$ in (a) and (b)]]. It is the only claim used, and
no published theorem is assumed. Clauses (a) and (b) stand or fall with
it. Without it, L6000 still gives the first two shapes in (a), from the
higher levels $1370$ and $1857$.

## How to verify

In the [proof](_proof.md) check that distinct values make the orbit
tend to infinity, and the convexity step that carries the comparison
from $j_0$ to every later level. Then run the
[[theory/g2_divergence/L14636_level_counts_below_the_entropy_rate/evidence/_index|evidence program]],
which decides the numerical comparisons in exact arithmetic.

## Roadmap

An independent review of L980 (b) would serve this claim and its uses.
A smaller exponent with an explicit constant would lower the levels in
(a).
[[research/g2_divergence/occupation_exponent_l980/_index|The page on the
occupation exponent]] states what is needed for one.
