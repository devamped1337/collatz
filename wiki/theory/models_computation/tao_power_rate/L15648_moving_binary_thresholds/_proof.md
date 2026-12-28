---
name: theory/models_computation/tao_power_rate/L15648_moving_binary_thresholds/_proof
desc: |
  Group binomial displacements into intervals of
  one convergent denominator. Sum the changes of
  each reciprocal height over sliding date ranges.
tags: []
sources: []
created: 2026-12-26T23:07:29Z
updated: 2026-12-26T23:07:29Z
---

# theory/models_computation/tao_power_rate/L15648_moving_binary_thresholds/_proof

***

Use the notation of [[theory/models_computation/tao_power_rate/L15648_moving_binary_thresholds/_index|L15648]].
All implicit constants in (3) are absolute.

## A bound for each individual source

Let $z_t$ be any nondecreasing positive real sequence.
Put $u_t=1/z_t$, $u_\infty=\lim u_t$ and use
$$
 W_t(s)=\sum_k 2^{-s-k}[z_t\le2^{s+k}<z_{t+1}],\qquad
 \mathcal P^i W(s)=\sum_j b_i(j) W(s+j\theta)
$$
with $b_i(j)=2^{-i}\binom ij$. Fix $t_0\ge0$ and write
$$
             G_m(s)=\sum_{\substack{i+t=m\\i\ge a,\ t\ge t_0}}
                              \mathcal P^i W_t(s).
$$
For $q$ large compared with fixed $a,C$ we claim
$$
 \boxed{\displaystyle
 \frac1N\sum_{0\le m\le N+a}\sup_s G_m(s)
     \ll \left(\frac1{\sqrt{a+1}}+\frac1C\right)u_{t_0}
                           +C(u_{t_0}-u_\infty).}              \tag{3}
$$
The implied constant is absolute. Only nonnegative quantities
are used in (3). The gain comes from time averaging the variation
of $u_t$ on a sliding interval.

For a consecutive set of at most $q$ choices of $j$, the
fractional parts of $s+j\theta$ put at most $q|I|+4$ points
in any interval $I$ on the circle. Indeed they agree up to
circular distance $1/q$ with a subset of a translated $q$-grid
by replacing $\theta$ with its convergent after shifting the
starting index.
Consequently, for any $r\le l$,
$$
       \sum_{j\text{ in block}}\sum_{t=r}^l W_t(s+j\theta)
                     \ll u_r+q(u_r-u_{l+1}).                   \tag{4}
$$
In fact the sum in $t$ telescopes the indicators. In each
dyadic octave the reciprocal weights differ by at most two,
so the length terms of the grid bound sum to at most twice
$q$ times the integral $(u_r-u_{l+1})/\ln2$. The terms from
the extra four points in each octave are bounded by a geometric
series starting at $O(u_r)$.

Group by $R\le i+1<2R$ for dyadic $R$, retaining $i\ge a$.
For each $j$ and $i$ in this range,
$$
 b_i(j)\ll R^{-1/2}\sum_{k\ge1}e^{-c k^2}
                           [|i-2j|\le k\sqrt R]                \tag{5}
$$
for some absolute $c>0$, by Stirling or ratios from the
central binomial coefficient. The estimate includes $i=0$.
There are $O(1+R/q)$ consecutive blocks of $j$ of length at
most $q$, using $0\le j<2R$. For each block and each $k$ in
(5), all the required dates $t=m-i$ lie in a translate by
$m$ of an interval of length
$$
              O\big(\min(R,q+k\sqrt R)\big).
$$
Indeed $i$ lies in a fixed interval of length at most $R$
and within $k\sqrt R$ of twice an index in the block.
Intersect the translated interval with $t\ge t_0$.

Apply (4) on that interval and drop the other constraints,
since all summands are nonnegative. In the sum over $m$, a
given difference $u_t-u_{t+1}$ can occur in the variation
term at most $O(\min(R,q+k\sqrt R))$ times for this block.
The other term in (4) is at most $O(u_{t_0})$ per date.
For $R\le N+a+1\le 2q^2$ and $k\ge1$ one has
$$
 (1+R/q)\min(R,q+k\sqrt R)\ll (1+k)R
$$
by splitting at $R=q$. Thus after summing over the blocks and
$k$, and dividing by $N$, the cost of this $R$ is at most
$$
 O\left((R^{-1/2}+\sqrt R/q)u_{t_0}
          +\frac{q\sqrt R}N(u_{t_0}-u_\infty)\right).
$$
Summing the geometric series over $(a+1)/2<R\le N+a+1$
proves (3). The factor $C$ on the variation comes from
$q/\sqrt N$. In particular this argument takes the limit
in $q$ for each fixed $C$.

## Applying the bound to the trit discrepancy

Unroll (4) of [[theory/models_computation/tao_power_rate/L15647_loss_at_a_binary_threshold/_proof|the proof of L15647]]. The result is
$$
 \mathcal P^a L_n=\mathcal P^{n+a} L_0+
       \sum_{0\le t<n}\mathcal P^{n-1-t+a}E_t .
$$
For fixed $B$ retain $t<B$. The retained expression converges
uniformly in phase to a constant as $n\to\infty$ by the
binomial rotation argument there. Indeed for $n\ge B$ the
retained expression is $\mathcal P^{n-B+a} L_B$. As $B\to\infty$
the constants approach $\lambda$, by the phase integral of
the recurrence and the limit of $\int L_B$.

For the omitted dates, split $E_t$ into input blocks
$[2^\ell,2^{\ell+1})$. The part $B\le t<\ell$ has vanishing
uniform cost as $B\to\infty$, by summing the bound
$O((t+1)2^{-\ell}3^{t/2})$ from the same proof. On the part
$t\ge t_0=\max(B,\ell)$ group inputs $x$ by
$(T^\ell x,J_\ell(x))$. Each group has one common
sequence $z_t=Z_t(x)$ for $t\ge t_0$, and the sum of absolute
signed coefficients over groups is
$O_A(2^\ell(1+\ell)^{-A})$ for every $A>0$ by
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (2)]] with time $\ell$, step one
and modulus three.
The common phase translation has no effect on the supremum.

Apply (3) to each group with $m=n-1+a$ for $n\ge1$.
Both $u_{t_0}$ and $u_{t_0}-u_\infty$ are bounded by
$2^{-\ell}$, while for fixed group the difference tends
to zero as $B\to\infty$. Take the upper limit in $q$ first.
For each fixed $a,C$ the sum over blocks is dominated by a
constant times $(1+\ell)^{-2}$ on taking $A=2$. Thus after
letting $B$ grow only the terms in $u_\infty=1/Q(x)$
survive. Their total weighted mass is bounded by an absolute
constant, and is zero if no trajectory escapes. This proves
(1) and the extra assertion in that case.

Finally, if there is an escape then $\lambda<\gamma$ and
$\int L_n\to\lambda$, so even the mean absolute deviation
from $\gamma$ cannot vanish on any unbounded sequence of
averaging lengths. If there is no escape, the stronger
zero bound in (1) with $a=0$, $C=1$ proves (2).

For the finite grid the same argument in the escape case
uses the fixed phase zero in (1) of L15647, whose mean
absolute deviation from $\lambda$ tends to zero. For a test
centered at $\lambda$ use the positive lower bound (2) of
L15647 on that very grid. With no escape $\gamma=\lambda$
and the smaller suprema are bounded by the full ones.
