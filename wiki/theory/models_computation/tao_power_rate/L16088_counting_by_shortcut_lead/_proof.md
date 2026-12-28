---
name: theory/models_computation/tao_power_rate/L16088_counting_by_shortcut_lead/_proof
desc: |
  Count possible least future sites, then bound inverse segments
  by a family of linear functions of time and log size. Equality
  singles out the level and the two times. Unit arrivals attain
  the required exponents.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16088_counting_by_shortcut_lead/_proof

***

For [[theory/models_computation/tao_power_rate/L16088_counting_by_shortcut_lead/_index|the count by lead]]
we use the inverse estimates of L15489 and L14148. All logarithms
are binary except $\ln$.

## 1. Completed heights

No path in the component repeats. Advancing two meetings to the
same date on the path from $x$ therefore brings them to the same
date on the path from $o$. This proves that $k$ and $j$ are
well defined. One forward step adds one to $k$ and the departure
parity to $j$.

Uniformly over such paths we have
$$
 x\le A(x):=\lim_{h\to\infty}2^h3^{-J_h(x)}T^h x
 =x\prod_{u\ \mathrm{odd\ on\ the\ path}}\left(1+\frac1{3u}\right)
 \ll x.                                                       \tag{5}
$$
Here is an elementary bound for the product. Among path sites
$u\le 2^h$, those with $J_h(u)\le 3h/5$ have distinct images
$T^h u\le 3^{3h/5}$. Indeed $u-2^h$ has the same first $h$
parities, since the difference after $l\le h$ steps is
$2^{h-l}3^{J_l(u)}$. The shifted path stays nonpositive.
Distinctness of the images follows from nonrepetition on the
original path. The remaining sites number at most
$2^{hH_2(3/5)}$, since the parity words distinguish the starts
in this interval by the same affine difference formula. The
binomial tail bound follows by giving each word with at least
$3h/5$ ones mass at least $2^{-hH_2(3/5)}$ under independent
bits of mean $3/5$. Both exponents in base two are less than
one. Summing reciprocals by octaves proves (5).

By the one-step rule for $A$ and any common future,
$$
 A(x)=A(o)3^{j(x)}2^{-k(x)}.                                  \tag{6}
$$
Units exist on every level. Forward odd returns give them at
all nonnegative levels. From a unit $v$ choose $g=1$ or $2$
with $2^g v\equiv1\bmod3$, increasing $g$ by two if the same
congruence holds modulo nine. Then $(2^g v-1)/3$ is a unit
predecessor of gap at most four. Since $A\ge1$, (6) gives
$k\le\theta j+\log A(o)$, so each maximum exists. Forwarding
a maximizing unit and taking such a predecessor from a maximizing
unit one level ahead give
$$
 1\le K_{i+1}-K_i\le4,\qquad
 i\le K_i\le\theta i+\log A(o)\quad(i\ge0).                    \tag{7}
$$
In particular $1\le\Delta\le\theta$.

## 2. Cutting at the minimum

For now let $\Delta<\theta$. Choose $0<\eta<\theta-\Delta$.
Then $\theta i-K_i\ge\eta i-O(1)$ for $i\ge0$.
Every odd site $v$ of level $i$ satisfies $v\gg 2^{\eta i}$.
This follows from (5) and (6) on units. For any other odd $v$,
the unit $4v+1$ has the same next odd site and the same level.
Negative levels satisfy the lower bound trivially.

For $x$ counted by $C_q(X)$ let $y=T^t x$ be its least future
site. Such a site exists by integrality, is unique by
nonrepetition, and is odd by the halving rule. We have $y\le2^X$
and $k(y)\ge q$. Thus $i=j(y)$ is bounded below by (6) and is
$O(1+X)$ by the lower bound on odd sites. Also $k(y)=O(1+X)$.
At the $l$-th future odd site from $y$, starting at $l=0$,
the value is at least $y$ and $\gg 2^{\eta l}$. Summing
reciprocals before and after $\lceil X/\eta\rceil$ bounds
$\ln(A(y)/y)$ by $O((1+X)/y)$. The bounded ratio in (5)
then gives
$$
 0\le A(y)-y\ll1+X .
$$
The two labels determine $A(y)$, hence allow $O(1+X)$ integer
values of $y$. There are $O((1+X)^3)$ possible minima in total.

Write $r=J_t(x)$. At each suffix of length $h$ with $l$ odd
departures, the starting value is at least $y$. The forward
multiplier is $3^l/2^h$ and the additive term is nonnegative,
so $h-\theta l\ge0$. For $r>0$ the target $y$ is a unit,
since an odd step lands prime to three and halving preserves
this property. Thus
$$
 t\le U_i:=K_i-q,\qquad
 0\le t-\theta r\le D_i(X)+O(1),\qquad
 D_i(X):=X-\theta i+K_i .                                    \tag{8}
$$
Indeed $A(x)=2^t3^{-r} A(y)$, $A(x)\ll2^X$ and
$A(y)\ge A(o)3^i2^{-K_i}$. For every $r$, $t\le k(y)-q$
is $O(1+X)$. At $r=0$ only doublings occur backwards.
The rows indexed by $(y,t,r)$ with $r=0$ or $i\le0$ therefore
contribute only polynomially many starts, since $i\le0$
also bounds $k(y)$ above by a constant.

All these upper bounds also apply when $y$ minimizes $A$
on the forward path. Indeed $A$ tends to infinity there, takes
distinct values by (6) and the strictly increasing $k$, and
decreases at every even step. Now $y\le A(x)\ll2^X$ and each
future odd site $v$ from $y$ satisfies $v\gg A(v)\ge A(y)\ge y$.
This suffices for the same bound on $A(y)-y$. Every suffix
satisfies $h-\theta l\ge0$ by the exact ratio of completed
heights. In particular we can use either rule to choose the
minimum in the row argument.

## 3. Linear upper bounds

Use display (3) in the
[[theory/models_computation/tao_power_rate/L15489_counting_one_odd_level_on_escape/_proof|inverse excursion proof of L15489]].
For every fixed $0<s\le1$, the number of inverse words at
any positive target with length $t$, odd count $r$, and
$h-\theta l\ge0$ at every inverse prefix of length $h$ and
count $l$ is at most
$$
 2^{s(t-\theta r)+\chi(s)r+o_s(t)},\qquad
 \chi(s)=\theta(s-1)-\log(2^s-1).
 \tag{9}
$$
The error is uniform in target and count. The suffix check
above gives exactly the required prefix condition.

Write $s_0=\log(4/3)$, $p_s=1-2^{-s}$. The linear form in
(9) can be written
$$
 a_s t+b_s(t-\theta r),\qquad
 a_s=\chi(s)/\theta,\quad b_s=s-a_s .
$$
For $s_0\le s\le1$ the coefficients are nonnegative, since
$\chi(1)=0$, $\chi'(s)=\theta-1/p_s<0$, and
$b_s=1+\log(2^s-1)/\theta$ increases from zero to one.
At $t=1$, $r=v$, this form is the tangent to $f(v)$ at $p_s$,
as $f'(p_s)=-\log(2^s-1)-\theta$ and
$f(p_s)-p_s f'(p_s)=s$.

For $U,D\ge0$ it follows that
$$
 E(U,D)=\min_{s_0\le s\le1}(a_s U+b_s D).                    \tag{10}
$$
Indeed the right side is an upper bound. If $U,D>0$ put
$\gamma=1-\theta/2$. For $D\le\gamma U$ take $s=1$,
$t=D/\gamma$, $v=1/2$. For $D\ge(1-\theta/4)U$ take
$s=s_0$, $t=U$, $v=1/4$. In between take $t=U$ and
$p_s=v=(1-D/U)/\theta$. These choices attain the bounds.
The zero cases follow from the same endpoints. In particular
$E$ is nondecreasing and 1-Lipschitz in $D$, including across
zero with the stated convention.

All $t$ in (8) are $O(1+X)$. For each fixed $s$ the error in
(9) on these rows is $o(X)$, allowing bounded lengths.
To take the minimum in (10), first restrict to a fixed finite
mesh of tilts. On $U,D=O(X)$ the error from the mesh, divided
by $X$, tends uniformly to zero as the mesh is refined by
continuity of both coefficients. Take $X$ to infinity before
refining. Thus (8) and (10) bound each log count by
$E(U_i,D_i(X))+o(X)$, absorbing the constant in (8) by the
Lipschitz bound. There are only polynomially many rows. This
proves the upper half of (1).

## 4. Lower counts

The maximum in (1) is attained because $D_i(X)<0$ for all
large $i$ at fixed $X$. It is $\gg X$ for large $X$ by taking
$i=\lfloor X/(2\theta)\rfloor$ and using (7). A bounded shift
of $X$ costs $O(1)$ by (10). Use the maximum with
$X'=X-\log A(o)$, take a maximizing level $i$, and let $y$
be a unit there with $k(y)=K_i$. It need not be a least site.

Use an attaining pair $(t,v)$ from (10) for
$U_i,D_i(X')$. Then $t\gg X$ and $t-\theta tv\ge\gamma t$.
Round $t$ down and $tv$ up to integers $h,n$ respectively.
This keeps $h\le U_i$, $h-\theta n\le D_i(X')$ and
$h-\theta n>0$ for large $X$. It changes $t f(v)$ to
$h f(n/h)$ by $O(1)$.

At this unit target use
[[theory/models_computation/tao_power_rate/L14148_prescribing_the_odd_departure_profile/_index|L14148 with constant profile]]
$n/h$. The ratios stay in a compact subset of $(0,p_*)$,
where $p_*>1/2$ is the positive root of $f$ above $1/2$.
Uniformly in $y$ there are at least $2^{h f(n/h)+o(h)}$ unit
starts $x$ with $T^h x=y$ and $J_h(x)=n$. They have
$k(x)=K_i-h\ge q$ and
$$
 x\le A(x)=A(o)2^{\theta i-K_i+h-\theta n}\le2^X .
$$
This proves the lower half of (1).

For the single lead in (2), allow $\Delta=\theta$ as well.
The function $3v(1-v)^{\Delta-1}$ is strictly increasing on
$[1/3,1/2]$ by $\Delta v<1$. It is at most one at $1/3$
and at least one at $1/2$, giving the stated $p$. Take
$i\to\infty$ along $K_i/i\to\Delta$ and use the same unit
target, now with $h=K_i-q$ and $n=\lfloor ph\rfloor$.
Every start supplied by L14148 has lead exactly $q$ and
$$
 \log x\le X_i:=\log A(o)+\theta(i-n)-q,\qquad X_i/i\to z>0.
$$
Dividing $h f(n/h)+o(h)$ by $X_i$ gives the lower limit $L$
along these cutoffs. If $K_i/i$ converges, the cutoffs work
for all large $i$. Taking $i=\lfloor(1-\delta)X/z\rfloor$
for $0<\delta<1$ gives $X_i\le X$ eventually and a lower
limit at least $(1-\delta)L$ at arbitrary $X$. Let
$\delta$ decrease to zero.

## 5. Equality and the time to the minimum

Set $s=-\log(1-p)$. Then $p=p_s$,
$\log(2^s-1)=\Delta s-\theta$ by the equation for $p$, and
$$
 a_s=(1-\Delta/\theta)s,\qquad
 b_s=\Delta s/\theta=L,\qquad f(p)=s(1-\Delta p).
 \tag{11}
$$
At $\Delta=\theta$ we get $p=1/2$, $L=1$, so (2) follows
from $C_q(X)\le 2^X$. At $\Delta=1$, $p=1/3$ gives
$L=\log_3(3/2)$.

Suppose $\Delta<\theta$. Both coefficients in (11) are
strictly positive and $s_0<s<1$. On a row of (8) with
$i\ge1$, (9) bounds the log count by
$$
 LX+s(K_i-\Delta i)-a_s(U_i-t)
 -b_s(D_i(X)-t+\theta r)+o(X),                               \tag{12}
$$
where the constant $-a_s q$ is absorbed in the error.
The positive part of $K_i-\Delta i$ is uniformly $o(X)$
for $1\le i=O(X)$ by the definition of the limsup.
The first slack is nonnegative and the second is bounded
below by a constant. This proves the upper half of (2),
and the forward conclusion from convergence of $K_i/i$.

Consider any sequence of rows whose log counts divided by
$X$ tend to $L$. As $L>0$ we must have $t\gg X$, by the
bound $2^t$ on words. The polynomial contributions of Section
2 are immaterial. By (12),
$$
 K_i-\Delta i=o(X),\qquad t=\Delta i+o(X),\qquad
 D_i(X)=t-\theta r+o(X).
$$
Also $r/t\to p$. Indeed on any subsequence with $r/t\to v$,
the differentiable function
$u\mapsto u(1-\theta v)+\chi(u)v$ must be minimized at $u=s$
on $[s_0,1]$. A fixed smaller value would improve (9) by
order $t$ over the bound at $s$. Its derivative at $s$ is
$1-v/p_s$, proving the assertion. Substituting gives
$X=zi+o(X)$. Thus every such sequence satisfies (4) eventually
for each fixed $\epsilon$. The log counts on violating rows
are therefore at most $(L-c')X$ for some $c'>0$ and large
$X$. Summing polynomially many rows and dividing by
$2^{LX+o(X)}$ proves (4), for instance with $c=c'/2$.

Finally, if $\log Q(X)/X$ converges, its limit must be $L$
and so must that for $C_q$. For each integer $l$ tending to
infinity take $X=zl$. A row of largest count has log count
$LX+o(X)$, so its level satisfies $i=l+o(l)$ and
$K_i=\Delta i+o(l)$. By (7), $|K_i-K_l|\le4|i-l|=o(l)$.
This proves the other direction in (3).
