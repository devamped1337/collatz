---
name: theory/models_computation/tao_power_rate/L15875_first_active_powers_and_vertical_frequencies/_proof
desc: |
  Mark both the allowance and the first positive terminal
  exponent. Cancel a quadratic kernel and sum the trit
  errors by their labels. Marking odd departures instead
  gives a first passage kernel with a correction at one.
tags: []
sources: []
created: 2026-12-27T02:36:37Z
updated: 2026-12-27T02:36:37Z
---

# theory/models_computation/tao_power_rate/L15875_first_active_powers_and_vertical_frequencies/_proof

***

For [[theory/models_computation/tao_power_rate/L15875_first_active_powers_and_vertical_frequencies/_index|L15875]] use the allowance test of
L13857 and L13856's comparison with the class two modulo
three. Use L13863 for the product measure and its bounds.
Write $M_i=\max_{j\le i}D_j$ with the initial zero included.

## 1. The first positive value

Through any date $i$ up to first arrival, every odd departure
is from at least three. Hence
$$
 1\le T^i x\le x(10/3)^{J_i(x)}2^{-i}.
$$
On a miss this forces $D_i\to+\infty$. On a hit the excess
alternates after arrival between $D_\tau$ and $D_\tau+1$,
so $M$ is finite and $L\ge1$. By
[[theory/models_computation/tao_power_rate/L13857_the_reciprocal_mass_of_one_power/_proof|L13857 (5) for the remaining allowance]],
$H(2^r x)$ is zero for $r<M$ and equals $r-D_\tau$ for
$r\ge M$. In particular $L\le M+\log_2 x$ by decrease
under $P$. For an odd visitor $u$ write $u_i$ for successive
odd sites before arrival, $g_i=v_2(3u_i+1)$, and $n=n(u)$.
Testing the excess just after each odd departure, including
the one from one, gives
$$
 L(u)=\max\left(1,1+\max_{0\le i<n}\sum_{j=i}^{n-1}(g_j-2)\right).
$$
Indeed each gap changes the excess by $2-g_i$, and an initial
zero cannot beat the first odd departure. Use $-\infty$ for
the empty maximum. Thus $M(1)=L(1)=1$.

We have $M(2x)=(M(x)-1)_+$ and $M(u)=1+M(Tu)$ for odd
$u$, also with infinite maxima. Doubling preserves $L$
except that $L(2x)=L(x)+1$ at $M(x)=0$. An odd step preserves
$L$, even $1\to2$, since the return has excess zero. Thus
$$
 A(2x)=\max(2x,A(x)),\qquad A(Tu)=\tfrac34(1+1/(3u))A(u).
$$
In particular $A(Tu)\le A(u)$. The test $A(x)\le Y$ is finite
by trying all $r$ with $2^r x\le Y$ under $P$.

In the positive term of $a_1$ change variables to $x=Tu$.
This is a bijection from odd integers onto the class two
modulo three and the summand becomes $2/u$. For the negative
term sum $1/(2^j u)$ over $j\ge0$ with $A(2^j u)\le Y$.
For $A(u)\le Y$ this gives $2/u$ minus the last summand
in (1), and otherwise zero. Each remainder is at most $2/Y$.
The map $u\mapsto A(u)$ preserves the odd part, hence is
injective into inputs through $Y$ with $H>0$. Those inputs
have $M_i=0$ for $i=\lfloor\log_2 Y\rfloor$. A complete
block of $2^i$ starts realizes each parity word once, since
adding $2^j$ preserves the first $j$ parities and toggles
the next one. The fraction with $M_i=0$ is
$2^{-i}\binom i{\lfloor i/2\rfloor}\ll(1+i)^{-1/2}$ by
reflecting at the first crossing. At most two such blocks
cover the interval, giving the remainder bound.

## 2. Grouping before taking absolute values

Take any prefix of $2^l\le x<2^{l+1}$, $l$ a nonnegative
integer. For $1\le\Re s\le2$, over visitors in this prefix,
$$
 \sum_{j,k}\left|\sum_{M=j,L=k}a_s(x)\right|
       \ll_B \min(1,(1+|s|)(1+l)^{-B})                         \tag{7}
$$
for every $B>0$. For all upper endpoints in the block, the
date in [[theory/models_computation/tao_power_rate/L13856_the_mean_terminal_valuation/_index|L13856 (1) for the input trit]]
is $r=\lfloor l/2\rfloor$. The triple $(D_r,M_r,T^r x)$
selects visitors and determines both labels, since
$$
 M(x)=\max(M_r(x),D_r(x)+M(T^r x)),\qquad
 D_{\tau(x)}(x)=D_r(x)+D_{\tau(T^r x)}(T^r x).
$$
The latter equality holds even past first arrival by the
zero excess of a complete return. For the mask
$3[x\equiv2\bmod3]-1$, subtract the bound through $2^l$
from that at the cutoff and restore the endpoint $2^l$.
The resulting vector of sums over labels has first norm
$O_B(2^l(1+l)^{-B})$ on every prefix. Partial summation
against $x^{-s}$ costs $O((1+|s|)2^{-l})$ and shifting
the denominator contributes $O(|s|2^{-l})$ in total by
integration of the derivative. The bound by a constant
also follows directly. Bounded blocks cause no difficulty.

Exactly the same estimate holds when also retaining $n(x)$.
Indeed on large blocks $T^i x\ge 2^{l-i}$ through $r$, so
$n(x)=(r+D_r(x))/2+n(T^r x)$. For (1) the cutoff on a
block takes all labels below one value of $M$, plus at
most one prefix at that value. Thus (7) dominates its
block sums uniformly. On fixed blocks the selection tends
to all visitors. Their grouped sum is $d\rho$ by
[[theory/models_computation/tao_power_rate/L13857_the_reciprocal_mass_of_one_power/_index|L13857 (2)–(3) for the total at growing exponent]],
since $(M,L)$ and $(-D_\tau,L)$ determine each other
and (7) permits summing all labels. This proves (1).

## 3. The marked Dirichlet series

For $\Re s>1$, $|z|,|w|<1$ write
$$
 \Phi=\sum_{x\in V}x^{-s}z^{M(x)}w^{L(x)},\qquad
 \Psi=\sum_{x\in V}a_s(x)z^{M(x)}w^{L(x)},\qquad
 I=\sum_{k\ge1} S_k(s) w^k .
$$
Multiply the split of $\Phi$ by $2^s z$. Even inputs give
$\Phi+(zw-1)I$ because $M=0$ is exactly $H>0$ and then
$H=L$. Odd inputs give $3^{s-1}z^2(\Phi+\Psi)$ by the odd
bijection. Hence
$$
 (2^s z-1-3^{s-1}z^2)\Phi=(zw-1)I+3^{s-1}z^2\Psi.             \tag{8}
$$
The root $z=z(s)$ is continuous on $\Re s\ge1$ and has
modulus at most one, strictly less than one in the interior.
Indeed the radicand lies in the closed disc of radius one
about one. Substitution and extraction of $w^k$ give (2).

Each $S_k$ is continuous up to the boundary by absolute
convergence at one from L13857 (1). For $U$, (7) controls
the first norm of every full or partial block since
$|z(s)|\le1$. It gives locally uniform convergence in that
norm, using absolute convergence directly away from the
boundary. Thus (2) extends continuously. At $s=1+it$,
summing (7) on either side of $l=(2+|t|)^\epsilon$ with
$B>1+1/\epsilon$ gives $\|U\|_1\ll_\epsilon(2+|t|)^\epsilon$.
The real part of $\sqrt{1-e^{-itd}}$ is comparable to its
modulus and hence to $\|td/(2\pi)\|^{1/2}$. Consequently
$1-|z|$ has the same order. Summing the geometric series
in (2) proves (3). For real $s\downarrow1$,
$1-z(s)\sim\sqrt{d(s-1)}$ and $\sum_k U_k(1)=d\rho$ by
Section 2. Summing (2) gives the stated real asymptotic.

## 4. Resonances

Let $t=t_m$. We have $z_m=2^{-it}$,
$3^{it}z_m^2=1$, and with $e=L-M$,
$$
 x=2^e(4/3)^{n(x)}q(x),\qquad x^{-it}z_m^{-e}=q(x)^{-it}.
$$
In the positive term at $x=Tu$ one has
$q(u)=(1-1/(2x))q(x)$ for $u\ne1$. For $u=1$ the extra
factor $3/4$ disappears on raising to $-it$. Thus (7)
gives $\sum_{k\ge1}z_m^{-k}U_k(s_m)$ as the limit of
$$
 2\sum_{\substack{u\le(2Y-1)/3\\u\in V,\ u\ {\rm odd}}}
        q(u)^{-it}/u-F(Y),\qquad
 F(Y)=\sum_{\substack{x\le Y\\x\in V}}q(x)^{-it}/x .
$$
Since $q(2x)=q(x)$ this is
$2F(2Y/3)-F(Y/3)-F(Y)+o(1)$. By
[[theory/models_computation/tao_power_rate/L13863_first_visit_products_at_fixed_odd_count/_index|L13863 for the product law on a compact subset of the positive axis]],
partial summation gives $F(bY)-F(aY)\to\ln(b/a)\int q^{-it}\,d\mu$
for fixed $0<a<b$. The difference of logarithms here is
$\ln2-\ln(3/2)=d$.

At $s=s_m+b/k^2$, $z(s)/z_m=1-\sqrt{db}/k+O_b(k^{-2})$.
Iterate (2), divide by $z_m^k$, and truncate the source at
a fixed index. Each fixed term gives its resonant value
times $e^{-\sqrt{db}}$. The discarded tail is uniformly
small as the index grows by first norm continuity and
$|z(s)|\le1$. This proves (4), including $b=0$.
The first marginal and tightness follow from L13857 (2)
after changing to natural logarithms. The displayed density
has Laplace transform $e^{-\sqrt{db}}$ for real $b\ge0$
by Gaussian integration. On compactifying $v$ by $e^{-v}$,
polynomials in this variable times trigonometric polynomials
on the circle span a dense subspace of continuous tests.
Equation (4) on those tests proves the product limit.

## 5. Counting odd departures

For $i,j\ge0$ and $l\ge1$ put
$c_{i,j,l}=\sum a_1(x)$ on visitors with $(n,M,L)=(i,j,l)$.
These sums are finite since $\tau=2i+l-j$ fixes the date
and $x\le2^\tau$. Denote their parts in input block
$2^r\le x<2^{r+1}$ by $c_{i,j,l,r}$. By Section 2,
$$
 \sum_{i,j,l}|c_{i,j,l,r}|\ll_B(1+r)^{-B},\qquad
 \sum_{i,j,l}c_{i,j,l}=d\rho .                                 \tag{9}
$$
By the positive lower bound on $q$ in L13863, on every
nonempty part
$$
 l-j=\log_2 x-i\log_2(4/3)-\log_2 q(x)
                      \le r+C-i\log_2(4/3).                  \tag{10}
$$
At $H=k\ge1$ we have $M=0$ and $\tau=2n+k$. Conversely
a first visit at this date with $n$ odd steps and $M_\tau=0$
survives even after arrival since $-k+1\le0$.

Use (8) at $s=1$ with the extra weight $v^{n(x)}$ in all
three sums, $0<v<1$. They converge absolutely by L13863 (2)
and $|a_1(x)|\ll1/x$. The odd branch gains a factor $v$,
except that $n(1)=n(2)=0$. Thus the left kernel is
$2z-1-vz^2$, and the right side becomes
$(zw-1)I+vz^2\Psi+2(1-v)z^2 w$. Set
$t=t(v)=1/(1+\sqrt{1-v})$, the smaller root. Divide by
$1-tw$ and extract $w^k$ to get
$$
 \sum_{n\ge0} B_n(k)v^n=2(1-v)t^{k+1}
  +\sum_{i,j,\ 1\le l\le k} c_{i,j,l} v^{i+1}t^{k+2-l+j}.       \tag{11}
$$
This identity extends to $|v|<1$ by absolute convergence.
In particular $B_0(k)=2^{-k}$. For $h\ge1$ write
$$
 p_h(m)=[v^m]t^h=\frac h{2m+h}\binom{2m+h}m 2^{-2m-h}
 \quad(m\ge0)
$$
and use zero for $m<0$. Indeed $t=(1+vt^2)/2$ records
first passage of a fair walk to one by the number of
downward moves. Concatenate $h$ passages and subtract
the paths reaching $h$ before the final step by reflection
to obtain the binomial formula.

## 6. Uniform weights

Stirling's formula gives, with an absolute $c>0$,
$$
 p_h(m)\ll\frac{h}{(m+h)^{3/2}}\exp(-c h^2/(m+h)).
$$
For $m\ge h/4$ the binomial proportions stay away from
zero and one. For $0\le m<h/4$ a binomial tail absorbs
the missing square root on decreasing $c$. Thus at fixed
$i,j,l$ with $k\ge l$, setting $h=k+2-l+j$, $m=n-i-1$,
$$
 n p_h(m)=\frac{u}{2\sqrt\pi}e^{-u^2/4}+o(1)
$$
uniformly after multiplying the error by $(1+u)^a$.
Indeed on compact $u$ use Stirling at $2m+h\sim2n$
with lattice spacing two. Outside compact sets the bound
absorbs every polynomial in $h/\sqrt n$, with Gaussian
decay through $h=n$ and exponential decay thereafter.
The omitted range $k<l$ has $u\to0$ at fixed $l$.

For domination retain the blocks in (9). When $i\le n/2$,
$n p_h(m)\ll_a(1+h/\sqrt n)^{-a}$ for large $n$. As
$k\le h+r+C$ by (10), the extra weight costs at most
$O_a((1+r)^a)$, summable in (9). For $n/2<i<n$, choose
$0<\delta<\log_2(4/3)$. If $r<\delta i$ then $h\ge k+c'n$
for an absolute $c'>0$ at large $n$, so exponential decay
beats the weight. Otherwise $r\gg n$ and
$p_h(m)\ll_a(1+h/\sqrt n)^{-a}$ by the same bound with
$m\le n$. The cost $O_a(n(1+r)^a)$ on this tail is negligible
to every inverse power by (9). Terms with $i\ge n$ vanish.
The initial term in (11) contributes twice the difference
of $p_{k+1}$ at $n,n-1$, with zero scaled limit by the
same fixed-shift argument. This proves (5) by (9).

Riemann summation of (5) with weights one and $u$ gives
(6), since the integrals of $u e^{-u^2/4}$ and
$u^2 e^{-u^2/4}$ on the positive axis are $2$ and
$2\sqrt\pi$. Taking $a$ arbitrarily large bounds both
tails past $u=n^\epsilon$ as claimed.
