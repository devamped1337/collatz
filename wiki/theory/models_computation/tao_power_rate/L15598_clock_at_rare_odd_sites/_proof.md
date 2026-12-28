---
name: theory/models_computation/tao_power_rate/L15598_clock_at_rare_odd_sites/_proof
desc: |
  Compare the inverse path with shorter independent gaps
  up to a fixed height. Keep the exact crossing time in
  the error bounds and reverse the gaps near the fold.
tags: []
sources: []
created: 2026-12-27T07:43:02Z
updated: 2026-12-27T07:43:02Z
---

# theory/models_computation/tao_power_rate/L15598_clock_at_rare_odd_sites/_proof

***

Use the [[theory/models_computation/tao_power_rate/L15598_clock_at_rare_odd_sites/_index|statement]]
and binary logarithms. Write $\Pr_*$ for independent gaps
of masses $3\cdot4^{-g}$, called tilted gaps. Call gaps of
masses $2^{-g}$ ordinary and write $p_n$ for their sum law
in $n$ independent trials. Both sum laws at $n=0$ put mass
one at zero. Constants in bounds may change from line to line.

## 1. The inverse chain and elementary estimates

By [[theory/models_computation/tao_power_rate/L13786_real_offset_density/_index|L13786]]
the initial weights sum to one, $f(x)\asymp(1+x)^{-2}$ on
$x>0$ and $3f(x)=\sum_{g\ge1}f((2^gx-1)/3)$ pointwise there.
The word lift in
[[theory/models_computation/tao_power_rate/L15588_terminal_clock_and_site_on_odd_grids/_proof|L15588, (1)]]
gives the claimed terminal masses. Indeed, for a positive
odd terminal $y$, each reversed word giving positive input
contributes $2\cdot3^{-q} f(x)$, and the sum is $2f(y)$
by the fixed point equation. Thus the conditional clock
has the law of the sum of the gaps in this chain from $X_0=y$,
$$
 X_i=(2^{g_i}X_{i-1}-1)/3,\qquad
 \Pr_x(g)=\frac{f((2^gx-1)/3)}{3f(x)}.                      \tag{1}
$$
Here $\Pr_x$ uses current state $x>0$. Write $\Pr$ for this
chain from $y$ and $H_i$ for gap sums under whichever law
is being considered. Under $\Pr_*$ use the same affine
recursion, which may leave the positive line.

We record the local normal estimates used below. For either
success probability $p=1/2,3/4$, let $a_n(k)$ be the law of
the sum of $n$ geometric gaps on the positive integers.
Put $m=1/p$, $s^2=(1-p)/p^2$ and $v=(k-mn)/\sqrt n$.
For $n\ge1$ and $\Delta b(k)=b(k)-b(k-1)$,
$$
 \left|a_n(k)-\frac{\phi(v/s)}{s\sqrt n}\right|
       +|\Delta a_n(k)|\ll \frac{(1+|v|)^{-4}}n.              \tag{2}
$$
Indeed on $|v|\le n^{1/8}$ use Stirling in
$\binom{k-1}{n-1}p^n(1-p)^{k-n}$. Its exponential rate as
a function of $b=k/n$ is
$b\ln b-(b-1)\ln(b-1)+\ln p+(b-1)\ln(1-p)$.
At $m$ the value and first derivative vanish and the second
derivative is $-1/s^2$. The prefactor is
$(2\pi n b(b-1))^{-1/2}(1+O(1/n))$. The relative error
in the normal approximation is $O((1+|v|)^3/\sqrt n)$.
Use the normal derivative also at the neighboring point.
Outside this range the exponential moment at small arguments
gives a tail $\ll\exp(-c\min(v^2,|v|\sqrt n))$ by using
a parameter of order $\min(1,|v|/\sqrt n)$ with the
appropriate sign. This proves (2), increasing constants
for bounded $n$. Summing (2) and integrating the normal
derivative over unit bins gives $O(n^{-1/2})$ first norm
error from the rounded normal and $\|\Delta a_n\|_1\ll n^{-1/2}$.
Splitting $n$ in half and taking one difference on each
factor gives $\|\Delta^2 a_n\|_\infty\ll n^{-3/2}$.
For tilted gaps $m=4/3$ and $s=\sigma$.

## 2. The exact tail of the stationary density

Under $\Pr_*$ put $D_i=\theta i-H_i$. Its increments have
mean $\mu>0$ and maximum $d=\theta-1$. The measure
$\mathcal U=\sum_{i\ge0}\mathcal L_*(D_i)$ has bounded
mass on every unit interval, uniformly in its position.
After the first visit, the expected number of further visits
is bounded by $\sum_{i\ge1}\Pr_*(D_i\le1)<\infty$ by
exponential deviation. For every bounded interval $I$,
$$
              \mathcal U(b+I)\longrightarrow |I|/\mu
                           \qquad(b\to\infty).                \tag{3}
$$
For $|i-b/\mu|\le R\sqrt b$, (2) gives at each lattice
point in $b+I$ the mass
$\phi((b-\mu i)/(\sigma\sqrt i))/(\sigma\sqrt i)+O_I(1/b)$.
On blocks of $\lfloor b^{1/4}\rfloor$ consecutive dates
the mean number of such points is $|I|+o(1)$ uniformly.
Indeed the lattice has phase $i\theta$, and the averages
of every nonconstant integer character tend uniformly to
zero by the geometric sum. Approximate the periodic count
above and below by continuous functions and then by
trigonometric polynomials. The normal mass varies by
$o_R(b^{-1/2})$ in each block. Outside this range with
$b/(2\mu)\le i\le2b/\mu$, (2) bounds the sum by
$O_I(\int_{|x|>R/2}e^{-c x^2}dx+b^{-1/2})$ for large $b$.
Other dates cost $O_I(e^{-c(b+i)})$ each. Summing by
integration and then increasing $R$ gives (3).

Start the affine recursion at $x>M$ with $M$ large. Put
$z_i=x2^{-D_i}$, $B_i=\sum_{j=1}^i1/(3z_j)$, so
$X_i=z_i(1-B_i)$. Let $\eta$ be the first date $z_i\le M$.
It is finite almost surely by positive drift of $D_i$.
Stop at $\eta$ or when $B_i\ge1/2$, whichever comes first.
Through this stop $z_i\ge2M/3$ and $B_i\le1/2+1/(2M)$.
The stopped $z_i^2 f(X_i)$ is bounded since $X_i\gg z_i$
and is a martingale since $3\cdot4^{-g}(2^g/3)^2=1/3$
in the fixed point equation. The unit interval bound of (3)
summed over the dyadic ranges above $M$, plus the last
step, gives $\mathbb E_* B_\eta\ll1/M$. Thus stopping first
at bounded times and then taking limits gives, with
$J=z_\eta B_\eta$,
$$
 x^2 f(x)=\mathbb E_*\big[z_\eta^2 f(z_\eta-J)
                        {\bf1}_{J<z_\eta/2}\big]+O(1/M).      \tag{4}
$$

We justify passage to a limit of the expectation at fixed
$M$. Now $b=\log(x/M)$ and $\eta$ is first passage of
$D_i$ to $[b,\infty)$. For fixed $r\ge1$ and $b>rd$ retain
only $J_r=\frac13\sum_{j=\eta-r+1}^\eta 2^{D_j-D_\eta}$.
For a discarded $j$ with $b-D_j\in[m,m+1)$ we have
$D_{j+r-1}<b$. By independence and the unit interval bound,
$$
 \mathbb E_*(J-J_r)\ll
       \sum_{m\ge0}2^{-m}\Pr_*(D_{r-1}<m+1)\ll e^{-cr},
$$
splitting at $\mu r/2$.

Compare the law of $(z_\eta,J_r)$ to the sum over all
$n\ge r$ with $D_n\ge b$ and $D_{n-r},\ldots,D_{n-1}<b$,
using $n$ in place of $\eta$. An extra crossing requires
$n-\eta>r$ and $D_n-D_\eta\le d$. The added mass is
$O(e^{-cr})$ by exponential deviation after $\eta$.
Fix the last $r$ gaps, of probability $p$. The constraints
on $D_{n-r}-b$ select an interval in $[-rd,0)$.
Summing over $n$ uses $p\mathcal U(b+\cdot)$ there.
By (3) the limit has density $p/\mu$ on the translated
interval for $v=D_n-b\in[0,d]$. The last $r$ gaps fix
$J_r$, and $z_n=M2^{-v}$. The unit interval bound permits
summation over words for fixed $r$.

Since $\mathbb E_* J\ll1$, the full laws are tight.
The two comparisons on bounded Lipschitz tests give a unique
weak limit as $b\to\infty$ by sending $r\to\infty$.
The projections $z_\eta-J$ and $z_\eta/2-J$ have limiting
densities bounded by $O(1/M)$, since this holds uniformly
for both projections of the limiting comparisons by the
derivative of $M2^{-v}$ and $\sum p=1$. Left continuity
of $f$ gives at most countably many discontinuities.
Indeed points of oscillation above a fixed positive size
each have a left interval avoiding the others, so these
intervals are disjoint. The bounded integrand in (4) is
therefore continuous almost everywhere for the limit.
This proves convergence of its expectation. The oscillation
of $x^2 f(x)$ at infinity is $O(1/M)$ for all large $M$,
so a limit $C$ exists.

For $Y$ of density $f$ put $m(R)=\mathbb E\min(Y,R)$.
Then $m(aR)-m(R)\to C\ln a$ for $a>0$ by integrating the
tail. The first fair bit gives $Y$ in law as $Y'/2$ or
$(3Y'+1)/2$ with equal chances and a fresh copy $Y'$,
by the geometric gap definition. Hence
$$
 m(R)=\tfrac14m(2R)+\tfrac34m(2R/3)
               +\tfrac14\mathbb E\min(1,(2R-3Y)_+).
$$
Subtract $m(R)$ and take the limit to get $C=c_*$.

## 3. Individual atoms near the boundary

Let $r=2^L=y2^h/3^q$. Reversing the order of the gaps
in the affine recursion expresses $X_q$ as $r-V_q$, using
the first $q$ terms of $V$ in that reversed order. If
$X_q>0$ then all earlier states are positive. Under
$\Pr_*$ words of a fixed total are equiprobable, and
(1) telescopes. Therefore
$$
 P_{q,y}(h)=p_q^*(h)\frac{r^2}{y^2 f(y)}
                \mathbb E_*[f(r-V_q)\mid H_q=h].              \tag{5}
$$
Use zero if $h<q$. We first keep $r$ bounded. When
$|h-4q/3|/\sqrt q\to\infty$, (2) and boundedness of the
factor following $p_q^*$ give the desired negligible
error. For $r\to0$ eventually $V_q\ge1/3>r$.
Otherwise pass to a subsequence with bounded standardized
deviation and $r\to r_0>0$. Then $y\to\infty$.

Under the conditioning in (5), each fixed initial word
has probability tending to its tilted probability by (2)
applied to the remaining sum and the full sum. For small
$s\in(0,1)$ we have $\rho=\mathbb E_*2^{s(g-\theta)}<1$.
The conditional $s$ moment of $2^{H_i-\theta i}$ is
$O(\rho^i)$ up to $i=q/2$ and $O(\sqrt q\,\rho^i)$ later,
by dividing the maximum remaining atom by $p_q^*(h)$.
These bounds show that $V$ is finite almost surely and
that the conditional $V_q$ converge in law to $V$.

We have $V\ge1$ since all gaps are positive. The recursion
$V=(1+2^g V')/3$ with an independent copy $V'$ rules out
atoms. An atom of maximal positive mass would require
preimages of that mass for every $g$, impossible for large
$g$ since the preimage would be below one. The countable
discontinuities of $f$ therefore do not affect passage to
the limit in (5), even at moving $r$. By Section 2 this
gives the first local formula, and continuity of $F$
follows in the same way. A long initial string of ones
followed by bounded $V'$ puts positive probability
arbitrarily close to one. This proves the asserted zero
set of $F$. We determine its limit at infinity in Section 7.

## 4. Stopping at a specified date

Fix a sufficiently large $M$ and start at $y>M$. Use
$\tau=\min\{i:X_i\le M\}$ and $D_t=\theta t-H_t$.
Under either law $\tau$ is finite almost surely. For
$\Pr_*$ use the positive drift of $D_t$ and
$X_t\le y2^{-D_t}$. For the true law the gap probabilities
above $M$ are $(1+o_{M\to\infty}(1))3\cdot4^{-g}$ uniformly
in $g$, by Section 2. Thus for some $s>0$ the conditional
mean of $X_{i+1}^s/X_i^s$ there is at most a constant below
one, by the exponential moment at zero and $\mu>0$.
Iteration on surviving paths suffices.

Through the stop, $X_t>(2M-1)/3$ and
$$
 C_t=\sum_{i=1}^t\log(1+1/(3X_i)),\qquad
 H_t=\theta t-\ell+\log X_t+C_t,\qquad
 \frac{\Pr(\text{word})}{\Pr_*(\text{word})}
        =2^{2C_t}\frac{X_t^2 f(X_t)}{y^2 f(y)} .               \tag{6}
$$
The positive sign of $C_t$ follows from
$2^{g_i}X_{i-1}=3X_i+1$. The word probabilities before
division are $3^{-t} f(X_t)/f(y)$ and $3^t4^{-H_t}$.
At the stop the ratio is at least $1-o_{M\to\infty}(1)$
uniformly. Since both stopped laws have mass one their
first norm difference is $o_{M\to\infty}(1)$.

Let $B_t$ be the largest $1\le j\le t$ with
$D_t-D_{t-j}<\mu j/2$, or zero if none. On $\tau\ge t$,
$X_{t-j}\ge X_t 2^{D_t-D_{t-j}}$. Hence
$C_t\ll(1+B_t)/M$ by summing a geometric tail after $B_t$.
For any integer $k$ and $b\ge0$,
$$
 \Pr_*(H_t=k,B_t\ge b)\ll(1+t)^{-1/2}e^{-c b}.                 \tag{7}
$$
For $b>0$ sum over bad suffixes of lengths $j\ge b$,
paying $O(e^{-cj})$ by exponential deviation and
$O((1+t-j)^{-1/2})$ for the independent initial atom.
Splitting at $t/2$ gives (7) with a smaller $c$. For
$b=0$ use (2).

On $\tau=t,B_t=j$, (6) restricts $H_t$ to $O(1+j/M)$
integers. On $\tau\ge t,X_t\le R,B_t=j$ with $R\ge M$
it allows $O(1+\log R+j/M)$. By (7) and the upper ratio
$O(2^{O((1+j)/M)})$, for either law we get
$$
 \begin{aligned}
 \Pr(\tau=t,B_t\ge b)&\ll(1+t)^{-1/2}e^{-cb},\\
 \Pr(\tau\ge t,X_t\le R)&\ll(1+\log R)(1+t)^{-1/2}.
 \end{aligned}                                               \tag{8}
$$
For large $M$ the exponential bound absorbs the ratio.
In particular the sum of absolute differences of
word masses on $\tau=t$ is at most $\epsilon_M/\sqrt{1+t}$
with $\epsilon_M\to0$. The same holds on $\tau>t,H_t=k$.
Indeed at fixed $j$ the ratio tends uniformly to one,
and the exponential bound sums over $j$.

Under the tilted law, for $t\ge1$,
$$
 \begin{aligned}
 \Pr_*(\tau\le q,H_q=h)&\ll_M q^{-1/2}e^{-cL}
                                            &&(L>0),\\
 0\le\Pr_*(\tau\le t)-\Pr_*(D_t\ge\ell)&\ll_M t^{-1/2}
                                            &&(t\text{ integral}).
 \end{aligned}                                               \tag{9}
$$
In the second line $D_t\ge\ell$ forces a stop. Conditional
on stopping at $i\le t$, $D_i=\ell-\log X_i-C_i$.
A discrepancy requires $D_t-D_i\le\log M+C_i$.
For the first line put $t=q$ and subtract $L$ on the
right. For small $a>0$ use the exponential moment of
$-(D_t-D_i)$ at $a$ and (8) for $e^{aC_i}$.
The bound at $i$ is $O_M((1+i)^{-1/2}\rho^{t-i})$
with $\rho=\mathbb E_*e^{-aD_1}<1$, times $e^{-aL}$
in the first line. Summing proves (9).

By (2) and (9), for real $t\ge1$,
$$
        |\Pr_*(\tau\le t)-\Pr(T\le t)|\ll_M t^{-1/2}.          \tag{10}
$$
Indeed the normal argument at integral $t$ is
$\mu(t-t_0)/(\sigma\sqrt t)$. Replacing $\sqrt t$ by
$\sqrt{t_0}$ costs $O(t^{-1/2})$ by the normal derivative
when $t/2\le t_0\le2t$ and exponential tails otherwise.
The same estimates allow rounding of $t$. As $t_0\to\infty$
the supremum difference over the entire line goes to zero,
using monotonicity below $t_0/2$.

## 5. The remaining clock at a stopped state

Use the true law. For each $t\ge1$ use the measure $\nu_t$
of $X_t$ on $\tau=t$, multiplied by $\sqrt{1+t}$.
It has bounded mass by (8), and all moments of $C_t$
on this scaled event are bounded. Include also $\nu_0$
equal to a single atom at any odd $y\le M$, with $\tau=0$.
The state after a positive stopping time can have a very
large denominator. We first control all subsequent gaps
under these measures.

For a chain begun with $\nu_t$, the mass at or below
$2^{-a}$ after any $j\ge0$ further steps is
$O_M(2^{-ca})$ for $a\ge1$. To see this take
$l=\lfloor a/\theta\rfloor$ large. The event requires
$t+j\ge l$, since $3^{t+j}X_{t+j}$ is a positive integer.
At $i=t+j-l$ the state $x=X_i$ must be at most
$2(3/2)^l$ by forward iteration from the small value.
From any such $x$ the probability of reaching $(0,2^{-a}]$
in $l$ inverse steps is at most
$$
       O((1+l)^3\,3^{-l}(1+x)^2)\ll (1+l)^3(3/4)^l.           \tag{11}
$$
Indeed the duration count in
[[theory/models_computation/tao_power_rate/L13786_real_offset_density/_proof|L13786, Section 3]]
uses only positivity and final value at most two.
Explicitly, starting afresh at $x$, write
$2^{H_k}x=P_k+3^k X_k$ with $P_k$ integral. With
$B=4(l+1)$ the recursion gives
$2^{-g_{k+1}}\le3^k X_k\le2^{B-g_{k+1}}$ for $k<l$.
Mark fractional ones in the binary expansion of $x$
whose distance from the preceding one exceeds $B$,
measuring from zero for the first and using trailing zeros
at dyadics. If $g_{k+1}>2B$ the first one after $H_k$
is marked and within $B$ of $H_{k+1}$ on the left,
possibly at that position. Each step passes at most two
marks. Hence the final total lies within $2Bl+B$ to the
right of zero or of one of the first $2l$ marks.
At fixed total the numerators
$P_l=\sum_{k=1}^l3^{k-1}2^{H_l-H_k}$ are distinct,
by subtracting the last term and reading successive
binary valuations. The spacing $3^{-l}$ allows at most
two terminal states in the interval. Each word costs
$O(3^{-l}/f(x))$ by (1). This proves (11).

For $j\ge l$ retain the stop at $t$ before applying (11).
For $j<l$ retain only $\tau>i$ and the necessary size
of $X_i$. The second bound of (8) costs
$O((1+l)/\sqrt{1+i})$ before scaling, including $i=0$
by inspection. Since $1+t\le(1+i)(1+l)$ the resulting
bound is still exponential. This proves the small-state
estimate. By (1), $\Pr_x(g>a)=f(2^a x)/f(x)$ for integral
$a\ge0$. Splitting at $x=2^{-a/2}$ now gives a common
exponential tail for each subsequent gap under $\nu_t$.

For any current state $x$ let $P_{m,x}$ be the sum law
of (1) and write
$$
       r_m(k,x)=P_{m,x}(k)-(p_1*P_{m-1,x})(k)
                      \qquad(m\ge1).
$$
Here convolution is in the integer clock. For each fixed
$A,D>0$ we have
$$
 \int\left(\sum_k(1+m+k)^D|r_m(k,x)|\right)^2 d\nu_t(x)
                \ll_{A,D,M}m^{-A},                           \tag{12}
$$
where only $k\ge m$ occur. In fact $f(x)r_m(k,x)$ is
the first difference of the time primitive in
[[theory/models_computation/tao_power_rate/L15588_terminal_clock_and_site_on_odd_grids/_proof|L15588, (4)]].
For each of the two individual values choose the terminal
grid containing $x$ at the specified duration. At duration
$j$ use $B$ the odd denominator, delay zero and residue
$2^j Bx$ modulo $B$. The numerator is odd and the estimate
is uniform in both denominator and residue.
The mesh factor there is two. Since $x\le M$ we have
$f(x)\gg_M1$. This gives any inverse power per atom
and proves (12) through $k=m^2$. For larger $k$ use
Cauchy-Schwarz with $\sum|r_m|\le2$. For any $d\ge1$
the integral of $\sum k^d |r_m|$ is $O_{d,M}(m^d)$
by the gap tails, including the extra ordinary gap in
the convolution. Choosing $d>4D+A$ suffices.

Define $U(x)=1+\sum_{m,k}(1+m+k)^4|r_m(k,x)|$.
By (12) and the triangle inequality in second norm,
its squared integral is bounded uniformly in $t$.
With $b(x)=-\sum_{m,k} k r_m(k,x)$, for all $n\ge1$
and integer $k$, for $\nu_t$-almost every $x$,
$$
 P_{n,x}(k)=p_n(k)+b(x)\Delta p_n(k)+O(U(x)n^{-3/2}).           \tag{13}
$$
Telescope the difference as $\sum_{m\le n}p_{n-m}*r_m$.
Each row $r_m$ sums to zero. For $m\le n/2$ expand
$p_{n-m}(k-j)$ through $-j\Delta p_{n-m}(k)$ with error
$O(j^2 n^{-3/2})$ by (2). Replacing $\Delta p_{n-m}$
by $\Delta p_n$ costs $O(m n^{-3/2})$ by convolution
with $p_m$ and the second difference bound. The fourth
power in $U$ absorbs the remaining $m>n/2$ terms, including
the unused tail of $b$.

## 6. The local formula for $L\to+\infty$

First take $y>M$. On $\tau=t$ put $n=q-t$ and
$k=h-H_t$. By (6),
$$
             k-2n=L-\beta n-\log X_t-C_t.                    \tag{14}
$$
For $n\ge1$, replacing the remaining conditional atom
$P_{n,X_t}(k)$ by $K_n(L)$ costs, in absolute expectation
on the event $\tau=t$,
$$
 \ll_M(1+t)^{-1/2}
 \left[n^{-3/2}+\frac1n
               (1+|L-\beta n|/\sqrt n)^{-4}\right].            \tag{15}
$$
Indeed apply (13), (2) with $p=1/2$ and the normal
derivative. For a shift $a=\log X_t+C_t$ the translated
weight costs a factor at most $(1+|a|)^4$ by the triangle
inequality. For the normal difference multiply also by
$|a|$. Under the scaled stop measure the required moments
are bounded by (8), (12) and Cauchy-Schwarz.

For $t<q/2$ the $n^{-3/2}$ errors sum to $O_M(1/q)$.
For the weighted term group $t$ by the integer part of
$|L-\beta(q-t)|/\sqrt q$. Each group has $O(\sqrt q)$
indices, so the sum of $(1+t)^{-1/2}$ there is $O(q^{1/4})$.
Hence that term contributes $O_M(q^{-3/4})$.
For $t\ge q/2$ first sum over $n\ge N$. The first error
costs $O_M((qN)^{-1/2})$. The second costs
$O_M((qL)^{-1/2})$ for $L\ge1$. Indeed for
$L/(2\beta)\le n\le2L/\beta$ group in distances of
$\sqrt L$ from $L/\beta$. Below that range bound the
weighted $1/n$ by $O(n/L^4)$ and above it by $O(n^{-3})$.
For each fixed $0\le n<N$, (14) forces $C_t$ or the
remaining duration to grow without bound on a successful
path. Under the scaled stop measure these have bounded
moments by Sections 4 and 5, and $K_n(L)\to0$. This covers
also $n=0$ and gives $o_{M,N}(q^{-1/2})$ at fixed $M,N$.
Letting $N$ increase gives the stopped contribution
$\mathbb E K_{q-\tau}(L)+o_M(q^{-1/2})$ for fixed $M$.

As a function of real $n>0$, $K_n(L)$ for $L\ge1$
is unimodal with maximum $O(L^{-1/2})$, by differentiating
its logarithm. Also
$$
       \int_0^\infty K_n(L)\,dn\to1/\beta,\qquad
       \sum_{n\ge1}K_n(L)\ll1.                                \tag{16}
$$
For the integral substitute $n=L/\beta+x\sqrt L$.
The rescaled integrand tends to
$\sqrt{\beta/(4\pi)}\exp(-\beta^3x^2/4)$ and is bounded
by $C e^{-c x^2}$ on $L/(2\beta)\le n\le2L/\beta$.
Below and above this interval use respectively
$Cn^{-1/2}e^{-cL^2/n}$ and $Cn^{-1/2}e^{-cn}$.
This also shows concentration at distance $O(\sqrt L)$
in the sense of tightness. Unimodality gives the sum bound.

Replace the law of $\tau$ by its tilted counterpart.
For $t<q/2$ use the first norm comparison in Section 4
and the bound $K_{q-t}\ll q^{-1/2}$. For later $t$ use
the specified date comparison after (8) and (16).
Together these cost $o_{M\to\infty}(1)q^{-1/2}$.
The actual unstopped atom differs from $p_q^*(h)$ by
$O((\epsilon_M+C_M e^{-cL})q^{-1/2})$ by (8) and (9).

Finally integrate against the difference of the tilted
passage law and the law of $T$. For $t\ge q/2$ use (10)
and the variation $O(L^{-1/2})$ of $K_{q-t}(L)$, including
the endpoint jump, to pay $O_M((qL)^{-1/2})$. On $t<q/2$
the variation is $O(q^{-1/2})$. If $t_0\to\infty$, the
global distribution function discrepancy tends to zero.
If $t_0$ stays bounded, both times are tight, since there
are only finitely many $y$. On bounded $t$ the derivative
in $t$ is $O(q^{-1})$ uniformly in $L$ by the normal
derivative. Truncating to bounded $t$ therefore also gives
$o_M(q^{-1/2})$. These cases suffice by subsequences.

If $y\le M$, apply (13) directly at $y$ and (2). Here
$\ell$ is bounded, so translating the normal by $\ell$
and replacing zero by the tight $T$ in the kernel costs
$o_M(q^{-1/2})$. Also $p_q^*(h)=o_M(q^{-1/2})$, since
$h=\theta q-\ell+L$. Thus taking $q,L\to\infty$ and
then $M\to\infty$ proves the second local formula.

## 7. The profile and the rounded laws

For $t_0\ge q/2$ the density of $q-T$ is $O(q^{-1/2})$,
so (16) bounds the kernel expectation by $O(q^{-1/2})$.
For $0<t_0<q/2$ split at $T=3q/4$. Below use the kernel
bound $O(q^{-1/2})$ and above use (16) with the exponentially
small normal density. The case $t_0=0$ is immediate.
Together with Section 3 and (2) these bounds give the
uniform atom estimate by subsequences.

For bounded $u$ and $L\to\infty$ with $L=O(\sqrt q)$,
(16) lets us evaluate the density of $q-T$ at $L/\beta$.
Indeed its derivative is $O(1/q)$, and the kernel mass
outside a sufficiently large fixed multiple of $\sqrt L$
from this center is arbitrarily small. Since $t_0/q\to1$,
with $w=(h-4q/3)/\sqrt q$ this gives
$$
 \sqrt q\,P_{q,y}(h)=\frac{\phi(w/\sigma)}\sigma+
       \frac{\mu}{\beta\sigma}\phi\left(
             \frac{u+\mu L/(\beta\sqrt q)}\sigma\right)+o(1).
                                                               \tag{17}
$$
For any sequence $r_i\to\infty$ take $h$ nearest $4q/3$
and $y$ nearest positive odd to $r_i 2^{\theta q-h}$
at fixed $i$. Then $2^L\to r_i$. By continuity and
Section 3 choose $q_i\to\infty$ so that
$\sqrt{q_i}P_{q_i,y}(h)$ differs from
$\phi(0)F(r_i)/\sigma$ by less than $1/i$ and
$|L-\log r_i|<1/i$, $\log r_i/\sqrt{q_i}<1/i$.
Now $u,w\to0$, so (17) proves the stated limit of $F$.

We derive (a) from the local formulas. Center at $m_q$
as specified below and spread each atom uniformly over
the bin of length $1/\sqrt q$ centered at
$(h-m_q)/\sqrt q$. Do the same for the proposed rounded
law. We show both densities converge almost everywhere
along subsequences to the same probability density. This
gives first norm convergence since the minimum with that
density converges in integral by domination. The first
norm between the two histograms is exactly the discrete
one before scaling.

For $u$ bounded pass to $u\to u_0$ and use $m_q=4q/3$.
At fixed coordinate $w<-u_0$, eventually $L\to-\infty$
and the limit is zero by Section 3. For $w>-u_0$ use
(17) with $L/\sqrt q\to u_0+w$. Its first term is the
density from the positive branch of $u_0+\sigma Z$.
The second is the density from the other branch by a
linear substitution. These are also the limits of the
bin averages of the proposed density away from $-u_0$.

For $u\to+\infty$ use the same center. At every fixed
coordinate $L\to+\infty$. On $n>0$ the density of $q-T$
is $o(q^{-1/2})$ since $(t_0-q)/\sqrt{t_0}\to\infty$.
Only the tilted normal remains by (16) and (2).

For $u\to-\infty$ set $m_q=2q-2t_0/3$ and pass to
$t_0/q\to a\in[0,1]$. Put $b=q-t_0$. At fixed scaled
coordinate $w$ we have
$$
    L=\beta b+w\sqrt q+O(1),\qquad b/\sqrt q\to\infty .
$$
The tilted atom is negligible by (2). For $a<1$, the
part of the kernel with $n=q-T<b/2$ contributes
$o(q^{-1/2})$ by the exponentially small normal tail
(or is empty for $t_0=0$). Elsewhere $\sqrt q K_n(L)$
is bounded, and at fixed $Z$ its limit is the normal
density of variance $2(1-a)$ evaluated at
$w+(\beta\sigma/\mu)\sqrt a\,Z$. Averaging gives variance
$2(1-a)+(\beta\sigma/\mu)^2 a$. For $a=1$ we have
$L=o(q)$, so the same evaluation of the density at
$L/\beta$ as in (17) applies, using $\sqrt L=o(\sqrt q)$.
Here $q-T$ has mean $b$ and variance $\sigma^2 t_0/\mu^2$.
After multiplication by $\sqrt q/\beta$ its density
at $L/\beta$ tends to the normal density of variance
$(\beta\sigma/\mu)^2$ at $w$. In both cases the proposed
rounded normal has the same density limit. This completes
all three first norm comparisons.
