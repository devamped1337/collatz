---
name: research/models_computation/tao_power_rate/balanced_targets
title: First visits to growing targets at a balanced time
desc: |
  At exactly twice as many shortcut steps as odd returns, the
  largest normalized count of first visits in a short interval
  of growing targets measures the largest escaping component
  contribution in the ternary density identity.
tags: []
sources: []
created: 2026-12-24T05:28:32Z
updated: 2026-12-24T05:28:32Z
---

# First visits to growing targets at a balanced time

***

Use $T(2x)=x$, $T(2x+1)=3x+2$ on positive integers. On positive
odds put $g(x)=v_2(3x+1)$, $Sx=(3x+1)/2^{g(x)}$ and
$G_t(x)=\sum_{j<t}g(S^j x)$ with $G_0=0$. Count
$$
 N_n(y)=\#\{x>0\text{ odd}: S^n x=y,\ G_n(x)=2n,\
                       S^j x\ne y\text{ for }0\le j<n\}.
$$
The initial site counts as a visit. The count is finite since
$3^n x\le 4^n y$. This count uses the same duration at every
target. The [[research/models_computation/tao_power_rate/endpoint_duration|peak test]]
also records the other durations.

Let $Y=Y_n\to\infty$ with $Y=o(\sqrt n)$ and put
$I_n=\{y>0\text{ odd}:Y\le y\le(3Y+1)/2\}$. Then
$$
 \sqrt{4\pi n}\,(3/4)^n\max_{y\in I_n}\frac{N_n(y)}{y}
        \longrightarrow \sup_{E\ {\rm escaping}} b_E,             \tag{1}
$$
with empty supremum zero. Here a component consists of all odd
starts whose paths eventually meet a given path, allowing different
arrival times. A path escapes if it leaves every finite set. Put
$$
 b_E=c\rho_E-\sum_{y\in E}\frac{R(y)}{y(3y+1)},
 \qquad c=\tfrac12\ln(4/3),
$$
where $\rho_E$ is the relative natural density among odds and
$R(y)$ is the limit of the ternary densities defined below.
By [[theory/models_computation/tao_power_rate/L13797_positive_sampling_of_ternary_densities/_proof|L13797, Section 2]],
$b_E>0$ on every escaping component and $b_E=0$ on every
component entering a cycle. A [[research/models_computation/tao_power_rate/ternary_increments|signed sum at two depths]]
recovers the sum of the contributions on short intervals
of binary logarithms.

## Counts and signed sources

Use the notation of
[[theory/models_computation/tao_power_rate/L13797_positive_sampling_of_ternary_densities/_proof|L13797 (1) through (5)]].
Set
$$
 B_t(z)=\prod_{j<t}\frac{3S^j z}{3S^j z+1}
        =\frac{3^t z}{2^{G_t(z)}S^t z},\qquad
 Q(z)=\lim_{t\to\infty} B_t(z).
$$
On pairs of an odd site and a nonnegative duration, $A$ sends
$(z,v)$ to $(Sz,v+g(z))$ with factor $B_1(z)$. Let $C$ add
one independent gap of law $\Pr(g=a)=2^{-a}$ for $a\ge1$ to the
duration. Write $p_r$ for the law of the sum of $r$ such gaps,
including $p_0$ concentrated at zero. Evaluate all arrays at
negative durations as zero. Put
$$
 \begin{aligned}
 U_0(y,h)&=[h=0]/y,\qquad U_r=A^r U_0,\qquad V_0=U_0,\\
 V_i(y,h)&=[y>3^{i-1}]\,(U_i-CU_{i-1})(y,h)\quad(i\ge1),\\
 \tau_i&=AV_i-V_{i+1}-[i=0]CU_0,\qquad
 F_r=\sum_{i=0}^r C^{r-i}V_i .
 \end{aligned}
$$
Thus $R_r(y)=y\sum_h U_r(y,h)$ and $R(y)=\lim_r R_r(y)$.
The cited identities give
$$
 \begin{aligned}
 U_n&=F_n+\sum_{i+t+r=n-1} C^r A^t\tau_i,\\
 \sum_{i,z,v}(1+i+v+\log_2 z)^2|\tau_i(z,v)|&<\infty,\\
 \sum_{z\in E}\sum_{i,v} Q(z)\tau_i(z,v)&=b_E .
 \end{aligned}                                                   \tag{2}
$$
All the time indices in these sums are nonnegative.

Each start in $U_n(y,2n)$ contributes $(3/4)^n/y$. If $y$ has
least positive period $p\le n$ under $S$, subtract
$$
                  B_p(y)U_{n-p}(y,2n-G_p(y)).                    \tag{3}
$$
Otherwise subtract zero. Indeed a previous visit occurs exactly
when the path ending at $y$ was there $p$ returns earlier.
The result is $(3/4)^n N_n(y)/y$, including when $p=n$.

For a periodic target as in (3), consider a unit of $\tau_i$
at $(z,v)$. Pair each term in (3) at time $t-p\ge0$ with
the term at time $t$ in (2). The independent gap count $r$
agrees, and the last $p$ returns add duration $G_p(y)$ and
factor $B_p(y)$. This cancels exactly the visits with $t\ge p$
and $S^{t-p}z=y$. A first visit can occur later than $p$ and
still survives the subtraction. When (3) is absent,
two visits within $n$ returns are impossible. In both cases
at most one term remains,
$$
 B_t(z)p_r(2n-v-G_t(z)),\qquad r=n-1-i-t,                        \tag{4}
$$
where $t$ is the first visit from $z$ to $y$, possibly zero.
A miss or $r<0$ gives zero.

## The terms from the initial array

Uniformly in $y\in I_n$, the contribution of $F_n$ and the
corresponding subtraction in (3) is $o(n^{-1/2})$. To see this,
L13797 (2) gives
$$
 \sum_h U_i(y,h)\le 2^i/y,\qquad U_i(y,h)\le 3^i p_i(h)/y.
$$
Only $i\le 1+\log_3 y=O(\log n)$ can enter $F_r(y,h)$.
For $r\ge n/2$ use $\|p_{r-i}\|_\infty\ll n^{-1/2}$
and the first estimate to get
$$
 |F_r(y,h)|\ll n^{-1/2} y^{\log_3 2-1}=o(n^{-1/2}).
$$
For $p>n/2$ in (3) take $r=n-p$. The second estimate and
convolution give $|F_r(y,h)|\ll p_r(h)$ by summing $3^i/y$
over the same range of $i$. For large $n$ the cycle through $y$
avoids one. Every odd departure $u$ on it satisfies
$3u+1\le(10/3)u$. Multiplying around the cycle gives
$G_p(y)\le p\log_2(10/3)$. Hence, with $\beta=2-\log_2(10/3)>0$,
$$
               2n-G_p(y)\ge 2r+\beta n/2.
$$
The probability there is exponentially small, also for $r=0$.
Indeed for $0\le r\le n$ the probability of exceeding the mean
by at least any fixed positive multiple of $n$ is exponentially
small by an exponential tilt. The log moment generating function
of a centered gap is quadratic to first nonzero order at zero.

## Uniform control of a single source

Write $D=1+i+v+\log_2 z$. After multiplication by $\sqrt{4\pi n}$
the term (4) is $O(D)$ uniformly. For $D>\sqrt n$ use the bound
one before scaling. Otherwise $r\ge n/4$ gives the assertion
by the maximum bound for $p_r$. If $0\le r<n/4$, then $t>n/2$
for large $n$. On the way to $y>1$ the path avoids one, so
$G_t(z)\le t\log_2(10/3)+\log_2 z-\log_2 y$. In particular
$$
 2n-v-G_t(z)-2r\ge\beta t-D .
$$
The same exponential tilt applies. By (2) omitting all but a
finite set of sources now costs arbitrarily little uniformly
in $n,y$ after scaling.

For a fixed source whose orbit enters a cycle the whole orbit
eventually lies below $Y_n$ as $n$ grows. For an escaping source
and a sequence of first visits to $y\in I_n$ the visit times
$t$ tend to infinity. If $t/\sqrt n\to s$ with $0\le s<\infty$,
the scaled term (4) tends to
$$
             Q(z)\exp\left(-\frac{(2-\log_2 3)^2s^2}{4}\right).
                                                                    \tag{5}
$$
Indeed $B_t(z)\to Q(z)>0$ by L13797 (1) on escape, and
$$
 G_t(z)=t\log_2 3+\log_2 z-\log_2 y-\log_2 B_t(z).
$$
Thus $r/n\to1$ and the excess over $2r$ in (4) is
$(2-\log_2 3)t+O_z(\log n+i+v+1)$. Apply the
[[research/models_computation/tao_power_rate/endpoint_duration|uniform local estimate for independent durations]].
If $t/\sqrt n\to\infty$ the limit is zero. For $r\ge n/4$
the excess divided by $\sqrt r$ tends to infinity, and the
same local estimate applies. Smaller $r$ were covered above.

## Passing to the maximum

Choose maximizing targets along a subsequence giving the upper
limit. If that limit is positive, some fixed source contributes
along a further subsequence by the uniform finite approximation.
It escapes. Pass again to make its $t/\sqrt n$ converge in
$[0,\infty]$. Every fixed source in its component eventually
visits these targets with the same limiting ratio, since the two
paths share a tail and their visit times differ by a constant.
No other component visits them. Summing (5) by (2) gives the
common exponential factor times $b_E$, with factor zero at
infinity. This proves the upper bound even though the individual
sources have signs.

Conversely take any escaping component and a fixed odd start in
it. Its first odd site at least $Y$ lies in $I_n$, since a step
from $u<Y$ gives at most $(3u+1)/2$. The earlier odd sites are
distinct and below $Y$, so this visit takes $O(Y)=o(\sqrt n)$
returns. The same summation gives the limit $b_E$ at these
targets. Taking the supremum proves (1).

The wider range $Y=O(n^{5/9})$, still with $Y\to\infty$, follows
if one assumes the finite-place rational Subspace Theorem and the
order-six four-point estimate of
[[theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/_index|L14098]].
Indeed before this crossing the shortcut states are distinct and
at most $2Y$, including the even states between odd sites. By
[[theory/g2_divergence/L14393_dense_visits_with_capped_corrections/_index|L14393 (1)]]
with zero corrections, $\xi=1/2$ and $\sigma+\epsilon<9/10$,
their number is at most $2(2Y)^{\sigma+\epsilon}=o(\sqrt n)$.
This is the only change needed for the lower bound.

Consequently boundedness of every positive orbit is equivalent
to $\max_{y\in I_n} N_n(y)/y=o((4/3)^n/\sqrt n)$ for any one
allowed choice of $Y_n$. The argument leaves this upper bound
open. The count does not exclude additional cycles.
