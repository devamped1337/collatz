---
name: theory/models_computation/tao_power_rate/L15479_parity_sums_and_remaining_delay/_proof
desc: |
  Control one increment by strict arrivals and then sum in
  time. On a moving input interval integrate reciprocal windows
  of ratio three. The resulting weights give the whole series
  again at dates of order the square root of the original date.
tags: []
sources: []
created: 2026-12-26T08:31:40Z
updated: 2026-12-26T08:31:40Z
---

# theory/models_computation/tao_power_rate/L15479_parity_sums_and_remaining_delay/_proof

***

For [[theory/models_computation/tao_power_rate/L15479_parity_sums_and_remaining_delay/_index|L15479]]
we use the notation of the card. The first three sections use the
signed row of L13901 and the head law of L13778. The cutoff and
tail estimates use L13790 and L15063 separately.

## 1. Two orders for the sign sum

Let $J_n(x)$ count the odd departures among the first $n$ steps.
For $1\le r\le 2^n$ and $k\ge0$,
$$
 T^n(r+2^n k)=T^n r+3^{J_n(r)}k .
$$
Indeed the difference stays even until the last step and each
odd departure contributes a factor of three in the numerator.
Thus on each progression of step $2^n$ the endpoints increase
and the signs alternate. With $g=e f$, both $g(T^n x)$ and
$g(T^n x)/x$ have nonincreasing magnitudes there. In particular
on every interval of inputs the sum without the reciprocal has
magnitude at most $2^n$. With the reciprocal, the tail on any
interval above $X>0$ has magnitude at most $2^n/X$.

Let $A$ push masses forward by $T$, $w(x)=1/x$, and
$\mu_n=A^n w$. For each endpoint $y$ its preimages at date $n$
are at most $2^n y$. Therefore
$$
                 B_n(f)=\sum_{y\ge1}g(y)\mu_n(y)
$$
in increasing order of $y$. Both orders preserve the order of
each of the finitely many convergent progression sums. Include
$n=0$ with $|B_0(f)|\le1$.

## 2. A summable error for one increment

By [[theory/models_computation/tao_power_rate/L13901_harmonic_endpoint_sources/_index|L13901 (4)–(6)]]
for $n\ge1$,
$$
 \mu_n(y)-\mu_{n-1}(y)
  =[y>3^{n-1}]\frac{K_n(y)-K_{n-1}(y)}y
   +\sum_{i=0}^{n-1}(A^{n-1-i}\sigma_i)(y).
$$
The numerator of the first term has period $3^n$, and the
average of its absolute value over one period is $O_D(n^{-D})$
for every $D>0$. The sources satisfy
$\sum_{i,x}|\sigma_i(x)|(1+i+\ln x)^D<\infty$.

For $n\ge3$ the first term vanishes through $2^n$. In each class
of its odd period, $g(y)/y$ alternates with decreasing magnitude.
Its sum above $3^{n-1}$ costs at most $3^{1-n}$ per class before
multiplication by the numerator. This costs at most three times
the absolute period mean in total. A source carried above $2^n$
in at most $n$ steps started at $x+1>(4/3)^n$, since
$T^j x+1\le(3/2)^j(x+1)$. All such sources cost $O_D(n^{-D})$
by the logarithmic moments. Thus a common output cutoff $2^n$
in the increment of $B_n(f)$ costs $O_D(n^{-D})$, uniformly in
$f$.

A head is a positive $v$ with $2^{i/128}T^i v\ge v$ for every
$i\ge0$. Use **all** heads here. For $h\ge0$ define
$$
 \Gamma_v(h)=\sum_{\substack{T^h x=v\\
               T^i x>2^{(h-i)/128}v\ (0\le i<h)}}\frac vx,
 \qquad
 d_v(h)=\frac{\Gamma_v(h)-\Gamma_v(h-1)}v,
 \qquad \Gamma_v(-1)=0 .
$$
From [[theory/models_computation/tao_power_rate/L13901_harmonic_endpoint_sources/signed_row|L13901, signed row (1), (3), and (4)]]
at tilt $1/128$, for some $\eta>0$,
$$
 \sum_{\substack{v>V\\v\ {\rm head}}}\frac1v\ll V^{-\eta},
 \qquad
 \sum_{h\ge0}(1+h)^D|d_v(h)|\ll_D 1/v,\qquad
 \sum_{h\ge0}d_v(h)=c\pi(v).
$$
Here the moments follow by summing the tail bound in that proof.
Multiples of three have $\Gamma_v(h)=2^{-h}$, so their total
coefficient is zero, though individual differences can be nonzero.

Equation (7) of the same proof approximates the cutoff increment
in first norm by masses $d_v(h)$ at $T^{n-h}v$, for heads
$v\le2^{n/512}$ and $0\le h<\lceil n/2\rceil$. Its error is
$O_D(n^{-D})$. The estimates above extend that sum to all heads
and $0\le h\le n$ at the same order of cost. Hence,
uniformly in $f$,
$$
 B_n(f)-B_{n-1}(f)=
 \sum_{v\ {\rm head}}\sum_{h=0}^n d_v(h)g(T^{n-h}v)
        +O_D(n^{-D}).                                          \tag{7}
$$
The constants cover $n=1,2$ by Section 1. The increments are
uniformly bounded.

Write $D_k(g,v)=\sum_{0\le i<k}g(T^i v)$. Set $B_{-1}(f)=0$
and define $r_n(f)$ to be the exact remainder in (7), including
at $n=0$ with $r_0(f)=O(1)$. For a fixed $f$ sum from zero to $n$.
With $\ell=(n-h+1)_+$ the result is
$$
 \begin{aligned}
 B_n(f)-c\sum_v\pi(v)D_n(g,v)
  &=\sum_{i=0}^n r_i(f)\\
  &\quad+\sum_{v\ {\rm head}}\sum_{h\ge0}
     d_v(h)\big(D_\ell(g,v)-D_n(g,v)\big).
 \end{aligned}                                                  \tag{8}
$$
The first sum is absolutely bounded by (7) with $D=2$.
The parentheses have magnitude at most $1+h$ even for $h>n$.
This proves (1). The same $f$ must be used throughout the sum
before choosing it as a function of $n$.

## 3. The least miss and the mean delay

For $j=\min(n,\tau(v))$ the signs at dates $j,\ldots,n-1$
contribute at most one in absolute value, since on a hit the
remaining states alternate between one and two. Every odd
departure before $j$ is at least three. Thus
$$
  1\le T^j v\le v2^{-j}(10/3)^{J_j(v)},\qquad
  a j-\frac{2\ln v}{\ln(10/3)}
  \le D_j(e,v)=2J_j(v)-j\le j .                                \tag{9}
$$
By [[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (a)]]
the law $\pi$ is supported on heads prime to three, with
$\pi(v)\asymp1/v$ there. The head tail in Section 2 gives
$\mathbb E_\pi\ln v<\infty$. This proves (3) by (1).

By L13778 (b), every invariant set has density equal to its
$\pi$ mass. In fact any nonempty invariant set has positive mass.
From a member one can remove the initial halvings and take one
odd step to reach a site prime to three. All later sites are
prime to three. Its first tilted minimum is a head prime to three
in the same set. In particular a least miss $m$ is odd and
$Tm\le2m$ is prime to three. Its first tilted minimum site is
at most $2m$ and has $\pi$ mass $\gg1/m$. This gives
$W_n\gg n/m$ for every $n$. Conversely $W_n/n\to0$ when
all starts reach one by dominated convergence.

If all starts reach one, the contributions at each fixed $(v,h)$
in the sum of (7) for $f=1$ at two consecutive dates eventually
cancel. The absolute majorant $2|d_v(h)|$ is summable over heads
and durations. Thus $B_n-B_{n-2}\to0$. The converse follows by
averaging the differences on each parity class to get $B_n/n\to0$.

Since $W_n$ increases to $\mathbb E_\pi\tau$, (3) proves the
bounded-subsequence criterion. Suppose that mean is finite.
All starts then reach one. For each fixed $v,h$, the two
partial sums of signs in (8) have limits along each parity
class. Use the same majorant for their difference as in (8)
and $\tau(v)+1$ for $|D_n(e,v)|$ in the expectation. The
remainder series converges. This proves both parity limits.

The atom lower bound gives $\sum_v\tau(v)/v<\infty$ over heads
prime to three. Consequently the sum of $\tau(v)$ on such
heads through $2X$ is $o(X)$, by removing a fixed finite segment
and then bounding $v$ on the rest by $2X$. A start through $X$
takes at most $1+\log_2 X$ steps to a site prime to three through
$2X$. From there the first tilted minimum occurs by
$128\log_2(2X)$, since the unweighted height is at least one.
This proves the bound on the maximum delay.

## 4. Separating the two types of miss

An orbit either enters a cycle or tends to infinity, since
repetition implies eventual periodicity. First consider an
escaping orbit. The following elementary estimate also occurs
in the proof of L13865 (7). In $[2^k,2^{k+1})$ all departure
words of length $k$ occur once, since the two lifts at each
step give opposite next parities by Section 1. For any $x$
there, $T^k x/3^{J_k(x)}\le2^{-k}x+1<3$ by iterating the map.
For $N$ sites of this orbit in the interval, their images
after $k$ steps are distinct positive integers. Therefore
$$
 \tfrac23 N^{3/2}\le\sum_{\rm sites}\sqrt{T^k x}
                 \le\sqrt3(1+\sqrt3)^k .
$$
Since $(1+\sqrt3)^2<8$, there are $O(X^{1-\delta})$ sites
through $X$ for some absolute $\delta>0$, and the sum of
reciprocals along the path is bounded absolutely.

For either weight in (4), on an escape the sum through $n$
dates costs $o(n)$ by counting sites through $n\ln n$ and
bounding each other weight by $1/n$. On a cycle basin the
average tends to $2\alpha_C-1$. Each extra cycle has
$2\alpha_C-1\ge a$ by applying (9) over many complete laps.
Dominated convergence in (1) gives the first line of (4).

For the difference in (4), only escaping paths contribute
after normalization, up to $o(1)$. On such a path,
$$
 D_n(e,v)=\left(\frac2\theta-1\right)n+
 \frac2{\ln3}\left(\ln(T^n v/v)
   -\sum_{\substack{j<n\\T^j v\ {\rm odd}}}
             \ln(1+1/(3T^j v))\right).
$$
This follows by multiplying the step ratios. The final sum
is uniformly bounded by the reciprocal estimate. Also
$\ln T^n v\le\ln(v+1)+n\ln(3/2)$, so all expectations exist.
Together with Section 3 this gives the second line of (4),
including positivity on any escape, and
$$
 M+(2/\theta-1)\pi(E)\le\liminf_n\frac{B_n}{cn}
 \le\limsup_n\frac{B_n}{cn}\le M+\pi(E).                         \tag{10}
$$

At fixed $n$, the series $\sum_{x\ge1}z^{T^n x}/x$ converges
absolutely for $|z|<1$, since $T^n x\ge x/2^n$. At $z=-r$
with $0<r<1$ its negative is $B_n(f)$ for $f(y)=r^y$. Its
negative tends to $B_n$ as $r\uparrow1$ by Section 1 and
the uniform input tail bound there.

## 5. Large inputs

For real $b_0=\gamma n+t\le2n$ with $t\ge0$, take $x$
uniform through $2^{b_0}$. We show that for every $L>0$,
$$
 \left|\mathbb E\,g(T^n x)\right|
       \ll_L n^{-L}+\exp(-t^2/(2\theta^2 n)).                  \tag{11}
$$
For $t<\sqrt n$ use the bound one. Otherwise let
$d=1+\lceil(3n)^{1/8}\rceil$ and take $n$ large. Replace
departures by independent fair bits as follows. The comparison
in [[theory/models_computation/tao_power_rate/L13790_critical_odd_count/_proof|L13790, proof §1]]
replaces one step on a uniform start through $2^v$ by a fair
bit $\xi$ and a fresh uniform start through
$2^{v-1+\theta\xi}$. If at least $1+\lfloor v^{1/8}\rfloor$
steps remain before the replacement, the endpoint laws at the
observation date differ in first norm by $O_A(v^{-A})$ for
every $A>0$.

After $j$ such steps the fresh height is
$$
 V_j=b_0-\gamma j+\tfrac12\theta Z_j,\qquad
 Z_j=\sum_{i=1}^j(2\xi_i-1).
$$
Stop at $j=n-d$ or the first $V_j\le t/2$. Prior heights
are between $t/2$ and $3n$, and there are at least $d+1$
steps left. Telescoping the conditional expectations has cost
$O_A(n(t/2)^{-A})$, at most $O_L(n^{-L})$ for $A=2L+2$.
The comparison is applied to each fresh law separately,
without conditioning any start on successful coupling.

A crossing through $j=n-d$ implies $Z_j\le-t/\theta$.
For $s>0$ the process $\exp(-sZ_j-js^2/2)$ is a nonnegative
supermartingale by $\cosh s\le\exp(s^2/2)$. Stopping at the
first such drop or $n$ bounds its probability by
$\exp(-st/\theta+ns^2/2)$. Take $s=t/(\theta n)$.
Without a crossing, the last $d$ steps start uniformly at a
height above $t/2$ conditional on the fair bits. Section 1
bounds the mean in magnitude by $2^d/\lfloor2^{t/2}\rfloor$,
which decays faster than every inverse power. This proves (11).

For $X\ge 2^{2n}$ use the interval bound $2^n/X$ in Section 1.
Otherwise cut the sum at $2^{2n}$ and apply partial summation
up to that cutoff. The two endpoint means satisfy (11) with
$t\ge u$. The integral of their bound in logarithmic height
costs
$$
 O_L(n^{1-L})+
 O\left(\int_u^\infty\exp(-t^2/(2\theta^2 n))\,dt\right)
 \ll_D n^{-D}+\sqrt n\,\exp(-u^2/(4\theta^2 n))
$$
for $L=D+1$, by taking half the exponent out at $u$. This
proves (2), including the limit at an infinite upper cutoff.

## 6. The tail at the transition

Use the notation of (5), and let $\varphi$ denote the standard
normal density. Define
$$
 U_n(s)=\frac1{\ln3}
   \sum_{X_n(s)<x\le3X_n(s)}\frac{e(T^n x)}x,\qquad
 p_i=\sum_v\pi(v)e(T^i v).
$$
Uniformly for $s$ in a fixed compact real interval,
$$
 U_n(s)=\frac1q\sum_{i\ge0}\varphi(s+i/q)p_i+o(1).              \tag{12}
$$
To prove (12), apply
[[theory/models_computation/tao_power_rate/L15063_precision_of_a_word_and_a_residue/_index|L15063]]
at date $n$, one bit, modulus one, and with reciprocal sampling.
The normalizing sum is $\ln3+O(1/X_n(s))$. The precision is
one, so the error there is $o(1)$ by the bounded normal density.
The fair bit contributes zero. Partition starts into components
$A$ under meeting at possibly unequal dates, with representatives
$u_A$ on the cycle if present. For reciprocal sampling the
weight of $A$ is its density $\pi(A)$, without an additional
phase. The contribution of the sign $e(T^i u_A)$ for
$0\le i\le n$ has this density times
$$
 q_s^{-1}\varphi\big((i+qs)/q_s\big),\qquad
 q_s=\frac{\theta}{2\gamma}\sqrt{\log_2(X_n(s))/\gamma}.
$$
Indeed the visit date in that formula is $n-i$, centered at
$\log_2(X_n(s))/\gamma=n+qs$. Since $q_s/q\to1$ uniformly,
the weights change by $o(1)$ in sum of absolute values on
replacing $q_s$ by $q$ and extending to all $i\ge0$. For
$i\le Rq$ use uniform continuity after scaling by $q$. For
$i>Rq$ use the Gaussian tail, then let $R$ increase.

For any fixed $v\in A$, the partial sums of the differences
$e(T^i u_A)-e(T^i v)$ are bounded by a constant depending on
their meeting offsets. The weights in (12) have maximum and
total variation $O(1/q)$, since the normal density is unimodal.
Thus replacing the representative by $v$ costs $o(1)$ by partial
summation. The cost is also bounded absolutely on the compact
interval, so we can average over $v$ with law $\pi$. This
proves (12).

For fixed $R>\max(z,0)$, integrate (12) from $z$ to $R$.
The input windows have width $2/\sqrt n$ in $s$. Each interior
term is counted for this full width. The two partial windows
at the ends have bounded reciprocal mass and hence cost
$O(1/\sqrt n)$ in the integral. Thus
$$
 \frac{S_n(z)-S_n(R)}{\sqrt n}
 =\frac{\ln3}{2q}\sum_{i\ge0}p_i
    \big(\Phi(-z-i/q)-\Phi(-R-i/q)\big)+o(1).
$$
The upper endpoint can be removed. Indeed (2) gives
$\limsup_n|S_n(R)|/\sqrt n\ll\exp(-b\theta^2 R^2/4)$
and the sum of the upper Gaussian weights divided by $q$
tends to $\int_R^\infty\Phi(-s)\,ds$. Both go to zero as
$R\to\infty$.

Since $\sqrt n\ln3/(2q)=c$, this gives
$$
 S_n(z)=c\sum_{i\ge0}h_i p_i+o(\sqrt n)
       =\sum_{j\ge1}(h_{j-1}-h_j)B_j+o(\sqrt n)
$$
by (1), summing by parts and using $\sum_{j\ge1}(h_{j-1}-h_j)
=h_0\le1$ for the bounded errors. This proves (5). Moreover
$$
 \frac{c}{\sqrt n}\sum_{j\ge1}j(h_{j-1}-h_j)
   =\frac{c}{\sqrt n}\sum_{i\ge0}h_i\longrightarrow K(z).
$$
Every fixed initial segment costs $o(1)$ after division by
$\sqrt n$. Apply (10) to get (6). The same identity shows
that $B_n/n\to A$ implies $S_n(z)/\sqrt n\to A K(z)/c$.

Conversely suppose $S_n(0)/\sqrt n\to L$. Interpolate $B_j$
linearly in $j$. By the bounded increments in (7), the
functions $F_m(x)=B_{mx}/m$ on $x\ge0$ have a common Lipschitz
bound. Along any sequence $m\to\infty$ one can pass to a
locally uniform subsequential limit $F$, by diagonal selection
at the nonnegative rationals. Then $|F(x)|\ll x$. For each
$\lambda>0$ take integers $n=n(m)$ so $q/m\to\lambda$.
At $z=0$ the weights $h_{j-1}-h_j$ integrate $\varphi$ on
$[(j-1)/q,j/q]$. Replacing $B_j$ there by the interpolated
$B_{qu}$ changes the sum by $O(1)$. Dividing (5) by $m$ and
using dominated convergence yields
$$
 \int_0^\infty F(\lambda u)\varphi(u)\,du
       =\frac{2\gamma}{\theta}\lambda L .
$$
The function $x\mapsto Ax$ with $A=cL/K(0)$ gives the same
integrals, since $\int_0^\infty u\varphi(u)\,du=
\int_0^\infty\Phi(-u)\,du$. Consequently
$$
 \int_0^\infty (F(x)-Ax)\exp(-t x^2)\,dx=0\qquad(t>0).
$$
Taking $t=1,2,\ldots$ shows that the finite signed measure
$(F(x)-Ax)\exp(-x^2)\,dx$ pushed forward under $x\mapsto
\exp(-x^2)$ to $[0,1]$ annihilates all polynomials. By uniform
polynomial approximation it is zero. Injectivity and continuity
give $F(x)=Ax$ everywhere. Every selected limit has $F(1)=A$,
so $B_m/m\to A$ as asserted.

## 7. Two limits of the method

First take $S(2j)=j$, $S(2j+1)=j+2$. This map keeps the
cycle of one and has $S^n(x+2^n)=S^n x+1$. It fixes three.
For $1\le x\le2^n$,
$$
 S^n x\le3+(x-3)2^{-n}<4,\qquad
 S^n x\equiv(-1)^n x\pmod3 ,
$$
by induction. Two residue classes have positive sign, one
negative. Harmonic summation in the three classes gives
$n\ln(2)/3+O(1)$ for the parity sum, since the alternating
tail above $2^n$ costs at most one.

Next let $a_k=(4^{k+1}-1)/3$ with $k\ge1$. Change $T$ only
by sending $a_k$ to itself. Write $\widetilde T$ and
$\widetilde B_n$ for the new map and sum. At fixed $n$ the
two power series in Section 4 differ by a polynomial, since
every input visiting $a_k$ by then is at most $2^n a_k$.
Yet
$$
 \widetilde B_n-B_n=c\lambda_{a_k}n+o(n),
$$
where $\lambda_{a_k}$ is the density ever visiting $a_k$.
Indeed let $m_i$ be the reciprocal mass first visiting $a_k$
at date $i$, including date zero. For a singleton target with
both costs one,
[[theory/g2_divergence/L14006_first_entry_clocks/_proof|L14006, proof §4]]
gives $m_i\to c\lambda_{a_k}$. Now
$$
 \widetilde B_n-B_n
       =\sum_{i=0}^n m_i(1-e(T^{n-i}a_k)).
$$
Replacing $m_i$ by its limit costs $o(n)$ in total. The
parentheses have mean tending to one since $3a_k+1=4^{k+1}$
and the original signs eventually alternate. Also
$a_k\equiv k+1\bmod3$, so the visit density is positive for
$k\not\equiv2\bmod3$ by
[[theory/models_computation/tao_power_rate/L14132_predecessors_in_every_dyadic_interval/_index|L14132]].
This change can be made above any prescribed one-step input
bound. It need not preserve the full binary coding.
