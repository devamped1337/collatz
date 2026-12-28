---
name: theory/models_computation/tao_power_rate/L15464_predicting_the_fair_inverse_bits/short_prefixes
desc: |
  Compute the intensity of a split into two large posterior
  masses from three coalescing particles. Its entropy fills
  the first-order allowance. This controls the hard decision
  cost of every other split.
tags: []
sources: []
created: 2026-12-26T08:28:47Z
updated: 2026-12-26T08:28:47Z
---

# theory/models_computation/tao_power_rate/L15464_predicting_the_fair_inverse_bits/short_prefixes

***

We finish the
[[theory/models_computation/tao_power_rate/L15464_predicting_the_fair_inverse_bits/_index|decision limits]]
using the [[theory/models_computation/tao_power_rate/L15464_predicting_the_fair_inverse_bits/_proof|ranked posterior and prefix entropy]].
The limits used here take $n\to\infty$ at a fixed positive
fraction $\delta$ of the bits first. No small-time error
estimate for convergence of the discrete paths is needed.

## 1. A lower bound from two intervals

For $s=1-\delta$, let $P_1\ge P_2$ be the two largest
fractions of $C_1(0)$ occupied by its time $s$ intervals,
using a zero for the second if necessary. Define
$$
 D(t)=1-t+t^2,\qquad
 w(t)=\frac{27}{2\pi\sqrt3}\frac{t(1-t)}{D(t)^3}.
$$
For any continuous nonnegative $J$ on
$\{p\ge q\ge0,\ p+q\le1\}$ we will prove
$$
 \liminf_{\delta\downarrow0}\frac{\mathbb E J(P_1,P_2)}{\delta}
 \ \ge\int_0^1 w(t)J(\max(t,1-t),\min(t,1-t))\,dt.           \tag{1}
$$

Write $A=|C_s(0)|$ and let $B,C$ be the extensions of its
right and left ends by time 1. Conditional on these marks,
zero lies uniformly in its earlier interval. To see this,
mark the left endpoint of every earlier interval by the
same three quantities for that interval. Their counting
measure has finite expectation on compacts by the grid bound
in Section 2 of the proof. Translation invariance gives
Lebesgue measure in the endpoint variable times a measure on
marks for its expectation. Restrict the integral to endpoints
whose interval contains zero. This multiplies the mark law
by the interval length and puts zero uniformly inside.

On the open quadrant let $\Lambda_\delta$ be the law of
$(A,B)$ weighted by $1/A$, omitting $B=0$. For $x,y>0$ put
$$
 \begin{split}
 F_\delta(x,y)&=\Pr(-x\in C_s(0),\ y\in C_1(0)\setminus C_s(0))\\
 &=\int\Lambda_\delta(da\,db)\int_0^{(a-x)_+}
                            \mathbf1_{\{u<y<u+b\}}\,du .
 \end{split}
$$
Here $u$ is the distance to the earlier right end.
In distributions on the open quadrant this gives
$$
       (\partial_y-\partial_x)\partial_x\partial_y F_\delta
                         =\Lambda_\delta.                  \tag{2}
$$
Indeed $-(\partial_x F_\delta)(x,t-x)$ is the integral of
$\mathbf1_{\{x<a<t<a+b\}}$ against $\Lambda_\delta$.
Differentiate in $x$ at fixed $t$, then in $t$. The first
derivative selects $a=x$ with a minus sign. Only the upper
endpoint $t=a+b$ contributes in $t>x$ for the second, giving
the measure at $b=t-x$ with positive sign. The argument
uses compactly supported tests away from the axes.

## 2. Three particles

Use $\psi(u)=u e^{-u^2}/\sqrt\pi$, $c=\sqrt{2/3}$ and the
standard normal distribution function $\Phi$. We claim
$$
 \begin{split}
 \lim_{\delta\downarrow0}F_\delta(x,y)/\delta
    ={}&\psi(y)\Phi(-c(2x+y))+\psi(x+y)\Phi(c(y-x))\\
       &-\psi(x)\Phi(-c(x+2y)).                            \tag{3}
 \end{split}
$$
The pair $0,y$ are distinct at $s$ but meet by 1 with
probability $\operatorname{erfc}(y)-\operatorname{erfc}(y/\sqrt s)
\sim\delta\psi(y)$. Subtract the part where all three
$\xi=(-x,0,y)$ are distinct at $s$. By order this leaves
exactly $F_\delta$.

On $z_1<z_2<z_3$ the density for survival of all three up to
$s$ with endpoints $z$ is
$$
 \det[p_s(\xi_i,z_j)]_{i,j=1}^3,\qquad
 p_s(u,v)=\sqrt{2/(\pi s)}\,e^{-2(v-u)^2/s}.
$$
Indeed expand in permutations of endpoints for independent
paths. Interchanging the two futures at the first collision
cancels opposite signs. Paths with no collision remain in
order. After $s$ the conditional probability of meeting of
the last pair is $\operatorname{erfc}((z_3-z_2)/\sqrt\delta)$
by the two-particle law, also in the presence of the first.

Put $z=(a,b,b+\sqrt\delta\,v)$. Subtract column two from
column three. The derivative in the last column is uniformly
bounded for $s\ge1/2$. The other two columns have integrable
Gaussian envelopes in $a,b$ for fixed $\xi$, and
$\int_0^\infty v\operatorname{erfc}(v)\,dv=1/4$ by reversing
integration. Thus the subtraction divided by $\delta$ tends to
$$
 \frac14\int_{a<b}
 \det[p_1(\xi_i,a),p_1(\xi_i,b),\partial_b p_1(\xi_i,b)]_{i=1}^3
                       \,da\,db .
$$
In the expansion along column one let $j<l$ be the two
indices different from $i$. The minor is
$4(\xi_l-\xi_j)p_1(\xi_j,b)p_1(\xi_l,b)$. The product of
the two densities integrates to
$e^{-(\xi_j-\xi_l)^2}/\sqrt\pi$. After normalization its
mean is $(\xi_j+\xi_l)/2$ and its variance $1/8$. Independently
$a$ has mean $\xi_i$ and variance $1/4$, so $a<b$ contributes
$\Phi(c(\xi_j+\xi_l-2\xi_i))$. Alternating signs in the
expansion and subtracting from $\psi(y)$ give (3).

The pair bound dominates $F_\delta/\delta$ on compact sets.
Apply (2) to (3). For the differentiation put
$G=e^{-4(x^2+xy+y^2)/3}/(\pi\sqrt3)$. On the three signed
terms of (3) take respectively $\partial_x$,
$\partial_y-\partial_x$, $\partial_y$ first. The results are
$-2yG,2(x+y)G,2xG$. Applying the remaining derivatives gives
$2(2(x+y)G_{xy}-xG_{xx}-yG_{yy})$. Hence
$\Lambda_\delta/\delta$ tends vaguely on the open quadrant to
the density
$$
             \lambda(a,b)=\frac{32}{\pi\sqrt3}ab(a+b)
                           e^{-4(a^2+ab+b^2)/3}.             \tag{4}
$$
Distributional convergence suffices since nonnegative
smooth majorants bound the masses on each compact set.

## 3. Selecting the two largest

For three distinct fixed labels the probability of being
distinct at $s$ and all together at 1 is $O(\delta^{5/2})$.
In the same determinant integrate against
$\operatorname{erfc}((z_3-z_1)/\sqrt\delta)$.
Taking divided differences in columns bounds the determinant
in absolute value by
$$
 C(z_2-z_1)(z_3-z_2)(z_3-z_1)\sum_i p_s(\xi_i,z_1),
$$
since first and second derivatives are uniformly bounded.
Scaling both gaps by $\sqrt\delta$ gives the bound.

Fix $0<l<M$ and $0<\eta<l/4$. On $l\le A,B\le M$ we may
require $C<\eta$ and a single earlier interval of length
at least $B-\eta$ in the right extension, losing probability
$O_{l,M,\eta}(\delta^{5/2})$. Indeed if $C\ge\eta$ choose
a mesh point in each extension and use zero for the third
label. If the right extension has no such long interval
choose points within $\eta/3$ of both ends inside it. These
must belong to distinct earlier intervals, also distinct
from that of zero. A fixed mesh of spacing $\eta/10$ on
$[-2M-\eta,2M+\eta]$ supplies all choices, giving a finite
union of triple events.

On this retained region the two largest fractions agree up
to $O(\eta/l)$ with the ranking of $(A,B)/(A+B)$. Its
reflection is disjoint since each event has a short extension
on the opposite side. Use both for a lower bound, divide by
$\delta$ and apply (4) with weight $2a$ from the length bias
and reflection. Compact rectangles have null boundary in (4)
and bounded rescaled mass. Let $\eta\downarrow0$ by uniform
continuity. Exhaust the quadrant by symmetric compact
rectangles. Symmetry of (4) and of the ranked test replaces
$2a$ by $a+b$. On putting $u=a+b,t=a/(a+b)$ the remaining
integral in $u$ is
$\int_0^\infty u^5e^{-(4/3)D(t)u^2}\,du=(3/4)^3/D(t)^3$.
This proves (1).

## 4. The entropy allowance

Consider the actual discrete posterior on the leaves of the
depth $k$ binary tree. Write $p_1\ge p_2\ge\cdots$ for the
ranked masses, appending zeros. At a node with child masses
$a,b$ take the two scores
$$
 \mathcal H(a,b)=(a+b)\ln(a+b)-a\ln a-b\ln b,\qquad
 m_r(a,b)=\min(a,b,r(a+b)),\quad 0\le r\le1/2.
$$
Use $0\ln0=0$. Let $\mathcal H_{\rm tot},L_r$ be the sums
of the respective scores over internal nodes. The former is
the leaf entropy by cancellation. For every tree
$$
 0\le L_r-m_r(p_1,p_2)
 \le\left(\frac1{\ln3}+\frac1{2\ln2}\right)
                 (\mathcal H_{\rm tot}-\mathcal H(p_1,p_2)). \tag{5}
$$
At the branching point of the leading two leaves the child
masses dominate $p_1,p_2$ in suitable order. Both scores are
increasing in either argument. The extra $m_r$ there is at
most the mass of the remaining leaves. Each such leaf has
mass at most $1/3$, so their total mass times $\ln3$ is
bounded by the entropy after combining the leading two,
the difference on the right. At other nodes use
$2\ln2\cdot m_r\le\mathcal H$ by concavity of binary entropy.
The one-leaf case is immediate.

The two needed integrals are
$$
 \int_0^1 w(t)\mathcal H(t,1-t)\,dt=\tfrac12,\qquad
 I_r:=\int_0^1 w(t)m_r(t,1-t)\,dt
        =3c_{\rm e}\frac{r(1-r)}{D(r)},\quad
 c_{\rm e}=\frac{\sqrt3}{2\pi}.                             \tag{6}
$$
Indeed $6t(1-t)/D(t)^3=-(1/D(t)-1)''$. Integrate twice,
using $(\mathcal H(t,1-t))''=-1/(t(1-t))$,
$1/D(t)-1=t(1-t)/D(t)$ and
$\int_0^1dt/D(t)=2\pi/(3\sqrt3)$. All boundary terms
vanish. For $m_r$ use the two unit drops in slope at
$r,1-r$ for $0<r\le1/2$, counting both at $1/2$ when equal.
At $r=0$ the score vanishes.

For fixed $k/n\to\delta\in(0,1)$ expectations of the two
scores on the leading leaves converge by the ranked limit.
The total expected entropy tends to
$-\frac12\ln(1-\delta)=\delta/2+O(\delta^2)$.
By (1) and (6) the leading leaves already account for
$\delta/2+o(\delta)$ in this limit. Apply (1) both to $m_r$
and to $\mathcal H/(2\ln2)-m_r\ge0$. The resulting lower
and upper bounds give $I_r$ for the limiting coefficient
of the leading decision score. By (5) we obtain
$$
 \lim_{\delta\downarrow0}
 \limsup_{\substack{n\to\infty\\k/n\to\delta}}
        \left|\frac{\mathbb E L_r}{\delta}-I_r\right|=0.     \tag{7}
$$
The same holds with $m_r(p_1,p_2)$ in place of $L_r$.
Only the entropy estimate of the actual observations was
used. Variation convergence alone on growing alphabets would
not justify it.

## 5. Decisions

At each depth allow a guess costing one on error or abstention
costing $r$. The conditional minimum cost times the mass of
a node is $m_r(a,b)$. Thus $\mathbb E L_r$ sums the optimal
risks at the successive bits with access to the true past.

Fix small $\delta>0$, put $k=\lfloor\delta n\rfloor$, and
start at the two precisions $(H+2k,q+k)$ and $(H-2k,q)$
as in Section 6 of the proof. There the loss comparison
after each true past gives
$$
 \mathbb E_+ L_r-O(k2^{-k})
 \le k\,\mathbb E\min(Z,r)\le\mathbb E_- L_r+O(k2^{-k}).
$$
The outside effective lengths are $n(1+O(\delta))$.
Along subsequences with limiting fractions
$\delta_\pm=\delta(1+O(\delta))$, apply (7), divide by
$k/n$, and let $\delta\downarrow0$. This gives
$n\mathbb E\min(Z,r)\to I_r$, hence $ne_1\to c_{\rm e}$
at $r=1/2$. The convergence in $r$ is uniform by monotonicity
and continuity of the limit. By concavity the right derivative
$n\Pr(Z>r)$ is squeezed by the two neighboring secant slopes.
This gives $3c_{\rm e}(1-2r)/D(r)^2$ at each interior $r$.

For $1\le k=o(n)$ guess successively using previous guesses
as if true. A first error is an error also with the true
past. All pulled-back lengths equal $n+O(k)$ uniformly.
Summing the one-bit errors gives $e_k\le(c_{\rm e}+o(1))k/n$.
For the reverse inequality take $m=\lfloor\delta n\rfloor$
and the finer precision $(H+2m,q+m)$. The error for that
block is at least the expected second leaf mass
$\mathbb E_+ m_{1/2}(p_1,p_2)$. By (7) and the same
subsequence comparison its lower limit divided by $\delta$
is at least $c_{\rm e}$ as $\delta\downarrow0$.

Guess that block instead in successive groups of length $k$,
truncating the last answer if necessary. Before the first
error the preceding groups are true. For each actual past
the pulled-back reading allows a group decision with risk
at most $e_k(H,q)+O(2^{-m})$, by the precision comparison.
Bounding the first-error events by these unconditional group
risks with true past gives
$$
 e_m(H+2m,q+m)\le\lceil m/k\rceil\big(e_k(H,q)+O(2^{-m})\big).
$$
Take $n\to\infty$ and then $\delta\downarrow0$ to obtain the
matching lower bound.

Finally a request after $i$ true bits is fixed conditional
on that past. For $i<\lfloor\min(H,q)/2\rfloor$ every
pullback has effective length at least $\min(H,q)/2$.
Apply the one-bit limit conditional on each past. Sum the
uniform relative estimates multiplied by the request flags.
This gives the asserted expected number of mistakes even for
rare requests.
