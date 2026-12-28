---
name: theory/models_computation/tao_power_rate/L15527_positive_weights_on_one_balanced_count/_proof
desc: |
  In the expansion by the first parity, a difference of cutoffs
  forces a large odd count at late dates. This gives a summable
  bound on the smaller scale of the window. Randomize both
  endpoints and remove the cutoff at the balance point.
tags: []
sources: []
created: 2026-12-26T11:32:34Z
updated: 2026-12-26T11:32:34Z
---

# theory/models_computation/tao_power_rate/L15527_positive_weights_on_one_balanced_count/_proof

***

We prove [[theory/models_computation/tao_power_rate/L15527_positive_weights_on_one_balanced_count/_index|L15527]].
The same expansion gives the central estimate and the bounded
window limit. The latter needs a stronger tail estimate.

## 1. Positive starts

For $y\ge1$ put
$$
 g(y)=\frac{3[y\equiv2\bmod3]}{y-1/2},\quad w(y)=g(y)-\frac1y,
 \qquad F(y,Y)=g(y)[y\le Y+1/2]-\frac{[y\le Y]}y .
$$
Take offset one in
[[theory/models_computation/tao_power_rate/L15521_balanced_harmonic_sums_for_signed_offsets/_index|L15521 (1) to (3)]].
The shortcut map preserves each sign on nonzero integers.
The terminal test $[y>0]$ therefore restricts the expansion
to positive integers. For every $X>0$ it reads
$$
 \begin{aligned}
 Y_j(y)&=(X/D)2^j3^{-J_j(y)},\\
 U_n(k,X)&=p_n(k)H(X/D)\\
 &\quad+\frac12\sum_{j=0}^{n-1}\sum_{y\ge1}
          p_{n-1-j}(k-1-J_j(y))F(y,Y_j(y)).
 \end{aligned}                                                  \tag{4}
$$
Here $p_t(i)=2^{-t}\binom ti$ for integers $0\le i\le t$
and zero otherwise. The half unit in $F$ comes from the odd
predecessor $(2y-1)/3$.

On the positive interval $I_l=(2^{l-1},2^l]$ for $l\ge1$
we have, uniformly in $j\ge0$ and $Z>0$, for every $L>0$,
$$
 \sum_{q=0}^j\left|
   \sum_{\substack{y\in I_l\\J_j(y)=q}}F(y,Z3^{-q})\right|
                              \ll_L (1+l)^{-L}.                  \tag{5}
$$
Indeed choose the sign of each inner sum as the test in
L15521 (2). On this positive interval the test depends only on
the count, so the short-date condition holds with period one
in the terminal site. No periodicity of $[y>0]$ is needed.
This bound allows cancellation within each count.

For a bounded invariant function $f$ on the positive integers,
extend it by zero on negative starts. L15521 (3) gives
$$
 \lim_{Y\to\infty}\sum_{1\le y\le Y}w(y)f(y)
   =2c\lim_{Y\to\infty}\frac1Y\sum_{1\le y\le Y}f(y).           \tag{6}
$$
The ordinary mean on the right is the mean over components
with their natural densities by
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (a) and (b)]].
Indeed the densities under eventual meeting at arbitrary times
sum to one, so a finite collection carries arbitrarily nearly
all the mass. Each component has positive density by the
tilted minimum argument in
[[theory/models_computation/tao_power_rate/L15526_moving_cutoff_for_the_next_parity/_proof|L15526, Section 1]].

For an absolute $\delta>0$ we will use
$$
 p_t(i)\ll (t+1)^{-1/2}
        \exp\left(-\delta\frac{(2i-t)^2}{t+1}\right).           \tag{7}
$$
Stirling bounds the largest mass by $O((t+1)^{-1/2})$.
For $m=\lceil t/2\rceil$ and $1\le h\le t-m$ the ratio at
$m+h$ to the preceding mass is
$(t-m-h+1)/(m+h)\le\exp(-(2h-1)/(t+1))$.
Multiply and use symmetry, adjusting the constant for the
central atoms and $t=0$. This proves (7).

## 2. The central estimate

By (5) with exponent $L+2$ and (7), cutting (4) at $y\le2^h$
for integer $h\ge1$ costs
$$
 \ll_L\sum_{l>h}(1+l)^{-L-2}\sum_{j<n}(n-j)^{-1/2}
               \ll_L\sqrt n\,h^{-L}.                            \tag{8}
$$
Keep $h$ fixed. At one $y$ set $q=J_j(y)$ and $t=n-1-j$.
The doubled deviation of the binomial argument is
$$
 2(k-1-q)-t=z\sqrt n-1-(2q-j).                                  \tag{9}
$$

Suppose $y$ never reaches one. Every odd site on its orbit
is at least seven, since $1,3,5$ reach one. Multiplication of
the step ratios gives
$$
 1\le T^j y\le y\,2^{-j}(22/7)^q.
$$
Thus $2q-j\ge\epsilon_0 j-O_y(1)$ for an absolute
$\epsilon_0>0$ since $22/7<4$. For $j\le n^{2/3}$ the
contribution is $O_y(n^{1/6})$ by the largest mass bound.
For larger $j$, (7) and (9) make it $o_y(1)$ for bounded $z$.
Here $|F(y,Y)|\le g(y)+1/y$ at all cutoffs.

If $y$ reaches one, then $2q-j=O_y(1)$ and
$$
 \ln Y_j(y)=\ln X-ct+O_y(1+|z|\sqrt n).
$$
For $X\ge1$ we may replace $F(y,Y_j(y))$ by
$w(y)[t\le bn]$ in (4), with $b$ as in (1).
Indeed $F=w$ for $Y_j\ge y$ and $F=0$ for $Y_j<y-1/2$.
Only $O_y(1+\sqrt n)$ dates can disagree at bounded $z$,
including when the untruncated value of $bn$ exceeds $n$.
Their cost is $O_y(n^{1/4})$ by summing $(t+1)^{-1/2}$.

For $t\ge\epsilon n$ with fixed $\epsilon>0$ the local
binomial estimate from Stirling and (9) gives, uniformly,
$$
 p_t(k-1-q)=\frac2{\sqrt t}\varphi(z\sqrt{n/t})
                   +o_{y,\epsilon}(n^{-1/2}).
$$
After the factor $1/2$ in (4) and division by $\sqrt n$ this
gives a Riemann sum up to $b$, uniform in the endpoint and
bounded $z$ by uniform continuity away from zero.
The part $t<\epsilon n$ costs $O_y(\sqrt\epsilon+n^{-1/2})$
on this scale by (7), and the integral near zero costs
$O(\sqrt\epsilon)$. Let $\epsilon$ decrease to zero. The
contribution at this $y$, after division by $\sqrt n$, is
$$
 w(y)\int_0^b\varphi(z/\sqrt u)\frac{du}{\sqrt u}+o_y(1).
$$
Sum through $2^h$ and then let $h\to\infty$, using (8) and
(6) with the indicator of reaching one. The integral is
bounded uniformly, so this proves (1). The harmonic term
was kept exact even for arbitrarily large $X$.

At balance $p_n(n/2)\sim 2\varphi(0)/\sqrt n$. For $X=2^n$
we have $H(X/D)=(n/2)\ln3+O(1)$ and the integral is
$2\varphi(0)$. This gives the stated full-interval value.

## 3. Subtracting before taking the tail

Now $n$ is even and $k=n/2$. To treat the upper boundary at
the same time take fixed $B\ge1$ and put
$$
 Q_{n,B}(v)=U_n(k,BD)-U_n(k,D3^{-v\sqrt n/2}),\qquad v\ge0 .
$$
Thus $Q_{n,1}=Q_n$. The terminal harmonic difference in (4)
costs at most $p_n(k)H(B)=O_B(n^{-1/2})$.
For $Y=2^j3^{-q}$ with $q=J_j(y)$ the remaining difference is
$$
 F(y,BY)-F(y,3^{-v\sqrt n/2}Y).
$$
If this is nonzero at some $y\in I_l$, then
$3^{-v\sqrt n/2}Y<y\le2^l$, since below or at the lower
unshifted cutoff both terms equal $w(y)$. Consequently
$$
 2q-j>\frac{2(\gamma j-l)}{\theta}-v\sqrt n .                   \tag{10}
$$
The argument includes both half-unit displacements.

For each $j,l$ use (5) at the two cutoffs. Omit count groups
on which the difference vanishes identically. Each remaining
group has a single binomial factor with (10). For
$j>C_0(l+v\sqrt n+1)$ with an absolute large $C_0$, the
right side in (10) is at least $\gamma j/\theta$. Thus (7)
and (9) bound the largest remaining factor by
$$
 \ll (n-j)^{-1/2}\exp(-\delta' j^2/n)
$$
for an absolute $\delta'>0$. The sum over these dates is
$O(1)$, by Gaussian summation for $j\le n/2$ and exponential
decay for the rest. On earlier dates the sum of the crude
bounds $(n-j)^{-1/2}$ is $O(1+v+l/\sqrt n)$. Indeed through
$n/2$ each costs $O(n^{-1/2})$, and if the early range reaches
$n/2$ this bound on the sum already allows $O(\sqrt n)$.

Multiply by the grouped bound (5) with exponent $L+3$ and
sum the intervals $l>h$. The cost of discarding $y>2^h$ in the
difference is
$$
                         O_L((1+v)h^{-L}).                       \tag{11}
$$
For $y=1,2$ use the same argument with $l=1$ and a constant
bound in (5). This proves $Q_n(v)\ll 1+v$ for all $v\ge0$.

## 4. The limiting window

Fix $v$ and $B$. For each fixed escaping $y$ we have
$Y=2^j3^{-J_j(y)}\to0$ by
[[theory/g2_divergence/L14039_signed_sources_and_odd_count_jumps/_proof|L14039, proof (5)]].
Eventually $BY<y-1/2$ and the difference vanishes.
The finitely many remaining dates contribute $o_y(1)$ as
$n\to\infty$.

If $y$ enters $C$, then
$$
 \ln Y=c A_C j+O_y(1),\qquad
 2q-j=(2r_C-1)j+O_y(1).
$$
Put $\sigma=\theta/(2\gamma)$, so $c\sigma=(\ln3)/2$.
The upper test equals $w(y)$ except at $O_{y,B}(1)$ initial
dates. The lower test is zero for $j$ more than a fixed
distance below $v\sigma\sqrt n/A_C$ and equals $w(y)$ more
than a fixed distance above it, since the two thresholds
$\ln(y-1/2)$ and $\ln y$ are fixed and $A_C>0$.
Thus the difference equals
$$
 w(y)[0\le j\le v\sigma\sqrt n/A_C]
$$
except at $O_{y,B}(1)$ dates. For fixed $y,v,B$ all relevant
dates are $O_{y,v,B}(\sqrt n)$, so each exception costs
$O_{y,v,B}(n^{-1/2})$.

By (9) and Stirling, on this range the binomial mass times
$1/2$ equals
$n^{-1/2}\varphi((2r_C-1)j/\sqrt n)+o_{y,v,B}(n^{-1/2})$.
The fixed source therefore contributes in the limit
$$
 w(y)\int_0^{v\sigma/A_C}\varphi((2r_C-1)u)\,du
       =\frac{\sigma}2w(y) f_{\beta_C}(v).
$$
Indeed $\sigma(2r_C-1)=1-A_C$, and at $r_C=1/2$ the
integrand is constant.

Assign $f_{\beta_C}(v)$ to the basin of $C$ and zero to
escapes. This is invariant and bounded by
$1+\sqrt{2/\pi}\,v$ since
$\operatorname{erf}(s/\sqrt2)\le\min(1,\sqrt{2/\pi}\,s)$
for $s\ge0$. Sum finitely many sources, then use (11) and
(6). The limit is exactly (2) for every fixed $B\ge1$.
This order of limits requires no common bound on $1/A_C$.

In particular for fixed $B>1$,
$$
 \sum_{\substack{D/B<x\le BD\\J_n(x)=n/2}}\frac1x
                  \longrightarrow0 .                            \tag{12}
$$
Above $D$ this follows at $v=0$. The part below or at $D$
is bounded by $Q_n(v)$ for each fixed $v>0$ and all large
$n$. Send $v$ down to zero in (2) by the same bounded
majorant over cycles.

## 5. Positive weights

Each $K_j(t)$ is positive for $t>0$, since for $j\ge1$
the variable $V_j$ has positive density throughout $(0,\infty)$,
and $W$ can exceed any fixed number. For $j=0$ condition on
$R$ to get the integral for $K_0$. For $j=1$ condition on
$tR=s$ and integrate
$$
 \int_0^s a^{-1}e^{-u/a}e^{-(s-u)}\,du
              =\frac{e^{-s/a}-e^{-s}}{a-1}.
$$
This gives the stated formula for $K_1$.

Put $t_x=2\log_3(D/x)/\sqrt n$ for $x\le D$. Since $Q_n(v)$
uses the strict inequality $t_x<v$,
$$
 \mathbb E\big[Q_n((V_j+W)/R)-Q_n(V_j/R)\big]
   =\sum_{\substack{x\le D\\J_n(x)=n/2}}\frac{K_j(t_x)}x.
                                                                    \tag{13}
$$
For each fixed $j$, Section 3 gives an integrable majorant
of constant times $1+(V_j+W)/R$, since
$\mathbb E(1/R)=\sqrt{\pi/2}$. Thus (2) passes through
the expectation. For $\beta>0$ apply
[[theory/models_computation/tao_power_rate/L15526_moving_cutoff_for_the_next_parity/_proof|L15526, proof (11)]]
to both endpoints. The mean increment of $f_\beta$ is
$$
 (1+1/\beta)\mathbb E e^{-\beta V_j}
                      (1-\mathbb E e^{-\beta W})
       =(1+a\beta)^{-j}.
$$
For $\beta=0$ it is $\sqrt{2/\pi}\,\mathbb E(W/R)=1$.
These increments are nonnegative, so they may be summed over
cycles. The right side of (13) tends to
$(\ln3)\sum_C d_C a_C^j/2$.

For fixed $j$ the kernel is Lipschitz on $[0,\infty)$.
For $j=0$ use $\mathbb E R<\infty$ in the integral.
For $j\ge1$ the conditional probability at $tR$ is the
difference of the distribution functions of $V_j$ and
$V_j+W$ there. Both have bounded densities, and the same
first moment of $R$ suffices. Replacing $D/x$ by $1+D/x$
inside the logarithm in $t_x$ changes the argument by
$O(x/(D\sqrt n))$ and hence (13) by $O_j(n^{-1/2})$.

Finally multiply by $(1+x/D)^{-1}$ and extend through $2^n$.
For fixed $B>1$ the cost on $(D/B,BD]$ tends to zero by (12)
since $0\le K_j\le1$. The costs elsewhere sum to at most
$$
 \sum_{x\le D/B}\frac1D+\sum_{x>BD}\frac D{x^2}\ll 1/B.
$$
Letting $B$ tend to infinity proves (3). The summation
arguments of $K_j$ are now strictly positive. The zeroth
kernel counts the cyclic mass. Since $a_C=1$ only on the
cycle of one and every nonempty component has positive
density, the first kernel gives the asserted equivalence.
