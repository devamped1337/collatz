---
name: theory/models_computation/tao_power_rate/L16135_first_common_site_of_marked_pairs/_proof
desc: |
  Truncate at the first tilted minimum. Smooth the
  shortcut duration at fixed odd count and subtract
  the contribution of shared children before adding
  the two clocks.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16135_first_common_site_of_marked_pairs/_proof

***

Use the notation of [[theory/models_computation/tao_power_rate/L16135_first_common_site_of_marked_pairs/_index|L16135]].
Write $\tau(x)$ for the odd date of first arrival at
one, infinite for a miss, and $\mathcal T_q$ for the
sites with $\tau=q$. All starts are odd unless specified.

## 1. Removing the history before one

$P_r$ is the law of the zero-based trial index of the
$r$th fair success. It has mean $2r-1$ and variance $2r$
by summing $r$ independent geometric waits and subtracting
one. By successive ratios it is unimodal with maximum
$O(r^{-1/2})$ by the central binomial estimate. Translation
by one therefore costs $O(r^{-1/2})$ in sum norm.
Increasing the order by one convolves with a geometric
wait of mean two, so costs the same order. A fixed change
of either parameter costs $o(1)$ as $r\to\infty$.

On starts hitting one we claim for all three ranks
$$
 \sum_{\tau(x)<\infty}\left|
       h_r(x)-x^{-1}P_r(n-\tau(x))\right|=o(1).                 \tag{3}
$$
For starts within the cutoff, cut at the first minimum
of $2^{l/16}T^l x$, whose site $z$ is the first head.
The cut occurs by first arrival at one, a head, and no
earlier mark is possible. For fixed $z$ with $\tau(z)$
finite, the distribution of the date of mark $r$ from
$z$ differs by $o(1)$ in sum norm from $\tau(z)+P_r$
in translation notation. For $r>\tau(z)$ condition on
the number of earlier marks and use the fixed order
change on the fair sequence starting at one. For any
$z$ the cost is at most two. Starts cut after $i$ odd
departures read this same comparison at date $n-i$.
Their reciprocal mass is $O(1/z)$ uniformly in $i$ by
[[theory/models_computation/tao_power_rate/L16020_strict_arrivals_at_tilted_heads/_index|L16020 (1)]].
Sum first over distinct dates, then use
$\sum_{z\ \mathrm{head}}1/z<\infty$. This proves (3)
within the cutoff.

Outside the cutoff the proxy vanishes unless $\tau\le n$.
For each child $w$ of $v$, $v/w=(3+1/w)2^{-h}$ with
$h=v_2(3w+1)\ge1$, at most one child per $h$. Hence
$\sum_{x\in\mathcal T_q}x^{-1/2}\le(2/(\sqrt2-1))^q$
by iteration. Multiplying by $2^{-6n}$ and summing over
$q\le n$ gives exponentially small cost, completing (3).

Write $B_q=\sum_{x\in\mathcal T_q}1/x$. By L16020 (3),
$B_q\to b>0$. The mass of the proxy tends to $b$ since
$n-P_r$ in draw notation tends to infinity in probability
for all ranks. The total marked masses tend to $\kappa,b,b$
by [[theory/models_computation/tao_power_rate/L16021_marking_odd_visits_and_testing_convergence/_index|L16021 (4)]].
The last two ranks give exponentially small mass to
$\tau>n$, including misses. All their trials through this
date have success probabilities at most $1/8$ on those
starts, so a binomial upper tail suffices even after
multiplication by the $O(n)$ sum of reciprocals.

A hit and a miss can never meet. Two hits of positive
proxy weight meet by $n$. Thus replacing the resolved
product by the full product of the two hitting proxies
costs $o(1)$ in sum norm. This follows by (3), the bounded
total masses, and the presence of at least one high rank
in each product. Each resolved mass tends to $b^2$.
Subtraction proves the unresolved limits. In the square
an unresolved pair requires at least one $\tau>n$,
giving the exponential bound.

## 2. The common site stays at bounded depth in probability

For $q\ge d$ and $v\in\mathcal T_d$ write
$$
      F_{q,d}(v)=\sum_{x\in\mathcal T_q,\ U^{q-d}x=v}1/x .
$$
By [[theory/models_computation/tao_power_rate/L16023_adaptive_rewards_on_odd_inverse_paths/_index|L16023]]
these measures converge in sum norm to $F$ at each fixed
$d$, with total limit $b$, and $F$ is the sum over
children. We show
$$
      \sup_{q\ge d}\sup_{v\in\mathcal T_d}F_{q,d}(v)
                                  \longrightarrow0 .            \tag{4}
$$

First consider paths first reaching a given odd site $v$
at a prescribed odd date, all their sites through $v$
at least $Y\ge1$. Cut at the earliest tilted minimum
through this visit. Its site $w$ is odd since a halving
decreases the tilted value. For each $w$ the remaining
path to $v$ is fixed, hence so is the odd count of the
strict prefix to $w$. By L16020 (5) the reciprocal sum
for this prefix is $O(1/w)$ even without a head condition.

On the octave $2^l\le w<2^{l+1}$ take $h=\lfloor l/2\rfloor$.
If the remaining shortcut duration is at least $h$, then
$2^{h/16}T^h w\ge w$. With $i$ odd departures we have
$T^h w\le 3^i2^{-h}(w+2^h)$ by expansion. Consequently
$i\log_2 3\ge15h/16-1$. This is an exponentially small
proportion of the octave by the binomial tail, since
parities through $h$ are in bijection with residues
modulo $2^h$ by the odd slope on unread bits. For shorter
durations there are at most $\sum_{j<h}2^j$ candidates
because each site has at most two shortcut parents.
Thus the sum of $1/w$ over possible cuts above $Y$ is
$O(Y^{-c})$ for some $c>0$, uniformly in $v$ and date.
The same estimate applies to all possible cuts $w\ge Y$
without requiring the earlier sites to exceed $Y$.

For a path contributing to $F_{q,d}(v)$ let $z$ be the
global first tilted minimum. Those with $\tau(z)\ge d/2$
cost at most a constant times
$\sum_{z\ \mathrm{head},\ d/2\le\tau(z)<\infty}1/z=o(1)$,
since the count to $z$ is $q-\tau(z)$. Otherwise $z$
comes after $v$, by at least $d/2$ shortcut steps.
Every site through $v$ then exceeds $2^{d/32}$ by
strictness. This proves (4).

Conservation gives $A(v)\ge0$. Summing over levels through
$d$ gives $b^2-\sum_{v\in\mathcal T_{d+1}}F(v)^2$, which
tends to $b^2$ by (4). Moreover two paths from depths
$q,q'$ whose first intersection has depth at least $d$
agree at layer $d$. Their reciprocal product mass there
is at most $\sup_q B_q$ times the left side of (4),
or zero if either depth is too small.

## 3. Keeping the shortcut durations

Fix an odd site $w$. Let $R_l(i;w)$ sum $w/x$ over
strict arrivals at shortcut duration $l$ with odd count
$i$, now including even starts. Strict means every earlier
tilted value exceeds the terminal one. By L16020 (4),
iterating its signed row equation gives
$$
 R_l(i;w)=\sum_{h\le l,\ k\le i} E_h(k;w)
                 2^{-(l-h)}\binom{l-h}{i-k},\qquad
 \sum_{h,k\ge0}|E_h(k;w)|<\infty ,
$$
with nonnegative indices. As a function of $l$ the
binomial factor including its power equals
$2P_{i-k+1}(l-h)$ on extension by zero. Thus, with
$r(w)=\sum_{h,k}E_h(k;w)$,
$$
          R_\cdot(i;w)=2r(w)P_{i+1}+o_{\ell^1}(1)
                   \qquad(i\to\infty).
$$
Truncate the absolutely summable errors and use Section 1
on every retained shift. The odd part of the row is
$R_l(i;w)-R_{l-1}(i;w)/2$, with the negative index zero,
since inserting an initial halving preserves strictness
in both directions. The odd reciprocal row is consequently
$r(w)P_{i+1}/w+o_{\ell^1}(1)$.

At fixed $v\in\mathcal T_d$ consider all starts reaching
$v$ for the first time at odd date $s$. These have
$\tau=d+s$. Cut as in Section 2 at $w$ through $v$.
The remaining segment from $w$ to first arrival at $v$
must stay at or above its initial tilted value.
Conversely any strict prefix to such a $w$ works.
A previous occurrence of $v>1$ would make it periodic
on the first-visit tree. For $v=1$ a strict prefix
cannot have visited one earlier, since that earlier
tilted value would be smaller. For each $w$ the added
count and duration are fixed. The previous shift estimate
therefore applies to any fixed finite set of cuts, and
the rest cost arbitrarily little by the octave bound
on $w$ and the uniform $O(1/w)$ strict column bound.
Summing the resulting approximation over durations
identifies its coefficient by $F_{s+d,d}(v)\to F(v)$.
The reciprocal row in duration is thus
$$
                        F(v)P_{s+1}+o_{\ell^1}(1).
$$

For $q,q'>d$ put $s=q-d$, $t=q'-d$. Multiply the two
rows at $v$, then subtract the products at the shared
children, shifted in both durations by the last step
from that child to $v$. This is exactly first intersection
at $v$, since the paths are simple through first arrival
at one. Each fixed child uses odd dates $s-1,t-1$,
so the order and duration shifts disappear by Section 1.
At each fixed level sum-norm convergence of $F_{q,d}$
and $F_{q,d+1}$ permits restricting to finite sets of
sites and children with arbitrarily small loss. We obtain
$A(v)P_{s+1}(L)P_{t+1}(M)$ in sum norm at that level as
$\min(q,q')\to\infty$. Truncate the levels by (4),
then mix over independent $q,q'$ with weights
$P_r(n-q),P_u(n-q')$. Nonpositive or bounded depths
cost $o(1)$ because each rank fraction stays below
$1/2$. These are exactly the two proxy factors of
Section 1. The truncations give (1) on the entire space.

## 4. Projecting the two products

At each fixed $v$ ignore either negative odd date by the same
concentration, first extending the odd dates to all
integers. The lag $s-t$ then has mean $2(u-r)$ and
variance $2(r+u)$. The event $|s-t-4k|<k$ has asymptotic
mass $b^2$ for the mixed product and zero for the square.
Truncating the summable $A$ justifies the assertion over
all sites. This gives the full sum-norm difference since
the complement separates in the other direction.

For independent draws from $P_i,P_j$ their sum is a
draw from $P_{i+j}$ minus one. Hence for $Q=s+t$,
$2(n-d)-Q$ has this law with orders $r,u$ up to negligible
tails, and conditionally on $s,t$ the sum $L+M$ has
this law with combined order $Q+2$. The two products
have the same $r+u$.

For independent draws $X,Y$ with orders each comparable
to $n$, shifting $(X,Y)$ by $(1,-1)$ preserves the sum
and changes the law by $O(n^{-1/2})$ in sum norm by
Section 1. Averaging the first $m$ such translations
and reducing $X$ modulo $m$ gives a uniform residue
independent of the sum at cost $O(m/\sqrt n)$. Apply
this first to $L,M$ at fixed $s,t$, whose orders are
comparable to $n$ off negligible mass. Apply it next to
the two draws giving $s,t$, since the conditional law
of $L+M$ depends only on $Q$. Truncate $v$ as before.
This proves cancellation on (2).
