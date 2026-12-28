---
name: theory/models_computation/tao_power_rate/L15555_pointwise_transfer_and_cycle_entry
desc: |
  For a biased inverse equation on positive integers, a bound
  on the maxima at crossings of a sequence of heights tests
  for escape. Positivity on units gives a criterion for reaching
  one. A polynomial lower bound at small gaps gives a criterion
  for logarithmic time to finitely many cycles.
tags: []
sources: []
id: L15555
statement: |
  Use T(2x)=x, T(2x+1)=3x+2 on positive integers. Units are
  prime to three. For 1<s<2 set q=1/(1+3^(s-1)), p=1-q,
  lambda=1/(2^s q), d=ln(1/lambda)/ln(3/2). Set w=q at even
  sites and 3p at odd sites, A k(y)=sum_(Tx=y) w(x)k(x).
  Use finite nonnegative k. Condition M is that the liminf over
  positive integers X tending to infinity of the maximum of
  k(Tx)/X^(s+d) for x<X<=Tx is finite (empty maximum zero).
  If k>=A k eventually, then along any escape y_n=T^n x with
  k(x)>0 and the inequality at all y_n for n>=1, we have
  k(y_n)>=exp(-200s/3) k(x)(y_n/x)^s lambda^(-n) and
  k(y_n)/y_n^(s+d) tends to infinity. At each fixed s the
  following are equivalent. All starts reach cycles with product
  of w on a lap below one. There exists k positive on units
  with k>=A k everywhere and M. There exists k positive on
  units with k=A k everywhere and k(y)/y^s summable, or
  equivalently bounded. At s=3/2 these are equivalent to all
  starts reaching one, even if in the inequality test positivity
  on units and k>=A k are required only at y>=11. There is an
  absolute b>0 for which the following are equivalent. All starts
  x enter one of finitely many cycles in O(ln(2x)) steps. For
  some 1<s<2 there exists k>=A k eventually with M and, for
  some c>0 and m>=0, at least one x in [N,N+N^b] with
  k(x)>=c x^(-m) for every large integer N. For some 1<s<2
  there exists k=A k everywhere with k>=1 on units and
  sum_y k(y)/y^s finite. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13805, L14150]
created: 2026-12-26T11:39:58Z
updated: 2026-12-26T11:51:21Z
---

# theory/models_computation/tao_power_rate/L15555_pointwise_transfer_and_cycle_entry

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15555_pointwise_transfer_and_cycle_entry/_proof|_proof]]: Two choices of height give a uniform contraction in the tail
and the critical bound at crossings. A forward sum and a
chain of doublings give opposite sources for the same equation.

[[theory/models_computation/tao_power_rate/L15555_pointwise_transfer_and_cycle_entry/evidence/_index|evidence/]]: Check the shift and the threshold at eleven, the level
crossings, and the two opposite sources in the construction
of a positive solution.

***

**At $s=3/2$, every positive start reaches one if and only
if the integer inverse equation below has a nonnegative
solution positive on units with $k(y)/y^{3/2}$ bounded.**

## Statement

Take $T(2x)=x$, $T(2x+1)=3x+2$ on positive integers. A unit
is a positive integer prime to three. For $1<s<2$ put
$$
 q=\frac1{1+3^{s-1}},\quad p=1-q,\quad
 \lambda=\frac{1+3^{s-1}}{2^s},\quad
 d=\frac{\ln(1/\lambda)}{\ln(3/2)}.
$$
Set $w(x)=q$ at even sites and $w(x)=3p$ at odd sites.
All functions $k$ below are finite and nonnegative on the
positive integers. Define
$$
 Ak(y)=\sum_{Tx=y}w(x)k(x)
      =qk(2y)+3p\,{\bf1}_{y\equiv2\bmod3}\,k((2y-1)/3),
$$
omitting the second term off its class. Use the condition
$$
 \liminf_{X\to\infty} X^{-s-d}
                   \max_{x<X\le Tx} k(Tx)<\infty .                \tag{M}
$$
Here $X$ runs through positive integers and an empty maximum
is zero.

**Escape.** Suppose $k\ge Ak$ at all sufficiently large sites.
On any escape $y_n=T^n x\to\infty$ with $k(x)>0$ and the
inequality at every $y_n$ for $n\ge1$,
$$
 k(y_n)\ge e^{-200s/3} k(x)(y_n/x)^s\lambda^{-n},
 \qquad \frac{k(y_n)}{y_n^{s+d}}\longrightarrow\infty .          \tag{1}
$$

**Fixed parameter.** For each $s$ the following are equivalent.

1. Every positive start reaches a cycle $C$ with
   $\prod_{x\in C}w(x)<1$, counting one lap.
2. There is a $k$ positive on units with $k\ge Ak$ everywhere
   and satisfying (M).
3. There is a $k$ positive on units with $k=Ak$ everywhere and
   $\sum_{y\ge1} k(y)/y^s<\infty$.
4. There is a $k$ positive on units with $k=Ak$ everywhere and
   $\sup_{y\ge1} k(y)/y^s<\infty$.

At $s=3/2$ these are equivalent to every start reaching one.
For this parameter one may even require the inequality and
unit positivity in condition 2 only at $y\ge11$.

**Logarithmic entry time.** There exists an absolute $b>0$
such that the following are equivalent.

1. Every positive $x$ reaches one of finitely many cycles
   within $O(\ln(2x))$ steps, with a common implied constant.
2. For some $1<s<2$ there is a $k$ satisfying (M) with
   $k\ge Ak$ at all sufficiently large sites. For some fixed
   $c>0$ and $m\ge0$, each $[N,N+N^b]$ for sufficiently large
   integers $N$ contains an $x$ with $k(x)\ge c x^{-m}$.
3. For some $1<s<2$ there is a $k$ with $k=Ak$ everywhere,
   $k\ge1$ on units, and $\sum_{y\ge1} k(y)/y^s<\infty$.

## What it says

Only an odd step can cross $X$ from below. Thus (M) needs
one upper bound along an unbounded sequence of heights,
only on the outputs $y\equiv2\bmod3$ with
$(2y-1)/3<X\le y$. A bound of order $X^{s+d}$ on the sum
there, or on the maximum throughout $[X,(3X+1)/2]$, also
suffices on that sequence.

In the last test, a polynomial lower bound on a set with
bounded gaps is enough. Allowing gaps up to a small power of
the height still forces a polynomial lower bound at every
sufficiently large unit. The time bound then comes from the
number of steps of geometric growth before the orbit reaches
a fixed finite interval.

## What it does not give

The construction of $k$ in each reverse direction assumes
the corresponding orbit conclusion. The logarithmic test
allows extra cycles. In (1) the needed positive value has to
occur on the path where the subsequent inequalities hold.
A density equation holding almost everywhere for ternary
Haar measure gives no such values on the positive integers,
a set of measure zero.

## What was on file and what is new

[[theory/models_computation/pair_trace/L9195_integrable_adjoint_certificate/_index|L9195]]
uses a strict inequality for a squared odd-return operator
to test for escape. The
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/global_inverse_mass/_index|forward Green sum]]
gives positive weights for powers of the slopes without
the multiplier $\lambda^{-1}$ per step.
[[theory/g0_cycles/L902_positive_inverse_green_potential/_index|L902]]
constructs a potential at a specific rate for inverse odd
gaps. Here the equality is homogeneous, the upper bound can
be checked at crossings, and the cycle product enters the
criterion at the chosen $s$.
[[theory/models_computation/tao_power_rate/L13804_simultaneous_first_visits/_index|L13804]]
already synchronizes growing blocks at prescribed odd unit
targets. We use prescribed times at general unit targets to
spread the lower bound.

**The search behind "new".** On 2026-12-26 the ledger, theory,
research, library, and pending changes were searched for
pointwise transfer, superharmonic weights, summable quotients,
inverse powers, $k(2y)$, $3p$, sparse maxima, syndetic sets,
and logarithmic cycle entry. A comparison with weighted counts
at moving targets concerns the same logarithmic conclusion
through a growth rate of finite sums. The present criteria
use one function on the integers. No outside literature
search or priority claim is made.

## Standing

Recorded at tier 0. Astra writers proposed the positive
transfer tests, the shift by one half, the crossing bound,
and the construction with cancelling sources. A separate
Astra reader examined the arguments independently of the
writers and the card's author. The author derived the tests
here, including the fixed-parameter criterion by cycle product,
the direct use of $y+1$ at the crossing exponent, and the
lower bound for polynomial gaps from prescribed visit times.
The cited inputs are used at their recorded standing.
No independent verification record is filed.

**Dependency roles.** [[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|L14150]]
supplies the elementary reciprocal bound on escapes for
the explicit constant in (1).
[[theory/models_computation/tao_power_rate/L13805_intervals_of_exact_first_visits/_index|L13805]]
supplies growing blocks with a common visit time for the
lower bound in the logarithmic criterion. Both are tier 0.

## How to verify

In the [[theory/models_computation/tao_power_rate/L15555_pointwise_transfer_and_cycle_entry/_proof|proof]]
check the two different height shifts, the positive
predecessor off each cycle, the range where the lower
bound propagates, and the cost of all repeated laps.
The [[theory/models_computation/tao_power_rate/L15555_pointwise_transfer_and_cycle_entry/evidence/_index|exact checks]]
include the cutoff at eleven and the balance of the two
sources at positive integer sites.

## Roadmap

To apply the test at $s=3/2$ one still needs integer values
with the required sign, inequality, and crossing bound
without first assuming convergence.
