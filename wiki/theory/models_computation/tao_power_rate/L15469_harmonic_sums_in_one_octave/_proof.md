---
name: theory/models_computation/tao_power_rate/L15469_harmonic_sums_in_one_octave/_proof
desc: |
  Cut at the first tilted minimum and keep the subsequent path
  unchanged. Compare fixed exponential rates by varying the weight
  of the starting height. Recover a lower bound at one octave by
  prepending arrivals of a prescribed count.
tags: []
sources: []
created: 2026-12-26T08:29:50Z
updated: 2026-12-26T08:29:50Z
---

# theory/models_computation/tao_power_rate/L15469_harmonic_sums_in_one_octave/_proof

***

This proves the fixed-tilt assertions of
[[theory/models_computation/tao_power_rate/L15469_harmonic_sums_in_one_octave/_index|L15469]].
The [moving calculation](moving_bias.md) and the
[entrance tests](entrance.md) use the same minimum.

## 1. Paths before and after the minimum

Use $T(2v)=v$, $T(2v+1)=3v+2$ on positive integers,
$J_n$ the odd count before $n$, $E_n=n-J_n$, and
$D_n=2J_n-n$. Write
$$
 \theta=\log_2 3,\quad \delta=1-\theta/2,\quad
 \beta_0=2/\theta-1,\quad L=\tfrac12\ln3,\quad
 \sigma=1/16,\quad \rho=(1-\sigma)/\theta>1/2.
$$
A unit here is a positive integer prime to three. Let
$$
 \mathcal V_t=\{v:2^{\sigma j}T^jv\ge v\ (0\le j\le t)\},
 \qquad \mathcal V=\bigcap_{t\ge0}\mathcal V_t .
$$
Cut at the earliest minimum of $2^{\sigma j}T^jx$ through
date $n$. Then $g$ steps lead to $v=T^gx$ and $t=n-g$
steps remain. The prefix is a **strict arrival**, meaning
$$
 T^{g-i}x>2^{\sigma i}v\qquad(1\le i\le g),
$$
and $v\in\mathcal V_t$. These two conditions characterize
the cut, so concatenations are counted exactly once even
with repeated visits. This includes $g=0$ and $t=0$.

For a general segment of length $g$ put $k=J_g(x)$,
$w=3^k2^{-g}$. Then
$$
 v=T^gx=wx+U=wx\,Q_g(x),\qquad
 Q_g(x)=\prod_{\substack{0\le j<g\\T^jx\ {\rm odd}}}
                     (1+1/(3T^jx)).
 \tag{1}
$$
The offset $U$ is one third of the sum, over odd departure
dates, of the multipliers of the suffixes beginning there.
On a strict arrival each length-$i$ suffix multiplier is
less than $2^{-\sigma i}$. Hence $0\le U\le
1/(3(2^\sigma-1))<8$, and the same geometric sum bounds
$\ln Q_g(x)$ by $8/v$. In particular
$$
 d_v(U)=1-U/v=1/Q_g(x)\ge D_*:=e^{-8},\qquad
 \log_2 x=g-\theta k+\log_2 v+\log_2 d_v(U).
 \tag{2}
$$

For $v\in\mathcal V_t$ and $v\ge2^{\sigma i}$,
$i\le t$, (1) gives
$\ln Q_i(v)\le\sum_{j<i}2^{\sigma j}/(3v)\ll1$.
Thus $J_i(v)\ge\rho i-O(1)$. Taking $i=\min(j,t)$
on the octave $2^j\le v<2^{j+1}$, we have
$$
 \sum_{\substack{v\in\mathcal V_t\\2^j\le v<2^{j+1}}}v^{-1}
               \ll \exp(-c\min(j,t))
 \tag{3}
$$
for some absolute $c>0$. Indeed that octave consists of
complete length-$i$ parity periods, with all words equally
frequent. Lifting a residue by $2^l$ adds the odd number
$3^{J_l}$ at time $l$, proving this by induction. Use
the binomial tail at any fixed fraction strictly between
$1/2$ and $\rho$. If $v\in\mathcal V_t\setminus\mathcal V$
then $v>2^{\sigma t}$ by positivity at the later failure.

For fixed $t,y$ there are $O((t+1)2^{\sigma t})$ sites
$v\in\mathcal V_t$ with $T^t v=y$. Count $v\le2^{\sigma t}$
directly. For larger $v$ we have the lower bound on $J_i$
at every $i\le t$. Thus
$$
 2^t3^{-J_t(v)}y=v+
 \sum_{\substack{0\le i<t\\T^iv\ {\rm odd}}}
                         2^i 3^{-J_i(v)-1}=v+O(2^{\sigma t}),
$$
so each final count puts $v$ in an interval of the required
length.

On any segment of length $l$ with distinct departure sites,
$\ln Q_l(v)\ll\ln(l+2)$ by summing reciprocals of the
smallest $l$ integers. It follows from (1) that
$$
 D_l(v)\ge\beta_0 l-O(\ln(2v)+\ln(l+2)).
 \tag{4}
$$
For $v\in\mathcal V_t$ and $l\le t$, on such a segment
beginning at $v$ the stronger bound
$D_l(v)\ge(2\rho-1)l-O(\ln(l+2))$ follows from
$T^l v\ge2^{-\sigma l}v$. For the whole $t$ take $l$
the first visit to $T^tv$. The first $l$ departures
are distinct, since an earlier repeat would give an
earlier visit to $T^t v$. Any remaining steps are whole
laps. Each cycle $C$ has centered odd fraction
$$
 \beta_C=2\#\{\text{odd sites in }C\}/|C|-1
                  \ \in [0,\beta_0).
$$
Indeed (1) gives strict upper inequality since a cycle
has an odd site. Each odd step increases by a factor at
most two, with equality only at one, and each even step
halves. Thus $\beta_C=0$ occurs only for $\{1,2\}$.
This proves
$$
                 D_t(v)\ge-O(1)\quad(v\in\mathcal V_t).
 \tag{5}
$$

## 2. Strict arrivals at a fixed bias

Put $p(u)=e^u/(2\cosh u)$,
$I(p)=\ln2+p\ln p+(1-p)\ln(1-p)$ with $0\ln0=0$, and
$$
 f_z(\tau)=\delta\tau\ln2+\ln\cosh(z-L\tau),\qquad
 b_z(\tau)=f'_z(\tau)/\ln2=1-\theta p(z-L\tau).
$$
We use two estimates from
[[theory/models_computation/tao_power_rate/L15430_weighted_inverse_counts_at_positive_targets/_index|L15430]],
specifically (7) and (8) of its
[[theory/models_computation/tao_power_rate/L15430_weighted_inverse_counts_at_positive_targets/_proof|proof]].
There exists $p_+>1/2$ such that for $0<p\le p_+$
and every positive target $v$,
$$
 \sum_{\text{strict }x:\ T^gx=v}
                 (3p)^{J_g(x)}(1-p)^{g-J_g(x)}\le e^{o(g)}.
 \tag{6}
$$
Indeed the suffix bound above implies the required guard
at $\sigma=1/16$. We can choose $p_+<\rho$ with
$$
 \rho\ln(2p_+)+(1-\rho)\ln(2(1-p_+))<\sigma I(\rho)
$$
by continuity at $1/2$. Decrease $p_+$ so that
$\ln2-I(p)-p\ln3>0$ for $0<p\le p_+$, using concavity
and positivity at $1/2$.

For $k/g\to p\in(0,p_+]$ and every unit $v$ there are
at least
$$
 \exp\{g(\ln2-I(p)-p\ln3)+o(g)\}
 \tag{7}
$$
starts at count $k$ and duration $g$ ending at $v$ with
$$
 -.02\le\log_2 x-(g-\theta k+\log_2 v)\le0.
$$
Use the constant profile $k/g$ in (8) there, allowing
offset at most $1-2^{-.02}$ in (2). The profile lies
eventually in a compact subset of the allowed open interval.
Both inputs are uniform in $v$.

Write $A=an$, $0<a\le1$, and use the entire octave
$2^A\le x<2^{A+1}$. For fixed $g,v$ the sum over strict
prefixes there satisfies, at $u=z-L\tau$, $p(u)\le p_+$,
$$
 \sum_x x^{-1}e^{zD_g(x)}
 \le C_\tau 2^{-A\tau}v^{\tau-1}\exp\{g f_z(\tau)+o(n)\}.
 \tag{8}
$$
In fact $x^{-1}\le 2^{|\tau|-A\tau}x^{\tau-1}$, and
$x^{\tau-1}\ll_\tau v^{\tau-1}w^{1-\tau}$ by (2).
Use
$$
 w^{1-\tau} e^{zD_g}
   =e^{\delta\tau g\ln2}w e^{uD_g},\qquad
 w e^{uD_g}=(\cosh u)^g(3p(u))^k(1-p(u))^{g-k}
$$
and (6). The error is uniform over $0\le g\le n$ by
separating bounded $g$. At $\tau=0$ this also holds
without restricting $x$ to the octave.

## 3. Upper bounds

For $0\le\beta\le1$ write $s_\beta$ for the root near
zero of $f_z(s_\beta)=\beta z$ at small $|z|$. The
derivative is bounded below by a positive constant near
$(z,\tau)=(0,0)$ and
$$
 s_\beta=\beta z/(\delta\ln2)+O(z^2)
 \tag{9}
$$
uniformly. For $z\le0$ use only $s_0$, defined on
$[z/L,0]$ at every such $z$ since
$f_z(z/L)=\beta_0 z$, $f_z(0)=\ln\cosh z$ and
$b_z\ge\delta$ there. We use $s=s_0$ on the negative
side, including zero. For small positive $z$ we first
take $s=s_\beta$ with $\beta=1-2c'$ where
$$
 E_t(v)\ge c't-K\ln(2v)\quad\text{for all }t,v,
 \qquad 0\le c'\le1/2 .
 \tag{10}
$$
All smallness restrictions may depend on (10) and are
independent of $a$. For $s\le\tau\le1$ the tilt
$p(z-L\tau)$ meets (6), since $z-Ls\le0$ on the negative
side and $z-Ls\le z+O(z^2)$ otherwise.

### One endpoint

At fixed $t,y$ sum $v^{\tau-1}e^{zD_t(v)}$ over
$v\in\mathcal V_t$ with $T^t v=y$. We claim a bound
$\exp(t f_z(\tau)+o(n))$ uniform in $t\le n,y$. For
$z\le0$, (5) bounds the exponential factor. The count
in Section 1 bounds the sum of $v^{\tau-1}$ by a
polynomial in $t+1$ times $2^{\sigma\max(\tau,0)t}$,
by summing over the smallest possible integers. Use
$f_z(\tau)\ge\max(0,\delta\tau\ln2)$. For positive $z$
the same argument with $e^{zt}$ suffices for
$\tau\ge z/((\delta-\sigma)\ln2)$.

For the remaining positive case $|\tau|=O(z)$. On
$v>2^t$ the count gives
$O((1+t)2^{-(1-\tau-\sigma)t}e^{zt})=O(1)$. For
$v\le2^t$ apply (10) to get
$$
 e^{zD_t(v)}\le e^{\beta zt}(2v)^{2Kz}.
$$
By (3) the sum on this range is $O(e^{\beta zt})$ for
small $z$, even without the endpoint condition. This
suffices since $f_z(\tau)\ge\beta z$. For $z\le0$ the
sum through $2^t$ without an endpoint condition costs
$O_z(1+t)$ whenever $s\le\tau\le0$, by (5).
Combining with (8), summing over $g$ and minimizing
gives for the largest endpoint subtotal the upper rate
$$
 F_B(a,z;s)=\min_{s\le\tau\le1}
                  (f_z(\tau)-a\tau\ln2).
 \tag{11}
$$

### All endpoints

Use the bounds through $2^t$ without fixing the endpoint.
For $v>2^t$, first evaluate the whole path at a tilt
$u\ge z$ with $u\le0$ or sufficiently small positive.
Use (8) at parameter zero and tilt $u$. There are
$O(n+1)$ possible octaves for $v$, since $v\le2^n x$.
Each costs $O(\exp(-ct+\max(u,0)t))$ on the suffix
by (3) and (5), taking $c$ from (3). Thus this class
costs at most $\exp(n\ln\cosh u+o(n))$. The product
correction on both segments is bounded by (2) and
$v>2^t$. Since $T^nx\ge1$ we have
$D_n\ge(2p_a-1)n-O(1)$, $p_a=(1-a)/\theta$.
Returning to $z$ gives the rate bound
$$
 \ln\cosh u+(z-u)(2p_a-1).
 \tag{12}
$$

Consequently the total upper rate is at most
$$
 F_G(a,z;s)=\max\left\{ F_B(a,z;s),\
   \sup_{p_a\le p\le1}\big(z(2p-1)-I(p)\big)\right\}.
 \tag{13}
$$
Indeed the supremum equals $\ln\cosh z$ for
$a\ge b_z(0)$, and $z(2p_a-1)-I(p_a)$ otherwise.
The latter value is at most every trial value in (11)
by $\ln\cosh u\ge u(2p_a-1)-I(p_a)$ at $u=z-L\tau$.

If $s\ge0$ use $\tau=s$ through $2^t$ and $u=z$ in
(12). For $a\le b_z(s)$ the first rate is (11),
which dominates $\ln\cosh z$ when $a\le b_z(0)$ by
convexity. For $a>b_z(s)$ the trial value at $s$ is
at most $\ln\cosh z$ by the same convexity. If $s<0$
minimize the trial value over $[s,0]$ through $2^t$ and
take $u=z-L\tau$ at that minimizer in (12). The two
upper bounds are identical. This gives $\ln\cosh z$
when $a\ge b_z(0)$, and (11) otherwise. This proves (13).

## 4. The rate of the remaining path

For small $z>0$ we can also use a crossing determined by
the actual trajectories. Write
$$
 W_{G,t}(z,s)=\sum_{\substack{v\in\mathcal V\\3\nmid v}}
                  v^{s-1}e^{zD_t(v)},\qquad
 \psi_i(z,s)=\limsup_{t\to\infty}t^{-1}\ln W_{i,t}(z,s)
$$
where $W_{B,t}$ takes the largest subtotal at fixed
$T^t v$. By (3) the series converges throughout a fixed
neighborhood of $s=0$, so the largest subtotal exists.
For some $\kappa>0$ the tail on $\log_2 v\ge u$ costs
$O(e^{zt-\kappa u})$. The term $v=1$ costs at least
one. Thus $0\le\psi_i\le z$, and restricting to
$\log_2 v\le2zt/\kappa$ leaves the rates unchanged.
Hence $\psi_i$ is nondecreasing in $s$ and Lipschitz
with constant at most $2z\ln2/\kappa$. The positive
lower derivative bound for $f_z$ gives a unique local root
$$
       f_z(\zeta_i)=\psi_i(z,\zeta_i),\qquad
                    s_0\le\zeta_i\le s_1.
 \tag{14}
$$

The upper bounds (11) and (13) hold for $s=\zeta_i$
provided $a\ge C_0z$ with a sufficiently large absolute
$C_0$. The only change in Section 3 is on $v\le2^t$ at
$|\tau|=O(z)$, with the constant fixed by (9) and the
threshold $z/((\delta-\sigma)\ln2)$. On units, the terms
in $\mathcal V_t\setminus\mathcal V$ cost $O(e^{-c't})$
for some $c'>0$, by (3) and $v>2^{\sigma t}$. The rest
cost at most
$$
 \exp(t\psi_i(z,\tau)+o(n))\le\exp(t f_z(\tau)+o(n))
 \quad\text{for }\tau\ge\zeta_i .
$$
Use the definition of upper limit, separating bounded
$t$, then the slope difference in (14).

When $3\mid v$ the only possible prefix is $g$ halvings.
Thus $x=2^gv$, and on $2^j\le v<2^{j+1}$ we need
$j+g\ge an-1$. By (3) and the reciprocal factor $2^{-g}$
the cost of all these terms in the original octave sum
is at most $\exp(n(z-c''a)+o(n))$ for some $c''>0$.
For large $C_0$ and small $z$, this is within the
desired bound because $f_z(\tau)\ge0$, $|\tau|=O(z)$
and $a\ge C_0 z$.

### Global sums

For $1\le x\le2^n$ the upper rates are at most
$\ln\cosh z$ for $z\le0$ and
$\max(\ln\cosh z,\psi_i(z,0))$ for small $z>0$.
Indeed use (8) at $\tau=0$ and the same suffix bounds.
On $v>2^t$ use tilt $z$ directly without imposing the
count in (12). For $z\le0$ the harmonic estimate through
$2^t$ includes all $v$. For $z>0$ first keep only unit
starts, even allowing $x\le4\cdot2^n$. Then $v$ is a
unit since both forward steps preserve this condition.
Multiply the prefix bound $\exp(g\ln\cosh z+o(n))$
by the suffix bound $\exp(t\psi_i(z,0)+o(n))$ through
$2^t$. Summing over $g$ gives the stated maximum.

For a nonunit $x\le2^n$ with first odd departure at
$j<n$ take $w=T^{j+1}x$, $l=n-j-1$. This is a unit
at most $4\cdot2^l$, determines $x$ for fixed $j$,
and has the same endpoint after $l$ further steps.
We have
$$
 x^{-1}e^{zD_n(x)}
 \le 2^{1-j}e^{z(1-j)}w^{-1}e^{zD_l(w)}.
$$
Sum the geometric costs, treating the single all-even
word separately. This proves the upper bound.

## 5. Matching lower bounds

For the global range apply (7) at target one, duration
$n$ and $k/n\to p(z)$ within the allowed range. All
starts are at most $2^n3^{-k}$. Even with one endpoint
the rate is at least
$$
 \ln2-I(p)-p\ln3+p\ln3-\ln2+z(2p-1)=\ln\cosh z,
 \qquad p=p(z).
$$
This holds in the lower limit. In fact the lower rate for
$B$ is strictly positive at every $z>0$. Choose a small
$0<u\le z$ with $p(u)\le p_+$. The same construction at
$p(u)>1/2$ has positive centered count for large $n$, so
its lower rate at $z$ is at least $\ln\cosh u>0$.
For small positive $z$ the upper rates also dominate $\psi_i(z,0)$ by retaining
$x=v$ on $\log_2 v\le 2zn/\kappa<n$.

For a full octave first take any $p=p(u)\le p_+$ with
$b=1-\theta p\le a$. Put
$$
 g=n,\qquad k=\lceil pn\rceil+6,\qquad
 Y=2^{an-n+\theta k}.
$$
There are $\gg Y$ units in $[5Y/4,7Y/4]$ since $Y\ge3^6$.
At each such target (7) gives starts in the required
octave. The rate for one is at least
$$
        \ln2-I(p)-p\ln3-a\ln2+z(2p-1),
 \tag{15}
$$
and summing all targets gives at least $z(2p-1)-I(p)$.
Use the identity, at $u=z-L\tau$, $b=b_z(\tau)$,
$$
 z(2p-1)-I(p)=f_z(\tau)-b\tau\ln2.
 \tag{16}
$$
The minimizer of (11) is $s$ if $a\le b_z(s)$, is $1$
if $a\ge b_z(1)$, and solves $b_z(\tau)=a$ otherwise.
At an interior minimizer or at $1$, (15) equals (11)
by (16). This covers also $a=b_z(s)$. For (13) take
$u=z$ when $a\ge b_z(0)$, and otherwise use the entropy
inequality from Section 3. All these lower bounds apply
at every sufficiently large $n$.

### Prepending paths when $a<b_z(s)$

Now set $u=z-Ls$, $p=p(u)$, $b=b_z(s)>a$. Suppose a
set of units $v$ at duration $t\to\infty$ has
$\log_2 v\in[j,j+.01)$, $0\le j\le at/2$, with
$$
 \ln\sum_v v^{-1}e^{zD_t(v)}
        \ge t f_z(s)-s j\ln2+o(t).
 \tag{17}
$$
For the $B$ bound require $T^t v$ to be common to the
set at each $t$. Choose integers
$$
 g=\frac{at-j}{b-a}+O_{a,z,s}(1),\qquad
 k=pg+O_{a,z,s}(1)
$$
with
$$
 .05\le(1-a)g-\theta k+j-at\le .94.
 \tag{18}
$$
Indeed the step $(1-a)/\theta$ on the circle belongs to
$(0,1)$. A rational step has denominator at least two,
so every translated interval of length $.89/\theta>1/2$
is hit in boundedly many steps. An irrational step has a
finite initial segment forming a sufficiently fine net,
by taking a nonzero multiple close to zero and using its
successive multiples. Start near the displayed choice of
$g$ and use this bounded adjustment. Equation (18) gives
the estimate for $k$ since $b=1-\theta p$.

With $n=g+t$, (18) puts the starts furnished by (7)
in the required octave. They are disjoint over $v$
because $g$ is common. Their reciprocal weights are at
least $2^{-g}3^k/v$. By (16) and (17) the logarithm of
the sum is at least
$$
 g(f_z(s)-bs\ln2)+t f_z(s)-sj\ln2+o(n)
            =n(f_z(s)-as\ln2)+o(n).
$$
This is the remaining lower bound in (11).

* For $z\le0$ take $s=s_0$ and $v=1$.
* For $z>0$ let $\beta_*=1-2c_*$ with $c_*$ the
  supremum in (10). Take $s=s_{\beta_*}$.
  By the
  [[theory/g2_divergence/L15467_harmonic_sums_and_even_departures/_proof|single-term argument of L15467]]
  there are starts with $\ln v=o(t)$ and
  $D_t(v)/t\to\beta_*$. They may be taken to be units.
  If needed move past the initial halvings and one odd
  step. This shifts by $O(\ln(2v))=o(t)$ steps, changes
  the count at fixed duration by $o(t)$ and increases
  the starting height at most by a factor two.
* For (14), take $s=\zeta_i$ and durations attaining
  $\psi_i(z,s)$ in the limit, choosing a maximizing
  endpoint for $B$. Restrict to $\log_2 v\le2zt/\kappa$,
  and enlarge $C_0$ to exceed $4/\kappa$. The best bin
  of width $.01$ loses at most a polynomial factor.
  Removing $v^s$ on that bin gives (17).

When a single fixed unit $v$ has
$zD_t(v)\ge t f_z(s)+o(t)$ at every large $t$, this
argument works at each prescribed large $n$. Take
$g=(an-\log_2 v)/b+O(1)$, $t=n-g$, and round
$g-\theta k+\log_2 v-an$ to the interval in (18)
using the irrational step $1/\theta$. This proves the
negative assertions with limits. On the positive side
take any fixed escaping unit and $\beta=\beta_0$, by
(4), or a unit entering a cycle $C$ and $\beta=\beta_C$
by repeating laps. Use $s=s_\beta$ in both cases.
A fixed nonunit can first be shifted to a unit. Escape
here means tending to infinity, automatic on a path
without repeats.

In particular if there is a least miss $m$ then $T^j m\ge m$
for every $j$. In case of entry into $C$ we have
$$
 \beta_C\ge 2\ln2/\ln(3+1/m)-1>0.
$$
On escape $s_{\beta_0}=z/L$, $b_z(s_{\beta_0})=\delta$.
Thus at $a=\delta-\theta z/2$ the lower limit of the
endpoint rate is at least $z^2$, without any hypothesis
on the speed of escape.

## 6. Consequences of the minima

Write $P_i(a,z)$ for the upper rate on the octave.
For small positive $z$ Sections 3 and 5 give
$$
 F_i(a,z;s_{\beta_*})\le P_i(a,z)\le F_i(a,z;s_\beta)
 \tag{19}
$$
for every (10), and equality at $s=\zeta_i$ in the
range $C_0z\le a\le1$. At $a=\delta/2$ both functions
$F_i$ reduce to $f_z(s)-as\ln2$ and are strictly
increasing in $s$ between $s_0$ and $s_1$. Consequently
$$
 \beta_*\le f_z(\zeta_i)/z\le1,\qquad
                  f_z(\zeta_i)/z\longrightarrow\beta_*
                  \quad(z\downarrow0).
$$
Indeed let $c'$ increase to $c_*$ in (19) after taking
the upper limit in $z$, or use $c'=0$ at $c_*=0$.

The choice $c'=0$ gives agreement in (19) for $B$ when
$a\ge b_z(s_1)$. For $G$ the rate is $\ln\cosh z$ when
$$
                a\ge\frac{z-\ln\cosh z}{s_1\ln2},
$$
since the right side lies between $b_z(0)$ and $b_z(s_1)$
and one may test $\tau=s_1$ in (11). More precisely within
$C_0z\le a\le1$ and $\zeta_G>0$ the exact threshold is
$(f_z(\zeta_G)-f_z(0))/(\zeta_G\ln2)$ by (11) and (13).
For $\zeta_G=0$ every such octave has the fair rate. For
$\zeta_G<0$ it holds exactly when $a\ge b_z(0)$, since
below that point both trial functions drop strictly
below $f_z(0)$ at their optima.

For fixed $a<\delta$ and small $z>0$, (9) gives
$$
 F_i(a,z;s_\beta)=\beta z(1-a/\delta)+O(z^2).
$$
For $a>\delta$ the fair rate for $G$ applies near zero.
At $a=\delta$, (11) minimizes $\ln\cosh(z-L\tau)$ and
(13) takes the maximum with $\ln\cosh z$. Here
$L s_\beta=(\beta/\beta_0)z+O(z^2)$. Dividing (19) by
$z$ or $z^2$ as appropriate and taking limits in the
same order proves the derivative and quadratic formulas.
At zero tilt the values being expanded vanish by (11)
and (13).
