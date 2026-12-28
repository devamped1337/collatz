---
name: theory/models_computation/tao_power_rate/L16040_marked_endpoint_peaks/_proof
desc: |
  Cut at the first tilted head and retain the endpoint when
  changing the mark rank. Bound only one sign on a periodic
  tail. For a least miss use strict arrivals of controlled
  duration without replacing the row by a limit.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16040_marked_endpoint_peaks/_proof

***

Use the notation of
[[theory/models_computation/tao_power_rate/L16040_marked_endpoint_peaks/_index|L16040]].
The input is L16020 on strict arrivals. All estimates below
apply to either rule, with its own heads.

## 1. Removing the cut and changing ranks

Write $A_i(v)$ for the reciprocal weight of odd starts cut at
$v$ with $i$ earlier odd departures. From L16020,
$$
 A_i(v)\ll 1/v,\qquad
 \sum_v|A_i(v)-w_v|\ll_D(1+i)^{-D},\qquad
 \sum_{v>Y}1/v\ll Y^{-c}
$$
over heads, for every $D>0$ and some $c>0$. Earlier sites
cannot be heads since the cut gives each a strictly smaller
tilted value. Thus the row without the start cutoff is exactly
$$
   \sum_{i=0}^n\sum_v A_i(v)\Pr_v(T_r=n-i)\delta_{U^{n-i}v}.
                                                               \tag{5}
$$
Here $\delta_y$ is the unit point mass at $y$.

The cost of the cutoff in sum norm is exponentially small,
even summed over ranks. Heads $v>2^n$ cost $O((n+1)2^{-cn})$.
At each target $y$ there is at most one odd parent $x$ per
shortcut gap $g\ge1$. The changed arrow has gap one and
target $1819\equiv1\bmod3$, which has no ordinary parent
of gap one. Since $2^g y\le4x$,
$$
 \sum_{Ux=y}x^{-1/2}\le 2y^{-1/2}\sum_{g\ge1}2^{-g/2}
       <5y^{-1/2}.
$$
Iterate this $i$ times, use $1/x\le2^{-6n}x^{-1/2}$ on
omitted starts, and sum over $v\le2^n$. The cost is
$O(2^{-6n}5^n 2^{n/2})$.

Replacing each $A_i$ by $w$ in (5) gives $L_{n,r}(h)$.
To bound the error let $N$ be the number of marks before
date $n-i$ on the suffix. For the two ranks the multipliers
are the final probability times the atoms of $N$ at $r-1,r$.
If the mean $\mu<r/2$, both atoms are $O(e^{-c'r})$ since
$\mathbb E 2^N\le e^\mu$. Otherwise the variance $\sigma^2$
is at least $\mu/20$. Multiplying the trial characteristic
functions gives
$$
 |\mathbb E e^{itN}|\le e^{-2\sigma^2\sin^2(t/2)}
      \le e^{-2\sigma^2 t^2/\pi^2}\qquad (|t|\le\pi).
$$
Fourier inversion gives $O(r^{-1/2})$ for either atom
and $O(1/r)$ for the difference, which inserts the factor
$1-e^{-it}$ of magnitude at most $|t|$. The errors of the
arrival rows are summable in $i$, proving (1).

## 2. Counting heads before a deadline

For odd $y$ let $g(y)$ count the shortcuts to $Uy$ and
$c(y)=g(y)+\log(Uy/y)$. Thus $\theta<c(y)\le C$ off one,
also at the edit since $35/1201<1/3$. At one $c=g=2$.
For a tilt $a$ put
$$
 \begin{aligned}
 L_a(x)&=\max_{k\ge0}\sum_{i<k}
    \left(g(x_i)-\frac{c(x_i)}{1-a}\right),
 &Q_a(x)&=\log x-L_a(x),\\
 D_a(x)&=\frac{c(x)}{1-a}-g(x)+L_a(x)-L_a(Ux).
 \end{aligned}
$$
Indeed $L_a$ is the drop in log tilted value to the cut
divided by $1-a$. It suffices to check odd sites since tilted
values decrease on halvings. Telescoping $\log(x_i/x_{i+1})$
shows $Q_a(x)\ge\inf_i\log x_i$. The recursion for the maximum
gives
$$
 D_a(x)=\left(\frac{c(x)}{1-a}-g(x)-L_a(Ux)\right)_+
       =\frac{a}{1-a}c(x)+Q_a(Ux)-Q_a(x).                    \tag{6}
$$
Positive $D_a$ requires $L_a(x)=0$, the head condition.
It is at most $(C-1+a)/(1-a)$, including at one where it
equals $2a/(1-a)$. Hence in $m$ dates starting at $v$, the
number of heads is at least
$$
 \frac{a\theta m-(1-a)(\log v-\inf_i\log U^i v)}{C-1+a}.
                                                               \tag{7}
$$
For the table in (2) at $a=1/16$, multiply this by $1/8$
to bound the expected number of marks from below. The
threshold for $s$ exceeds $3/200$ by $\theta>19/12$ and
$C<7/4$, both by taking powers.

Choose small fixed $\delta>0$ depending on $s$. For
$\log v\le\delta n$ and $m\ge(1-\delta)n$ this mean exceeds
$sn$ by a fixed positive multiple of $n$. A lower deviation
of that size in at most $n+1$ trials costs $O(e^{-c_s n})$.
Indeed for independent Bernoulli trials the second derivative
of the log moment generating function of each is at most
$1/4$, so either tail at distance $d$ for $m$ trials is
bounded by $\exp(-2d^2/m)$ by exponential Markov.
Thus terms in (5) with $i<\delta n$ have exponentially
small sum for these $v$, for both $A_i$ and $w$. Larger
$v$ cost exponentially little by the reciprocal tail.
For $i\ge\delta n$ the sum of row errors is $O_{s,D}(n^{-D})$
by increasing the power there. The same tail bounds allow
the deadline $n$ to be removed after replacement. By (7)
there are infinitely many independent trials with probabilities
at least $1/8$ from each start. This proves (2).

## 3. The law on the list of heads

For a head $v$ list the heads visited from it, starting with
$v$ at index zero, retaining repeats but stopping just before
one. The list from one is empty. In (2) off one, each index
$t$ of this list carries $w_v f_r(t)$, where
$$
 f_r(t)=p\Pr(\operatorname{Bin}(t,p)=r-1).
$$
As a sequence on all $t\ge0$ this has sum one. It vanishes
for $t<r-1$ and has adjacent ratio $q(t+1)/(t-r+2)$ for
$t\ge r-1$. Thus $8(r-1)$ is a mode. Stirling's formula
gives $M_r=\max_t f_r(t)\sim P/\sqrt r$, unchanged to leading
order at any bounded shift of that mode. At $t=8(j-1)+O(1)$
the trial tail gives $f_{j+l}(t)=o(j^{-1/2})$ since
$l/\sqrt j\to\infty$ at a power rate.

For the adjacent difference write $z_t=j-p(t+1)$ and
$\pi_t=\Pr(\operatorname{Bin}(t,p)=j)$. Then
$$
 g_t=f_j(t)-f_{j+1}(t)=f_j(t)\frac{z_t}{jq}
      =\pi_{t+1}-\pi_t.                                     \tag{8}
$$
The last equality conditions on trial $t+1$. The positive
and negative sums in absolute value both equal
$\pi_{8j}\sim1/\sqrt{2\pi qj}$, by the sign in (8) and
Stirling's formula. For $t\ge j-1$, multiplying the difference
$g_{t+1}-g_t$ by $jq(t-j+2)/f_j(t)$ gives
$$
 z_t^2-z_t-pq(t+1)=z_t^2-p z_t-qj.
$$
The two extrema for large $j$ occur within bounded distance
of the two roots, at $z_t=\pm\sqrt{qj}+O(1)$. At either
location and any bounded shift,
$$
 f_j(t)\sim \frac{p}{\sqrt{2\pi qj e}},\qquad
 |g_t|\sim\frac{p}{qj\sqrt{2\pi e}}.
$$
Indeed with $k=j-1$ and $u=k/t$, Stirling gives the prefactor
$p/\sqrt{2\pi t u(1-u)}$ and exponential factor with log
$-t(u\ln(u/p)+(1-u)\ln((1-u)/q))$.
Here $t p q\sim qj$ and $(k-tp)^2/(tpq)\to1$, so Taylor
expansion gives $-1/2+o(1)$. At the mode of $f_j$ the
corresponding log tends to zero. The sign pattern of the
quadratic and $g_t\to0$ as $t\to\infty$ give
$\sum_{t\ge0}|g_{t+1}-g_t|=O(1/j)$.

## 4. Combining lists

All three ranks in (3) satisfy (2) for large $n$. The errors
remain negligible after multiplication by $j$, also for the
positive and negative parts by their Lipschitz bound.

On an escaping component each list has distinct sites. Thus
per unit weight the upper bounds on the peak, the positive
peak for the separated difference, and the adjacent positive
peak are $M_j,M_j,\max_t g_t$ respectively. The two adjacent
sum bounds are the sums of the corresponding parts of $g$.
All bounds are attained asymptotically after combining the
lists on this component. To see this, fix a reference list.
Any other fixed list agrees with it beyond finite prefixes,
with a fixed integer shift, since the orbits meet and there
are infinitely many heads. Test the first two peaks at the
reference site of index $8(j-1)$ and the last at an index
maximizing $g$. Each fixed list achieves the same leading
terms there by §3. To test the positive sum, use the reference
sites of indices through $8j-1$. Each fixed list loses at
most $O_v(1/j)$ of the signed sum relative to its full
positive sum, by the one sign change and the bounded shift.
Its fixed initial segment has zero mass eventually. The
negative sum matches the positive one since the difference
has total zero on this component. In each test the scaled
absolute contributions per unit weight are bounded by §3.
Summability justifies all the limits. The component of one
contributes zero in the limit by the same bounds, since each
of its lists is finite and has distinct sites.

On a component $K$, (7) gives $d_K\ge1$. For each fixed
list the transient sites have zero mass for all large $j$.
The distribution on the cycle tends exponentially fast to
uniform on its $d_K$ heads. Indeed the index plus one of
success $r$ has generating function
$(pz/(1-qz))^r$, by the independent geometric waiting
times. At each nonidentity $d_K$-th root of unity the
base has modulus below one. Fourier inversion on residues
gives the assertion since the transient indices have all
been passed. This proves the unscaled limit for each list
and makes all its scaled differences vanish. To sum the
adjacent differences in first norm uniformly, use
$\sum_t|g_t|=O(j^{-1/2})$ before grouping.

For the positive peaks one needs uniform bounds even when
entry is very late. A cyclic site collects a progression
$L+d_K\mathbb N_0$. For either $b=f_j-f_{j+l}$ or $b=g$,
$$
 \sum_{u\ge0}b_{L+ud_K}
 \le\frac1{d_K}\sum_{t\ge L} b_t
       +\sum_{t\ge L}|b_{t+1}-b_t|.
$$
Compare the first entry of each block of length $d_K$
to its average. The tail sum is nonpositive since the
later success occurs later in the same trial sequence.
The variation costs at most $2M_j+2M_{j+l}$ in the first
case by unimodality and $O(1/j)$ in the second by §3.
The same orders bound individual transient terms. This
controls the scaled positive part of a sum by summing the
bounds for its summands. An absolute value would retain
the possibly large tail term.

Consequently after retaining finitely many lists, the others
can increase each positive peak by at most a constant times
their total weight in the indicated scaling. For the raw
scaled peak use this only when there is no $K$. For lower
bounds take the limits on one full component at a time.
Components have disjoint supports and all weights sum to
$\kappa$, so first norms add and suprema give exactly (3).
Any $K$ has positive weight by the unit head bound of
L16020 since each odd successor is prime to three.

## 5. One incoming row

Let $m$ be the least miss. It is odd by halving. Put
$u=Um$ and cut the path from $u$ at $v$. All odd successors
are prime to three, including $1819$ at the edit. Thus $v$ is
a unit head and
$$
 m\le v\le u\le5m/3,\qquad \inf_i U^i v\ge m .
$$
On the list from $v$ take the head at index $t_*=8(j-1)$
and let $t$ be its odd date. By (7) with $\lfloor n/2\rfloor$
dates, the list through then contains more than $t_*$ heads
for large $n$. Thus
$$
 t_*\le t\le n/2,\qquad n/2\le i=n-t\le63n/64+O(1).
$$

For any fixed $\eta>0$, L16020 gives weight $\gg1/v$ among
odd starts cut at $v$ after $i$ odd departures with shortcut
length $d\le(2+\eta)i$. Indeed the full weight tends to
$w_v\gg1/v$ with error uniform after multiplication by $v$,
and the discarded part has that same uniform decay. The lower
constant can be absolute for sufficiently large $i$ depending
on $\eta$. On either map all odd numerators have positive
additive term, so these starts satisfy
$$
      x\le2^d3^{-i}v\le (5m/3)2^{(2-\theta+\eta)i}.
$$
Take $0<\eta<\epsilon/2$. The hypothesis of (4) places all
these starts within the cutoff for sufficiently large $n$.
There are no marks before the cut. Each retained path at
endpoint $U^t v$ therefore has probability $f_j(t_*)=M_j$
of giving mark $j$ at date $n$, even if the endpoint repeats.
Keeping these nonnegative summands proves (4).
