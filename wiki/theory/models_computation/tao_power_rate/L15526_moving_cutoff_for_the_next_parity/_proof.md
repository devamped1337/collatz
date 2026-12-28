---
name: theory/models_computation/tao_power_rate/L15526_moving_cutoff_for_the_next_parity/_proof
desc: |
  Stop a fair walk at bounded height and compare the remaining
  count to the threshold before taking a normal limit. Remove
  the first parity at the lower cutoff. A product of independent
  random variables converts the resulting profile to moments.
tags: []
sources: []
created: 2026-12-26T11:32:34Z
updated: 2026-12-26T11:32:34Z
---

# theory/models_computation/tao_power_rate/L15526_moving_cutoff_for_the_next_parity/_proof

***

We prove [[theory/models_computation/tao_power_rate/L15526_moving_cutoff_for_the_next_parity/_index|L15526]]
using the stopped comparison of L13790 and the signed source
estimates of L14039. The tie on an escaping path requires
agreement of the integer counts.

## 1. The components

A component consists of starts whose forward paths meet, allowing
different dates. A path either enters a cycle or escapes to infinity,
since in the absence of a repeat it visits any bounded set only
finitely often. By
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (a) and (b)]]
the component densities are the masses assigned to the components
by one probability on the positive integers. In particular
$d_E+\sum_C d_C=1$.

Every component has positive mass. Take the state $y$ just
after an odd departure. It and all subsequent states are
prime to three. Take the first $j$ minimizing $2^{j/128}T^j y$.
Then $T^j y$ is odd since a halving would decrease the weighted
value. It minimizes its own tilted path at date zero, so
L13778 gives it positive mass.

For a lap of length $P$ with $Q$ odd sites,
$$
 2^P=\prod_{\substack{y\in C\\y\text{ odd}}}(3+1/y).
$$
Thus $1/2\le r_C=Q/P<\lambda$, with equality on the left
only for $\{1,2\}$. In particular $0<A_C\le1$ and
$\beta_C\ge0$. Put $\sigma=\theta/(2\gamma)$. We will use
$$
 \sigma(2r_C-1)=1-A_C,\qquad
 \beta_C=\frac{r_C-1/2}{\lambda-r_C},\qquad
 a_C=\frac1{1+2\lambda\beta_C}.                                \tag{6}
$$

## 2. The stop

For (1) first take a uniform positive integer $x\le rX$ at
fixed $r>0$. Set $b=\log_2(rX)$ and retain $N=\ln X/c$,
so $b=\gamma N+\log_2 r$. For a simple symmetric walk
$B_j$ starting at zero put
$$
 V_j=b-\gamma j+\frac{\theta}2 B_j,\qquad
 \tau=\min\{j:V_j\le H\}
$$
with $H$ large and fixed. We have $H-1<V_\tau\le H$.
Given the walk take $Y$ uniform among the positive integers
through $2^{V_\tau}$.

Use the coupling in
[[theory/models_computation/tao_power_rate/L13790_critical_odd_count/_proof|L13790, proof (3)]].
Its Section 2 starts at integer height. The same construction
applies to this real $b$. Section 1 replaces a uniform integer
through $\lfloor2^v\rfloor$ at every real $v>H$ with a fair
step and a fresh draw at its new height, retaining the count
and site after $1+\lfloor v^{1/8}\rfloor$ departures. The
occupation bound used to sum the errors depends only on
the increments after first visiting each unit interval.
The bound on the changes still affecting a given date uses
$V_i\le V_j+j-i$ for $i\le j$, also independent of the
initial fractional part. Hence outside a set of probability
$O_L(H^{-L})$ for any fixed $L>0$ we have
$$
 \begin{aligned}
  2J_n(x)-n&= B_n+O((1+V_n)^{1/4}) &&(n<\tau),\\
  2J_n(x)-n&= B_\tau+2J_{n-\tau}(Y)-(n-\tau)
                                      &&(n\ge\tau+C H^{1/8})
 \end{aligned}                                                  \tag{7}
$$
for an absolute $C$.

Let $Z_N=B_{\lfloor N\rfloor}/\sqrt N$. The strong law gives
$\tau/N\to1$ in probability. Indeed $\tau\to\infty$ as $b$ grows
and $V_\tau=b-\gamma\tau+o(\tau)$ on almost every walk.
The stop equation now gives
$$
 \frac{\tau-N}{\sigma\sqrt N}
   =\frac{B_\tau}{\sqrt N}+O_{H,r}(N^{-1/2})
   =Z_N+o_{\Pr}(1),\qquad Z_N\ \Longrightarrow\ \mathcal N(0,1).
                                                                    \tag{8}
$$
For the replacement of $B_\tau$, restrict to $|\tau-N|\le\eta N$.
The maximal inequality for sums forward and backward from
$\lfloor N\rfloor$ bounds the chance of a change above
$\epsilon\sqrt N$ there by $O(\eta/\epsilon^2)+o(1)$.
Then let $\eta$ decrease to zero.

Both distribution functions in (8) converge uniformly to $\Phi$
by continuity of the limit. A shrinking interval therefore has
probability tending to zero even with moving center. In particular
we may discard $|n-\tau|\le N^{1/4}$. This observation also
allows an additive $o_{\Pr}(1)$ in a threshold comparison
with $Z_N$, by first bounding the error by a fixed $\epsilon$.

## 3. Comparing the count

Use the exact identity
$$
 s=\frac{n-N}{\sigma\sqrt N}=t+u,\qquad u\ge0.
$$
It suffices to work along any sequence of parameters and pass
to subsequences where $s$ stays bounded or tends to one of the
two infinities. Work outside the failure in (7).

Before the stop, $J_n(x)<k+i$ has negligible probability for
bounded $i$. If $s$ stays bounded, $n=N+O(\sqrt N)$ and
$(2J_n(x)-n)/\sqrt N=Z_N+o_{\Pr}(1)$ there by (7) and the
same maximal inequality. The height error suffices since
$V_n=O_r(N)$ before the stop in this range. By (8) we need
$Z_N\ge s+o_{\Pr}(1)$ before the stop, whereas the count
condition requires $Z_N<t+o_{\Pr}(1)$ with $t\le s$.
If $s\to-\infty$, then $n\le N$ eventually and $t\to-\infty$,
while $B_n/\sqrt N$ is tight and the height error is still
$o(\sqrt N)$. If $s\to+\infty$ the probability of observing
the walk before the stop itself tends to zero.

After the stop, put $m=n-\tau>N^{1/4}$. For an escaping $Y$
the exact equality in (7) gives
$$
 J_n(x)-k=\log_3(D\,2^{V_\tau-b})+J_m(Y)-\lambda m .
$$
Indeed $2^{V_\tau-b}=2^{-\tau}3^{(\tau+B_\tau)/2}$.
The logarithm is bounded below by $\log_3(2^{H-1}/r)$ even
when $X=D$. By
[[theory/g2_divergence/L14039_signed_sources_and_odd_count_jumps/_proof|L14039, proof (5)]]
we have $T^mY\ll_Y 3^{J_m(Y)}2^{-m}$ on escape. Hence the
last difference tends to positive infinity. There are only
finitely many possible $Y$ at fixed $H$, so this excludes
every escaping $Y$ for large $N$.

For $Y$ entering $C$ we have $J_m(Y)=r_Cm+O_Y(1)$.
Equations (6) to (8) yield
$$
 \frac{2J_n(x)-n}{\sqrt N}
    =A_C Z_N+(1-A_C)s+o_{\Pr}(1).
$$
The term involving $s$ has its exact coefficient regardless
of the size of $n$. At fixed $H$ the finitely many relevant
$A_C$ have positive minimum. The event $J_n(x)<k+i$ thus
agrees up to negligible probability with
$$
 Z_N<\frac{t-(1-A_C)s}{A_C}=t-\beta_C u.                         \tag{9}
$$
The right side is at most $s$, so (9) already requires the
stop before observation up to negligible probability by (8).
These comparisons use unconditional small-interval bounds for
$Z_N$ at the finitely many thresholds, with no conditioning
of the walk on the component.

Given the walk, the component law of $Y$ differs from the
density law by $o_{H\to\infty}(1)$ in total variation,
uniformly over the possible cutoffs above $2^{H-1}$.
This follows from L13778 by retaining finitely many components
of arbitrarily large total mass. Replace the component in (9)
at this cost by an independent draw, including zero contribution
from escape. Uniform normal approximation now gives $B_{n,k}(X)$
up to errors tending to zero first as $N\to\infty$ at fixed
$H$, then as $H\to\infty$. This proves the uniform assertion
for an initial interval. Subtract the interval through $lX$
if $l>0$, keeping $N$ unchanged. Finally
$|J_{n+h}(x)-J_n(x)|\le |h|$, so bounded date shifts follow by
squeezing between two bounded threshold shifts. This proves (1).

## 4. Subtracting the lower interval

Put $P(y)=[J_n(y)\ge k]$, $Q(y)=[J_{n+1}(y)\ge k+1]$ and
$$
 w(y)=\frac{6[y\equiv2\bmod3]}{2y-1}-\frac1y .
$$
For an integer $M\ge1$ let $S_M$ be the signed sum in (2)
with range $1\le x\le M$. Then
$$
 S_M=\sum_{y\le3M}w(y)P(y)
       +\sum_{M<y\le3M}\frac{P(y)}y
       -2\sum_{M<x\le2M}\frac{Q(x)}x.                           \tag{10}
$$
Indeed $e(T^n x)[J_n(x)=k]=2Q(x)-[J_n(x)\ge k+1]-P(x)$.
Extend the first term through $2M$ and subtract the extension.
The even starts in the extended term cancel the middle indicator.
The odd starts give $y=(3x+1)/2\equiv2\bmod3$ through $3M$
with weight $6/(2y-1)$. Adding and subtracting $P(y)/y$ gives
(10).

At $M=\lfloor X\rfloor$ the two interval sums, with their signs,
give
$$
 (\ln3-2\ln2)(1-B_{n,k}(X))+o(1)
                  =-2c(1-B_{n,k}(X))+o(1).
$$
Use (1) on each interval of a fixed partition of $[1,3]$
in units of $X$, with shifts $(0,0)$ for $P$ and $(1,1)$
for $Q$. Approximating the reciprocal on this scale by step
functions gives the result as the mesh tends to zero.
Rounding the endpoints costs $O(1/X)$.

At the upper endpoint use
[[theory/g2_divergence/L14039_signed_sources_and_odd_count_jumps/_proof|L14039, proof (1)]]
and its truncation bound, with $w$ twice the weight $h$ there.
For $Z\sim\operatorname{Bin}(n,1/2)$ they give
$$
 S_{2^n}=\sum_{y\ge1}w(y)P(y)-2c\Pr(Z\ge k)+O(\Pr(Z=k)).
$$
The source series uses increasing $y$. By (3) of that proof
its tail beyond $3M$ tends uniformly to zero, since $P$ is
a function of the single count $J_n$. Subtract (10) from this
formula. The largest binomial atom is $O(n^{-1/2})$, and
$\Pr(Z<k)=\Phi((2k-n)/\sqrt n)+o(1)$ uniformly in $k$.
This proves (2).

## 5. Balance and the moment transform

For the cut in (3),
$$
 t=0,\qquad N=n-\sigma v\sqrt n,\qquad u=v\sqrt{n/N}.
$$
Thus (2) gives (3) by bounded convergence in the component law.
If $v\to\infty$ with $X\to\infty$, then $u\to\infty$ and
only the basin of one contributes to $B_{n,k}(X)$ in the limit,
with contribution $d_1/2$. For every fixed $v>0$ all other
cycles have strictly positive error function in (3). Together
with Section 1 this proves the stated tests.

For $R$ of the stated density and independent standard normal
$G$ the characteristic function of $RG$ is
$$
 \mathbb E e^{-t^2R^2/2}=\frac1{1+t^2}.
$$
This is the characteristic function of the density $e^{-|x|}/2$.
Thus $R|G|$ is mean-one exponential. For any independent
nonnegative variable $V$ and $\beta\ge0$,
$$
 \mathbb E\left[1-\operatorname{erf}
             \left(\frac{\beta V}{\sqrt2 R}\right)\right]
       =\Pr(R|G|>\beta V)=\mathbb E e^{-\beta V}.                \tag{11}
$$
Use $V=2\lambda W_j$ and (6). Each cycle contributes
$(1+2\lambda\beta_C)^{-j}=a_C^j$ to the transform before
multiplication by its density, and escape contributes zero.
This proves (4).

## 6. The pair average

Independence and the binomial formula give
$H_j=\mathbb E(A-B)^{2j}$ and
$L_h=1-\mathbb E(1-(A-B)^2)^h\in[0,1]$. In particular
$L_1=2\operatorname{Var}(A)$. Put $b_0=1$ and
$b_h=\prod_{i=1}^h(1-1/(4i))$. Then $w_h=b_{h-1}-b_h>0$
and $b_h\le(h+1)^{-1/4}$ by summing logarithms. Hence
$\sum_{h\ge1}w_h=1$. The binomial series
$$
 1-(1-z)^{1/4}=\sum_{h\ge1}w_h z^h
$$
holds throughout $[0,1]$, including $1$ by the coefficient
sum. Substitute $z=1-(A-B)^2$, subtract from one, and take
expectations by monotone convergence of the sum of
$w_h(1-z^h)$. The result is (5), with tail at most $b_K$.
