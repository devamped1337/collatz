---
name: theory/g1_tower/L14617_moving_deficit_without_a_clock_hypothesis
desc: |
  Under Evertse's Theorem 2, a tending toll-one chain has
  infinitely many indices where the next three clocks are
  small against the elapsed clock. The moving deficit of
  L12064 therefore holds on an infinite set with no clock
  hypothesis. It holds only on some infinite set.
tags: []
sources:
  - "J.-H. Evertse, On sums of S-units and linear recurrences, Compositio Mathematica 53 (1984), no. 2, 225-244, Theorem 2, display (14) (p. 228)"
id: L14617
statement: |
  Assume Evertse (1984), Theorem 2, display (14), over Q with
  places infinity, 2, 3, as L12063 uses it. Let positive integers
  m_j with fixed odd m_0=M satisfy
  2^(r_(j+1)+1)m_(j+1)=3^r_j m_j+1, with r_j>=1 tending to
  infinity. Use the notation of L12064: sigma_i=sum_(h<=i)r_h,
  N_i=sigma_i-r_0+i, a=log2 3, and h_i, Phi_1, Phi_2 as there.
  Then there is an infinite set I of indices along which
  (r_i+r_(i+1)+r_(i+2))/N_i tends to zero. Along I,
  h_i=aN_i+o(N_i), Phi_1=(2a+1)N_i+o(N_i) and
  Phi_2=(a+2)N_i+o(N_i), so Phi_1/h_i tends to 2+1/a and
  Phi_2/h_i to 1+2/a, both below 3.
  [map: shortcut T toll-one complete-prefix forms]
status: proved
tier: 0
depends_on: [L12063, L12064]
created: 2026-12-24T10:48:54Z
updated: 2026-12-26T05:00:01Z
---

# theory/g1_tower/L14617_moving_deficit_without_a_clock_hypothesis

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L14617_moving_deficit_without_a_clock_hypothesis/_proof|_proof]]: If every three-clock window were a fixed fraction of the
elapsed clock, k windows would multiply it beyond the
factor a that L12063 allows. Hence the windows are small
on an infinite set, where L12064 applies.

***

**Under Evertse's Theorem 2 the small future clocks that L12064 assumes
occur on an infinite set of indices of every tending toll-one chain.**

## Statement

Assume Evertse (1984), Theorem 2, display (14), over $\mathbb Q$ with
the places $\infty,2,3$, as
[[theory/g1_tower/L12063_toll_one_fixed_window_clock/_index|L12063]]
uses it. Let positive integers $m_j$ with fixed odd $m_0=M$ satisfy
$$
   2^{r_{j+1}+1}m_{j+1}=3^{r_j}m_j+1,
$$
with integers $r_j\ge1$ tending to infinity. Use the notation of
[[theory/g1_tower/L12064_complete_prefix_moving_deficit/_index|L12064]]:
$\sigma_i=\sum_{h\le i}r_h$, $N_i=\sigma_i-r_0+i$, $a=\log_23$, and the
heights $h_i$ and prices $\Phi_1,\Phi_2$ defined there.

There is an infinite set $I$ of indices with
$$
     \frac{r_i+r_{i+1}+r_{i+2}}{N_i}\to0\qquad(i\to\infty,\ i\in I).
$$
Along $I$,
$$
 h_i=aN_i+o(N_i),\quad \Phi_1=(2a+1)N_i+o(N_i),\quad
 \Phi_2=(a+2)N_i+o(N_i),
$$
so $\Phi_1/h_i\to2+1/a$ and $\Phi_2/h_i\to1+2/a$, both below $3$.
[map: shortcut T toll-one complete-prefix forms]

## What it says

L12064 assumes that the next three clocks are $o(N_i)$ on an infinite
set. L12063 bounds every fixed window of clocks against the elapsed
clock by the factor $a$. A product of window ratios that stay above
$1+c$ would exceed $a$, so the three-clock windows are small infinitely
often. The deficit of L12064 then holds with no hypothesis beyond
Evertse's theorem.

## What it does not give

The proof gives no conclusion at every sufficiently large index.
The bound in L12063 alone permits
$r_i+r_{i+1}+r_{i+2}\ge c\,\sigma_{i-1}$ infinitely often. At such
indices the argument for the formulas of L12064 need not apply.
The statement excludes no chain. It
concerns a single representation, and a different representation may
have no deficit. Like L12063, it has no effective constant.

## What was on file and what is new

L12064 keeps the small-clock condition as a hypothesis, and the
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/run_series/charged_modules/moving_deficit|research page on the moving deficit]]
calls it the retained sufficient small-height hypothesis. L12063 states
the fixed-window bound for the same chains.
[[theory/g1_tower/pointwise_slack/L8837_subexponential_path_clocks/_index|L8837]]
also gives the small windows: a tail of the chain, with $D_i=r_i$,
$K_i=r_{i+1}+1$ and toll one, is a path of its class, so $\sigma_j$ grows
more slowly than any exponential in $j$, and windows of ratio at least
$1+c$ at all large indices would make it grow exponentially. No page
applied either bound to the hypothesis of L12064. New here is only that
application: the deficit of L12064 on an infinite set of every tending
toll-one chain, under Evertse's theorem alone.

**The search behind "new".** The search on 2026-12-24 covered the
ledger, the research and theory pages, the library's cards and the
paper, for L12063 with L12064, small future clock, small-height
hypothesis and L8837 with toll-one. Only the ledger, the chapter index
and one research index name L12063 and L12064 together, and none
derives the small clocks. No search of the literature outside the
repository was made.

## Standing

Author-recorded at tier 0. No independent verification record is filed.
Every session named here is a session of Claude Opus (versions 5.5 and
5.6). The join comes from a working text written by one session. A
second reader, a separate session in a fresh context charged to refute
that text, checked it and rechecked the application of Evertse's theorem
inside L12063. No third reader is recorded. The card's author, a
separate session that took no part in the working text or its check,
derived the proof for the card. A further session in a fresh context
rederived each step of the proof before the card was filed. That reading
is not a review under the verification rules and confers no tier. Every
reader is a language model in its own context, and none is a human
reader. The author and the readers are of one model family, in separate
contexts.

**Dependency roles.**
[[theory/g1_tower/L12063_toll_one_fixed_window_clock/_index|L12063]]
(tier 0) supplies the bound $\limsup_J\sigma_{J+r}/\sigma_{J-1}\le a$ at
one fixed $r$.
[[theory/g1_tower/L12064_complete_prefix_moving_deficit/_index|L12064]]
(tier 0) supplies the asymptotics on any infinite set where the clock
hypothesis holds.
[[../library/evertse_1984_sums_of_s_units/theorem_2|Evertse (1984), Theorem 2]]
supplies display (14) inside L12063, over $\mathbb Q$ with
$S=\{\infty,2,3\}$, $T=\{2\}$ and dimension $r+1$. The library holds
it at the read status claims checked, proof not verified.

## How to verify

Read the [proof](_proof.md). Check that the window length $r=3k-1$ is
fixed before $J$ tends to infinity, and that $N_i\ge\sigma_{i-1}-r_0$.

## Roadmap

A bound for the windows at all large indices, or for windows whose
length grows, is open; L12063 records that its constants are not uniform
in the window length.
