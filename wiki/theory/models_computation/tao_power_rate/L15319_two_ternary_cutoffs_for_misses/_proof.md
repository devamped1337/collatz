---
name: theory/models_computation/tao_power_rate/L15319_two_ternary_cutoffs_for_misses/_proof
desc: |
  Recover the same positive start at both dates. Compare
  the loss since the tilted minimum with that since first
  reaching one. At the central date sum the local arrival
  law before taking a difference of counts.
tags: []
sources: []
created: 2026-12-25T22:38:10Z
updated: 2026-12-25T22:38:10Z
---

# theory/models_computation/tao_power_rate/L15319_two_ternary_cutoffs_for_misses/_proof

***

For [[theory/models_computation/tao_power_rate/L15319_two_ternary_cutoffs_for_misses/_index|L15319]]
we use the time laws of L14131 and L14158, positivity from
L14133, the product bound in the proof of L14316, and the
projected moments of L15318.

## 1. The positive grid

For a chronological binary word of length $\ell$, number the
positions from the right, starting at one. For the positions
$h_1<\dots<h_j$ of the ones put
$$
 R_\ell=\sum_{i=1}^j3^{i-1}2^{-h_i},\qquad
 r_\ell\in\{1,\ldots,3^j\},\quad r_\ell\equiv R_\ell\pmod{3^j}.
$$
The congruence uses modular inverses of two. Write
$Z_\ell=r_\ell/3^j$, $\delta_\ell=(r_\ell-R_\ell)/3^j$,
and $A_\ell=2^\ell Z_\ell$. For $T(2v)=v$, $T(2v+1)=3v+2$
let
$$
 D_t(x)=\prod_{\substack{0\le k<t\\T^kx\ {\rm odd}}}
              \frac{3T^kx}{3T^kx+1}.
$$
The words correspond bijectively to $1\le x\le2^\ell$ by
the first $\ell$ departure parities, and
$$
 T^\ell x=r_\ell,\qquad x=2^\ell\delta_\ell,\qquad
 D_\ell(x)=\frac{x3^j}{2^\ell T^\ell x}
          =\frac{\delta_\ell}{Z_\ell},\qquad
 A_\ell=\frac{x}{D_\ell(x)}.                                    \tag{1}
$$

Indeed a word of length $k$ fixes one class modulo $2^k$.
Starting with the empty word, adding $2^k$ preserves the
first $k$ bits and changes the next site by $3^{j_k}$, odd,
where $j_k$ counts the ones among the first $k$ bits.
Thus the two lifts have opposite next bits. Iteration gives
$T^\ell x=3^jx/2^\ell+R_\ell$, since each odd departure
contributes $1/2$ multiplied by the slopes after it.
At each $k\le\ell$ we have $T^kx\le3^{j_k}2^{\ell-k}$.
For $k<\ell$ the bound is even, so an odd input is at least
one below it, proving the induction. Hence $T^\ell x$ is
the indicated representative, also for $j=0$ when $r_\ell=1$
and $x=2^\ell$. Multiplying step ratios gives the product in (1).

Suppose $1\le m<n$ and $1\le X\le Y\le2^m$. Test $A_m\le X$
on the first $m$ letters and $A_n\le Y$ on the whole word.
The latter test forces $x\le Y\le2^m$, so the prefix has
the very same representative $x$. Thus the accepted grid
points are exactly
$$
 \mathcal A=\{1\le x\le X:x\le X D_m(x),\ x\le Y D_n(x)\}.         \tag{2}
$$
In particular each passing prefix has at most one passing
extension. The only candidate is the continuation from its
positive representative.

## 2. Cutoffs on opposite sides of the typical time

Put $c=\tfrac12\ln(4/3)$, $\lambda=\ln(22/21)$, $u=\ln X/c$,
and $b=n-u$. Take $X\to\infty$ with
$$
 \frac{\min\{u-m,\ \ln(Y/X)-\lambda b,\ cb-\ln(Y/X)\}}
      {\sqrt u}\longrightarrow+\infty.                            \tag{3}
$$
Let $H$ be the earliest minimizer of $2^{k/16}T^kx$ and
$\tau$ the first visit to one, infinite on a miss. For
uniform positive $x\le X$,
[[theory/models_computation/tao_power_rate/L14131_joint_landing_time_and_label/_index|L14131]]
gives $H=u+O_{\Pr}(\sqrt u)$ and, conditional on visiting
one, $\tau=u+O_{\Pr}(\sqrt u)$. Here $O_{\Pr}(1)$ means
bounded in probability. Write $L_t=-\ln D_t(x)$.
For $k<H$ we have $T^kx\ge2^{(H-k)/16}$, so
$$
 L_H\le\frac13\sum_{i\ge1}2^{-i/16},\qquad
 L_m\ll2^{-(H-m)/16}\quad(m\le H).
$$
Thus $D_m\to1$ in probability. For fixed $0<\epsilon<1$ the
prefix rejects only $x>(1-\epsilon)X$ or $D_m<1-\epsilon$.
Letting $\epsilon$ decrease to zero gives $o(X)$ rejections.

Every odd departure on a miss is at least seven since
$3\mapsto5\mapsto8\mapsto4\mapsto2\mapsto1$. Hence
$L_n\le L_H+\lambda(n-H)_+$ on a miss, where
$t_+=\max(t,0)$. By (3), $b/\sqrt u\to\infty$, so all
but $o(X)$ misses have $L_n\le\ln(Y/X)\le\ln(Y/x)$.
On a hit the alternating departures from one give
$L_n\ge c(n-\tau)_+$. Since $\ln(X/x)=O_{\Pr}(1)$, the last
margin in (3) gives $L_n>\ln(Y/x)$ for all but $o(X)$ hits.
This proves
$$
 \#(\mathcal A\mathbin{\triangle}(\mathcal M\cap[1,X]))=o(X),
 \qquad \#\mathcal A/X\longrightarrow d,                          \tag{4}
$$
where $\mathcal M$ is the set of misses. Both $\mathcal M$
and its complement are invariant since one returns to one.
By [[theory/models_computation/tao_power_rate/L14133_density_from_the_least_invariant_element/_index|L14133]]
the density $d$ exists, $d<1$, and $d=0$ exactly when
$\mathcal M$ is empty.

Write $q=4/3$. We have $\lambda<c/2$ by $3\cdot22^4<4\cdot21^4$.
For even $n$, $m=n/2$, $X=q^{3n/8}$, and $Y=q^{7n/16}$,
we have $u=3n/4$, $b=n/4$, and $\ln(Y/X)=cb/2$.
This verifies (3), and $Y<2^m$.

## 3. Loss of passing prefixes at the central date

Take instead $X=e^{cm}$, $n=m+h$, and $Y=Xe^{ch/2}\le2^m$.
Let $S_m$ count length $m$ words with $A_m\le X$ and
$K=\#\mathcal A$. By (2), $S_m-K$ counts starts passing the
prefix test but with $x/D_n(x)>Y$. No miss contributes since
$L_n-L_m\le\lambda h$. On a hit, the sites before $\tau$
are distinct, so the
[[theory/models_computation/tao_power_rate/L14316_product_measure_on_components/_proof|distinct path bound in L14316, Section 1]]
and the loss $2c\lceil(t-\tau)_+/2\rceil$ from the cycle
at one give
$$
 c(t-\tau)_+\le L_t\le c(t-\tau)_++O(1)
$$
with an absolute constant. Since $x\le X$, for $h\to\infty$
each contribution requires
$\tau\le m+h/2+O(1)$. For $\tau=m-k\le m$ we need
$x\le W=Xe^{-ck}$. When $W\ge\sqrt X$, the uniform
exact-date bound of
[[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_index|L14158 at one]]
gives $O(W/\sqrt m)$ such starts. Summing over $k\ge0$
and counting all $x\le\sqrt X$ once costs $O(X/\sqrt m)$.

For fixed $R\ge1$ let $l_R$ be the largest finite $\tau(v)$
for $v\le R$. If $m+l_R<\tau<\infty$, all sites through
$m$ exceed $R$, so the same distinct path bound gives
$D_m\ge1-\epsilon_R$ with $\epsilon_R\to0$. Therefore
for fixed $0<\eta<1-\epsilon_R$ all starts with
$$
 \eta X\le x\le(1-\epsilon_R)X,\qquad
 m+l_R<\tau<m+h/2-c^{-1}\ln(1/\eta)
$$
contribute. For $h\to\infty$, $h=o(\sqrt m)$, and fixed
$0<r\le1$, the number through $rX$ in any date interval
from $m+O(1)$ to $m+h/2+O(1)$ is
$$
 (r p_1\varphi(0)+o(1))\frac{Xh}{2\sigma\sqrt m},\qquad
 p_1=1-d,\quad \sigma=\frac{\ln3}{2c}.                           \tag{5}
$$
Indeed in L14158 all standardized dates tend uniformly to
zero, $\varphi$ is the standard normal density, and the
per-date error is $o(X/\sqrt m)$. The continuous factor
$\Omega_1$ of mean one and irrational period $\log_2 3$
averages to one uniformly in the starting phase by geometric
summation of each nonconstant Fourier mode and uniform
trigonometric approximation. Use (5) at $r=1$ for the upper
bound and subtract the estimates at $1-\epsilon_R$ and $\eta$
for the lower bound. Taking $R\to\infty$ and $\eta\downarrow0$
gives (5) at $r=1$ for $S_m-K$.

For $h=1$ a loss requires an odd departure at $T^m x$ with
increment above $c/2$, hence site one or three since
$(16/15)^4<4/3$. Site three is impossible by (1), since
$r_m$ is a unit modulo three if $j>0$, and otherwise one.
At site one, $A_m/X=3^{m/2-j}$, so for odd $m$ a passing
prefix has $A_m/X\le1/\sqrt3$. Multiplication by $4/3$
still leaves it below one. Thus $S_m=K$ in this case.

## 4. One multiplier at two scales

Take $b_i/\sqrt i\to\infty$, $b_i=o(i)$, and
$$
 X_i=2q^i,\quad n_i=\lceil2i+b_i\rceil,\quad
 Y_i=X_i e^{cb_i/2},\quad m_i=\lceil\log_2 Y_i\rceil.
$$
Then $u_i=2i+O(1)$, $n_i-u_i=b_i+O(1)$, and
$m_i/i\to\Delta=\log_2 q<2$, so (3) holds. For uniform
$U\in[1,2)$ let $E_i$ be the event that $\lfloor q^iU\rfloor$
belongs to the accepted set at these parameters. Each grid
point has probability at most $q^{-i}$. With
$F_i={\bf1}_{\mathcal M}(\lfloor q^iU\rfloor)$, (4) gives
$$
 \|{\bf1}_{E_i}-F_i\|_2^2=o(X_i)q^{-i}=o(1).
$$
The mean of $F_i$ tends to $d$ by subtracting initial
intervals, with at most two partial cells.

Conditional expectation contracts the $L^2$ norm, so this
replacement costs $o(1)$ uniformly in binary depth. It also
costs $o(1)$ for the projected difference of the two block
averages by the triangle inequality and Cesàro averaging.
All variables have norm at most one. Thus Cauchy-Schwarz
transfers both moment limits from
[[theory/models_computation/tao_power_rate/L15318_covariance_at_two_ages_after_binary_erasure/_index|L15318]]
applied to the invariant indicator of $\mathcal M$, whose
natural variance is $d(1-d)$. In particular, the covariance
at full precision is computed on the same $U$ at both dates.
For $a>0$ the kernel is positive, and the signed integral
is positive by the strict increase through depth two in
L15318 (2) and constancy thereafter. By Section 2, $d(1-d)$
vanishes exactly when every positive start reaches one.
