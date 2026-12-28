---
name: theory/models_computation/tao_power_rate/L15863_angular_differences_of_binary_loss
desc: |
  At phases one rotation apart the losses approach one
  another at every fixed phase. This holds uniformly
  exactly in the absence of escape. Each escaping start
  forces a difference at every late odd departure.
tags: []
sources: []
id: L15863
statement: |
  Use positive T(2u)=u, T(2u+1)=3u+2. Put theta=log_2 3,
  Z_n(x)=2^n T^n(x)/3^J_n(x) with J_n(x) the number of odd
  departures before n, and Q(x)=lim Z_n(x). Let W_n(x;s)
  sum 1/b over b=2^(k+s), k integral, Z_n(x)<=b<Z_(n+1)(x).
  Set L_n(s)=sum_(x>=1) W_n(x;s), Delta V(s)=V(s+theta)-V(s).
  Write h(x) for the first date minimizing 2^(i/128) T^i x
  and P(x)=T^h(x) x. For V_(Z,D,n) the sum of W_n over
  escaping starts with P(x)<=Z and h(x)<=D, the supremum
  over phases of abs(Delta(L_n-V_(Z,D,n))) tends to zero
  in the order limsup n, limsup D, limit Z, each to infinity.
  For every fixed s, Delta L_n(s) tends to zero. This is
  uniform in s iff no positive orbit escapes. For each x
  with T^n x tending to infinity, Q(x) is finite and some
  integer K>=1 gives, at every sufficiently late n with
  T^n x odd, max_(0<=l<K) abs(Delta L_n(log_2 Z_n(x)+l theta))
  >=1/(2K Q(x)), l integral. Thus the lower Cesaro mean
  of sup_s abs(Delta L_n(s)) is at least 1/(2 theta K Q(x)).
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L328, L14150, L15862]
created: 2026-12-27T02:29:53Z
updated: 2026-12-27T02:29:53Z
---

# theory/models_computation/tao_power_rate/L15863_angular_differences_of_binary_loss

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15863_angular_differences_of_binary_loss/_proof|_proof]]: Difference the strict arrival row before summing over
dates. Count ordered intervals in each band together.
A finite set of limiting phases determines the number
of shifts needed to detect a given escape.

[[theory/models_computation/tao_power_rate/L15863_angular_differences_of_binary_loss/evidence/_index|evidence/]]: Compare angular differences before and after grouping
strict arrivals by odd count. Include both endpoints
of crossing intervals and the outer binomial indices.

***

**The difference across one rotation detects escape at
the very dates when an escaping orbit leaves an odd site.**

## Statement

Use $T(2u)=u$, $T(2u+1)=3u+2$ on positive integers.
Write $J_n(x)$ for the number of odd departures before $n$,
$\theta=\log_2 3$, $Z_n(x)=2^n3^{-J_n(x)}T^nx$, and
$Q(x)=\lim_n Z_n(x)$, possibly infinite. Set
$$
 \begin{aligned}
 W_n(x;s)&=\sum_{k\in\mathbb Z}2^{-k-s}
                    [Z_n(x)\le2^{k+s}<Z_{n+1}(x)],\\
 L_n(s)&=\sum_{x\ge1}W_n(x;s),\qquad
 \Delta V(s)=V(s+\theta)-V(s).
 \end{aligned}
$$
All phases are taken modulo one. The norm is the supremum
over **all** phases, including the boundary points.

Let $h(x)$ be the first date minimizing $2^{i/128}T^ix$
for $i\ge0$, and put $P(x)=T^{h(x)}x$. A start escapes if
$T^nx\to\infty$. For positive integers $Z,D$ put
$$
 V_{Z,D,n}(s)=
   \sum_{\substack{x\ {\rm escaping}\\ P(x)\le Z,\ h(x)\le D}}
                        W_n(x;s).
$$
The set is finite since $x\le2^D Z$ on it. Then
$$
 \lim_{Z\to\infty}\limsup_{D\to\infty}\limsup_{n\to\infty}
            \|\Delta(L_n-V_{Z,D,n})\|_\infty=0.              \tag{1}
$$
Consequently
$$
 \begin{aligned}
 &\Delta L_n(s)\longrightarrow0
                  &&\text{for every fixed }s,\\
 &\|\Delta L_n\|_\infty\longrightarrow0
                  &&\Longleftrightarrow\quad\text{no escape}.
 \end{aligned}                                                \tag{2}
$$
For every escaping $x$, $Q(x)<\infty$ and there is an integer
$K=K_x\ge1$ such that, at every sufficiently late $n$ with
$T^nx$ odd,
$$
 \max_{0\le l<K}|\Delta L_n(\log_2 Z_n(x)+l\theta)|
                    \ge\frac1{2KQ(x)}.                       \tag{3}
$$
Here $l$ is integral. In particular
$$
 \liminf_{M\to\infty}\frac1M\sum_{n<M}\|\Delta L_n\|_\infty
                     \ge\frac1{2\theta KQ(x)}.               \tag{4}
$$

## What it says

The shift is fixed. Each escape supplies a finite list of
translates to test at its current height. The length of
that list is independent of the date. No separation of
limiting phases of different orbits is assumed.

## What it does not give

A small difference does not control the absolute loss at
a prescribed phase. Convergence of $L_n(0)$ and the
existence of escaping starts remain open. The cutoff in
(1) retains complete arrival rows.

## What was on file and what is new

An individual jump compares one boundary with its left
limit. Here the two phases are a fixed distance apart.
[[theory/models_computation/tao_power_rate/L15862_positive_approximation_of_binary_loss/_index|L15862]]
estimates moving errors in averages along selected lengths.
In (1) the approximation holds at individual dates.

**Search scope.** On 2026-12-27 the ledger, related theory,
research, and library cards and proposed threshold results
were checked for angular differences, moving phases,
binomial rotations, and completed heights. This comparison
is local to the corpus. No priority claim is made.

## Standing

Proved, tier 0. The statement and argument come from
working notes on ordered crossings. The card author
(GPT-6) derived the difference estimate, the summation
over dates, and the converse, taking the inputs below
at their stated scope. No verification record is filed.
A separate GPT-6 reader checked the argument in the working
text at the stated hypotheses. This reading confers no tier.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L15862_positive_approximation_of_binary_loss/_index|L15862]]
at tier 0 supplies the expansion at the first minimum,
the limit before it, the duration convolution with sixth
moments, and the summable reciprocals of heads.
[[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|L14150]]
at tier 0 gives the elementary occupation and reciprocal
bounds on distinct segments.
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]]
at tier 1 bounds successive denominators of $\theta$.
It carries the use of
[[../library/rhin_1987_pade_effective_measures/proposition|Rhin's Proposition on p. 160]],
whose statement the library checked. The statement is
taken as published through L328.

## How to verify

Check the outer indices in the [proof](_proof.md), count
all dates of each run together, and choose $K$ before the
accuracy in (1). The
[[theory/models_computation/tao_power_rate/L15863_angular_differences_of_binary_loss/evidence/_index|finite tests]]
compare the angular difference on strict arrivals with
the regrouped sum and test adjacent binomial masses.

## Roadmap

The criterion is proved. Proving that the supremum in
(2) tends to zero would exclude escape.
