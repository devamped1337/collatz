---
name: theory/models_computation/tao_power_rate/L15642_signed_order_at_the_right_endpoint
desc: |
  A parity difference stays nonnegative near the right
  endpoint even after each surviving positive mass moves
  one denominator step to the right. First arrivals for
  the reflected map give the main term. The sign near
  zero remains open.
tags: []
sources: []
id: L15642
statement: |
  Use T(2v)=v, T(2v+1)=3v+2. At integer p>=1 place +1 for
  odd x and -1 for even x at r=T^p(x)/3^J, 1<=x<=2^p, J the
  odd departure count. Let s_p(r) be the net mass, N(r) the
  reduced denominator, S_p(t) the sum through t, D_p(t) the
  sum through t after moving each positive net mass to r+1/N(r).
  For U(2v)=v, U(2v+1)=3v+1 on positive integers let A(d,j)
  count first visits to one including time zero with d even
  and at most j odd departures. At q_j=1-3^(-j), 1<=j<p,
  s_p(q_j)=A(p-j,j)-2A(p-j-1,j)<=0, zero iff p-j=2.
  Also s_p(q_p)=1, s_p(1)=-1, D_p(1-)=D_p(1)=S_p(1)=0.
  Put Y=3^p(1-t) and R=sum over 1<=l<p, 3^l<Y of
  2A(l-1,p-l)-A(l,p-l). For 0<Y<=3^(p/3) one has
  D_p(t)=R>=0 and S_p(t)=R+[Y<=1]. Using L15430 proof (7)
  and L15547 proof Section 4, when log_3(Y)/p tends to
  a in (0,2/3) as p tends to infinity, D_p(t) and S_p(t)
  are each (3/2)^(a p+o(p)). For every fixed e>0, for all
  sufficiently large p one has D_p(t)>=0 throughout
  1-3^(-(1/3+e)p)<=t<=1. [map: shortcut T and reflected U]
status: proved
tier: 0
depends_on: [L15430, L15547, L15640]
created: 2026-12-26T23:04:21Z
updated: 2026-12-26T23:04:21Z
---

# theory/models_computation/tao_power_rate/L15642_signed_order_at_the_right_endpoint

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15642_signed_order_at_the_right_endpoint/_proof|_proof]]: Reflect the dyadic block into the fixed point of the
minus map. Compare the exact margin from arrivals with
the cost of a first crossing at a prescribed site.
Split off cycles before counting the crossing words.

[[theory/models_computation/tao_power_rate/L15642_signed_order_at_the_right_endpoint/evidence/_index|evidence/]]: Enumerate the two forward maps on complete dyadic blocks.
Verify the endpoint atoms, all jumps in the exact interval,
and the contributions at three moving cuts per date.

***

**Near one, the signed sum stays nonnegative even after
moving the surviving positive masses one step to the right.**

## Statement

Use $T(2v)=v$, $T(2v+1)=3v+2$. For each integer $p\ge1$
take $1\le x\le2^p$, let $J_p(x)$ count odd departures,
and put $r=T^p(x)/3^{J_p(x)}$. At $r$ add one for odd $x$
and subtract one for even $x$. Write $s_p(r)$ for the net
mass there, $s_p^\pm(r)=\max(\pm s_p(r),0)$, and $N(r)$
for the reduced denominator. Put
$$
 S_p(t)=\sum_{r\le t}s_p(r),\qquad
 D_p(t)=\sum_{r+1/N(r)\le t}s_p^+(r)-\sum_{r\le t}s_p^-(r).
$$

Use $U(2v)=v$, $U(2v+1)=3v+1$ on positive integers.
Let $A(d,j)$ count starts first reaching one with $d$ even
and at most $j$ odd departures, including the empty visit.
For $q_j=1-3^{-j}$,
$$
   s_p(q_j)=A(p-j,j)-2A(p-j-1,j)\le0\qquad(1\le j<p),
$$
with equality exactly at $p-j=2$. Also $s_p(q_p)=1$,
$s_p(1)=-1$, and $D_p(1^-)=D_p(1)=S_p(1)=0$.

Put $Y=3^p(1-t)$ and
$$
 R=\sum_{\substack{1\le l<p\\3^l<Y}}
      \big(2A(l-1,p-l)-A(l,p-l)\big).
$$
For $0<Y\le3^{p/3}$ one has $D_p(t)=R\ge0$ and
$S_p(t)=R+[Y\le1]$. Thus $D_p(t)\ge0$ on the whole
interval $1-3^{-2p/3}\le t\le1$ at every date.

If $\log_3 Y/p\to a\in(0,2/3)$ as $p\to\infty$, then
$$
 D_p(t)=(3/2)^{ap+o(p)},\qquad S_p(t)=(3/2)^{ap+o(p)} .
$$
For each fixed $\epsilon>0$ and all sufficiently large $p$,
$$
           D_p(t)\ge0\qquad(1-3^{-(1/3+\epsilon)p}\le t\le1).
$$

## What it says

Cancellation takes place at each atom before displacement.
Since $S_p(t)\ge D_p(t)$, the same intervals work for the
ordinary sum. The strict cutoff $3^l<Y$ includes the correct
ties when the cut passes through a reflected arrival.

## What it does not give

The two asymptotic estimates allow different values at the
same cut. They do not decide the sign at the boundary exponent
$a=2/3$ or at cutoffs tending to zero. This gives
no exclusion of escape or of further cycles.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L15547_reflected_series_for_a_dyadic_ray/_index|L15547]]
uses the reflected first visits in a series along a dyadic
ray. [[theory/models_computation/tao_power_rate/L15430_weighted_inverse_counts_at_positive_targets/_index|L15430]]
bounds weighted inverse counts. The order here requires
individual signs after grouping by the reduced rational
and a bound for the other starts near a moving cut.

**The search behind "new".** On 2026-12-26 the ledger, nearby
theory, research pages, and library cards were checked for
reflected counts, signed atoms, right endpoints, inverse
words, and the negative fixed point. No outside literature
search was made.

## Standing

Proved, tier 0. Working arguments on signed ternary rows
supplied the reflection, terminal interval, and crossing
analysis. A Codex (GPT-6) reader independent of the source
writers and card author read the source arguments, checked
the use of the two exponential inputs below, and tested
small cases through date 11. The reading included the evidence
driver. It did not cover this final proof page or card.
The Codex (GPT-6) card author derived the endpoint identities,
the margin using the strict layer comparison, and the crossing
estimate using the indicated corpus results. The two earlier
exponential estimates were read at the passages used and
taken as inputs. No independent verification record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L15640_reflected_counts_with_an_odd_budget/_index|L15640]]
supplies the all-budget ratio, hence the exact signs and a
strict lower bound for each margin from level three on.
For the asymptotic part only,
[[theory/models_computation/tao_power_rate/L15547_reflected_series_for_a_dyadic_ray/_index|L15547]]
in Section 4 of its proof supplies the reflected row exponent
and the lower count at half the even budget.
[[theory/models_computation/tao_power_rate/L15430_weighted_inverse_counts_at_positive_targets/_index|L15430]]
in the first line of (7) of its proof gives the weighted
bound at arbitrary ternary addresses for biases through
one half. All three inputs are at tier 0.

## How to verify

In the [proof](_proof.md) check the use of the upper tail
at a tie, the two exceptional factors in (4), and the removal
of the cycle suffix before applying (7). The
[[theory/models_computation/tao_power_rate/L15642_signed_order_at_the_right_endpoint/evidence/_index|direct checks]]
compare integer jumps with the exact formulas and count
crossings at three moving cuts per date from date three on.

## Roadmap

The right intervals are proved. Extending the sign to
smaller cutoffs requires control beyond the entropy
comparison in Section 6.
