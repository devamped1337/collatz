---
name: theory/models_computation/tao_power_rate/L16120_one_sided_correction_gaps
desc: |
  In an escaping component the corrections from one odd level
  accumulate exactly on later levels and one. Approaches from
  above require unboundedly early levels. An inverse series
  characterizes such approaches, and a factorial factor sharpens
  the finite-depth separation. Escape remains open.
tags: []
sources: []
id: L16120
statement: |
  On a component of positive integers tending to infinity
  under T(2x)=x, T(2x+1)=3x+2 let U be the odd return,
  g(x)=v_2(3x+1), H_l(x) the sum of the first l gaps g.
  For odd x set q(x)=product_(a>=0) (1+1/(3U^a x))^(-1).
  Use integer levels j with j(Ux)=j(x)+1. Let D_i contain
  precisely the q values at level i of units (positive odds
  prime to three) and F_i={1} union all D_j with j>=i.
  Then closure(D_i)=F_i and F_i' = F_(i+1) for the set of
  accumulation points. The intersection over i is {1}.
  Fix a unit m at level i and r(y)=m(q(y)/q(m)-1).
  For units with j(y)>=i-K, r(y)>0, integer K>=0, we have
  r(y)>=c_m max(1,K! exp(-C K)) / product_(s=0 to K-1)(1+3^s)
  with c_m>0 and absolute C>0. One can take c_m=1/4 if
  m and Um minimize q on their respective unit levels.
  There are infinitely many such m. For these m, no
  positive integer w prime to three below 3^k(m+1/3),
  nor 3^k m itself, meets m at a common shortcut date
  with k more odd departures from m than w, for any k>=1.
  For general m the meeting with 3^k m is impossible for
  all large k and when it occurs gives a unit y on level
  i+1 with r(y)=1/(3*4^k). Unit q values approach q(m)
  from above iff there are l>=1, z_0=U^l m and units z_a,
  U z_a=z_(a-1) for all a>=1, with G_a=sum_(b=1 to a)g(z_b)
  and sum_(a>=1)3^(a-1)2^(-G_a)=z_0-3^l 2^(-H_l(m)) m.
  At least one unit m in the component has no such path.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13827, L13888]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16120_one_sided_correction_gaps

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16120_one_sided_correction_gaps/_proof|_proof]]: Extract a bounded site from a path with substantial correction.
Compare dyadic spacings at successive levels and count distinct
small numerators. An inverse limit gives the right-gap test.

[[theory/models_computation/tao_power_rate/L16120_one_sided_correction_gaps/evidence/_index|evidence/]]: Check the unit created from an adjusted meeting and the
integer and series recurrences on two inverse paths per start.

***

**At bounded depth behind a unit there is a gap to its right.
The exact criterion for losing the gap uses an infinite path.**

## Statement

Take $T(2v)=v$, $T(2v+1)=3v+2$ on positive integers.
Work in one meeting component whose paths tend to infinity.
For an odd $x$ let $g(x)=v_2(3x+1)$, $Ux=(3x+1)/2^{g(x)}$,
and $H_l(x)=\sum_{a<l}g(U^a x)$, starting at $a=0$. Define
$$
 q(x)=\prod_{a\ge0}\left(1+\frac{1}{3U^a x}\right)^{-1}.
$$
Number the odd levels by $j(Ux)=j(x)+1$, fixing one odd
site at level zero. A unit is an odd integer prime to three.
Let $D_i$ be the set of $q$ values of units at level $i$,
and $F_i=\{1\}\cup\bigcup_{j\ge i}D_j$.

**Successive accumulation sets.** With prime denoting the set
of accumulation points,
$$
 \overline{D_i}=F_i,\qquad F_i'=F_{i+1},\qquad
 \bigcap_{i\in\mathbb Z} F_i=\{1\}.
$$

**Separation.** Fix a unit $m$ at level $i$, and put
$r(y)=m(q(y)/q(m)-1)$. There are $c_m>0$ and absolute $C>0$
such that for every integer $K\ge0$ and every unit $y$ with
$j(y)\ge i-K$ and $r(y)>0$,
$$
 r(y)\ge c_m\frac{\max\{1,K!e^{-CK}\}}
                         {\prod_{s=0}^{K-1}(1+3^s)}.             \tag{1}
$$
If $m,Um$ attain the minima of $D_i,D_{i+1}$ respectively,
one may take $c_m=1/4$. There are infinitely many such pairs.

**Meetings.** Call a meeting adjusted by $k\ge1$ if for some
$t\ge0$ the sites $T^t w,T^t m$ agree and the count of odd
inputs before $t$ from $m$ exceeds that from $w$ by $k$.
For $w=3^k m$ such a meeting is impossible for all sufficiently
large $k$. When it occurs it yields a unit at level $i+1$
with $r=1/(3\cdot4^k)$. For the minimizing pairs above, it is
impossible for every $k\ge1$, as is an adjusted meeting with
any $w$ prime to three satisfying $0<w<3^k(m+1/3)$.

**Right limits.** Unit values approach $q(m)$ strictly from
above if and only if for some $l\ge1$ there is an infinite
path of units $z_0=U^l m$, $Uz_a=z_{a-1}$ for $a\ge1$, with
$$
 \sum_{a\ge1}3^{a-1}2^{-G_a}
      =z_0-3^l2^{-H_l(m)}m,\qquad G_a=\sum_{b=1}^a g(z_b).     \tag{2}
$$
The sum is real. At least one unit in the component admits
no such path for any $l$.

## What it says

Every additional accumulation operation discards exactly
one level. The bound (1) quantifies the cost of allowing
earlier levels. In (2), both the value of the sum and the
legality of every inverse step matter.

## What it does not give

The right side of (1) tends to zero. It does not show a
positive gap at each unit or settle existence of an escape.

## What was on file and what is new

L13828 uses the order of level minima for ratios of inverse
maxima. L13829 studies the records of their shortcut times.
L15489 counts the sources on a single level. Here the
comparison is with all unit corrections on all levels above
a moving lower bound. Distinct small integer numerators on
short ranges of levels give the factorial in (1). These
comparisons are internal to the corpus.

## Standing

Author-recorded at tier 0. The card author (GPT-6) read the
working argument on correction gaps and derived the accumulation,
separation, meeting, and inverse-path arguments here. The two
inputs below are used at their recorded scope. No independent
verification record is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.** [[theory/models_computation/tao_power_rate/L13888_paired_unit_criterion/_index|L13888]]
gives infinitely many unimprovable pairs on escape.
[[theory/models_computation/tao_power_rate/L13827_product_of_meeting_ratios/_index|L13827]]
supplies nullity and attainment of left gap endpoints in the
proof of the final existence assertion.

## How to verify

In the [proof](_proof.md), check the orientation of the
correction ratio, the divisibility at adjacent levels, and
the subsequence choice in the inverse construction. The
[[theory/models_computation/tao_power_rate/L16120_one_sided_correction_gaps/evidence/_index|finite tests]]
use ordinary paths, with no escape assumption in the code.

## Roadmap

The criterion is exact. Whether an escaping component can
have the required gap remains open.
