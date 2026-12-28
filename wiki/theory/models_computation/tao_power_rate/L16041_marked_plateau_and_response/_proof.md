---
name: theory/models_computation/tao_power_rate/L16041_marked_plateau_and_response/_proof
desc: |
  Use two rational slopes to set the mean count on misses.
  Translate paths onto a common labeled segment before
  changing the mean. A separate capped potential identifies
  the location of the change by integrated derivatives.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16041_marked_plateau_and_response/_proof

***

Use the notation of
[[theory/models_computation/tao_power_rate/L16041_marked_plateau_and_response/_index|L16041]].
Take the cut at tilt $A$ throughout. We use L16020 for
its reciprocal rows and L16040 for marked coefficients and
the cut potential. The estimates below apply to both maps.
Use the bounds
$$
 \theta=\log 3>198/125,\qquad C=\log(10/3)<1737/1000
$$
from $3^{125}>2^{198}$ and $10^{1000}<3^{1000}2^{1737}$.
Then $\theta<c(x)\le C$ off one and $c(1)=2$.

## 1. Counts after the cut

On the path from $v$ let $N_m$ count independent marks at
dates $0,\ldots,m-1$ with a given table $h$. If $0\le h\le19/20$
and it is supported on $A$-heads, L16040 (1) gives for
$r$ comparable to $n$ and $L=n+1$
$$
 \begin{aligned}
 H_r(h)&=\sum_v w_v\Pr_v(N_L\ge r)+O(n^{-1/2}),\\
 Z(h)&=\sum_v w_v\sqrt n\,\Pr_v(N_L=R)+O(n^{-1/2}).
 \end{aligned}                                                 \tag{7}
$$
In the second line use the difference estimate with the
same table. Before replacement these sums come from
$$
   H_r(h)=\sum_{i=0}^n\sum_v A_i(v)
     \Pr_v(\text{mark }r\text{ at }n-i)+O(\exp(-c_0n)),       \tag{8}
$$
where $A_i(v)$ sums $1/x$ over odd starts cut at $v$ after
$i$ odd departures, $c_0>0$. The proof of L16040 §1 bounds
even the omitted start weight on cuts through date $n$
by this error. By L16020 we may replace $A_i$ by $w$ with
rapid error when $i\ge n^\alpha$ for any fixed $\alpha>0$,
by summing the row errors. Also $A_i(v),w_v\ll1/v$, so
omitting heads with $\log v>n^\alpha$ costs rapid error
even summed over all $i\le n$. Both statements allow constant
positive multiples of $n^\alpha$.

We detail the uniform normal estimates used below. Let $N$
be any sum of at most $L$ independent Bernoulli variables
with probabilities at most $19/20$, mean $\mu$, and variance
$V$. For $\mu<R/2$, the atom at $R$ is exponentially small
by $\mathbb E 2^N\le\exp(\mu)$. Otherwise $V\ge\mu/20$
is of order $n$, so $\sqrt n\,\Pr(N=R)$ is bounded by the
Fourier estimate in L16040 §1. More precisely when $V\gg n$,
uniformly in integers $k$,
$$
 \sqrt V\Pr(N=k)=\frac1{\sqrt{2\pi}}
       \exp\left(-\frac{(k-\mu)^2}{2V}\right)+o(1).              \tag{9}
$$
In Fourier inversion put $t=y/\sqrt V$. The centered product
has natural logarithm $-y^2/2+O(L|y|^3/V^{3/2})$ on each bounded interval
by Taylor expansion for individual bounded trials. Its modulus
is at most $\exp(-2y^2/\pi^2)$ on $|y|\le\pi\sqrt V$ by the
same sine bound. Thus the integral error tends uniformly to
zero since the remaining phase has modulus one. Integrating
the Gaussian gives (9). Summing on bounded standardized
intervals and using Chebyshev outside them also gives
$\Pr(N\ge R)=\Phi((\mu-R)/\sqrt V)+o(1)$ uniformly there
and in the tails. In all these uniform estimates the lower
constant for $V/n$ is fixed.

## 2. The fixed table

Through the first arrival at one, or for all $m$ on a miss,
$$
 \sum_{i<m}(g(x_i)-h)
   =\log x-\log x_m+\sum_{i<m}(c(x_i)-h)
   \le\log x-(h-C)m .
$$
For $h=d,e$ the maximum defining $M_h$ therefore needs at
most $80\lceil\log x\rceil$ steps, stopping earlier at one.
For $x>1$ its recursion gives
$$
 F_h(x)=h-g(x)+M_h(x)-M_h(Ux).
$$
As $h$ increases, $M_h$ decreases weakly and $F_h$ increases
weakly. Thus $f(x)$ lies between zero and $u(e-1)<179/200$,
and is a multiple of $1/17920$ by the denominators.
If $F_e(x)>0$, every allowed prefix of $m$ gaps sums to at
most $em$. Since $e<\theta/(1-A)$, the log of the tilted
height at $x_m$ is at least that at $x$. This checks the
head condition up to one. Later odd sites stay at one and
tilted height increases from that visit. Checking the odd
sites suffices since a halving lowers tilted height. Thus
$f$ is supported on $A$-heads.

Write $B_0=M_d-M_e$, so $0\le B_0(x)\le\log x$ and $B_0(1)=0$.
Since $u(e-d)=\rho$, telescoping yields
$$
 \mathbb E_x N_m(f)=
 \rho m+u(B_0(x_m)-B_0(x))+(1/2-\rho)(m-\tau(x))_+.           \tag{10}
$$
The final term is zero on a miss. For the plateau take
$D=n^{1/2+\eta}$. If $i\le D/4$ and $\log v\le D/4$ the
mean for $n-i$ trials from $v$ exceeds any $r\le R-D$ by
at least $(1-(\rho+u)/4)D$. The trial tail bound in L16040
§2 gives rapid decay for the event of mark $r$ at $n-i$.
For the other terms of (8) apply the two truncations in §1.
This proves replacement with rapid error also at small ranks.
With $w$ in place of $A_i$, the main term is the cumulative
probability as in (7), and the same argument at $L$ makes
it $\kappa$ up to rapid error.

On a fixed hit, $\sqrt n\,\Pr_v(N_L(f)=R)\to0$ by the
eventual fair trials. On a miss with $M_d(x_L)=0$, (10)
places the mean within $O_x(1)$ of $R$ and $V\asymp n$.
Thus (9) bounds the scaled atom below by an absolute positive
constant for all sufficiently large such dates. On a miss
$$
 \sum_{i<m}F_d(x_i)=dm-\sum_{i<m}g(x_i)+M_d(x)-M_d(x_m)
    \ge(d-C)m-\log x.
$$
Here $M_d(x_m)\le\log x_m$. Each term is at most $d-1$ and
positive only if $M_d(x_i)=0$. Since $(d-C)/(d-1)>17/1000$,
using $m=64N+1$ and dropping the first $N+1$ dates gives
at least $(64\cdot17/1000-1)N-O_x(1)$ good indices $L=n+1$
for $N\le n<64N$. This is a positive proportion. Apply Fatou
to the nonnegative main terms of (7) for the average and
use the uniform upper bound from §1 and dominated convergence
on hits for the upper limit. This proves (1).

## 3. A common scaling on each fixed path

All $h_s$ are supported on $A$-heads, with probabilities at
most $(21/20)(179/200)<47/50$. On hits the last $n-O_v(1)$
trials are fair, so from each fixed hitting head the cumulative
probability in (7) tends to one and the scaled atom to zero.

For a fixed miss $v$, let $z$ be the least odd member of
its component. Fix $i_0,j_0$ with $U^{i_0}v=U^{j_0}z$.
Eventually $z\le\lceil\log(n+1)\rceil$ and $j_0+n-i_0\le2n$.
All dates $i_0\le i\le n$ on the path from $v$ then have
label $z$, since a smaller label would belong to the same
component. In particular the path from $z$ itself uses
this multiplier at all dates through $n$.

By (10), $S_z\ge\rho L-u\log z$ even for a hitting seed.
Thus for all seeds, uniformly for bounded $s$, clipping is
inactive eventually since $V_z\le L$. Also
$\lambda_s(z)-\lambda_0(z)=O_s(n^{-1/2})$ uniformly and
$V_z\asymp n$ because the scaled probabilities at $s=0$
sum to $\rho L$ and stay bounded away from one.
For the fixed miss, translation by $j_0-i_0$ changes the
sums of means and variances from $z$ by $O_v(1)$, since
only bounded initial and final portions differ. From $z$
the mean is exactly $\rho L+s\sqrt{V_z}$ and the variance
is $V_z+O_s(\sqrt n)$ by the Lipschitz bound for $t(1-t)$.
Thus from $v$ the mean minus $R$, divided by the standard
deviation, equals $s+o(1)$. Apply §1 to obtain (2), with uniformity by
restricting first to finitely many heads and using summability
for the rest. Taking $s=0$, (9) bounds the scaled atom below
on every fixed miss for all large $n$. Now (7) proves the
two bounds for $Z(h_0)$ as in §2, without averaging.

## 4. Perturbation size

Use (7) uniformly for every admissible $l$. From each fixed
hit the cumulative probability tends uniformly to one, and
from each fixed miss the baseline probability tends to $1/2$.
Thus the contribution to the absolute change per unit weight
is at most $1/2+o_v(1)$ on a miss. All estimates from a fixed
start can be summed by first retaining finitely many heads,
since each change has magnitude at most one.

For $p>2$ use $l=h_s$ with fixed $s>0$. Only
$O(n\log n)$ labeled sites change and the norm cost is
$O_s((n\log n)^{1/p}n^{-1/2})=o(1)$ by §3, taking
$1/\infty=0$. Letting $s$ grow after the limit in $n$ gives
the matching lower bound by (2). For $p\le2$ each fixed
escaping path has $L$ distinct sites. The absolute sum of
changes on it is at most $\epsilon\sqrt L$ by Cauchy–Schwarz
and the counting norm inequality. Thus both the mean and
the variance change by at most $\epsilon\sqrt L$. By §3 the
baseline variance is $\gg n$, with absolute constant for
all large $n$ depending on the start. The uniform normal
estimate bounds the probability change on that path by
$O(\epsilon)+o_v(1)$ for $0<\epsilon\le1$.

For a lower bound at arbitrarily small cost, select finitely
many extra cycles. On each choose a site with $f>0$, which
exists by (10) over a lap. It is eventually labeled and its
baseline $h_0$ stays bounded away from zero because
$S_z\le L$ and hence $\lambda_0(z)\ge\rho$. Increase all
selected sites by a sufficiently small fixed amount. The
gap from $47/50$ to $19/20$ allows this within either norm
constraint, including the weighted distance. The mean
increases linearly on every fixed path entering one of the
selected cycles, so its cumulative probability tends to one.
On all other paths the cumulative probabilities cannot
decrease, by coupling the trials using common uniform
variables. Exhaust the cyclic weight by finite selections.
This proves (3), including the restriction to labeled sites.

For (4) let $t_E$ be the weighted distance spent on the
component $E$ by a given table at date $n$. On an escaping
path there, Cauchy–Schwarz gives
$$
 \sum_{i<L}|l(x_i)-h_0(x_i)|
       \le t_E\sqrt{\sum_{i<L} h_0(x_i)(1-h_0(x_i))}.
$$
Thus the absolute standardized mean shift is at most $t_E$
and the variance changes by $O_\epsilon(\sqrt n)$. Relative
to its baseline the variance ratio tends to one uniformly
for a fixed start. The absolute probability shift is at most
$\Phi(t_E)-1/2+o_v(1)$ by §1, uniformly also when the
$t_E$ vary in $[0,\epsilon]$. Sum over heads and take the
supremum using $\sum_E t_E^2\le\epsilon^2$. This proves the
upper bound.

For the reverse inequality take finitely many $t_E$ of total
square strictly below $\epsilon^2$. In each selected component
use the first $L$ sites from its least odd member $z$. On
these distinct sites $y$ add
$$
                t_E h_0(y)(1-h_0(y))/\sqrt{V_z}.
$$
Each component costs exactly $t_E$ in distance and gives
exactly this standardized shift from $z$. From any fixed
start in that component the shift tends to $t_E$ by the fixed
translation of §3. The changes are $O_\epsilon(n^{-1/2})$,
eventually labeled, zero at zeros, and admissible for all
large $n$. Use the spare distance on any finite selection of
cycles as above. Finite selections with slack approximate the
supremum by summability and continuity, proving (4).
Finally $\Phi(t)-1/2\le t/\sqrt{2\pi}$ for $t\ge0$, with
ratio tending to equality at zero. Cauchy–Schwarz gives
the claimed derivative as an upper bound. Taking $t_E$
proportional to $W_E$ with norm $\epsilon$ matches it.
If there is no escaping weight, the derivative is zero.

## 5. The four tables

Write $t=A/(1-A)$ in this section. By (6) in the proof of
L16040, $Q=Q_A\ge0$ and
$$
       D_A(x)=t c(x)+Q(Ux)-Q(x)
$$
is nonnegative and supported on $A$-heads. Off one
$D_A\le C/(1-A)-1<6/5$. At an $a$-head the maximum
$L_a=\log x-Q_a$ is zero. Since $L_A\le L_a$ pointwise,
the recursion in that proof gives
$D_A(x)\ge (t-1/15)c(x)>1/4$ there.

For $x>1$ write $J(x)=t c(x)+B(Ux)-B(x)$. Capping $Q$
can only shrink its increments toward zero. Hence
$J(x)\ge\min(t c(x),D_A(x))$. If $Q(x)<3n/10$, then
$J(x)\le D_A(x)$ as well. The definition of $q$ now gives
$$
            p\le q\le3/5,\qquad 2q(x)\le J(x)\quad(x>1).
$$
Both tables are supported on $A$-heads since every $a$-head
is also an $A$-head.

Two estimates suffice. On a miss they give
$$
 2\sum_{i<L}q(x_i)\le t C L+3n/10,
$$
by telescoping. Thus the upper rank $j+2k$ exceeds the mean
by a fixed multiple of $n$ for large $n$. For a lower estimate
let $\log x\le n/1000$ and $m\ge99n/100$. Until $Q$ first
reaches the cap, $2q=J$ off one, and $2q(1)=1\ge2t$.
With no crossing through $m$,
$$
 2\sum_{i<m}q(x_i)\ge t\theta m-n/1000>408n/1000
$$
by $t\theta>4135/10000$. If the first crossing is at $h\le m$,
then $h\ge(299n/1000)/(C-1)$ since
$Q(Ux)-Q(x)\le c(x)-1$ off one by the bound on $D_A$
with $c(x)$ in place of $C$. At one the increase is zero.
Telescoping to $h$ gives at least
$t\theta h+299n/1000>408n/1000$ for twice the mean.
Thus the middle rank is exceeded by a linear margin.

Apply (8) as in §2, discarding large heads and replacing
the rows with $i\ge n/100$. At the other indices the lower
estimate with $m=n-i$ bounds the probability of mark $R$
at that date exponentially for $q$. For rank $j$ all four
tables dominate $p$, and (7) of the proof of L16040 at tilt
$a$ gives the same conclusion since
$$
 \frac{a\theta(99/100)-(1-a)/1000}{8(C-1+a)}>1/512 .
$$
The lower estimates also hold at $m=L$. These are the rapid
entries of (5).

For every fixed hit all four tables eventually use the fair
probability after a fixed number of dates. On misses the
upper estimate excludes the high rank and $p\le1/8$ excludes
the middle. On a path entering another cycle, the set in §4
of the statement eventually contains the whole finite orbit.
On an escape the sites are distinct, so using the set changes
the mean relative to the table on its complement by $o(n)$.
The linear margins then imply the remaining entries of (5)
by the trial tails and (7).

## 6. Derivatives recorded at each site

Use the segment $p+t\Delta$ for $0\le t\le1$. For a fixed
path $x_i$ let $\xi_i$ denote trial $i$, $N_m=\sum_{i<m}\xi_i$,
and write $\Pr_t$ for its law at parameter $t$. The integrated
site derivative of $\Pr_t(N_m\ge R)$ is the positive measure
$$
 I_m=\sum_{i<m}\Delta(x_i)\delta_{x_i}
      \int_0^1\Pr_t(N_m-\xi_i=R-1)\,dt.
$$
Indeed condition on a single trial before differentiating.
Repeated visits give distinct trial derivatives at the same
site. Its total is the difference of the two cumulative
probabilities, at most one. The corresponding derivative
for the event that the last trial is mark $R$ is $I_m-I_{m-1}$.

Uniformly over paths and $1\le m\le L$,
$$
          \|I_m-I_{m-1}\|_1\ll(\ln n)/\sqrt n.                 \tag{11}
$$
The new trial's own term costs $O(n^{-1/2})$ by the atom
estimate of §1 with $R-1$ in place of $R$. For any earlier trial, exposing the new
trial gives a multiplier at most one times a difference of
atoms at $R-2,R-1$ on the remaining trials. Write
$\mu_t=\mathbb E_t N_m$ and $D_*=\sum_{i<m}\Delta(x_i)$.
Outside $|\mu_t-R|\le\sqrt n\ln n$ both atoms have rapid
bounds by the trial tails even after two omissions. Inside,
the variance after omissions is $\gg n$ since probabilities
are at most $3/5$. The adjacent atom bound in L16040 §1
is then $O(1/n)$. If $D_*>0$ the interval in $t$ has length
at most $2\sqrt n\ln n/D_*$ by linearity. Sum with weights
of total at most $D_*$ to obtain (11). For $D_*=0$ the
measure vanishes.

In (8) the differentiated cutoff error remains exponentially
small. Indeed the sum of absolute trial derivatives per start
is at most $n+1$ before the factor $1/x$, and all vanish if
the cut is after $n$. The omitted weight estimate in §1
therefore applies, and also justifies summing the derivatives.
There are no derivative terms before the cut. For $m=n-i+1$
use (11) against $\sum_{i,v}|A_i(v)-w_v|<\infty$ to replace
the rows in this differentiated sum at cost $o(1)$ in first
norm. Telescoping gives $\sum_v w_v I_L$ up to that error,
each $I_L$ formed from its respective head.

On a fixed hit the mass of $I_L$ tends to zero and on a fixed
miss to one by §5. In the latter case $D_*\gg n$ at $m=L$
by the two mean bounds. The integrals attached to any two
indices in $I_L$ then differ by $O((\ln n)n^{-3/2})$.
Indeed expose the other trial in each integrand. The difference
is a bounded factor times an adjacent atom difference with
both trials omitted. The same integration as for (11) now
has interval length $O((\ln n)n^{-1/2})$. Replacing each
integral by the common $\Delta$-weighted average thus costs
$o(1)$ in first norm, since $D_*\le L$. This gives the
normalized measure of (6) for that path up to $o(1)$.

From any two fixed starts of the same component the weighted
occupation sums differ in first norm by $O(1)$, with constant
depending on the pair. A fixed translation matches their
tails, and the same table applies on both. Dividing by their
linear totals on misses gives an $o(1)$ difference in the
normalized measures. All masses are bounded by one, so
summability of the $w_v$ proves (6).
