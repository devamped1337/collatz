---
name: theory/models_computation/tao_power_rate/L15483_harmonic_endpoint_energy_on_an_arc/_proof
desc: |
  Fit the periodic frequencies in the endpoint series.
  Strict arrivals give a positive sum of path blocks and
  a bounded error. A set of sites that never meet at equal
  times admits uniform coefficient estimates on any arc.
tags: []
sources: []
created: 2026-12-26T08:31:40Z
updated: 2026-12-26T08:31:40Z
---

# theory/models_computation/tao_power_rate/L15483_harmonic_endpoint_energy_on_an_arc/_proof

***

We prove the [statement](_index.md). Use the convention
$e(t)=\exp(2\pi i t)$ and identify a square summable sequence
of coefficients indexed by positive sites with its Fourier
series on the circle. The inputs are the signed sources of
[[theory/models_computation/tao_power_rate/L13901_harmonic_endpoint_sources/_index|L13901]]
and the path comparison and class sums of
[[theory/models_computation/tao_power_rate/L15482_positive_changes_on_a_delayed_path/_index|L15482]].
The [escape test](escape.md) and
[one-step tests](increments.md) use the estimates below.

## 1. A bounded error after summing paths

Let $F_n(t)=\sum_{y\ge1}\mu_n(y)e(yt)$, with the reciprocal
weights of the statement. For fixed $n$ there are at most
$2^n$ terms in each $\mu_n(y)$ and any contributing $x$
satisfies $x+1\ge (2/3)^n(y+1)$. Hence $\mu_n(y)=O_n(1/y)$.
The series defines a square integrable function, the second
norm limit of its radial sums.

For $n\ge3$, in the notation of L13901 (2)–(6),
$$
 \begin{aligned}
 \mu_n-\mu_{n-1}&=D_n+R_n+P_n,\\
 P_n(y)&=[y>3^{n-1}](K_n(y)-K_{n-1}(y))/y,\\
 R_n(y)&=[y>2^n]\sum_{i=0}^{n-1}(A^{n-1-i}\sigma_i)(y).
 \end{aligned}                                                  \tag{1}
$$
Here $A$ transports along $T$, and $D_n$ is the change at
$y\le2^n$. Indeed $3^{n-1}\ge2^n$. The transported sources
in $R_n$ require $x+1>(4/3)^n$ and their logarithmic moments
are finite. Hence $\|R_n\|_1\ll_D n^{-D}$ for every fixed
$D>0$. The numerator in $P_n$ has period $3^n$, maximum
absolute value at most $2^{n+1}$, and absolute mean at most
two. Group the sum of squares in consecutive intervals of
length $3^n$ above $3^{n-1}$. On interval number $j$,
numbering from zero, $y\ge(j+1/3)3^n$. Thus
$$
 \|P_n\|_2^2\ll (2/3)^n\sum_{j\ge0}(j+1/3)^{-2}
                    \ll (2/3)^n.                               \tag{2}
$$

For $0\le r\le s$ let
$$
    M_{r,s}^w(y)=\sum_{r\le j<s}[T^j w=y],\qquad
    H_{r,s}(y)=\sum_{w\in\mathcal H^*} a_w M_{r,s}^w(y).
$$
Use any fixed tilt $0<\sigma\le1/128$ in L15482. The weights
$a_w$ are positive on the unit heads, have total mass $c$,
and sum to $c d_C$ in each component $C$. By
[[theory/models_computation/tao_power_rate/L15482_positive_changes_on_a_delayed_path/_proof|L15482, proof (7)]],
$$
 \sum_{r<n\le s} D_n=H_{r,s}+O_{\ell^1}(1).                    \tag{3}
$$
Subtract two initial sums to see that the error is uniform in
$r,s$. Equations (1)–(3), with the bounded initial terms,
give
$$
      \mu_N=H_{0,N}+O_{\ell^2}(1).                              \tag{4}
$$
The same estimate holds for the Fourier series in $L^2$ by
Parseval. It uses the full reciprocal weight without any
input cutoff. The periodic terms in (1) generally preclude
summing their absolute values over all $y$.

## 2. Interpolation on every arc

Call a set $\Lambda$ of positive frequencies separated under
iteration if $T^j x\ne T^j y$ for distinct $x,y\in\Lambda$
and all $j\ge0$. Uniformly for such sets, every interval of
$Y$ successive positive integers contains $O(Y^s)$ members
for some absolute $s<1$. To prove it for $Y\ge2$, enlarge to
$2^k$ successive integers with $Y\le2^k<2Y$. The parity words
of length $k$ occur once each. Indeed two lifts of a length
$i$ word that differ by $2^i$ give endpoints differing by
$3^j$ for $j$ odd departures, so give opposite next parities.
Take $1/2<r<1/\log_2 3$. The number with more than $rk$ ones
is at most $2^{kH_2(r)}$, by weighting each word by
$r^j(1-r)^{k-j}\ge 2^{-kH_2(r)}$ on that range. For fixed
$j\le rk$ use
$$
            0\le T^k x-3^j2^{-k}x<3^j .
$$
Each odd step contributes at most $3^j2^{i-k}$ at date
$i<k$ to the additive part. So the images at this count
lie in an interval of length at most $2\cdot3^j$. They
are distinct. Sum over $j$ to obtain the bound with
$s=\max(H_2(r),r\log_2 3)<1$.

For a finite such set put $P(t)=\sum_{\ell\in\Lambda} b_\ell e(\ell t)$.
If $I$ is any nonempty open arc then
$$
 \|b\|_\infty\ll_I\|P\|_{L^1(I)},\qquad
 \|b\|_2\ll_I\|P\|_{L^2(I)}.                                   \tag{5}
$$
For any nonzero smooth function $\varphi$ on the circle and
$1\le q\le\infty$ we also have
$$
          \|\widehat{\varphi P}\|_q\asymp_\varphi\|b\|_q,       \tag{6}
$$
where the norm on the left is on the Fourier coefficients.

Choose a real interval inside $I$ with center $t_0$ and
radius $r_0>0$. For each $\ell\in\Lambda$ use the nonzero
differences $d=\ell'-\ell$ for $\ell'\in\Lambda$.
By the count just proved, dyadic summation gives
$\sum_{|d|>R}1/|d|\ll R^{s-1}$. Choose $R$ so large that
$\sum_{|d|>R}1/(4|d|)<r_0/4$ uniformly. For each such $d$
take the probability with equal masses at $\pm1/(4|d|)$.
It integrates $e(dt)$ to zero. For each of the remaining
at most $2R$ differences take
$$
               \frac{\delta_h-e(dh)\delta_0}{1-e(dh)}
$$
for one fixed $h>0$ satisfying $2Rh<r_0/4$ and $Rh<1/2$.
These measures have mass one, uniformly bounded total variation
for fixed $R,h$, and the same cancellation at their respective
differences.

Convolve all the measures with a fixed smooth probability
density supported within $r_0/4$ of $t_0$. This gives a
smooth complex density $K_\ell$ supported in the interval,
with integral one and every fixed derivative bounded uniformly
in the set and $\ell$. By multiplication of the integrals of
each character under convolution,
$$
          b_\ell=\int_I P(t)K_\ell(t)e(-\ell t)\,dt .            \tag{7}
$$
This proves the first inequality in (5). For the lower bound in
(6) choose the interval where $|\varphi|$ is bounded below,
replacing $I$ if necessary. Use $\varphi P$ and
$K_\ell/\varphi$ in (7), extending the quotient by zero.
Two integrations by parts give
$$
       |b_\ell|\ll_\varphi\sum_{k\in\mathbb Z}
           (1+|\ell-k|)^{-2}|\widehat{\varphi P}(k)|.
$$
The triangle inequality for translated sequences proves the
lower bound. The upper bound holds for any frequencies by
convolution with $\widehat\varphi\in\ell^1$. The second
inequality in (5) follows from (6) at $q=2$ by choosing a
nonzero smooth function supported in $I$ and using Parseval.
Finite truncation extends the second norm estimates to square
summable coefficients. Likewise (6) extends to $\ell^q$ for
finite $q$ with multiplication interpreted as convolution.

## 3. The cyclic term

The distance from an $L^2(I)$ function to a span of
frequencies is unchanged by deleting exactly those terms of
its whole-circle Fourier series. Distances are 1-Lipschitz
in the function, and a whole-circle error bounds the error
on $I$. When the retained frequencies and fitted frequencies
together are separated under iteration, (5) applies to every
choice of fitted coefficients. In that case the distance is
comparable with the second norm of the retained coefficients
uniformly in both frequency sets.

First fit $1,2$ and divide (4) by $N$. For each fixed head
in a cyclic component its normalized block converges in
second norm to the uniform measure on the cycle. The
ordinary cycle disappears after deleting $1,2$. On escape
all sites are distinct and the normalized second norm is
$1/\sqrt N$. The normalized first norm of any block is
one, so dominated convergence gives the second norm limit
after deletion,
$$
       c\sum_{C\in\mathcal Z}\frac{d_C}{P_C}
                         \sum_{y\in Z_C}e(yt),                 \tag{8}
$$
with $Z_C$ the extra cycle of length $P_C$.

Distinct periodic sites never agree after equal numbers of
steps since $T$ is a permutation on the periodic sites.
Thus the limiting distance to the two fitted frequencies
is comparable with the whole-circle second norm of (8).
On the whole circle it equals that norm. This proves the
cyclic estimate.

## 4. The escaping term in the presence of cycles

Now fit the set
$\Lambda_N=\{y:T^k y=y\text{ for some }1\le k\le N\}$.
It is finite and computable. For each of the finitely many
parity words of length $k$ solve its affine equation
$2^k y=3^j y+A$, with $j$ the number of odd steps. The
coefficient $2^k-3^j$ is nonzero, so each word gives at
most one positive integer. Check the word on that integer.

Delete these sites from a length $N$ block. All remaining
frequencies are distinct within it, since a repeated site
is periodic of period at most $N$. The residual second norm
is therefore at most $\sqrt N$, even for a long transient.
For a fixed start in a cyclic component the residual norm
is bounded as $N\to\infty$ because eventually its entire
cycle is fitted. Dominated convergence gives $o(\sqrt N)$
for the total cyclic contribution to (4) after deletion.

Choose a representative $z_C$ in each escaping component.
Every block of a head in that component can be replaced
by the block from $z_C$ at a cost bounded for this fixed
head. Indeed two paths with a meeting share a tail after
two fixed offsets. At most a bounded number of terms from
the two ends change. Their second norm difference is at
most $2\sqrt N$ uniformly since both paths escape. Thus,
with $\Pi_N$ deleting $\Lambda_N$,
$$
 \left\|\Pi_N\mu_N
            -c\sum_{C\in\mathcal E}d_C M_{0,N}^{z_C}\right\|_2
                       =o(\sqrt N).                            \tag{9}
$$
Here $\mathcal E$ denotes all escaping components. The sites
on a representative path stay distinct after any common
number of steps, as a repetition would give a cycle.
Different components never meet. Consequently the union of
all these frequencies with $\Lambda_N$ is separated under
iteration. Apply (5) after any fit, first for finitely many
components, then in the second norm limit. The whole-circle
second norm of the main term in (9) is
$c\sqrt{N\sum_{C\in\mathcal E}d_C^2}$.
This proves the asserted escape estimate. In the absence
of extra cycles, $\Lambda_N=\{1,2\}$ once $N\ge2$.

If the least miss $m$ escapes, the head $w\le2m$ reached
from it in §3 of the proof of L15482 has $a_w\gg1/m$
at tilt $1/128$. Its component has $c d_C\ge a_w$.
If $m$ reaches an extra cycle, the limit in §3 is positive.
These alternatives give the claimed lower bound after
fitting only $1,2$ in either case.

## 5. Radial values

Let $R_N=\exp(-(2/3)^N)$. For each fixed $x$,
$$
          \max_{0\le j\le N} T^j x=o((3/2)^N).                \tag{10}
$$
Indeed each odd step multiplies $x+1$ by $3/2$, and at an
even step this quantity can only decrease. There are
infinitely many even steps since an all-odd tail from $y$
would require $2^j\mid y+1$ for every $j$. Thus the number
of odd steps through $N$ is at most $N$ minus a quantity
tending to infinity. This proves (10), including for the
maximum.

Multiplying each coefficient at $y$ by $R_N^y$ contracts
the whole-circle second norm and commutes with either
deletion. It converges to the identity on the fixed series
(8). For (9), (10) gives a change of $o(\sqrt N)$ on each
fixed representative block, with uniform bound $\sqrt N$.
Dominated convergence proves both radial versions.
