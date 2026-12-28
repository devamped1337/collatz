---
name: theory/models_computation/tao_power_rate/L15855_left_intervals_at_dyadic_cuts
desc: |
  At five dyadic points the shifted signed sum stays
  nonnegative throughout a left interval. Both sums
  have the same growth exponent inside it. A smaller
  interval needs only the finite layer estimates.
tags: []
sources: []
id: L15855
statement: |
  Use T(2v)=v, T(2v+1)=3v+2. At date p put +1 for odd x
  and -1 for even x at r=T^p(x)/3^J, 1<=x<=2^p, J the
  odd departure count. S_p(t) sums the net masses through
  t. D_p(t) first moves positive net masses right by the
  reciprocal of their reduced denominators. Take b/2^h
  in {1/8,1/4,3/8,1/2,3/4} in lowest terms, integer n>=1,
  p=n+h, 0<=delta<1/3, t=(b-delta)/2^h, Y=3^n delta.
  Then D_p(t)>=0 for 12Y<=3^(n/3) and also for all large
  n and delta<=3^(-13n/25) using only finite layer bounds.
  Using the exponential estimates in L15642, if log_3(Y)/n
  tends to a in (0,2/3) as n tends to infinity, S_p(t) and
  D_p(t) are each (3/2)^(an+o(n)). For each fixed e>0,
  D_p(t)>=0 throughout delta<=3^(-(1/3+e)n) for all large n.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L15640, L15642, L15854]
created: 2026-12-27T02:22:18Z
updated: 2026-12-27T02:22:18Z
---

# theory/models_computation/tao_power_rate/L15855_left_intervals_at_dyadic_cuts

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15855_left_intervals_at_dyadic_cuts/_proof|_proof]]: Reflect a longer block and retain its last few steps.
Their offsets change the arrival margin by a bounded
factor in its argument. The remaining new crossings
involve at most eight sites at each odd count.

[[theory/models_computation/tao_power_rate/L15855_left_intervals_at_dyadic_cuts/evidence/_index|evidence/]]: Compare forward rows with reflected groups before
and after cancellation. Check all relevant jumps
at the five centers for finite dates.

***

**To the left of five dyadic points, the shifted parity
sum stays nonnegative and has the same growth exponent
as the ordinary sum.**

## Statement

Let $T(2v)=v$, $T(2v+1)=3v+2$ and let $J_p(x)$ count
odd departures in $p$ steps. At $r=T^p x/3^{J_p(x)}$
write $s_p(r)$ for the number of odd starts minus the
number of even starts over $1\le x\le2^p$ and $N(r)$
for the reduced denominator. Define $s_p^\pm(r)=\max(\pm s_p(r),0)$
and
$$
 S_p(t)=\sum_{r\le t}s_p(r),\qquad
 D_p(t)=\sum_{r+1/N(r)\le t}s_p^+(r)-\sum_{r\le t}s_p^-(r).
$$
Take $b/2^h\in\{1/8,1/4,3/8,1/2,3/4\}$ in lowest terms.
Put $p=n+h$ with integer $n\ge1$, and take
$$
        0\le\delta<1/3,\qquad t=(b-\delta)/2^h,
        \qquad Y=3^n\delta .
$$
We have $D_p(t)\ge0$ for $12Y\le3^{n/3}$. Using only
finite layer estimates, this sign also holds throughout
$\delta\le3^{-13n/25}$ for all sufficiently large $n$.

With the exponential estimates of L15642, whenever
$\log_3 Y/n\to a\in(0,2/3)$ as $n\to\infty$, we have
$$
       S_p(t)=(3/2)^{an+o(n)},\qquad
       D_p(t)=(3/2)^{an+o(n)} .
$$
For every fixed $\epsilon>0$ and all sufficiently large
$n$, uniformly at the five centers,
$$
             D_p(t)\ge0\quad
                (0\le\delta\le3^{-(1/3+\epsilon)n}).
$$

## What it says

The ordinary sign follows on the same intervals since
$S_p(t)\ge D_p(t)$. The estimates allow a change in the
center with $n$. The scale $Y$ uses the number of steps
before the final $h$ steps.

## What it does not give

The common exponent allows different values of the two
sums. There is no sign conclusion here at exponent
$a=2/3$, on right neighborhoods, or near zero.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L15642_signed_order_at_the_right_endpoint/_index|L15642]]
estimates the margin near one.
[[theory/models_computation/tao_power_rate/L15854_one_more_trit_at_reflected_arrivals/_index|L15854]]
bounds the displacement loss at the five exact centers.
The left intervals require a comparison for nonzero
offsets. Both the arrival threshold and the possible
crossing sites change in the final steps.

**The search behind "new".** The local search on
2026-12-27 covered the ledger, related theory and
research, and library cards for signed order, reflected
counts, dyadic cuts, and endpoint intervals. No outside
literature search was made.

## Standing

Proved, tier 0. A working argument on signed ternary
rows supplied the transfer to the five centers. The
GPT-6 card author derived the two comparisons for
arrival groups, the finite growth bound, and the
reduction of the remaining terms to prescribed sites.
The author ran exact tests of both orders. The earlier
estimates were read at the passages used and taken as
inputs. No independent verification record is filed.
A separate GPT-6 reader checked the argument in the working
text at the stated hypotheses. This reading confers no tier.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L15640_reflected_counts_with_an_odd_budget/_index|L15640]]
supplies the finite block minimum in its proof (4).
[[theory/models_computation/tao_power_rate/L15642_signed_order_at_the_right_endpoint/_index|L15642]]
supplies the arrival signs and margins, the step product,
and, for the larger interval, the exponential estimates
on the margin and on counts at prescribed triples.
These last estimates use L15547 and L15430 through
L15642. Only the finite offset and width tests in
[[theory/models_computation/tao_power_rate/L15854_one_more_trit_at_reflected_arrivals/_index|L15854]]
are needed from that claim. All direct inputs are tier 0.

## How to verify

In the [proof](_proof.md) check the order of cancellation
in (2), the threshold factors on visits to one, and the
eight extra sites at the final date in (6). The
[[theory/models_computation/tao_power_rate/L15855_left_intervals_at_dyadic_cuts/evidence/_index|integer jump checks]]
compare shifting at the two possible stages and test
the small interval at every jump for finite dates.

## Roadmap

The transfer is complete for the stated left intervals.
It leaves open the sign beyond the exponential range.
