---
name: theory/g0_cycles/L15532_convexity_near_odd_spread_four
desc: |
  For sufficiently large least odd period P and odd spread
  at most 4+(log_2 P)^(-5), the ordered dyadic lifts are
  strictly convex even across the end of the list. On arcs
  shorter than a specified multiple of sqrt(P), a sum of
  two lifts identifies the pair. Only O(log log X) distinct
  such periods occur through X.
tags: []
sources: []
id: L15532
statement: |
  Use S(x)=(3x+1)/2^(e(x)), e(x)=v_2(3x+1), on positive odd
  integers. Write log=log_2, theta=log 3. Fix b>79/19.
  On a cycle of least period P>=2 with minimum M, maximum RM,
  and A=sum e(x) in one lap, suppose R<=4+(log P)^(-b).
  Order the unique lifts 2^r x in [4M,8M), r integral, as
  Y(0)<...<Y(P-1), and set Y(j+P)=2Y(j) for integer j.
  The following hold for all sufficiently large P, using
  L14700(a) with its prime and continued fraction inputs.
  The threshold may depend on b and on the fixed c in (b).
  (a) Put lambda=2^(1/P). Uniformly for integers
  0<h<k<=P/(log P)^b let B=1+lambda^k-2lambda^h and
  D_j=Y(j+k)-2Y(j+h)+Y(j). Then |B|>=(1-o(1))/(16M).
  For every integer j, D_j>0 if B>0 and D_j<=0 if B<0.
  The ranks where any such D_j vanishes occupy
  O(P(log P)^(1-b)) classes modulo P. In particular
  Y(j+2)-2Y(j+1)+Y(j)>0 for every integer j.
  (b) On any W+1 consecutive integer ranks, 1<=W=o(P),
  each nonzero real d occurs as Y(u)-Y(v) on at most
  1+(ln(2)/4+o(1))W^2/P+O(P^2/M) ordered pairs, uniformly.
  For fixed 0<c<2/sqrt(ln 2) and W<=c sqrt(P) a sum of two
  lifts there determines its unordered pair with repetition.
  (c) Put C=(2-theta)5theta/3+(2theta-3)3/2 and rho=theta/C,
  so 2.172958<1+rho<2.172959. Then M>>(P/log P)^(1+rho).
  The reduced fraction A/P is an upper continued fraction
  convergent of theta, with next denominator of order M/P
  and next partial quotient of order M/P^2. Distinct such
  periods P<P' satisfy P'>>P^rho/(log P)^(1+rho).
  There are O(log log X) distinct such P<=X.
  [map: odd Syracuse]
status: proved
tier: 0
depends_on: [L14700]
created: 2026-12-26T11:34:20Z
updated: 2026-12-26T11:34:20Z
---

# theory/g0_cycles/L15532_convexity_near_odd_spread_four

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15532_convexity_near_odd_spread_four/_proof|_proof]]: A congruence prevents a negative difference from turning
positive. Separation of the exceptional ranks handles zero.
Increasing gaps then let short records of mark differences
determine the starting rank.

[[theory/g0_cycles/L15532_convexity_near_odd_spread_four/evidence/_index|evidence/]]: Exact checks of the local sign cases, recovery of a difference
on short integral paths, and a rational enclosure of the
exponent for the minimum.

***

**Near odd spread four, the gaps between consecutive ordered
lifts strictly increase, including the gap to twice the first
lift and the one after it.**

## Statement

On positive odd integers take $e(x)=v_2(3x+1)$ and
$S(x)=(3x+1)/2^{e(x)}$. Write $\log=\log_2$, $\theta=\log 3$.
Fix $b>79/19$, for instance $b=5$. Consider a cycle of least
period $P\ge2$ with minimum $M$, maximum $RM$, and
$A=\sum_x e(x)$ over one lap. Suppose
$$
                    R\le4+(\log P)^{-b}.
$$
Multiply each site $x$ by the unique power of two $a$ that
puts it in $[4M,8M)$. Order these lifts as
$Y(0)<\cdots<Y(P-1)$ and extend to integer ranks by
$Y(j+P)=2Y(j)$. The conclusions below hold for all sufficiently
large $P$ using the logarithm estimate under Standing. The
threshold may depend on $b$ and on the fixed $c$ in (b).

**(a) Triples.** Put $\lambda=2^{1/P}$. For integers
$0<h<k\le P/(\log P)^b$, set
$$
  B=1+\lambda^k-2\lambda^h,\qquad
  D_j=Y(j+k)-2Y(j+h)+Y(j).
$$
Uniformly in the offsets,
$$
 |B|\ge\frac{1-o(1)}{16M},\qquad
 \begin{cases}
    D_j>0 & \text{if } B>0,\\
    D_j\le0 & \text{if } B<0
 \end{cases}
 \qquad(j\in\mathbb Z).
$$
Only $O(P(\log P)^{1-b})$ ranks modulo $P$ can have equality
for any of these comparisons, counting their union. In particular
$$
            Y(j+2)-2Y(j+1)+Y(j)>0\qquad(j\in\mathbb Z).
$$

**(b) Local sums.** Take any $W+1$ consecutive ranks with
$1\le W=o(P)$. Uniformly in this arc and in real $d\ne0$,
the number of ordered pairs $(u,v)$ there with $Y(u)-Y(v)=d$
is at most
$$
        1+\left(\frac{\ln 2}{4}+o(1)\right)\frac{W^2}{P}
             +O(P^2/M).
$$
For each fixed $0<c<2/\sqrt{\ln 2}$ and $W\le c\sqrt P$, a sum
$Y(u)+Y(v)$ on the arc determines the unordered pair of ranks,
even if $u=v$.

**(c) Minimum and periods.** Put
$$
 C=(2-\theta)\frac{5\theta}{3}+(2\theta-3)\frac32,\qquad
 \rho=\frac{\theta}{C},\qquad 2.172958<1+\rho<2.172959 .
$$
Then $M\gg(P/\log P)^{1+\rho}$. The fraction $A/P$ is reduced
and is a simple continued fraction convergent of $\theta$
from above. Its next denominator is $\asymp M/P$ and its
next partial quotient is $\asymp M/P^2$. For distinct periods
$P<P'$ meeting the spread condition,
$$
                    P'\gg P^\rho/(\log P)^{1+\rho}.
$$
There are $O(\log\log X)$ distinct such periods up to $X$.

## What it says

Even when $R$ exceeds four by the allowed amount, the sign
of the exponential comparison controls every translated triple.
Writing $E_j=Y(j+1)-Y(j)$, this gives
$E_{P-2}<E_{P-1}<2E_0$ at the seam. A difference spanning
any fixed number of ranks then determines where it starts.
Recording the changes of two nearby lifts over successive
odd steps gives the estimate on $M$ in (c). It makes the
error $O(P^2/M)$ in (b) tend to zero.

## What it does not give

The sign argument uses the fact that three marks from $\{2,4\}$
can form an arithmetic progression only when they agree.
Equality of sums allows the two marks in a pair to trade places
from one date to the next. The proof gives no uniqueness over
a whole lap or at the endpoint $c=2/\sqrt{\ln 2}$. It gives no
starting period and no bound on how many cycles share a period.

## What was on file and what is new

[[theory/g0_cycles/L2643_bounded_lift_rank_rotation/_index|L2643]]
and [[theory/g0_cycles/L13774_mantissa_rank_structure_of_a_cycle/_index|L13774(A)]]
already give a rank rotation below spread eight. Lemma 10.2 of
[[theory/g0_cycles/L13505_cycle_spread_five_halves/_proof|the proof of L13505]]
gives strict convexity for triples inside the list in its
$5/2$ argument. It uses $M>P^4$ to dominate an $O(P)$ error
by curvature of order $M/P^2$. Here the signs follow from
integrality and the spacing of exceptional ranks. The estimate
on $M$ follows afterwards.

[[theory/g0_cycles/L15528_signed_differences_of_exponential_labels/_index|L15528]]
bounds difference multiplicities on a longer interval for
general perturbed exponential labels in its height range.
Part (b) uses the exact cycle recurrence to reach uniqueness on
short arcs. With the finite-place Subspace Theorem,
[[theory/g0_cycles/L15529_minimum_growth_at_bounded_odd_spread/_index|L15529]]
gives the stronger $\liminf\log M/\log P>2.532$ when
$\limsup R\le4$. The estimate in (c) gives a route from
convexity to spacing without that theorem.

The count $O(\log\log X)$ also follows by combining coprimality
with [[theory/g2_divergence/L13504_wide_band_endpoint_count/_index|L13504(c)]]
and the fraction comparison in the proof. Its bound
$P\le M^{0.4998}$ for large $M$ and $R<5$ already gives
a minimum exponent above two, under its Subspace Theorem input.
[[theory/g0_cycles/L15015_periods_in_short_intervals/_index|L15015]]
bounds counts in moving intervals without restricting the spread.

**The search behind "new".** On 2026-12-26 the ledger, theory,
research, library, and pending changes were searched for rank
rotations, ordered lifts, convex lists, second differences,
equal pair sums, Sidon sets, repeated differences, odd spread,
periods and convergents, $1+\lambda^k-2\lambda^h$,
$4+(\log P)^{-5}$, and $2.17295$. I found no corresponding
all-rank sign comparison or uniform local uniqueness result
extending above four. No outside literature search was made.

## Standing

Author-recorded at tier 0. An Astra writer supplied the
working argument for the signs, the entropy bound, the
multiplicity estimate, and the period consequences. A separate
Astra reader independent of that writer and the card author
read the complete argument, including the case of a triple
across the seam and the conditioning on both offset values.
The Astra card author derived all these steps, used one
exceptional set for all triples, and included a derivation of
the continued fraction criterion. No independent verification
record is filed.

**Dependency roles.** The tier 0
[[theory/g0_cycles/L14700_two_sided_log_bound/_index|L14700(a)]]
gives $|a\ln2-q\ln3|>2^{-53}q^{-79/19}$ for every integer $a$
and every integer $q\ge1$. It bounds $\log M$ and separates
visits to the exceptional arc. Part (b) with exponent $25/6$
suffices for $b=5$. We take this estimate as stated, including
the prime bound, continued fraction theorems, and finite
calculations used through
[[theory/g0_cycles/L13505_cycle_spread_five_halves/_index|L13505]].
Those inputs were not rederived here. The other claims above
are comparisons.

## How to verify

In the [proof](_proof.md), check which rank supplies the
exponent in (3), why a zero needs an exceptional predecessor,
and why the numerator in (5) is divisible by four at a wrap.
In (6) the lower bound conditions on the values of both offsets.
The upper bound uses independence given the starting rank.
The [finite checks](evidence/_index.md) cover local sign cases,
the recovery of short differences, and the numerical exponent.

## Roadmap

The lower bound on $M$ in (c) is compatible with the upper
bound $M\ll P^{1+79/19}$ from the logarithm estimate. The
count of periods alone does not exclude cycles throughout
this band or settle
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526, exclusion of every nontrivial positive integer cycle]].
