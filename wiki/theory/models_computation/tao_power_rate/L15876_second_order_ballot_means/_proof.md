---
name: theory/models_computation/tao_power_rate/L15876_second_order_ballot_means/_proof
desc: |
  Count the tilted minima after one odd step. Use a
  renewal sum for the prefix and an alternating sum for
  the phase. At a stopped fair walk, compare the remaining
  loss with the truncated delay from the minimum.
tags: []
sources: []
created: 2026-12-27T02:36:37Z
updated: 2026-12-27T02:51:50Z
---

# theory/models_computation/tao_power_rate/L15876_second_order_ballot_means/_proof

***

For [[theory/models_computation/tao_power_rate/L15876_second_order_ballot_means/_index|L15876]] use the head law of L13778,
the strict arrivals of L13814, and the class comparison
of L13856. All logs are binary except $\ln$. Use the
notation of the statement, with $B=\log X$,
$c=\theta/(2\gamma)$, and $\lambda=1/128$.

## 1. The two signs

The path from $-x$, $1\le x\le X$, stays negative and
$$
 |T^p(-x)|\le x 2^{-\gamma p+\theta D_p(-x)/2}.
$$
For $p\ge N>0$ survival would give a right side strictly
below $2^\gamma$, forcing $D_p=0$ and endpoint $-1$.
A last halving would require $D_{p-1}=1$. The other
possible predecessor $-1$ loses a factor $2/3$ relative
to the bound, impossible since $(2/3)2^\gamma<1$.

At positive $x$, the loss $A_i-A_{i+1}$ at $y=T^i x$
is zero for $y$ even and $\log(4y/(3y+1))$ for $y$ odd.
It vanishes at one and is at least $\log(6/5)$ at other
odd sites. There are infinitely many odd departures.
Thus $A_i\downarrow d$, $d\le\log x$, and $-D_i\le\log x$.
Before or at the first visit we have
$1\le T^i x\le x(10/3)^{J_i(x)}2^{-i}$ since the odd
departures are at least three. After arrival the excess
alternates between $-d$ and $1-d$. Thus for all $i$,
$$
 D_i(x)\ge a_0\min(i,R(x))-C_0\log x,\qquad
 a_0=2/\log(10/3)-1>0,\quad C_0=2/\log(10/3).                \tag{5}
$$
In particular $D_i\to\infty$ on misses, while on hits
$|d|\le R\ll\log x+|d|$.

## 2. Counts at each head

Call $z$ a head if $Z(z)=z$, and fertile if also $3\nmid z$.
A head is odd since halving reduces tilted size. By
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (a) for the tilted minimum]],
$Z$ has limiting law $\pi_*$, with mass comparable to
$1/z$ on fertile heads and zero elsewhere.

There are $O(Y^{1-\eta})$ heads in $[Y,2Y]$ for some
absolute $0<\eta<1$. Take $r=\lfloor(\log Y)/2\rfloor$.
Except at this many sites $J_r\le0.55r$ by the binomial
tail on full blocks of $2^r$ starts. The parity bijection
follows since adding $2^j$ preserves the first $j$ parities
and reverses the next. On the remaining sites,
$$
 T^r z\le (3^{0.55}/2)^r z+(3/2)^r<2^{-\lambda r}z
$$
for large $Y$, by composing the branches. Thus
$\pi_*([Y,\infty))\ll Y^{-\eta}$ and every polynomial
in $\log z$ is integrable.

For $y=2^i u$ with $u$ odd, use the first tilted minimum
restricted to dates after the first odd departure, namely
$$
 \ell'(y)=i+1+\ell(Tu),\qquad Z'(y)=Z(Tu).
$$
The head is fertile since $Tu$ is prime to three and
this persists. As $\ell(y)\le128\log y$, both dates are
$O(1+\log y)$ and $Z'(y)\le2y$. The two dates and heads
agree unless $u$ is a head, since the initial halvings
strictly decrease tilted size. The exceptional fraction
through $Y$ is $O(Y^{-\eta})$ by summing the head count
over octaves and initial powers of two. At one the
restricted date is two.

Write $\pi_Y(z)=E_Y[Z'(y)=z]$. There is an absolute
$C_1$ such that
$$
 \pi_Y(z)\ll\pi_*(z)\quad(Y\ge1),\qquad
 \pi_Y(z)\gg\pi_*(z)\quad(z\le Y/C_1).                        \tag{6}
$$
For a fertile head $z$, the odd starts with $Z(y)=z$
are exactly its strict arrivals, including $z$ itself.
Before reaching $z$ tilted size must be strictly greater
than at the arrival, and afterwards the head condition
suffices. By
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814 (1) at both precisions zero]]
their number through $Y$ is $(b_z+o(1))Y/z$ uniformly
as $Y/z\to\infty$, with $b_z\asymp1$. For $1\le Y/z\le C$
the date is at most $128\log C$, with at most one inverse
per parity word. For $Y<z$ there are none. Thus the upper
count $O(Y/z)$ always holds. Summing over initial powers
of two gives it for all starts with ordinary head $z$.
At each fixed $i$, $u\mapsto Tu$ is injective with
$Tu\le2Y/2^i$, so another geometric sum gives the upper
estimate in (6). For the lower estimate take just the odd
strict arrivals other than $z$. Their positive arrival
dates ensure $Z'=z$ and the single deletion costs at most
half the lower count for large $Y/z$.

It follows by (6) and convergence at each $z$ that the
$Z'$ averages converge for every $\pi_*$-integrable test.
For $Z$ the same conclusion holds for tests bounded by
a polynomial in $1+\log z$ by the exceptional count.
The means of $D_\ell$ and $D_{\ell'}$ differ by $o(1)$
for the same reason.

## 3. Prefix and phase

Put $\alpha=\theta-1$, $\Lambda(y)=-D_{\ell(y)}(y)$.
We prove
$$
 E_{2^v}\Lambda\to D_*\in\mathbb R,\qquad
 E_{2^v}\big([R<\infty]\,(-1)^R\big)\to0,                       \tag{7}
$$
using zero on misses in the second test. Write $F(v)$
for either mean, zero for $v<0$, and $\epsilon=1,-1$
respectively. Then
$$
 e(v)=F(v)-\tfrac\epsilon2(F(v-1)+F(v+\alpha))
       \ll_A(1+v)^{-A}\quad(v\ge0)                             \tag{8}
$$
in absolute value for every $A>0$.

Indeed $\Lambda(y)=(-1)^y+\Lambda(Ty)$ outside heads,
and the phase test changes sign under $T$, including
at one. The parity sum is bounded and the head error
is $O((1+v)2^{-\eta v})$ after normalization. Split
at the first step. Even images give the full interval
through $2^{v-1}$, odd images the class two modulo three
through $2^{v+\alpha}+1/2$. Dropping the last half unit
costs $O((1+v)2^{-v})$. Put $w=v+\alpha$, $r=\lfloor w/2\rfloor$.
The phase test is determined by $T^r y$ and $r$. To apply
[[theory/models_computation/tao_power_rate/L13856_the_mean_terminal_valuation/_index|L13856 (1) on the triple at date $r$]]
also to the prefix test, replace $\Lambda(y)$ by
$-D_r(y)+\Lambda(T^r y)$. Both are $O(1+w)$ and agree
if $\ell(y)\ge r$.

To bound exceptions discard $y<2^{0.9w}$ and sites with
$|J_i-i/2|>0.01w$ at some $i\le\lfloor w\rfloor$.
The next full power of two and the binomial tail give
an exponentially small discarded fraction in $w$.
On the rest,
$$
 |\log T^i y-\log y+\gamma i|\le0.01\theta w+o(1)
 \qquad(i\le\lfloor w\rfloor).
$$
The additive part in the affine formula is at most
$(3/2)^w$, negligible beside the slope contribution
at least $2^{(0.9-\gamma-0.01\theta)w}$. Since
$(\gamma-\lambda)/2>0.02\theta$, the tilted size at
$\lfloor w\rfloor$ beats every date before $r$.
This justifies the replacement. Comparing three times
the class indicator with one now gives (8) since
$2^\alpha/3=1/2$.

Take independent fair parities with $J_n$ their total
and $S_n=n-\theta J_n$ of drift $\gamma$. Iteration gives
$$
 F(v)=\sum_{n\ge0}\epsilon^n\mathbb E e(v-S_n).
$$
The remainder tends to zero by the linear bound on $F$
and the binomial tail for $S_n\le v$ at fixed $v$.
Expected visits of $S_n$ to any unit interval are bounded
uniformly. After first entrance a return $i$ steps later
requires a fresh $S_i\le1$, with summable probabilities.
Since $e=0$ below $-\alpha$, (8) therefore permits compact
truncation at arbitrarily small uniform cost.

For compactly truncated $e$, only $n=v+\theta j+O(1)$
contribute at $J_n=j$. Dates outside
$|n-v/\gamma|\le A\sqrt v$ cost arbitrarily little as
$A$ grows, uniformly at large $v$. Indeed they are at
least $v-O(1)$, have boundedly many admissible $j$ per
date, and their masses are
$O(n^{-1/2}\exp(-c_2(\gamma n-v)^2/n))$ by Stirling and
the binomial tail. On the central dates Stirling replaces
the masses with total error $o_A(1)$ as $v\to\infty$ by
$$
 g_v(j)=\sqrt{2\gamma/(\pi v)}
           \exp(-\gamma(2\gamma j-v)^2/(2v)).
$$
Here $2j-n=2\gamma j-v+O(1)$. Extending the Gaussian
sum to all $j\in\mathbb Z$ costs a vanishing tail as
$A\to\infty$, leaving
$$
 \sum_j g_v(j)\,Q_\epsilon(v+\theta j),\qquad
 Q_\epsilon(u)=\sum_{n\in\mathbb Z}\epsilon^n e(u-n).
$$
The compact truncation gives only finitely many jumps
per period. For $\epsilon=1$ this function has period one
and integral $\int e$ on a period. For $\epsilon=-1$
it changes sign under a unit translation and has mean
zero over period two. Since $\theta$ is irrational,
averages along the rotation converge uniformly in the
initial point to these means, by geometric summation
on Fourier modes and continuous upper and lower
approximation. The weights have variation $O(v^{-1/2})$
and sum $1/\gamma+o(1)$ by Gaussian integration. Averaging
over blocks of fixed length first costs at most that
length times the variation times a constant. Then let
the block length grow and remove the truncation. This
gives (7) with $D_*=\gamma^{-1}\int_{\mathbb R} e$ for
the prefix test.

For every positive input,
$$
 d(y)=-D_{\ell'}(y)+d(Z'(y)),\qquad
 A_{\ell+m}(y)=-D_\ell(y)+A_m(Z(y)).
$$
The first identity holds even after a visit by the
zero excess of a complete return. For $d$ use (6) with
the integrable upper envelope $\log z$, truncating
negative values for the upper bound in the infinite
case. For fixed $m$, $|A_m(z)|\le\log z+m$. Thus (7)
and Section 2 give (1) by monotone convergence applied
to the loss. By (5) and the log moment,
$\bar d>-\infty$ exactly when $\mathbb E_{\pi_*}R<\infty$.
A single miss gives a fertile miss via $Z'$, hence positive
mass of infinite delay.

## 4. The stopped comparison

For residual duration $s$ and allowance $h$ put
$$
 G_{s,h}(y)=(1+h-D_s(y))[M_s(y)\le h].
$$
Let $h_i$ be a simple symmetric walk from zero, $\tau$ its
first visit to $-1$, and define
$$
 L=N^{1/10},\quad w_i=B-\gamma i-\theta h_i/2,\quad
 \sigma=\min\{i:w_i\le L\}.
$$
Before death $w_i\le B-\gamma i$ and the only decrement
is one. Thus $\min(\sigma,\tau)\le\lceil(B-L)/\gamma\rceil
\le N$ for large $N$. On $\sigma<\tau$ write
$h=h_\sigma$, $w=w_\sigma$, and $s=p-\sigma$. Then
$$
 L-1<w\le L,\quad B-L\le\sigma,\qquad
 s\ge c h+(w-1)/\gamma.
$$

For $p\ge N$, the mean of $K_p$ equals
$\mathbb E[\mathbf1_{\sigma<\tau} E_{2^w}G_{s,h}]$
up to $O_A(N^{-A})$ for every $A>0$. This works too for
the indicator of survival in place of the score. Indeed
$0\le G_{s,h}(y)\le1+h+\log y$ by Section 1, regardless
of $s$. Before the stop at date $i$, log size $v=w_i$,
split the starting interval at the first departure.
The even branch is half the residual mean with log size
$v-1$ and allowance $h_i+1$. At $h_i=0$ the odd branch
dies. Otherwise its log size becomes $v'=v+\alpha$ and
allowance $h_i-1$. As in (8), drop the half unit and
replace the class two by the full interval. Indeed
$p-i-1\ge v/\gamma-2\ge r=\lfloor v'/2\rfloor$.
The triple at $r$ tests survival to $r$, updates the
allowance by subtracting $D_r$, and gives the continuation
site. By L13856 (1) the error at each step is
$O_H(N(L^{-H}+2^{-L}))$ for every $H>0$ as all log sizes
and allowances are $O(N)$. The weights sum to at most
one at each of at most $N$ steps. This proves the comparison.

The martingale $1+h_i$ at the bounded stop gives
$\mathbb E[\mathbf1_{\sigma<\tau}(1+h)]=1$.
The floor in subtracting a constant inside $E_{2^w}$
costs $O(N2^{-L})$. Hence
$$
 L_p(X)-1=
 \mathbb E\left[\mathbf1_{\sigma<\tau}
    E_{2^w}\big(G_{s,h}-(1+h)\big)\right]+o(N^{-1/2}).        \tag{9}
$$

We need the stopped distribution with its first moment,
$$
 \sqrt N\Pr(\sigma<\tau,\ h/\sqrt N\in du)
   \Longrightarrow\sqrt{2/\pi}\,u e^{-u^2/2}\,du\quad(u\ge0).
                                                                    \tag{10}
$$
For $n=N-\lceil N^{7/10}\rceil$, except with probability
$O(\exp(-c_3 N^{1/5}))$ no stop at $w_i\le L$ occurs
before $n$, and $|h_i-h_n|\le N^{9/20}$ for $n\le i\le N$.
Indeed an early crossing requires an excursion of order
$N^{7/10}$ and both bounds follow by binomial tails and
a union bound. At a fixed date $j$, reflecting paths at
their first visit to $-1$ gives for admissible $r\ge0$
$$
 \Pr(\tau>j,\ h_j=r)
    =\frac{2(r+1)}{j+r+2}2^{-j}\binom j{(j-r)/2}.              \tag{11}
$$
At $j=n,N$, Stirling with mesh $2/\sqrt N$ gives (10)
at that date, with all fixed moments by the Gaussian
bound on the binomial mass. The surviving events at
these dates sandwich survival to the stop off the
exception, and both have the same limiting scaled mass.
Normalized heights differ by at most $N^{-1/20}$ there.
The Gaussian tail at $n$ controls the first moment and
the exceptional heights are at most $N$, proving (10).

In (9) discard $h\le C L$ for a fixed large $C$.
At fixed $h$ the strip $L-1<w\le L$ allows boundedly
many dates, all comparable to $N$. By (11) each mass
is $O((1+h)N^{-3/2})$ and the correction is $O_C(L)$.
The cost is $O_C(L^3N^{-3/2})=o(N^{-1/2})$.

## 5. The remaining loss

At retained stops take $C$ large enough that $h,s$
both exceed $2\ell'(y)+L$ throughout $1\le y\le2^w$.
There is no killing through $\ell'$. Set
$$
 z=Z'(y),\quad h'=h-D_{\ell'}(y),\quad s'=s-\ell'(y),\qquad
 \Delta=G_{s',h'}(z)-(1+h').
$$
Then $G_{s,h}(y)-(1+h)=-D_{\ell'}(y)+\Delta$.
Uniformly $h/2\le h'\le2h$, $s'\ge h/2$. On killing
$-\Delta=1+h'$ and on survival $-\Delta=D_{s'}(z)$.
Thus by (5)
$$
 \tfrac12 a_0\min(h,R(z))-C_0\log z
 \le-\Delta\le1+2\min(h,R(z)).                                \tag{12}
$$
For the upper bound use both $-\Delta\le1+h'$ and
$-\Delta\le1+R(z)$. Indeed killing at a visiting head
requires $h'<1+R(z)$, and its excess always has absolute
value at most $1+R(z)$.

Always $\Delta\le\log z$. At any fixed miss
$\Delta\to-\infty$ uniformly by (12). At a visiting
head $|\Delta|\le1+R(z)$, and at each fixed such head
eventually
$$
 \Delta=d(z)-[T^s y=2].                                      \tag{13}
$$
This holds because both $h'$ and $s'$ tend uniformly to
infinity. If $\mathbb E_{\pi_*}R$ is finite, all inputs
hit. By (6) restrict to a finite list of heads with
arbitrarily small error in the mean of $|\Delta|$.
On that list replace the indicator in (13) by
$[s-R(y)\text{ odd}]$. Restore the entire interval for
this bounded phase test at the cost of the omitted mass.
Its mean tends to $1/2$ by (7), uniformly in the parity
of $s$. This step uses no phase law conditional on a head.
With the prefix mean in (7), the residual mean in (9)
therefore tends uniformly to $\bar d-1/2$.

Otherwise on any fixed finite list use the eventual
upper bound $d(z)$ on hits and uniform divergence to
$-\infty$ on misses, which have positive limiting mass
if present. Off that list use $\log z$ and (6). Exhausting
the lists gives uniform divergence of the residual mean
to $-\infty$. Equation (10) now proves the first limit
in (2) in both cases.

At two sufficiently late consecutive dates for all starts
through $X$, every path has either died or survived onto
the cycle of one forever. Indeed misses die by (5) and
zero allowance at one dies on the next step. By
[[theory/models_computation/tao_power_rate/L13856_the_mean_terminal_valuation/_proof|L13856 (11) for the allowance at one]]
the two scores then average to $H+\tfrac12[H>0]$.
In the infinite case this upper bounds $H$, proving
the second limit. In the finite case
$\sqrt N E_X[H>0]\to\sqrt{2/\pi}$ by the indicator
version of Section 4. At these late dates discard the
same small heights, use (6) to retain a finite list,
and observe that every head on the list survives at all
remaining stops for large $N$. Use (10) and exhaust the
list. Subtracting half the scaled mass gives the second
constant in (2).

## 6. Truncation and rates

The prefix and the logarithmic cost in (12) contribute
$O(1)$ after scaling by $\sqrt N$ by (6), (7), and (10).
For the lower bound on loss retain only the nonnegative
truncated term on $\sqrt N\le h\le2\sqrt N$. Its scaled
stopping mass is bounded below by (10), and (6) applies
up to $2^{L-1}/C_1$. The omitted part of $W(\sqrt N)$
costs $O(\sqrt N\,2^{-\eta(L-1)})$ by Section 2. For
the upper bound use (6), the first moment in (10), and
$$
 \min(h,R)\le(1+h/\sqrt N)\min(\sqrt N,R).
$$
This proves (3). A bounded scaled loss along a subsequence
bounds $W$ everywhere by monotonicity. Also
$W(t)/t\ge\Pr_{\pi_*}(R=\infty)$, giving the weaker
criterion in the statement.

Since $W(t)=\int_0^t P(v)\,dv$ and $P$ is decreasing,
$W(t)=O(t^{1-2\delta})$ is equivalent to the stated
tail estimate for $0<\delta<1/2$. Every integer $N$
is attained, so (3) tests this bound on a sufficient
sequence of scales. At $\delta=1/2$ bounded $W$ means
finite first moment. The mass $\pi_*(z)\gg1/z$ on a
fertile head, applied to $P(R(z)/2)$ for positive delay,
gives $R(z)\ll z^{1/(2\delta)}$ in the first case.
Finite first moment gives $R(z)/z\to0$. Both conclusions
extend to all starts via
$R(x)\le\ell'(x)+R(Z'(x))$ and $Z'(x)\le2x$. Conversely
$R(x)\ll x^C$ gives $P(t)\ll t^{-\eta/C}$ by Section 2,
sufficient for some positive $\delta$.

Finally multiply (3) by $n^{(\beta-3)/2}$ for $N=n$.
The additive errors are summable, also after taking the
positive part. Splitting at $n=r^2$ gives
$$
 \sum_{n\ge1} n^{(\beta-3)/2}\min(\sqrt n,r)
                      \asymp_\beta r^\beta\qquad(r\ge1)
$$
since $0<\beta<1$. Both sides vanish at zero and diverge
at infinity. Averaging by positivity proves (4).
