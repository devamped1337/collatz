---
name: research/models_computation/tao_power_rate/minimum_groups
title: First visits to groups of surviving minima
desc: |
  A common lower bound on the minima controls the cost of
  mergers when summing first-visit weights. The resulting
  interval bound leaves room for an escaping component.
tags: []
sources: []
created: 2026-12-24T08:34:40Z
updated: 2026-12-24T08:34:40Z
---

# First visits to groups of surviving minima

***

Use $T(2u)=u$, $T(2u+1)=3u+2$, the next odd site $S$ and
binary logarithms. For odd $z>1$ prime to three use the
[[research/models_computation/tao_power_rate/minimum_increments|first visits and increments at one minimum]],
so that
$$
 F_d(z)=\sum_{\substack{x>0\ {\rm odd},\ S^dx=z\\
                          S^ix>z\ (0\le i<d)}}\frac1x .
$$
Let $A$ consist of $k$ such $z\ge D\ge2$ with $S^iz\ge z$
through $i=N$, for an integer $N\ge0$. With the inputs of
[[theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/_index|the common image bound L14098]],
there is an absolute $s_0<0.906311$ such that
$$
 \sum_{z\in A}\max_{0\le d\le N}F_d(z)
       \ll D^{s_0-1}+\frac{k(1+\log D)^5}{D}.                 \tag{1}
$$
The depths may differ across targets. For permanent minima
one may take the supremum over all depths by letting $N$ grow.

## Counting the cuts

Use the
[[theory/models_computation/tao_power_rate/L14539_first_visits_with_growing_mergers/_proof|image and merger estimates in L14539 (6) and (9)]].
Fix an integer $K\ge1$ and $1/2<\xi<s_0<0.906311$ with
$|T^{Km}[1,2^m]|\ll2^{\xi m}$ on integer starts for every
integer $m\ge1$. Choose an admissible tilt $0<\sigma\le1/128$
so small that $\xi+K\sigma<s_0$.

Cut each start counted by $F_d(z)$ at the earliest minimum
of $2^{\sigma t}T^tx$ through the visit. For the odd cut
site $a$ let $l$ be the number of returns left to $z$.
The decomposition used to prove (7) for increments gives
the contribution $b_{a,d-l}/a\ll1/a$ at
each depth $d\ge l$. The suffix stays strictly above $z$
before the visit and satisfies $T^i a\ge2^{-\sigma i}a$
through it. A cut site can occur for only one target in $A$.
Indeed a later target within $N$ returns would have to be
smaller than the earlier one, contrary to survival.
Thus it suffices to sum $1/a$ over the distinct cuts.

Let $G$ be the union of the forward $T$ orbits from $A$.
Adding one orbit creates at most one site with two parents
in $G$, at the first contact with the old union or the first
repetition on the new path. Hence $|E|\le|T^j E|+jk$ for
finite $E\subseteq G$ by counting losses at each step.

Take $X=2^m\ge D$, $X/2<a\le X$, $n=Km$ and let $t$ be
the earlier of $n$ and the visit to the target. For fixed
$t<n$ the possible $T^t a$ lie in $G$ and have at most
$O(X^\xi)$ images after $n-t$ more steps. Thus there are
$O(X^\xi+nk)$ possibilities, also valid at $t=n$.

Every site through $t$ is at least $D$, since even sites
before the visit are at least the next odd site. Together
with the tilt this gives, for $J$ odd departures before $t$,
$$
 \begin{aligned}
 0\le 2^t3^{-J}T^t a-a
 &=a\left(\prod_{i<t,\ T^ia\ {\rm odd}}
                 \left(1+\frac1{3T^ia}\right)-1\right)\\
 &\ll n\min(X^{K\sigma},X/D).
 \end{aligned}
$$
Indeed the log of the product is $O(n X^{K\sigma-1})=O(1)$
and also $O(n/D)$. For fixed $t,J,T^t a$ the interval for
$a$ therefore contains $O(n\min(X^{K\sigma},X/D))$ integers.
Counting the pairs $t,J$ and dividing by $X/2$ bounds the
reciprocal sum on this octave by
$$
 \ll n^3 X^{\xi+K\sigma-1}
       +k n^4\min(X^{K\sigma-1},1/D).
$$
The first term sums to $O(D^{s_0-1})$. For the second use
$1/D$ through $X=D^2$ and sum the geometric tail with its
polynomial factor beyond, using $K\sigma<1/2$. This proves (1).

## One interval

Let $A$ consist of all survivors as above in $(D,2D]$. Put
$\theta=\log 3$, $m=\lceil\log D\rceil$. Use the
[[theory/models_computation/tao_power_rate/L14538_first_contact_at_two_deadlines/_proof|optimized finite deadline in L14538 (3)]]
with its hypotheses and optimizing constants $0.335<b<0.337$ and
$0.07508868<\nu<0.07508869$. Put $h=\lfloor m/(1-b)\rfloor$.
Whenever $\theta N\ge h$,
$$
 \sum_{z\in A}\max_{0\le d\le N}F_d(z)\le D^{-\nu+o(1)}.      \tag{2}
$$
In particular $N\ge m$ suffices since $1/(1-b)<\theta$.

Indeed before the $N$th odd return every site is at least
$z$. At dates $t$ from that return through $h$ there have
been at least $N$ odd departures, so $T^t z\ge3^N2^{-t}z\ge z$.
Thus the shortcut descent time exceeds $h$. Taking $K=0$
in L14538's progression and $x_0=\lfloor D\rfloor+1$ gives
$k\le2^{(1-\nu)m+o(m)}$. Now use (1) and $s_0<1-\nu$.

For $N=n+1$ the same upper bound holds for $\sum_{z\in A}P_n(z)$
when the cutoff in (7) of the increment argument covers $2D$.
For the permanent minima fix $D$ and take $n\to\infty$
with cutoff $\lceil n^{2/3}\rceil$. The error in (7) tends to
zero by (1). Convergence of the increments then gives
$w_z=\lim_n F_{n+1}(z)$ at these minima.

## Longer survival and permanent minima

There is a stronger estimate when $z\le2^{\sigma\theta N}$
for every $z\in A$.
With the same $s_0$ and tilt as in (1),
$$
 \sum_{z\in A}\left(\max_{0\le d\le N}F_d(z)\right)^{s_0}
     \ll \sum_{\substack{a\ge D\\a\in\mathcal H}} a^{-s_0}=o(1)
                        \qquad(D\to\infty),                     \tag{3}
$$
where $\mathcal H$ consists of odd $a$ with
$2^{\sigma t}T^t a\ge a$ for all $t\ge0$. In particular the
left side of (1) is $o(D^{s_0-1})$, uniformly in $N$ and $k$ in
this range. For permanent minima these statements hold with no
upper cutoff, using the supremum over all depths.

Indeed $z$ itself is in $\mathcal H$. As in the proof of (2),
all sites through shortcut time $\lfloor\theta N\rfloor$ are
at least $z$. Thereafter the tilt factor alone is at least $z$. Each cut $a$ obeys its tilt
inequality through its visit to $z$ and hence also afterwards.
The disjointness of the cuts and subadditivity of the power
$s_0$ give (3). The series converges by
[[theory/models_computation/tao_power_rate/L14430_first_entries_at_separate_odd_depths/_proof|the proof of L14430 (3)]],
since $\xi+K\sigma<s_0$. For the first power use
$1/a\le D^{s_0-1}a^{-s_0}$ on the same cuts. Take $N$ to
infinity first on any finite set of permanent minima, then
exhaust the set.

## What an escaping component contributes

By the
[[research/models_computation/tao_power_rate/minimum_increments|bounded threshold limit (5)]],
$$
 B(D)=\lim_{n\to\infty}
 \sum_{D<z\le(3D+1)/2}\int_0^1 K_{n,z}(t)\,dt
 =\sum_{\substack{D<z\le(3D+1)/2\\z\ {\rm escaping}}}\min(1,w_z)
 =o(D^{s_0-1})
$$
by (3) and its first power estimate, since positive weights
require permanent minima.
Each escaping component containing an odd site at most $D$
contributes $\gg1/D$. Follow that site past its last odd
visit at or below $D$. The next odd site is at most
$(3D+1)/2$. The least odd site on the remaining path,
including that next site, is a permanent minimum prime to
three in the indicated interval. Its weight is $\gg1/D$,
and different components give different minima.

Thus $\liminf_{D\to\infty}D B(D)=0$ exactly when there is
no escape, since in that case $B(D)=0$ for every $D$.
The stronger bound in (3) leaves room for a single component
at every scale. Even for one target the image term in (1)
exceeds the scale $1/D$ of its compulsory first visit.
