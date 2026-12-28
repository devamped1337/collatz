---
name: research/models_computation/tao_power_rate/optimal_segments
title: Long segments with one maximizing ancestor
desc: |
  At a permanent minimum, all ancestors maximizing the multiplier
  above the same floor lie in a short interval. Counting their
  parity words bounds the number of changes through one lap.
  On escape a single ancestor wins on the whole tail.
tags: []
sources: []
created: 2026-12-24T06:35:00Z
updated: 2026-12-27T05:30:29Z
---

# Long segments with one maximizing ancestor

***

Suppose some positive start misses one. Take an odd integer $z>1$
prime to three whose odd returns never fall below $z$, as in
[[research/models_computation/tao_power_rate/fixed_minimum|the fixed minimum estimate]].
We bound how often another path staying above the same floor can
improve the largest multiplier on the path from $z$. When $z$ is
the least odd unit in its component the floor is automatic.

## Ancestors and switches

Use $T(2u)=u$, $T(2u+1)=3u+2$ on positive integers. On odd
integers put $g(x)=v_2(3x+1)$ and $Sx=(3x+1)/2^{g(x)}$. A unit
is prime to three. Every odd return is a unit. A path missing one
has a least odd site after its first odd return, so such a $z$
exists. Consider odd unit starts reaching some $y_i=S^i z$.
Require their paths through that site to stay at least $z$.
One can choose $z$ to be the least odd unit among all starts
whose paths meet the given path, allowing different arrival times.
Then all odd sites on these incoming paths belong to the same
component and are units. Every intervening even site is at
least the next odd site, so the floor imposes no further condition.

For $r\ge0$ write
$$
 P_r(x)=\frac{3^r}{2^{\sum_{j<r}g(S^jx)}},\qquad
 Q_r(x)=\prod_{j<r}\left(1+\frac1{3S^jx}\right),\qquad
 S^rx=xP_r(x)Q_r(x).
$$
For an odd unit $y\ge z$ put
$$
 M(y)=\max\{P_r(w):w\text{ an odd unit},\ r\ge0,\ S^rw=y,\ S^j w\ge z\ (0\le j\le r)\}.
$$
The empty path gives one. A contender with multiplier at least one
has $w\le y$. For each such $w$ its first arrival is best, since
a further lap has multiplier $1/Q_r(y)<1$ for a return of length
$r>0$ to $y$. This proves attainment.

Here $M(y)$ maximizes the multiplier over all lengths $r$
subject to the floor. The winners of
[[theory/models_computation/tao_power_rate/L15335_three_consecutive_cost_winners/_index|L15335]]
minimize $w/2^{H_r(w)}$ at fixed $r$, where $H_r(w)$ is the
shortcut duration of the $r$ returns.

Call the edge $u\to Su$ a switch if
$$
                     M(Su)>P_1(u)M(u).
$$
The reverse strict inequality is impossible by concatenation.
On a string without switches any maximizing path to its first
site extends optimally through every site. Conversely every prefix
of a maximizing path is maximizing, since a better prefix would
improve the whole path. Ties cost no switch.

## Bound and consequences

Let $y_0,\ldots,y_{N-1}$ be distinct, $N\ge1$. On a periodic
tail we may take $N$ equal to the preperiod plus one least period,
so $y_N$ is the first repeat. Put
$$
 H=1+z(Q_N(z)-1),\qquad p=\log_3 2,\qquad
 h=-p\log_2 p-(1-p)\log_2(1-p).
$$
The number of distinct maximizing starts for all $y_0,\ldots,y_N$
together, and the number of switches on the $N$ edges, are each
$$
       \ll \frac{H^h}{(\ln(2H))^{3/2}},\qquad
       H\ll\min(N,z^{.97}).                                    \tag{1}
$$
All constants are absolute. In particular a single start maximizes
at every site on a segment of at least
$$
                   cN^{1-h}(\ln(2N))^{3/2}                       \tag{2}
$$
consecutive distinct odd sites for some absolute $c>0$. Indeed
cut the first $N$ sites at switches and take the longest piece,
using that $u^h/(\ln(2u))^{3/2}$ is eventually increasing and
absorbing bounded $u$ in the constant.

On escape the bound is uniform in $N$, so after finitely many
switches a single maximizing path extends forever. In particular
its start $w$ satisfies $P_j(w)=M(S^jw)>1$ for every $j>0$,
since $3^j$ is never a power of two. Compare
[[theory/g2_divergence/L4721_positive_potential_minimum/_index|the minimum of the limiting potential]]
for the unrestricted ancestor problem.

On a cycle of $K$ odd sites there is at least one switch, since
equality around the lap would give $P_K=1$. With $N$ through
the first repeat, cutting the circle at switches gives a segment
of at least $cK(\ln(2H))^{3/2}/H^h$ sites on the cycle itself.
In particular one can always start at the cycle minimum and
apply (2) with $N=K$, keeping the floor on incoming paths.

## Reciprocal sum on a simple path

We give the short counting argument used in
[[theory/g2_divergence/L13914_first_meetings_on_successive_rises/_proof|the estimate for long visits]].
On a finite shortcut path of distinct sites the number in
$[2^b,2^{b+1})$ is $O(2^{.97b})$ for each integer $b\ge0$.
Indeed remove the last $b$ sites, or all if fewer. The map $T^b$
is injective on the remaining list. In any full interval of
$2^b$ consecutive integers the first $b$ parities run once over
all binary words. Adding $2^i$ preserves the first $i$ parities
and changes the site at date $i$ by a power of three,
so the two lifts have opposite next parities.

The number with more than $.61b$ odd departures in $b$ steps
is at most $2^{bH_2(.61)}$ by the binomial bound, where $H_2$
is binary entropy. For the others, expanding the affine steps
gives $T^b x\le(2+b)3^{.61b}$ since each additive term is at
most $3^{.61b}$. Both $H_2(.61)$ and $.61\log_2 3$ are less
than $.97$. This proves the count, including the discarded sites.

A list of distinct successive odd sites expands through its last
odd site to a simple shortcut path. A repeated even site would
give the same next odd site twice. Summing the count by size
therefore gives
$$
                 \sum_{j<N}\frac1{y_j}\ll z^{-.03}.
$$
The trivial bound is $N/z$, so $\ln Q_N(z)\ll\min(N/z,z^{-.03})$.
Exponentiating proves the bound for $H$ in (1).

## Counting all maximizing starts

If $w$ wins at $y_i$ with $i\le N$, then $S^r w=y_i$ for some
$r$ and $P_r(w)\ge P_i(z)$. Hence
$$
               z\le w\le y_i/P_i(z)=zQ_i(z)\le z+H-1.          \tag{3}
$$
Put $k=\lfloor\log_2 H\rfloor$. Even if $w$ reaches its target
early, follow it for $k$ shortcut steps. All sites are at least
$z$ since each even site is at least the next odd unit. Up to
the first repetition the reciprocal sum is $O(z^{-.03})$ by
the same count, and the remaining terms cost at most $k/z$.
For $J$ odd departures this gives
$$
 \frac{3^J}{2^k}
 =\frac{T^k w}{w}
   \prod_{0\le t<k,\ T^t w\text{ odd}}
                 \left(1+\frac1{3T^t w}\right)^{-1}
 \ge \frac z{z+H-1}\exp(-O(z^{-.03}+k/z))\gg1.
$$
The same bound holds at every earlier date. Thus for some
absolute $C\ge1$ each candidate word has
$Z_i=(\log_2 3)J_i-i\ge-C$ throughout $0\le i\le k$, where
$J_i$ counts the ones in the first $i$ bits. The interval (3)
contains at most $2^{k+1}$ integers. Each parity word occurs
at most twice.

Give the bits independent bias $p$ towards one. A word has
probability $2^{-hk+\chi Z_k}$ where $\chi=\log_3(p/(1-p))>0$.
By [[theory/models_computation/tao_power_rate/L14526_first_contact_past_binary_length/_proof|the ballot bound in L14526 (6)]],
the probability of staying above the floor $-C$ and ending
at any particular height $v\ge-C$ is at most
$$
              O\big((2+C+v)(1+k)^{-3/2}\big).
$$
Apply that bound to the walk shifted by $C-1$, so the floor
is $-1$. Divide by the word probability at $v$ and sum over
the possible $v$, spaced by $\log_2 3$. The sum of
$(2+C+v)2^{-\chi v}$ is bounded. This gives (1) for starts.

## Assigning switches to starts

For a switch into $y_i$, $1\le i<N$, take any maximizing path
to $y_i$. It cannot use the edge from $y_{i-1}$ as its last
edge. If it previously hit any of $y_0,\ldots,y_{N-1}$, it
followed their forward orbit from there. Until the first repeat
on the orbit from $z$, the only possible last edge into $y_i$
on that list is from $y_{i-1}$. After the first repeat the only
additional possibility is the closing edge into the first cycle
site. Thus apart from that one site, each switch requires a
start whose first contact with the list is its target. Distinct
such targets require distinct starts. Allowing also the last
edge into $y_N$ adds at most two exceptions in total. This
proves (1).

## A stronger count on the short interval

With the finite-place rational Subspace Theorem and the integer
checks of L13886, for every fixed $s>0.90679804$ the number
of maximizing starts and the number of switches are both
$O_s(H^s)$. In particular, for $s<1$ one obtains a segment of
length $\gg_s N^{1-s}$. This count includes all ties.

Use the relative descent estimate of
[[theory/g2_divergence/L14043_relative_descent_on_translated_intervals/_index|L14043]]
on $V=\max(2,\lceil H\rceil)$ consecutive integers starting at $z$.
Its moment estimate, with $a=0.90679804$ and with no corrections,
gives for a suitable $l=\lceil A_s\log_2 V\rceil$
$$
 \sum_{z\le w<z+V}
 \left(\min_{0\le i\le l}\frac{T^i w}{w}\right)^{1-a}
                  \ll_s V^s .
$$
Indeed the minimum including time zero is at most the quantity
$D(w)$ there, by using the zero schedule. Every winning start
in (3) stays at least $z$ forever, including after arrival.
Its minimum ratio is at least $z/(z+H-1)\gg1$ by (1).
Thus the moment counts even short incoming paths. The argument
assigning switches applies without change.

With the inputs of
[[theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/_proof|L14098, Section 6]],
the count on a simple path used above is $O(X^\xi)$ through
$X$ for some $\xi<0.906311$. The same shell sum gives
$H\ll\min(N,z^\xi)$, so the count is also $O_s(z^{\xi s})$.

## What remains

The bound leaves open how to force a better ancestor on the
optimal segments. On escape this would have to rule out a
single infinite maximizing path. On a cycle it would suffice
to force more switches than (1) permits through the first
repeat. Long finite segments alone are compatible with convergence.

For example take the family in
[[theory/g2_divergence/L11813_least_ancestor_clean_rises/_proof|L11813]].
For odd $a\ge3$, $e=3^{a-1}$, the odd start
$2^a(2^e+1)/3^a-1$ reaches $2^e$ by $a$ odd shortcuts.
It is a unit since the cubing induction there gives
$(2^e+1)/3^a\equiv1\bmod 3$. Maximize the shortcut multiplier
to $2^e$ among odd units, with floor one. This multiplier is
$3^J/2^t$ for $J$ odd departures in $t$ steps. As before a
maximizer exists. Its multiplier is at least $(3/2)^a$, so it takes at
least $a$ odd departures. Each prefix ending at an odd departure
site is optimal by concatenation. These give at least $a$ optimal
sites on a path reaching one. They remain optimal if the floor
is raised to the starting value since every positive prefix
to an odd site has multiplier greater than one.
