---
name: theory/models_computation/tao_power_rate/L15436_critical_tails_of_biased_offsets/renewal
desc: |
  The increasing tangent integral tests weak integrability.
  A two-step renewal argument gives the exact tail and
  clipped-moment limits.
tags: []
sources: []
created: 2026-12-26T08:06:44Z
updated: 2026-12-26T08:06:44Z
---

# theory/models_computation/tao_power_rate/L15436_critical_tails_of_biased_offsets/renewal

***

For [[theory/models_computation/tao_power_rate/L15436_critical_tails_of_biased_offsets/_index|L15436]]. The first three sections use
only $1/3<p<p_*$. Let $1<s<r$ be fixed. Then
$f\in L^s$ by [[theory/models_computation/tao_power_rate/L15435_conditional_moments_of_ternary_offsets/_index|L15435]].
We have $C>0$ since a vanishing integral would mean the two
branches are disjoint almost everywhere. Their positivity sets
have sizes $\Pr(f>0)$ and $\Pr(f>0)/3$, whose sum exceeds
$\Pr(f>0)$.

For independent copies of $V$ let $S_n$ be their partial sum,
$S_0=0$, and $U=\sum_{n\ge0}\mathcal L(S_n)$. We have

$$
 \int e^{-(r-s)y}\,dU(y)=\sum_{n\ge0}B_s^n<\infty,\qquad
                 \sup_x U([x,x+1])<\infty .                    \tag{5}
$$

For the second bound, after the first visit the expected total
number of visits including that one is at most
$\sum_{n\ge0}\Pr(S_n\le1)$, bounded by the first estimate.
Whenever $R(z)=O(e^{(r-s)z})$ and
$R(z)-\mathbb ER(z-V)=J(z)$, iteration gives $R=U*J$
absolutely by (5).

## 1. Comparing the rescaled tail and the overlap

Let $J_T^*(v)$ equal $v^r$ up to $T$ and its tangent extension
above $T$. Write $D_*(T)$ for the integral of the single
difference $J_T^*(f)-J_T^*(A)-J_T^*(B)$. By

$$
       J_T^*(v)=r(r-1)\int_0^T t^{r-2}(v-t)_+\,dt
$$

the difference increases to $\Phi(A,B)$. For values $v\ge w$
of the two branches it equals $(r-1)T^r$ for $T\le w$ and
$r T^{r-1}w-w^r$ for $w\le T\le v$. Above $v$ it increases
to $\Phi(v,w)\asymp_r w v^{r-1}$. Thus $D_*(T)$ is comparable
to the integral in (1), $D_*(T)\uparrow C$, and
$D_*(cT)\ll_r c^r D_*(T)$ for $c\ge1$.

Put $H(z)=e^{(r-1)z}\int(f-e^z)_+\,du$. It satisfies the
growth bound preceding this section. By the two branch changes
of variable,

$$
 J(z)=H(z)-\mathbb E H(z-V)
   =e^{(r-1)z}\int\min(e^z,A,B,(f-e^z)_+)\,du .
$$

In particular $J(z-h)\ge e^{-rh}J(z)\ge0$ for $h\ge0$.
Tonelli and integration give

$$
 \frac{D_*(e^z)}{r(r-1)}
   =\int_{-\infty}^z J(t)\,dt=\mathbb E\int_{z-V}^z H(t)\,dt .    \tag{6}
$$

On any cylinder of depth $j$ with mean $W_j=P_j f>0$
the mean of $f^s$ is at most $W_j^s\|f\|_s^s$. Indeed stop
the Bernoulli word on the $j$th one. Conditional on that
cylinder the law in its rescaled coordinates is a probability
mixture of translates of $f$ composed with unit multiplications,
since every compatible prefix has this whole cylinder as
its image. Apply convexity.

For $T=e^z\ge1$ take cylinders where the mean first exceeds
$2T$. They cover $\{f>2T\}$ up to null sets by differentiation.
Their means are at most $6T$ by comparison to the parent.
A fixed positive fraction of each has $f>T$ by Hölder and
the conditional bound, since values at most $T$ contribute
less than half its mean. It follows that

$$
 \int_{f>2T}f^s\,du\ll T^s\Pr(f>T),\qquad
 H(z+h)\ll e^{(r-s)h} F(z)\quad (h\ge\ln2).                      \tag{7}
$$

Apply (6) at $z+\ln(3p)+\ln2$ and drop the negative oriented
integral. Equations (7) and monotonicity give $D_*(e^z)\ll F(z)$.

Conversely $F(z)\le 2^r H(z-\ln2)$. Put $x=z-\ln2$ and
split $H(x)=\int J(x-y)\,dU(y)$ at $y=-R$, for large fixed
$R>2\ln2$. For $y\ge-R$, partition into unit intervals.
The supremum of $J$ on each reflected interval is bounded by
a constant times its integral over that interval enlarged
one unit on the left, by the inequality for $J(z-h)$.
This part costs $O(D_*(e^{x+R}))=O_R(D_*(e^z))$ by (5)
and (6). For $y<-R$ use $J\le H$ and (7). This part costs

$$
          O\left(F(z)\int_{y<-R}e^{-(r-s)y}\,dU(y)\right).
$$

By (5) choose $R$ large enough to absorb this term, proving
(1) and the divergence assertion when $C=\infty$.

## 2. Finite overlap

Assume $C<\infty$ from now on. Then $F$ is bounded by (1)
and the trivial bound for $z<0$. Define

$$
 G(z)=e^{rz}\big(\Pr(f>e^z)-\Pr(A>e^z)-\Pr(B>e^z)\big).
$$

The branch changes give $F-\mathbb E F(\cdot-V)=G$ and
$F=U*G$. For values $v\ge w$ the corresponding indicator
difference is minus one below $w$ and plus one from $v$ up
to $v+w$, vanishing elsewhere apart from endpoints. Integrating
its absolute value against $e^{rz}\,dz$ costs $O_r(wv^{r-1})$,
so $G$ is integrable and $\int G=C/r$.

For $h>0$ let $F_h(z)=h^{-1}\int_z^{z+h}F(t)\,dt$ and
define $G_h$ likewise. From any translates tending to positive
infinity one can extract a locally uniformly convergent
subsequence of translates of $F_h$ by boundedness and the
common Lipschitz bound. Its limit $L$ satisfies
$L(z)=\mathbb E L(z-V)$ since $G_h$ tends to zero.
Iterate $n$ steps. The binomial count of upper steps differs
from its unit translate in total variation by its maximum
atom, $O(n^{-1/2})$ by Stirling. Thus $\ln(3p)-\ln q$ is a
period, and the one-step equation gives each step as a period.

For irrational step ratio $L$ is constant. Integrating the
averaged equation from $-\infty$ to a translating point $z$
gives

$$
 \int_{-\infty}^z G_h(t)\,dt=\mathbb E\int_{z-V}^z F_h(t)\,dt .
$$

In the limit $C/r=\nu L$. This identifies all subsequential
limits. Since the unscaled tail is decreasing,

$$
                 e^{-rh} F_h(z)\le F(z)\le e^{rh}F_h(z-h).
$$

Let $h\downarrow0$ for the stated nonlattice limit.

## 3. Every lattice progression

Write $\ln q=-a l$, $\ln(3p)=b l$ with $a,b$ positive
coprime integers. For $u_k=U(\{kl\})$,

$$
 \sum_{k\in\mathbb Z}u_k z^k
      =\frac1{1-(1-\theta)z^{-a}-\theta z^b},\qquad
 u_k=\frac l\nu\mathbf1_{k\ge0}+O(e^{-c|k|}).                    \tag{8}
$$

The series converges absolutely on $1-\epsilon<|z|<1$
for small $\epsilon$ by the positive mean and geometric
summation. Equality in the triangle inequality and coprimality
leave only the pole at one on the unit circle. Subtract
$(l/\nu)/(1-z)$ to remove it, then use Laurent coefficient
bounds on an annulus straddling that circle.

For $0\le t\le l$ the negative part of $G$ is summable on
$t+l\mathbb Z$ with a uniform bound. Indeed it is at most
$e^{rz}\Pr(\min(A,B)>e^z)$, whose sample is at most a fixed
multiple of its integral over the preceding interval of length
$l$. This function is integrable by $C<\infty$. In

$$
                    F(t+Nl)=\sum_j u_{N-j}G(t+jl)
$$

move the negative part to the left. Boundedness and Fatou
as $N\to\infty$ give a uniform bound for the sum of the
positive part too. Dominated convergence at each $t$ gives

$$
                \lim_{N\to\infty} F(t+Nl)
                     =\frac l\nu\sum_{j\in\mathbb Z}G(t+jl).
$$

The profile has the asserted mean by integration and is
bounded above and below by positive constants by (1).
Bounded convergence proves the span norm claim.
In either case $M(z)=r\int_{-\infty}^z F(t)\,dt\sim Cz/\nu$,
using successive whole spans in the lattice case.

## 4. Corrections in the expanding range

Now use (2). The indicator calculation for $G$ gives
$\int e^{\epsilon|z|}|G(z)|\,dz<\infty$ for some $\epsilon>0$.
At positive $z$ the cost at $v\ge w$ is $O(wv^{r-1+\epsilon})$
when $v\ge1$, with bounded cost otherwise. At negative $z$
use $O(e^{rz})$ directly. This and (8) give exponentially
fast convergence in the span norm, since the error there is
bounded by a constant times

$$
   \sum_j\left(e^{-c|N-j|}+\mathbf1_{j>N}\right)
                    \int_{jl}^{(j+1)l}|G(z)|\,dz .
$$

Put $J_z(v)=\min(v,e^z)^r$ and

$$
 D(z)=\int(J_z(f)-J_z(A)-J_z(B))\,du,\qquad
 D_0(z)=D(z)-C\mathbf1_{z>0}.
$$

We have $M-\mathbb E M(\cdot-V)=D$. Moreover $D_0$ decays
exponentially at both ends. At negative $z$ use the direct
bound. At positive $z$ the integrand differs from $\Phi(v,w)$
only for $v+w>e^z$. Its absolute value is bounded by
$\max(w^r,\Phi(v,w))$ by the three clipping cases. Apply (2).

For the irrational case integrate this equation up to $z$.
Since $M'=rF$ almost everywhere and $rF\to C/\nu$,

$$
 \mathbb E\int_{z-V}^z M(t)\,dt
    =\nu M(z)-\frac C{2\nu}\mathbb E V^2+o(1).
$$

Thus $M(z)-Cz/\nu$ tends to

$$
            \frac{C\,\mathbb E V^2}{2\nu^2}
                      +\frac1\nu\int_{\mathbb R}D_0(t)\,dt .
$$

In the lattice case write $u_k=(l/\nu)\mathbf1_{k\ge0}+w_k$.
The constant term after removing the pole in (8) gives
$\sum_k w_k=(\mathbb E V^2-\nu l)/(2\nu^2)$.
We have $M=U*D$ by $M(z)\le e^{(r-s)z}\int f^s\,du$.
At $z=t+Nl$, $0<t\le l$, the step part of $D$ contributes
$C((N+1)l/\nu+\sum_k w_k)$ up to exponentially small error.
Convolve the decaying part using (8) as above. Uniformly,

$$
 M(z)-Cz/\nu=\frac{C\,\mathbb E V^2}{2\nu^2}
       +\frac{C(l/2-t)}{\nu}
       +\frac l\nu\sum_{j\in\mathbb Z}D_0(t+jl)+O(e^{-c' N}).
$$

The endpoint jumps cancel since $D$ is continuous and the
step convention gives the value from the left. This defines
a continuous periodic correction with the same mean as the
nonlattice constant formula.
