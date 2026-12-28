---
name: research/models_computation/tao_power_rate/minimum_pairs
title: Orbit minima at a fixed shift
desc: |
  The off-diagonal law of two minima at a fixed shift has a
  product limit after division by the probability of permanent
  disagreement. Five times the binary logarithm of the upper
  endpoint in shortcut steps suffices. The factors are normalized
  minimum increments.
tags: []
sources: []
created: 2026-12-24T08:33:26Z
updated: 2026-12-27T05:30:29Z
---

# Orbit minima at a fixed shift

***

Use $T(2u)=u$ and $T(2u+1)=3u+2$ on positive integers. Write
$$
 M_t(x)=\min_{0\le j\le t}T^jx,\qquad M(x)=M_\infty(x).
$$
Let $\pi_z$ be the natural density of $M(x)=z$. These densities
form a probability law. With $\kappa=\tfrac12\ln(4/3)$ we have
$$
 \pi_1=\rho,\qquad \pi_z=w_z/\kappa\quad(z>1),                  \tag{1}
$$
where $\rho$ is the density of starts visiting one and $w_z$ is
the limit of the
[[research/models_computation/tao_power_rate/minimum_increments|minimum increments in (1)]],
extended by zero to even $z$.

Fix an integer $k\ge1$. Sample $x$ uniformly among the positive
integers through $X$. Put
$$
 B=\log_2 X,\qquad \gamma=1-\tfrac12\log_2 3,\qquad
 p_X=2L_{0,k}\sqrt{\frac{\gamma}{\pi B}},
$$
using the positive shift constant of `neighbours_constants` in
`paper/parts/p02_two_starts/pair_law.tex`. For (2) assume the rational
Subspace Theorem at infinity, two and three. For every fixed
$\epsilon>0$, uniformly in integer $t\ge(1/\gamma+\epsilon)B$
and also at $t=\infty$,
$$
 \sum_{i\ne j}\left|
 \frac{\Pr\{M_t(x)=i,\ M_t(x+k)=j\}}{p_X}-\pi_i\pi_j
 \right|\longrightarrow0 .                                     \tag{2}
$$
Here $i,j$ range over all positive integers. The sum of the
limiting terms is $1-\sum_i\pi_i^2$.

## Normalization at a minimum

Let $\Lambda(x)$ be the site of the earliest minimum of
$2^{j/16}T^jx$. We use `label_facts`, `landing_law` and
`landing_law_upper_bound` in
`paper/parts/p01_one_random_start/landing_law_and_densities.tex`.
The landing time is at most $16\log_2 x$. The site is an odd
head $a$, meaning $\Lambda(a)=a$. Every earlier site exceeds
$a$, so $M(x)=M(a)$. The law of $\Lambda$ converges in total
variation to a probability $\varpi$, and for some $c>0$
$$
 \sup_{X\ge1}\Pr_{x\le X}\{\Lambda(x)\ge R\}\ll R^{-c}.          \tag{3}
$$
Indeed (3) follows by summing the initial interval bound
`landing_finite_count` over dyadic shells of heads using
`label_facts` (e). Thus $\pi$ is the image of $\varpi$ under $M$. Also
$\sum_a1/a<\infty$ over all heads by the power saving in
`label_facts` (e), including heads divisible by three.

Fix odd $z>1$ prime to three with $M(z)=z$. For each head $a$
with $M(a)=z$, let $l_a$ count odd departures before the first
visit to $z$. With $F_d(z)$ as in the minimum increments page,
$$
 F_d(z)=\sum_{a:M(a)=z} H_a(d-l_a).
$$
Here $H_a(h)$ is the reciprocal mass of odd strict arrivals at
$a$ with $h$ odd departures at tilt $1/16$, zero for $h<0$.
Indeed a path first reaching $z$ from strictly larger sites
has global minimum $z$. Its landing occurs by that visit.
Conversely every strict arrival at such a head has this landing
and first reaches $z$ after the indicated further count, even
when $z$ is periodic.

By the
[[research/models_computation/tao_power_rate/fixed_minimum|strict arrival formula (5)]],
$H_a(h)\ll1/a$ and its limit as $h\to\infty$ is
$g_a=\int dB_a(v)/(a-v)$. The strict arrivals among all starts
are precisely the starts landing at $a$. Their density is
$g_a/\kappa$ by `strict_size_law` in
`paper/parts/p04_backward_tree/first_arrivals_uniform.tex`.
The factor for removing initial halvings is already included
in (5). Thus $g_a=\kappa\varpi(a)$, also for $3\mid a$ when
both sides vanish. Dominated convergence gives
$F_d(z)\to\kappa\pi_z$. Taking $m=\lceil n^{2/3}\rceil$ in
(7) of the minimum increments page identifies this limit with
$w_z$. This argument allows the tilt defining $w_z$ to differ
from $1/16$.

Every global minimum is odd and satisfies $M(z)=z$. A multiple
of three can only be visited from its own doublings, a set of
density zero. The corresponding weights vanish by the support
description after (1) on the minimum increments page. This
proves (1).

## The pairs that stay separate

Let $J_s$ count odd departures in the first $s$ steps. Write
$\tau$ for the first time the two paths agree in both site and
$J_s$, with value infinity if they never agree. Such agreement
persists. The remaining paper references are in `pair_law.tex`. The
conditional independence argument uses the finite-place rational
Subspace Theorem through `lem_separated_scales` in the adjacent
file `shifts_and_residues.tex`, as in
[[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_proof|the proof of L14401]].

By `pair_law_fixed_shift` and `neighbours_constants`,
$\Pr(\tau=\infty)\sim p_X$. Conditional on this event, the
first hits of any fixed $[1,R]$ converge in total variation to
independent copies of the natural first hit law. Here a miss
means the path never enters $[1,R]$. Mapping a hit $y$ to $M(y)$
and a miss to a separate symbol
gives exactly the minimum with values above $R$ grouped together.
The limiting probability of a miss is $\sum_{i>R}\pi_i$. Hence
by first taking $X\to\infty$ and then $R\to\infty$, the full
conditional pair of minima converges in total variation to
$\pi\otimes\pi$. The same statements hold on $[2^w,2^{w+1})$
by subtracting the two initial intervals before conditioning,
since $p_{2^{w+1}}/p_{2^w}\to1$.

It remains to control pairs that coalesce and the finite deadline.
For both purposes we use the comparison before the last part of
the paths.

## A common observation time

Work on $[2^w,2^{w+1})$ with $b=\lfloor w\rfloor$ and write
$$
 n=\left\lfloor(b-b^{0.90})/\gamma\right\rfloor,\qquad
 r=\lfloor b^{0.84}\rfloor,\qquad s=n+r,\qquad D=2^{b^{0.60}} .
$$
With probability $1-O(b^{-0.52})$ both paths stay above $D$
through time $s$. Indeed the proof of `pair_early_visit` applies
with this growing cutoff. At each observation $m+r$ for
$\lceil b/2\rceil\le m\le n$ the probability of either log
height falling below $b^{0.90}/3$ is $O(b^{-0.68})$. Observe
every $r$ steps and include $s$. A visit below or at $D$ gives
log height at most $b^{0.60}+r$ at the next observation.
Before the first observation both log heights exceed $b/3$
for large $b$. The union bound costs $O(b^{0.16})$ times the
single observation error.

By `pair_law_cutoff` with $d=0,I=k,m=n$, any indicator of the
states at $s$ and their future has expectation within
$O_k(b^{-0.68})$ of the following average. Generate the fair
pair history through $n$ and give discarded histories zero
weight. On retained histories restart at time $n$ with sites
$$
 Y,\quad 3^gY+I_n,\qquad
 v=b^{0.90}+O(b^{0.54}),\qquad
 g+\log_2(2+|I_n|)=O(b^{0.54}),
$$
in order of increasing count, where $Y$ is uniform on the
integers in $[2^v,2^{v+1})$. Keep the counts and run $r$
steps before testing. The fair probability of still being
separate at $n$ is asymptotic to $p_{2^w}$ by
`pair_absolute_gap` as used in `pair_law_fixed_shift`.
On the other histories the two restarted sites and counts
agree. In particular
$$
 \Pr(\tau>s)\le(1+o(1))p_{2^w},\qquad
 \Pr(s<\tau<\infty)=o(p_{2^w}),                                \tag{4}
$$
by the permanent disagreement probability on this interval.

## Finite and infinite minima

For $t\ge(1/\gamma+\epsilon)b$ consider the two suffixes from
$s$ through $t$. We bound two events using only the states at
$s$ and their future.

First suppose the counts and sites agree at $s$ but the common
suffix through $t$ stays above $D$. On fair histories already
coalesced at $n$ this requires $\Lambda(Y)>D$. Indeed the first
$r$ steps from $Y$ stay above $D$ and $16\log_2 Y<t-n$ for
large $b$. By (3) the cost is $O(D^{-c})$ since the sampling
interval has length comparable to its upper endpoint.

For the other histories we give a bound that also handles the
second event. On every retained history, with probability
$1-o(1)$, each restarted path attains its global minimum
between $s$ and $t$ and this value is at most $D$. The error
here is uniform in the history. To see this first use $Y$ or
the replacement $Y'=3^gY+U$ with $U$ independently uniform
on the integers in $[0,3^g)$. Both marginals are uniform on
intervals of length comparable to their upper endpoints.
For fixed $A$, (3) bounds the chance of a landing above $A$
by $O(A^{-c})$. Every head through $A$ attains its minimum
in a finite number of further steps, bounded by some $C_A$
because the set is finite. Thus the minimum is attained by
$O(b^{0.90})+C_A<t-n$ steps from restart for large $b$. Neither
path reaches $A$ in the first $q=\lfloor v/3\rfloor>r$ steps.

The actual upper path also stays above $A$ through $q$. It
agrees at $q$ with the replacement except with probability
$O(b^{-0.18})$, by the comparison in `pair_law_continuation`.
Indeed for each fixed $U$ the low $q$ bits of $Y'$ are uniform
up to $O(2^{q-v})$ because $3^g$ is odd. The shift $I_n-U$
has $\log_2(2+|I_n-U|)=O(b^{0.54})$, so the fair failure
bound is $O(\sqrt{b^{0.54}/q})$, also valid for zero shift.
This uses no lower bound on $g$. Letting $A$ grow after $b$
proves the uniform assertion.

The second event is disagreement of states at $s$ with either
suffix minimum through $t$ exceeding $D$ or differing from its
infinite suffix minimum. Only fair histories still separate
at $n$ contribute to this event. For either event these histories
therefore cost $o(1)O(p_{2^w})$. Adding the comparison errors
shows that both events have probability $o(p_{2^w})$.

Outside these events and the early visit exception, pairs that
agree at $s$ have equal minima on both horizons. On pairs still
separate at $s$ both finite minima equal their infinite values.
Together with (4) this proves (2) on the interval. For a general
endpoint $X$, partition into successive halves down to $X/B^2$,
rounding the number of intervals up. The omitted mass is
$O(B^{-2})$ and endpoint rounding costs $O((\ln B)/X)$.
All retained intervals have $b=B-O(\ln B)$, so their errors
are uniformly $o(p_X)$ and their main factors are asymptotic
to $p_X$. This proves (2).

## A finite test

Take $t=\lceil5\log_2 X\rceil$, since $1/\gamma<5$. By (2)
the number of pairs with distinct minima through $t$, divided
by $Xp_X$, tends to $1-\sum_i\pi_i^2$. This limit is zero
exactly when every start visits one. Indeed $\pi_1>0$ by
the mass of the head one. If any orbit misses one, take the
minimum $z$ of its tail starting at the next odd return.
Then $z>1$ is prime to three and $M(z)=z$. By (1) and the
lower bound for $w_z$ the limit is at least
$2\pi_1\pi_z\gg1/z$.

More precisely, for every fixed odd $z>1$ prime to three, (2)
and (1) give
$$
 \frac{\#\{1\le x\le X:M_t(x)=z,\ M_t(x+k)=1\}}{Xp_X}
   =\frac{\rho}{\kappa}P_{\lfloor B\rfloor}(z)+o(1)
$$
with the $\lceil n^{2/3}\rceil$ cutoff of the minimum increments
page. Thus a zero lower limit on the left forces descent from
$z$. In fact (7) and (8) on that page give
$$
 \lim_{n\to\infty}\frac{P_n(z)}{F_{n+1}(z)}
 =\begin{cases}
  0 & \text{if the normalized count tends to zero},\\
  1 & \text{otherwise}.
 \end{cases}
$$
In the first case $P_n(z)\to0$ and $F_{n+1}(z)\gg1/z$ by
the first visit bound in the proof of (7). In the second case
$M(z)=z$ and the delayed term in (7) vanishes. The pair
comparison alone gives an upper bound of order $Xp_X$ for the
count, which allows a positive limit.
