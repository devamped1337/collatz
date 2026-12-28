---
name: theory/models_computation/tao_power_rate/L16042_marked_slice_hessian/_proof
desc: |
  Condition on the number of trials at one. Jensen's
  inequality gives a lower bound by squared partial sums.
  Disjoint blocks with zero sums give a positive subspace.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16042_marked_slice_hessian/_proof

***

Use the notation of
[[theory/models_computation/tao_power_rate/L16042_marked_slice_hessian/_index|L16042]]
and the estimates of L16020 at tilt $1/16$. Write $P=P_{n,m}$
and $H=P(\mathbf1)>0$. The term from $x=1$ alone is positive.
Constants below may depend on $\delta$.

## 1. Mass of a range of arrival dates

For the first global minimum of the tilted path, let $A_i(v)$
sum $1/x$ over odd starts with $i$ odd departures before that
cut at head $v$, with no size cutoff. There is no head strictly
earlier, since from every earlier site the tilted value drops
by the cut. Mark each visit independently with the indicated
probability. For a path from $v$ let $f_v(t)$ be the probability
of success number $m+1$ at date $t$, counting from zero. Thus
$$
 H\le\sum_v\sum_{i=0}^n A_i(v) f_v(n-i)
     \ll\sum_{v\ {\rm head}}\frac1v\ll1.
$$
Here L16020 supplies $A_i(v)\ll1/v$ and summability. For each
$v$ the date probabilities sum to at most one.

Under the monomial law retain the start as part of the outcome,
using each start's nonnegative contribution to the coefficient.
For $L\in I$ take the event that the cut is at one with
$i=n-L$ odd departures. The cutoff $x\le2^{12n}$ removes at
most $2^{-6n}5^i$ from $A_i(1)$. Indeed each target $y$ has at
most one parent per gap $g\ge1$, since the changed arrow goes
to $1819\equiv1\bmod3$ with no ordinary parent at gap one.
Each odd parent $x$ satisfies $2^g y\le4x$, so
$\sum_{Ux=y}x^{-1/2}\le2y^{-1/2}\sum_{g\ge1}2^{-g/2}<5y^{-1/2}$.
Iterate and use $1/x\le2^{-6n}x^{-1/2}$ on omitted starts.
As $i\ge2\delta n-\sqrt n$, L16020 gives a uniform positive
lower bound for the remaining mass from $A_i(1)\to w_1>0$.

All previous trials before the cut are inactive, leaving $L$
fair trials and the final required success. Hence each of these
disjoint events has probability at least
$$
       \frac{c}{H}2^{-L-1}\binom Lm\gg n^{-1/2}.              \tag{1}
$$
At $L=2m$ use Stirling's formula. For $L$ increasing by one,
the multiplier $(L+1)/(2(L+1-m))$ is between $1-O(n^{-1/2})$
and one, for at most $\sqrt n$ steps. Given this event, the
selected set $J$ is uniform among the $m$-subsets of the
first $L$ positions in backwards order.

## 2. Positive directions

For a real vector $d$ indexed in this order, put
$D_L=\sum_{i=1}^L d_i$ and $Y=\sum_{i\in J}d_i$. By
multiaffinity, with the Hessian indexed in the same order,
$$
 \frac{d^\top P''(\mathbf1)d}{H}
   =\mathbb E Y^2-\mathbb E\sum_{i\in J}d_i^2
   \ge \frac{c'}{\sqrt n}\sum_{L\in I}D_L^2-\|d\|_2^2.
                                                               \tag{2}
$$
Indeed drop the nonnegative second moments from the remaining
starts and use (1) and Jensen's inequality. The mean given
each event is $(m/L)D_L$, with $m/L$ bounded below.

Take $t=\lceil C n^{1/4}\rceil$ and pack consecutive disjoint
blocks of $2t$ positions inside $I$, leaving fewer than $2t$
unused. Give each block its own real value on its first half
and the opposite value on the second. Set the vector to zero
elsewhere. The partial sums return to zero after each block.
On a block of amplitude $a$ the sum of squares of partial sums
is $a^2(2t^3+t)/3$, at least $t^2/3$ times the squared norm on
that block. For $C$ fixed large enough, (2) is positive for
every nonzero vector in this subspace of dimension
$\lfloor |I|/(2t)\rfloor\gg n^{1/4}$. By the spectral theorem
the Hessian has at least this many positive eigenvalues.
The log Hessian is $P''/H$ minus the outer product of the
log gradient with itself, so restricting to vectors orthogonal
to that gradient loses at most one dimension. The same
restriction to a kernel loses at most the rank of any further
symmetric correction.

## 3. Correlations

Let $Z=|J\cap I|$. On the event indexed by $L$ in (1), its
conditional mean is $m(L-2m+1)/L$. As a function of real $L$
in this interval, the derivative $m(2m-1)/L^2$ is bounded below
by a positive constant. The first and last quarters have
probabilities bounded below by (1), with conditional means
separated by $\gg\sqrt n$. Use the partition by the events
and their complement. The variance of the conditional mean
is half the expected squared difference of two independent
copies, hence $\gg n$ by restricting to the two quarters.
The full variance is at least as large. The individual
indicator variances sum to $O(\sqrt n)$, leaving $\gg n$
in the sum of covariances over $O(n)$ ordered distinct pairs.
This proves the assertion.
