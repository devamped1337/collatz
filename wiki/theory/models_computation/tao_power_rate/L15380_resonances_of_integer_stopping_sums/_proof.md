---
name: theory/models_computation/tao_power_rate/L15380_resonances_of_integer_stopping_sums/_proof
desc: |
  Separate the poles by bands of imaginary parts. Their
  residues are values of one analytic function of the
  rotation error. A lower bound on a fixed interval of log
  size detects one coefficient even in the presence of all
  the other poles.
tags: []
sources: []
created: 2026-12-26T10:16:07Z
updated: 2026-12-26T10:16:07Z
---

# theory/models_computation/tao_power_rate/L15380_resonances_of_integer_stopping_sums/_proof

***

We prove
[[theory/models_computation/tao_power_rate/L15380_resonances_of_integer_stopping_sums/_index|L15380]].
First read the
[[theory/models_computation/tao_power_rate/L15380_resonances_of_integer_stopping_sums/landing_comparison|comparison with the independent gap walk]]
for (5) and (6), and the
[[theory/models_computation/tao_power_rate/L15380_resonances_of_integer_stopping_sums/record_operators|factorization at strict records]]
for (9) to (16). They give the continuation, the location
of all possible poles, and the residues at simple roots.
The remaining questions are simplicity, recovery of the
integer mean, and how much cancellation is possible.

## 1. Locations and multiplicities

Use $\ell=\ln 2$, $h=\ln 3$, $\mu=2\ell-h>0$, and
$\omega=2\pi/\ell$. Write
$$
 P(p)=2^{1+p}-1-3^p,\qquad M_3(p)=3^p/(2^{1+p}-1).
$$
At a common zero of $P,P'$ the two linear equations would
give $2^{1+p}=h/(h-\ell)$ and $3^p=\ell/(h-\ell)$.
Both numbers are positive real. Since $h/\ell$ is irrational,
$p$ would be real. For $p\le-1$ we have $P(p)<0$. On
$(-1,0)$ strict convexity gives $M_3(p)>1$, and at 0
$P'(0)=\mu$. Thus all the roots in $\Re p\le0$ are simple.
This also proves simplicity throughout the scalar range
where (15) continues the quotient beyond the expectation.

For each integer $j$ choose $\beta_j\in[-\pi,\pi]$ congruent
to $2\pi j\theta$ modulo $2\pi$. Use the band
$p=ij\omega+z$, $|\Im z|\le\omega/2$, so
$$
 P(ij\omega+z)=2e^{\ell z}-1-e^{i\beta_j+hz}.
$$
Allow any phase $\beta\in[-\pi,\pi]$ on the right. At
$\Re z=0$ equality of the two terms $2e^{\ell z}$ and
$1+e^{i\beta+hz}$ forces both unit summands on the right
to be 1. In this band only $z=0,\beta=0$ works. In particular
the only root on the imaginary axis of the original equation
is $p=0$.

The derivative in $z$ at that pair is $\mu$. A holomorphic
root $z(\beta)$ through zero is locally unique, with
$$
 z(\beta)=i\beta/\mu-\ell^2\beta^2/\mu^3+O(|\beta|^3).
                                                               \tag{17}
$$
Indeed for quadratic coefficient $u$ the equation is
$\mu u-\ell^2/\mu^2+(1+h/\mu)^2/2=0$.
By compactness of the imaginary segment and the phase
interval, every root sufficiently close to the imaginary
axis must be in this local chart. As $\|j\theta\|\to0$,
the roots $p_j=ij\omega+z(\beta_j)$ satisfy
$$
 -\Re p_j\asymp\|j\theta\|^2\qquad(j\ne0).
$$
There are infinitely many such indices by pigeonholing
the fractional parts of $0,\theta,\ldots,Q\theta$ and
letting $Q$ grow. Formula (15) ensures genuine unmarked
poles at all these roots sufficiently close to the axis.

## 2. Two specific bands

The preceding local argument does not specify the first
usable index. We certify one simple zero in each indicated
disk. For $j$ in the table set $k$ to the displayed integer
and $z_*=2\pi i(j\theta-k)/\mu$. Use radius $R$ about
$ij\omega+z_*$ in the $p$ plane.

| $j$ | $k$ | Upper bound $b$ for $\lvert\beta_j\rvert$ | $R$ | $d_*$ |
| --- | --- | --- | --- | --- |
| 53 | 84 | 0.019 | 0.009 | 0.17 |
| 306 | 485 | 0.00928 | 0.0018 | 0.19 |

Here and in the following inequalities all finite decimals
are exact bounds or parameters. For $x=2,3$, let
$r=(x-1)/(x+1)$. Summing $2r^i/i$ over odd $1\le i\le47$
leaves a positive remainder in $\ln x$ at most
$2r^{49}/(49(1-r^2))$ by the geometric series. Thus
$$
 \begin{gathered}
 1.5849625007<\theta<1.5849625008,\\
 \ell<0.694,\qquad h<1.099,\qquad \mu>0.287 .
 \end{gathered}
$$
These bounds and $\pi<22/7$ give the two phase bounds and
show that $k$ is nearest to $j\theta$. At
$p_*=ij\omega+z_*$ put $v=e^{\ell z_*}$. Since
$i\beta_j+hz_*=2\ell z_*$, we have
$$
 P(p_*)=-(v-1)^2,\qquad
 |P'(p_*)|=|2\ell-hv|\ge\mu .
$$
Throughout each disk
$|P''|\le 2\ell^2 e^{\ell R}+h^2 e^{hR}<2.3$, using
$e^u\le1/(1-u)$ for $0\le u<1$. On the circle the constant
and the remainder after the linear term together have
modulus at most
$$
 (0.694 b/0.287)^2+1.15R^2<0.287R .
$$
The linear term dominates, so Rouché's theorem gives exactly
one zero with multiplicity. Its real part is negative by
the axis test and $|M_3(p)|<1$ for $0<\Re p<1$.

To check the integer strip, differentiation twice gives
$1-H_2(a)\ge2(a-1/2)^2/\ell$ for $0<a<1$, by equality
and zero first derivative at $1/2$. For $0<d\le d_*$
use $a=(1-d)/\theta$ and the two rational comparisons
$$
 2\left(\frac{1-d_*}{1.585}-\frac12\right)^2
 >0.694\,d_*R .
$$
Thus $I/d>R$ in each row. Even the marked continuation
covers the disk since $R<1/2$. In the unmarked case the
zero and its conjugate give genuine poles by (15).
The [[theory/models_computation/tao_power_rate/L15380_resonances_of_integer_stopping_sums/evidence/_index|rational checks]]
include both margin comparisons.

## 3. Invert the averaged model

For $t\ge0$ put
$$
 A(t)=\tfrac12\int_0^t e^{u-t} \Phi_q(d\cdot u)\,du .
$$
By (6) the integer mean at $X=e^t$ is
$A(t)+O(e^{-ct})$ for any fixed $0<c<\min(I,d/2)$.
Use $A(t)=0$ at negative $t$. It is bounded and continuous.
Its Laplace transform at $dp$ is
$\mathcal T(p)/(1+dp)$ by (12) and Fubini. We invert this
transform alone. The holomorphic discrepancy (13) need
not decay along a vertical line.

Choose a small fixed positive $\sigma<\min(1/2,q)$.
On $\Re p=\sigma$, (12) and (14) give
$$
 \frac{\mathcal T(p)}{1+dp}=O((1+|\Im p|)^{-2})
$$
since $|M_3(p)|\le M_3(\sigma)<1$. The two powers come
from $p-q$ and $1+dp$. Fourier inversion for
$e^{-d\sigma t} A(t)$, which is integrable with integrable
transform, gives
$$
 A(t)=\frac{d}{2\pi i}\int_{\Re p=\sigma}
      e^{dpt}\frac{\mathcal T(p)}{1+dp}\,dp .
$$
The leading $d$ is the constant $1-\gamma$.

Use a thin strip inside the marked continuation, avoiding
$-1/d$, with positive boundary $\sigma$ decreased if needed.
Choose a small $\eta_1>0$ inside the strip. In each band
with $|\beta_j|<\beta_*$ move to $\Re p=-\eta_1$, choosing
$\beta_*>0$ so small that the local root in (17) lies to
the right of $-\eta_1/2$ and is the only root crossed.
This is possible by the local chart and compactness away
from it. For the complementary closed set of phases the
continuous absolute value of the exponential polynomial
is bounded below on the imaginary segment. Thus a move
to $\Re p=-\eta_2$ for some $0<\eta_2\le\eta_1$ crosses
no root in any of these bands.

Both sets of new vertical pieces are uniformly separated
from zeros in the sense that $|P|$ has a positive lower
bound there, by compactness in the phase variable. The
horizontal connectors have the same property, because
$e^{i\ell\Im z}=-1$ at band boundaries and the strip is
thin. Equations (12) and (14) bound the transform on all
these pieces by $O((1+|j|)^{-2})$. Apply the residue theorem
to finitely many consecutive bands. For fixed $t$ the two
end pieces from the original line vanish as the extreme
indices tend to infinity. On the remaining connectors and
new vertical pieces the exponential contributes at most
$e^{-d\eta_2 t}$ and the transform bounds are summable.
Consequently for some $c'>0$,
$$
 \frac1{e^t}\sum_{\substack{n\le e^t\\n\ {\rm odd}}}f(n)
 = C+\sum_{j\in\mathcal J} c_j e^{dp_j t}
       +O(e^{-c't}),                                       \tag{18}
$$
where $\mathcal J=\{j\ne0:|\beta_j|<\beta_*\}$. The number
$C$ is (16) at zero. Each $c_j$ is (16) at $p_j$ divided by
$1+dp_j$. Here the prefactor $d$ in inversion converts the
$p$ residue to the $w$ residue. The convention includes
zero residues when a pole cancels. One can decrease
$\beta_*$ at will and rechoose $\eta_2,c'$.

## 4. The order of a marked residue

We give a single analytic test for the order $m$. Near
$(\beta,z)=(0,0)$ replace every word weight
$2^{-L_k}e^{-zW_k}$ by
$$
 2^{-L_k}e^{i\beta k-zW_k}.
$$
Use subscripts $\beta,z$ on the objects of (9) to (14)
with this change, so the step operator becomes
$e^{i\beta}\mathcal A_z$. For complex $\beta$ near zero
the length factor is allowed by the exponential margins
in the word estimates and the inverses of the two
contracting blocks. Thus the triangular construction
and both identities for the survival operator remain
holomorphic. On $z=z(\beta)$,
$e^{i\beta}M_3(z)=1$ by the defining root equation.
Set
$$
 \begin{aligned}
 R(\beta)&=\mathcal G_{\beta,z}^{-1}\mathcal V_{\beta,z},\\
 J(\beta)&=
 -\frac{\Lambda((\mathcal P_q-\mathcal P_{\beta,z})
                   R(\beta) f_0)}
        {2e^{i\beta}M_3'(z)},\qquad z=z(\beta).
 \end{aligned}                                             \tag{19}
$$
The final $\mathcal P_q$ remains untwisted, as in (12).
Since $M_3'(0)=-\mu$, this is holomorphic near zero.
At the retained indices $e^{-ij\omega W_k}=e^{i\beta_j k}$
exactly, so
$$
 C=-J(0)/q,\qquad c_j=\frac{J(\beta_j)}
                           {(p_j-q)(1+dp_j)}.
$$
After decreasing the cutoff these coefficients are
$O(j^{-2})$. Thus (18) converges absolutely and its sum
over $j$ tends to zero by dominated convergence. This
proves the limiting mean.

If $J$ vanishes identically near zero, (18) gives a power
saving in $X$. Otherwise its order of vanishing $m\ge0$
is finite. Again reducing the cutoff if necessary, put
$\delta_j=\|j\theta\|$. For $j\in\mathcal J$,
$$
 |c_j|\asymp |j|^{-2}\delta_j^m,\qquad
 s_j=-d\Re p_j\asymp\delta_j^2.                             \tag{20}
$$
Nonzero $C$ forces $m=0$, in particular for unit tests.

## 5. Upper bounds for the error

Fix $b>0$ and suppose $j^{1/b}\delta_j\ge c_0>0$ for every
positive integer $j$. Among $j>0$ with $\delta_j\le u$ the
first index is at least $(c_0/u)^b$ and any two are spaced
by at least $(c_0/(2u))^b$ by subtraction. Hence
$$
 \sum_{\substack{j>0\\\delta_j\le u}} j^{-2}
       \ll_b (u/c_0)^{2b}.                                 \tag{21}
$$
Group the terms of (18) first at $\delta_j\le t^{-1/2}$
and then in the ranges $2^{k-1}<\delta_j\sqrt t\le 2^k$
for $k\ge1$. Include both signs of $j$. From (20) and
(21), after multiplying by $t^{b+m/2}$, the first part
is bounded and the $k$th part is at most a constant times
$2^{(2b+m)k}\exp(-c_1 4^{k-1})$ for some $c_1>0$.
This gives the big-oh bound including the endpoint.

If $j^{1/b}\delta_j\to\infty$, a single $c_0>0$ still
works globally. At each fixed $k$ the eligible positive
indices and their positive differences tend uniformly
to infinity with $t$ since $\theta$ is irrational. Hence
(21) for $u=2^k/\sqrt t$ allows an arbitrarily large
$c_0$ once $t$ is large enough. Each normalized part tends
to zero and the global bound just given is summable.
This proves the little-oh bound.

## 6. Detecting one term in a fixed window

Let $\xi_j=d\Im p_j$. For small enough cutoff,
$|\xi_j-\xi_k|\ge\Delta |j-k|$ for distinct retained
indices, with $\Delta=d\omega/2$, by (17). Fix $L$ with
$L\Delta\ge64$, then reduce the cutoff so that
$2L\sup_{j\in\mathcal J}s_j\le1/2$. Use the probability
density $v(u)=30u^2(1-u)^2$ on $[0,1]$. For finite
coefficients $b_j$ expand
$$
 \int_0^1 v(u)
 \left|\sum_{j\in\mathcal J}b_j
            e^{(-s_j+i\xi_j)Lu}\right|^2du.
$$
Each diagonal coefficient is at least $e^{-1/2}>1/2$.
Twice integrate an off-diagonal term by parts against
$e^{i(\xi_j-\xi_k)Lu}$. Both $v$ and $v'$ vanish at the
two ends. The second derivative of
$v(u)e^{-(s_j+s_k)Lu}$ has modulus at most $60+30+2=92$
by differentiation. The sum of absolute off-diagonal
entries in any row is at most $368/(L\Delta)^2<1/4$
since $\sum_{r\ge1}r^{-2}<2$. Using
$2|b_j b_k|\le |b_j|^2+|b_k|^2$ bounds the integral
below by $\sum_j|b_j|^2/4$.

Absolute convergence extends the inequality to
$b_j=c_j e^{dp_jt}$. Denote the centered integer mean
by $E_f(X)$. Equation (18) gives, for every retained $j$,
$$
 |c_j|e^{-s_j t}\le
 2\sup_{0\le u\le L}|E_f(e^{t+u})|+O(e^{-c't}).              \tag{22}
$$
Suppose $E_f(e^t)=O(t^{-b-m/2})$. At $t=1/s_j$ along
any sequence with $\delta_j\to0$, (20) and (22) imply
$j^{-2}\ll\delta_j^{2b}$. Indices with phase bounded
away from zero already satisfy the required lower bound.
If the estimate is little-oh, we get
$j^{-2}=o(\delta_j^{2b})$ along every such sequence.
Any unbounded positive sequence of indices with
$j^{1/b}\delta_j$ bounded would contradict this.
This proves both converses.

Infinitely many positive $j$ satisfy $\delta_j\le1/j$
by the same pigeonhole argument as before. For those
indices (22) at $t=1/s_j$ detects an error at least a
constant times $t^{-1-m/2}$ somewhere in $[t,t+L]$ in
logarithmic size. In particular no finite order admits
a power saving in $X$.

## 7. Binary examples

Let $\lambda_\beta$ be the left functional in
$\mathcal V_{\beta,z(\beta)}$. It ignores the stable part
and is invariant on masses for the scalar step operator
with weights $w_g=2^{-g}e^{i\beta}a_g^{z(\beta)}$.
Its value on constant mass one is one. The scalar operator
removes the first letter of a cylinder indicator and
multiplies by that letter's weight. Consequently
$$
 \lambda_\beta(1_{h_v X_2}\delta_o)
 =2^{-L_k}e^{i\beta k} (3^k 2^{-L_k})^{z(\beta)}
$$
for any word $v$ of length $k$. The value depends only on
$k,L_k$. For the difference of two such indicators with
the same pair, $R(\beta)f_0$ vanishes in (19) for every
choice of the terminal tests. This proves the power saving
with mean zero.

For the binomial test on the card the left factor is
$(w_1-1/2)^m$. The step mass equation gives
$w_1=1-2^{-1-z(\beta)}$, so the difference has a simple
zero since $z'(0)=i/\mu$. With $b_0=\phi=1$ the remaining
factor of $J$ is nonzero at zero. Indeed with initial
test 1 the left factor is 1 and $C>0$. Thus the binomial
examples have exactly the stated orders.
