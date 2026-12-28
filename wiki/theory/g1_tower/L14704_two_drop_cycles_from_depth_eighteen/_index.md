---
name: theory/g1_tower/L14704_two_drop_cycles_from_depth_eighteen
desc: |
  The bounded-drop inequalities of L10772 with quadratic
  approximation constants for d t <= 2^8192 and exponent 25/6 for
  all d t, at both tolls. At floor one, two drops are impossible
  from depth 18 for toll +1 and toll -1 alike.
tags: []
sources: []
id: L14704
statement: |
  Use the notation of L10772: Q = 3^d > A = 2^h with d, h >= 1, and
  2^K_i m_(i+1) = Q m_i + s a positive odd integer cycle of period
  t with K_i >= h, where s = 1, or s = -1 and Q - A >= 2. R counts
  the letters K_i > h, theta = log2 3 and rho = d theta/h. For
  constants C > 0 and alpha > 0 put M(t) = log2(1 + C (dt)^alpha).
  (a) If d t <= 2^8192, then with C = 8230 R/ln 2 and alpha = 1,
  Q - A < C (dt)^alpha for s = 1, Q - A - 1 < C (dt)^alpha for
  s = -1, and t < M(t) (sum_(j=0)^(R-1) rho^j)/h. For every d and t
  the same holds with C = 2^53 R and alpha = 25/6.
  (b) For h = 1 and R <= 2 no such cycle exists for any d >= 18,
  for either sign of s.
  Clause (a) uses Corollary 6.2 of the proof of L13505 and L14700.
  Clause (b) uses L10772 and L328, and Corollary 6.2 of the proof
  of L13505, but not L14700.
  [map: positive toll cycles with multiplier 3^d, toll +1 or -1]
status: proved
tier: 0
depends_on: [L328, L10772, L13505, L14700]
created: 2026-12-24T10:50:53Z
updated: 2026-12-26T04:14:58Z
---

# theory/g1_tower/L14704_two_drop_cycles_from_depth_eighteen

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L14704_two_drop_cycles_from_depth_eighteen/_proof|_proof]]: Replace the L328 separation in the proof of L10772 by
Corollary 6.2 of L13505 or by L14700, at either sign. For two
drops at floor one, L328 bounds the period, the quadratic form
excludes each depth up to 999, and L328 alone does the rest.

[[theory/g1_tower/L14704_two_drop_cycles_from_depth_eighteen/evidence/_index|evidence/]]: Certify the period ceilings under L328 and under the quadratic
constants at every depth from 18 to 999, check the tail at depth
1000, and show where the method stops: depth 17, and depth 212
under L328 alone.

***

**At floor one a positive integer cycle with multiplier $3^d$ and
toll $\pm1$ has more than two drops once $d\ge18$.**

## Statement

Use the notation of
[[theory/g1_tower/L10772_bounded_drop_depth_obstruction/_index|L10772]]:
$Q=3^d>A=2^h$ with $d,h\ge1$, and
$$
 2^{K_i}m_{i+1}=Qm_i+s
$$
a positive odd integer cycle of period $t$ with $K_i\ge h$, where
$s=1$, or $s=-1$ and $Q-A\ge2$. Let $R$ count the letters
$K_i>h$, and put $\theta=\log_2 3$ and $\rho=d\theta/h$. For
constants $C,\alpha>0$ put $M(t)=\log_2(1+C(dt)^\alpha)$.

* **(a)** If $dt\le2^{8192}$, then with $C=8230R/\ln2$ and
  $\alpha=1$,
  $$
   Q-A<C(dt)^\alpha\ (s=1),\qquad Q-A-1<C(dt)^\alpha\ (s=-1),\qquad
   t<\frac{M(t)}h\sum_{j=0}^{R-1}\rho^j .
  $$
  For every $d$ and $t$ the same holds with $C=2^{53}R$ and
  $\alpha=25/6$.
* **(b)** For $h=1$ and $R\le2$ no such cycle exists for any
  $d\ge18$, for either sign of $s$.

Clause (a) uses Corollary 6.2 of the
[[theory/g0_cycles/L13505_cycle_spread_five_halves/_proof|proof of L13505]]
and [[theory/g0_cycles/L14700_two_sided_log_bound/_index|L14700]].
Clause (b) uses L10772,
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]] and
Corollary 6.2, but not L14700.

## What it says

L10772 bounds $Q-A$ by the separation of $N=\sum K_i$ from
$dt\theta$, which it takes from L328 with $C=360R/\ln2$ and
$\alpha=133/10$. The toll $-1$ gives $N<dt\theta$, so the bound is
needed at both signs. Corollary 6.2 of L13505 gives
$|N-dt\theta|>1/(8230dt)$ while $dt\le2^{8192}$, and L14700 gives
$|N\ln2-dt\ln3|>2^{-53}(dt)^{-25/6}$ always.

For (b), L328 first bounds the period: for each $18\le d\le999$ it
gives $t<T_1(d)$ with $dT_1(d)$ far below $2^{8192}$. Then clause
(a) with the quadratic constants gives a much smaller period bound
$T_2(d)$, and $3^d-3\ge(16460/\ln2)\,dT_2(d)$ excludes the depth.
For $d\ge1000$, L328 alone gives $t<d^2$ and then
$3^d-3>1039d^{39.9}$, which excludes every such depth. L10772
reaches $d\ge213$ for toll $+1$ only.

## What it does not give

At $d=17$ the period ceiling used here with the constant $8230$
does not exclude two drops. This gives no example of a cycle at
$d\le17$. The further thresholds of the
[[theory/g1_tower/L10772_bounded_drop_depth_obstruction/certificates|L10772 certificates]],
for other floors and drop counts, and the table of
[[theory/g1_tower/L14465_period_and_spread_of_unit_toll_cycles/_index|L14465]]
are not redone here. Cycles with unbounded drop count are not
touched.

## What was on file and what is new

[[theory/g1_tower/L10772_bounded_drop_depth_obstruction/_index|L10772]]
proves the inequalities with the L328 constants and excludes two
drops at floor one for $d\ge213$ and toll $+1$. Its certificates
give the other thresholds.
[[theory/g1_tower/L14465_period_and_spread_of_unit_toll_cycles/_index|L14465]]
improves the toll $+1$ cutoff to $212$ with a sharper sum over run
starts. New here are the constants of (a), the cutoff $18$, and the
toll $-1$ case of the cutoff.

**The search behind "new".** A search on 2026-12-24 with `git grep`
of the ledger, the theory and research pages, the library's cards
and the paper's parts for bounded-drop cutoffs, the depths $18$,
$212$ and $213$, the toll $-1$ form $Q-A-1$, cycles of
$2^{K_i}m_{i+1}=3^dm_i\pm1$ and later uses of L10772 found L10772,
its certificates, L14465,
[[theory/g1_tower/pointwise_slack/L15005_unit_toll_cycles_against_slack_suppliers/_index|L15005]],
which concerns unit toll cycles with every $K_i$ large and excludes
none, and the research pages that use them, and no
cutoff below $212$. No search of the literature outside the
repository was made.

## Standing

Proved, tier 0. The result is author-recorded and no independent
verification record is filed. The substitution and the cutoff $18$
come from a working text by Claude Opus (versions 5.5 and 5.6). A
second reader, a separate fresh-context session of Claude Opus
(versions 5.5 and 5.6) charged to refute that text, found it to
hold. The card's author, a separate session of Claude Opus (versions
5.5 and 5.6) that took no part in the working text or its check,
derived the proof on this card, with the tail argument for
$d\ge1000$, and checked every depth from $18$ to $999$ in exact
arithmetic. The run identities of L10772, L328, L14700 and
Corollary 6.2 of the proof of L13505 are used as stated. Before the
card was filed, a further separate fresh-context session of Claude
Opus (versions 5.5 and 5.6) rederived each step of the proof and ran
the evidence; that reading is not a review under the verification
rules and confers no tier. Every reader is a language model in its
own context and none is a human reader; the author and the readers
are one model family in separate contexts.

**Dependency roles.** The tier 0
[[theory/g1_tower/L10772_bounded_drop_depth_obstruction/_index|L10772]]
supplies the run identities (1) to (8) of its proof, which use no
approximation bound, and with L328 the period bound used in (b). The
tier 1 [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]]
bounds the period for $18\le d\le999$, so that $dt\le2^{8192}$, and
handles every $d\ge1000$. Corollary 6.2 of the proof of the tier 0
[[theory/g0_cycles/L13505_cycle_spread_five_halves/_index|L13505]]
gives the quadratic constants; it rests on Khinchin's Theorems 13 and
19. The tier 0
[[theory/g0_cycles/L14700_two_sided_log_bound/_index|L14700]] gives
the constants $2^{53}R$ and $25/6$ and rests on the published bounds
on primes that L13505 uses.

## How to verify

In the [proof](_proof.md) check that the separation is used at both
signs, that a period ceiling is certified by one power comparison and
the monotonicity of $M(t)/t$, and the tail inequalities at
$d=1000$. Then run the
[[theory/g1_tower/L14704_two_drop_cycles_from_depth_eighteen/evidence/_index|evidence program]],
which certifies both period ceilings and the exclusion at every depth
from $18$ to $999$.

## Roadmap

Redo the certificates of L10772 for larger drop counts and floors
with the constants of (a), and the depth table of L14465. The
growth condition (11) of L10772 should improve in the same way, with
$25/6$ in place of $133/10$; that is not checked here.
