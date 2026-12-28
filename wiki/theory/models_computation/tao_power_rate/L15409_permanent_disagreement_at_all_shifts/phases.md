---
name: theory/models_computation/tao_power_rate/L15409_permanent_disagreement_at_all_shifts/phases
desc: |
  Bounded marks carrying two finite clock phases have means.
  Centered marks decorrelate across separated scales and at shifts
  comparable with the sampling length.
tags: []
sources: []
created: 2026-12-26T08:18:26Z
updated: 2026-12-26T08:18:26Z
---

# theory/models_computation/tao_power_rate/L15409_permanent_disagreement_at_all_shifts/phases

***

## Two phases

Assume the arithmetic input of [[theory/models_computation/tao_power_rate/L15409_permanent_disagreement_at_all_shifts/_index|L15409]].
Let $f$ on positive integers be bounded by one and satisfy
$$
 f(y)=\alpha\beta^{e(y)} f(Ty)
$$
outside a fixed finite set, where $e(y)$ is parity and
$\alpha,\beta$ are roots of unity. Extend $f$ by zero and write
$F_w(z)=f(\lfloor 2^w z\rfloor)$. Then $f$ has a natural mean,
zero if either phase is nontrivial. Take two such functions $f,g$
of mean zero, with possibly different phases. Write $G$ for the
scaled function of $g$. On a fixed nondegenerate interval $J$,
$$
 \Xi(w,d,b)=\int_J F_w(z)G_{w+\theta d}(z+b)\,dz=o(1)
 \qquad (w\to\infty)
$$
in either range below. Keep $J$ and $J+b$ in fixed compact
subintervals of $(0,\infty)$.

* $d$ is integral, $|d|/\sqrt w\to\infty$, $|d|\le3w^{0.61}$.
* $d=0$ and $|b|$ stays bounded away from zero.

Limits are uniform along these sequences. One may vary interval
endpoints in compact sets by taking subsequences and bounding
the length of symmetric differences.

## Means and changes of scale

Write $\langle\cdot\rangle_D$ for normalized integration over $D$.
If $D$ of length $2^{-j}$ remains in a fixed compact positive
interval and $w-j\to\infty$, splitting the integer floor by parity
gives for any fixed $C>0$
$$
 \langle F_w\rangle_D
 =\tfrac\alpha2\langle F_{w-1}+\beta F_{w-1+\theta}\rangle_D
   +O_C((w-j)^{-C}).
$$
Each endpoint and the half-unit translation of the odd child cost
$O(2^{j-w})$. Use [[theory/models_computation/tao_power_rate/L15409_permanent_disagreement_at_all_shifts/trits|erasure]]
to remove the odd child's residue modulo three at delay
$\lfloor(w-j)/4\rfloor$. The count at the delay supplies its phase.
All sites stay above the exceptional set through that delay.

For $A(w)=\int_1^2 F_w$, all translates $A(w+u)$ are uniformly
Lipschitz by changing variables. Along any sequence $w\to\infty$
take a locally uniform limit $a(u)$ of a subsequence.
Iterating its exact equation from the display gives
$$
 a(u)=\alpha^n\mathbb E[\beta^{K_n}a(u-n+\theta K_n)],
 \qquad K_n\sim\operatorname{Bin}(n,1/2).
$$
The total variation distance between $K_n$ and $K_n+1$ tends to
zero by unimodality and the maximum atom bound. Comparing the
two expectations yields $a(u)=\beta a(u+\theta)$ and the
one-step equation gives $a(u)=\alpha a(u-1)$. Multiplying
$1,\theta$ by a common order of the phases gives periods with
irrational ratio. Thus $a$ is constant, zero for nontrivial phases.

For trivial phases the oscillation of $A$ on $[R-1,R]$ therefore
tends to zero. From any $w>R$ iterate the approximate equation
until the height first reaches that interval. The error accumulated
with $C=2$ is $O(1/R)$ by
[[theory/models_computation/tao_power_rate/L15409_permanent_disagreement_at_all_shifts/restart|unit interval occupation]].
Thus $A$ has a limit also in this case. Sum octaves for the mean
on initial segments and subtract for all fixed intervals $J$.

For integral $|i|\le w/(3\theta)$ and $|h|\le2^{-w/2}$ we will use
$$
 \begin{aligned}
 \int_J|\beta^i F_{w+\theta i}(z)-F_w(z)|\,dz
      &\ll(1+|i|)/\sqrt w,\\
 \int_J|F_w(z+h)-F_w(z)|\,dz
      &\ll\sqrt{(1+\log(1+2^w|h|))/w}.
 \end{aligned}
$$
For $i\ge0$ condition on the fractional part of $2^w z$.
The floors are $y,3^iy+q$ with $y$ uniform on consecutive integers
and $0\le q<3^i$ fixed. Compare their first $\lfloor w/4\rfloor$
steps by the low bits, which cost exponentially little to make
uniform. The [[theory/models_computation/tao_power_rate/L15409_permanent_disagreement_at_all_shifts/trits|integral exit bound]]
with initial gap $i$, normalized square root at most one and
distance $O(1+i)$ gives failure $O((1+i)/\sqrt w)$. On success
the two count factors cancel $\beta^i$. Interchange the scales
for negative $i$. For the second inequality use a translation of
size at most $1+2^w|h|$ and the translation bound there.

## Integrated tests at a deterministic date

Take $B$ large, $0\le d\le5B^{0.61}$ integral and $K$ integral.
Set $b'=2^{-B}3^{-d}K$, $x_1=x$, $x_2=3^d x+K$ and
$d_1=0,d_2=d$. For an even $n=(B-B^{0.96})/\gamma+O(1)$ use
$$
 \mathcal H_i(j,z)=
 \alpha_i^n\beta_i^j F_{i,B-n+\theta(d_i+j)}(z).
$$
For two marks with the indicated phases,
$$
 \begin{aligned}
 &\langle F_{1,B}(z) F_{2,B+\theta d}(z+b')\rangle_J\\
 &\quad=\mathbb E_{\rm fair}
  \langle\mathcal H_1(J_n(x_1),z)
   \mathcal H_2(J_n(x_2),z+b')\rangle_J+O(B^{-0.1}).
 \end{aligned}
$$
First replace the upper floor by $3^d\lfloor2^Bz\rfloor+K$.
Conditional on the lower fractional part this costs
$O(\sqrt{(1+d)/B})$ by the translation bound and the odd slope
of the upper integer. Use a uniform lower integer at endpoint
cost. Apply the [[theory/models_computation/tao_power_rate/L15409_permanent_disagreement_at_all_shifts/restart|prefix comparison]]
to date $n$ on $2^B J$, retaining phases by keeping the counts
at each delay. Cut at any centered count exceeding $B^{0.51}$
in magnitude. This loses less than every inverse power by a union
bound on binomial tails. The remaining log lengths through the
cut are at least $B^{0.96}/2$ and the spread is at most $6B^{0.61}$.
For this spread use erasure directly with $\rho=0.9$ and delay a
quarter of the smaller log length. The sum of errors is again
smaller than every inverse power.

At $n$ impose $U_i\le B^{14}$ at cost $O(B^{-12})$. Sample a
point in the lower real interval including its offset using the
same $z$ as in the integral, then condition on its fractional part.
Its floor gives the integer experiment up to endpoint error.
Removing the offsets and rounding changes both sites by fixed
integers of size $O((1+B^{14})3^{|D_n|})$. The old sites have
odd slopes in that floor. Comparing through one quarter of the
smaller log length costs
$O(\sqrt{(1+B^{0.61}+\log B)/B^{0.96}})$ by the translation bound.
All comparisons are above the finite exceptional sets. This
proves the display.

## Replacing the counts

In this integrated comparison we may replace the two fair counts
by independent $\operatorname{Bin}(n,1/2)$ variables in either
of the following cases.

* If $d/\sqrt B\to\infty$ the error is $o(1)$.
* If $d=0$, average over $K$ independent of the starting fair bits
  with $|K|\le2^{B-j}+1$ and point masses $O(2^{j-B})$, where
  $B^{0.98}\le j\le B/4$. The averaged absolute error is
  $O(\sqrt{j/B}+B^{-0.01})$.

Write $Q_t$ for moves and $A_t$ for active dates. We need
$$
 \max_{t\le n}|Q_t-A_t/2|=O(B^{0.90})
 \quad\text{outside probability }O(B^{-0.1}).
$$
Here are the parameters and estimates in the block argument of
[[theory/models_computation/tao_power_rate/L15406_growth_of_the_affine_coalescence_metric/_proof|L15406, part 4]].
Begin after $\lceil B^{0.70}\rceil$ dates. On the good prefix
counts the gap $g$ is at most one eighth of the elapsed time $t$.
Impose all prefix offsets at most $B^{14}$ at cost $O(B^{-12})$
up to a constant by summing their means. For fixed counts and
order the ordered intercept lies in an interval of length
$O(B^{14}3^g)$ and each value has joint mass $O(B^{14}3^{-g})$.
Indeed it fixes the upper word numerator modulo $3^g$ since
the upper row has at least $g$ actual odd steps on these counts.
The upper numerator lies in $[0,2^tB^{14}]$ and determines the
word at fixed count.

Take block length $k=\lceil B^{1/4}\rceil$. When $g\ge2k$,
averaging the possible intercepts over $3^g$ consecutive integers
gives independent uniform rows modulo $2^k$ within $2^k3^{-g}$.
Thus the chance of a block with move fraction differing from
$1/2$ by over $B^{-0.1}$ is bounded, after covering the allowed
intercepts and summing over dates and counts, by a polynomial times
$2\exp(-2kB^{-0.2})+2^k3^{-2k}$. For the smaller gaps the expected
number of active dates is $O(k\sqrt B)$ by the simple walk atom
bound through $n$ moves and the summed mean waits at nonzero
levels. At zero only departures are active. Scan one date at a
time on small gaps and by whole blocks otherwise. Allow one
incomplete block and use Markov's inequality for the small gaps.
This proves the displayed bound.

In the first case there is no tie through $n$ outside probability
$O(B/d^2)$ by the martingale maximal inequality. Thus $A_n=n$
there. In the second put $a=\lfloor(B-j)/\gamma\rfloor$. We claim
$A_a\ge a-B^{0.90}$ outside probability $O(B^{-0.1})$. On every
subinterval of length $\ell$ impose centered counts at most
$C_0\sqrt{\ell\log B}$ in magnitude and offsets at most $B^{14}$,
and impose prefix deviations at most $B^{0.51}$. Binomial tails
and first moments cost $O(B^{-2})$ for large $C_0$. The number
of departures from zero is at most $B^{0.7}$ outside probability
$O(B^{-0.2})$ by the mean distance bound for $K$.

Use the first backward code of L15406, part 5, with common input
held fixed. At $a$ the signed intercept
$T^a x_2-3^{D_a}T^a x_1$ has denominator dividing $3^{(-D_a)_+}$
and magnitude at most $2^{O(B^{0.51})}$ by the word formula
and the bound on $K$. Sending this intercept and $D_a$ costs
$O(B^{0.51})$ bits. Endpoints and counts of the active blocks cost
$O(B^{0.7}\log B)$ bits. Each such block of length $\ell$ and
second count $l$ needs at most $\max(0,\ell-\theta l)+O(\log B)$
further bits by recovery of the second numerator modulo $3^l$.
Cauchy–Schwarz bounds the sum of count errors over the blocks by
$O(B^{0.85}\sqrt{\log B})$. Hence at most
$$
 2^{\gamma(a-B^{0.90})+O(B^{0.85}\sqrt{\log B})}
$$
values of $K$ on good records can violate the active time claim.
The maximum atom assumption proves it by averaging.

A tie between $a$ and $n$ now requires a zero of the sign walk in
$[a/2-O(B^{0.90}),n/2+O(B^{0.90})]$, outside the stated errors.
Its cost is $O(\sqrt{j/B})$ by the maximum atom at the left
endpoint and the expected maximum absolute increment $O(\sqrt j)$
over this interval. With no such tie the remaining dates are active.

Consequently $|Q_n-n/2|=O(B^{0.90})$ within the claimed budgets.
Using independent simple walks $S,H$ at moves and holds respectively
gives centered counts
$$
 (H_{n-Q_n}-S_{Q_n})/2,\qquad (H_{n-Q_n}+S_{Q_n})/2 .
$$
Let fresh independent coins choose the walk at each date instead.
The two signs at that date are then independent fair signs and
the new move count also lies within $O(B^{0.90})$ of $n/2$ except
with exponentially small tail in a power of $B$. On either walk
all values in that window are within $B^{0.46}$ of the central
value outside probability smaller than any inverse power by
binomial tails. This uses no conditioning on $Q_n$. The scale
change estimate above costs $O(B^{0.46-0.48})$ in the integral
for each changed count since all typical heights are at least
$B^{0.96}/2$. Precisely the factor $\beta_i^j$ in $\mathcal H_i$
compensates the change of scale. This proves both replacements.

## Short prefixes of the real argument

For centered $f$ use $U_B=\mathbf1_J F_B$ on $\mathbb R$.
For **integral** $j\ge1$ let $\mathcal P_j^u$ average on the cells
$[u+a2^{-j},u+(a+1)2^{-j})$, $a\in\mathbb Z$. Then
$$
 \begin{aligned}
 V_B(j)&=\int_0^1\|\mathcal P_j^u U_B\|_2^2\,du\\
 &=\int_{\mathbb R}2^j(1-2^j|v|)_+
   \int_{\mathbb R} U_B(z)\overline{U_B(z+v)}\,dz\,dv .
 \end{aligned}
$$
The second identity counts offsets placing two points in one
cell. The first gives monotonicity by nesting for each $u$.
For $1\le j\le B/8$ we will show
$$
 V_B(2j)-V_B(j)\ll\sqrt{j/B}+j^{-0.009}.
$$
First take $B^{0.98}\le j\le B/4$. Draw $v$ from the triangular
density in the display and set $K=\lfloor2^B v\rfloor$.
Ignoring the shifted boundary of $J$ costs $O(2^{-j})$.
Replacing $v$ by $2^{-B}K$ in the second argument costs
$O(B^{-1/2})$ by the translation estimate. Apply the second
count replacement to $f,\overline f$. Typical terminal heights
are $B^{0.96}+O(B^{0.51})$, so we may suppress the terminal
translation at cost $O(B^{-0.48})$ by the same estimate. Hence
$$
 V_B(j)=
 \int_J\left|\mathbb E[\alpha^n\beta^{K_n}
       F_{B-n+\theta K_n}(z)]\right|^2 dz
 +O(\sqrt{j/B}+B^{-0.01}) .
$$
The main term is independent of $j$. This gives the desired
difference estimate for $B^{0.98}\le j\le B/8$.

Otherwise take large $j$ and $q=j^{1/0.98}<B$. On each full cell
at rank $2j$ inside $J$, use the one-step comparison until the
height first falls to $w\le q$. Its value belongs to $(q-1,q]$.
The law of $w$ and of the accumulated phase $\chi$ on the fair
walk is independent of the cell and its offset. The log length
stays above $q-1-2j$, so the sum of errors in the mean of a cell
is $O(j^{-2})$ by unit occupation with a sufficiently high power.
Allowing the two boundary cells gives
$$
 \|\mathcal P_{2j}^u U_B-
      \mathbb E[\chi\mathcal P_{2j}^u U_w]\|_2\ll_J j^{-2}+2^{-j}.
$$
Apply $1-\mathcal P_j^u$, then Jensen's inequality and the
Pythagorean identity. After averaging in $u$,
$$
 V_B(2j)-V_B(j)\le
 \mathbb E[V_w(2j)-V_w(j)]+O_J(j^{-2}).
$$
Here $w^{0.98}\le j\le w/8$ for large $j$, so the first case
applies, with $\sqrt{j/w}\ll j^{-1/98}$. Increase the constant
for bounded $j$. For each fixed $j$ we have $V_B(j)\to0$ by
the mean on intervals and bounded convergence. Sum over doublings
from fixed large $j_0$ to the first rank at least $j=o(B)$. The
sum of the growing errors is $O(\sqrt{(j+j_0)/B})$ and of the
decreasing errors $O(j_0^{-0.009})$. Use monotonicity, then
$j_0\to\infty$, to get $V_B(j)\to0$ at every such rank.

To remove the projection take $j=\lfloor B^{0.96}-B^{0.80}\rfloor$.
Iterate the one-step comparison on each full rank $j$ cell for
$n$ dates. Cutting on count deviations above $B^{0.51}$ loses
less than any inverse power. The log length stays above
$B^{0.80}/2$ and ends below $2B^{0.80}$ there. Thus uniformly
in the offset, allowing boundary cells as before,
$$
 \mathcal P_j^u U_B=
 \mathbb E[\alpha^n\beta^{K_n}\mathcal P_j^u U_{B-n+\theta K_n}]
 +o_{L^2}(1).
$$
For typical terminal heights $w$ the integrated squared deviation
of $U_w$ from its projection is at most the double integral of
squared differences in common cells divided by their length.
Majorize by all $|v|\le2^{-j}$ and use boundedness and the
translation estimate, with $\log(1+2^w|v|)\le1+2B^{0.80}$.
The resulting bound tends to zero uniformly in $u$, including
$O(2^{-j})$ from the boundary. Remove the projection on the right,
integrate the squared norm in $u$ and use the limit of $V_B(j)$.
We have proved
$$
 \left\|\mathbb E[\alpha^n\beta^{K_n} F_{B-n+\theta K_n}]
 \right\|_{L^2(J)}\longrightarrow0 .
$$

For the first range of $\Xi$, take $d\ge0$ and round $b$ to
$K/(2^B3^d)$ with $B=w$, using the translation estimate. Apply
the integrated comparison and the first count replacement.
Independence gives the product of the mean functions. Use the
last limit on the first row and boundedness on the second.
For negative $d$ interchange the rows and translate $J$. The new
base height $B+\theta d$ is asymptotic to $B$, so the constant
five in the comparison suffices. This proves the separated
scales claim.

## Shifts comparable with the sampling length

First, for every centered $f$ above, writing $e_*(x)=\exp(2\pi i x)$,
$$
 \sup_{\xi\in\mathbb R}
 \left|\int_J F_w(v)e_*(\xi v)\,dv\right|\longrightarrow0.
$$
For bounded frequencies approximate exponentials by step functions.
For fixed $q=2^a3^b$ with integral exponents,
$F_w(qv)=\alpha^a\beta^{-b}F_w(v)+o_{L^1(J)}(1)$. For threes
this follows by the scale change estimate. For a factor two use
$f(2y)=\alpha f(y)$ for large $y$. The cost of comparing $2y$
and $2y+1$ is bounded by twice the corresponding full interval
average for a unit translation, which tends to zero. Inverse
factors follow by changing variables.

By irrationality take $M$ distinct such $q$ within $\epsilon$
of one. Substitute and change variables to bound the modulus of
the integral by
$$
 \int_J\left|M^{-1}\sum_q\chi_q e_*(\xi v/q)\right|dv
   +O_J(\epsilon)+o(1)
$$
with unimodular $\chi_q$. As $|\xi|\to\infty$ the squared $L^2(J)$
norm of the sum with its normalization tends to $|J|/M$ because
every cross term tends to zero. Use Cauchy–Schwarz and arbitrary
$\epsilon,M$.

For $|b|$ bounded away from zero this implies
$$
 \sup_{d\in\mathbb Z,b}\int_{-1}^0|\Xi(R+s,d,b)|\,ds\to0
 \qquad(R\to\infty).
$$
Indeed with $r=2^s$, $v=rz$, the inner integral becomes
$r^{-1}\int_{rJ}F_R(v)G_{R+\theta d}(v+rb)\,dv$. Partition
$[1/2,1]$ into intervals of length at most $\epsilon$. Freeze
$rJ$ at $J'$ in each at cost $O_J(\epsilon)$. Restrict the second
function to a fixed compact interval containing all arguments
and extend by zero, calling it $V$. For $U=\mathbf1_{J'}F_R$
Plancherel gives
$$
 \int_{\mathbb R}\left|\int_{\mathbb R}U(v)V(v+t)\,dv\right|^2dt
 \le\|\widehat U\|_\infty^2\|V\|_2^2=o(1).
$$
Use $t=rb$, Cauchy–Schwarz and then $\epsilon\downarrow0$.

Finally round the macroscopic shift to $b'=K2^{-B}$ as before.
Compare rows $x,x+K$ on $2^B J$ until first-row height
$w_1=B-t+\theta J_t(x)$ first reaches $R$ or below, or until
$|D|\ge w_1^{0.58}$ if earlier. Here $R$ is large and fixed.
Both heights through the stop are at least $R-O(R^{0.58})$ and
the spread is at most $w_1^{0.58}+O(1)$. The integrated comparison
at this stop, now summing errors by unit occupation, bounds
$|\Xi(B,0,b)|$ by
$$
 \mathbb E|\Xi(w_1,D,b')|+o_R(1)+o_B(1),
$$
where the first error tends to zero uniformly for $B>R$ as $R$
increases. Indeed both offsets may be bounded by $w_1^{20}$
outside probability $O(R^{-4})$. On $w_1\in[l,l+1)$ the other
height ranges over length $O(1+l^{0.58})$. Use the weighted
occupation bound and sum $O((1+l^{0.58})l^{-10})$.
The terminal floor comparison costs
$O(\sqrt{(w_1^{0.58}+\log w_1)/w_1})$ and prefix phases have
modulus one.

On the gap stop the expectation is $o_R(1)$ by separated scales.
On the height stop $w_1=R+s$ with $-1<s\le0$. Discard
$|D|>M\sqrt R$ at cost tending to zero as $R$ and then $M$
increase, again by separated scales and a diagonal subsequence.
Otherwise round $D$ to a multiple of $\lceil\epsilon\sqrt R\rceil$.
The absolute value changes by $O(\epsilon+R^{-1/2})$ by the
scale change estimate since its phase has modulus one.

The retained law of $s$, without renormalizing, is dominated by
the first-entry law for the unrestricted first row. For fixed $R$
its limiting upper mass on any interval $D_0\subset[-1,0]$ is
at most $C|D_0|$ with absolute $C$. In fact set $H=B-R$.
A crossing with $k$ ones must have $t=\lceil H+\theta k\rceil$.
For $k\le10H$ the binomial point bound at this pair is
$$
 O\left(H^{-1/2}
       \exp(-c(k-H/(2\gamma))^2/H)\right),
$$
and the remaining sum is exponentially small since
$k-t/2=\gamma k-H/2+O(1)$. In each block of $\lfloor\sqrt H\rfloor$
successive $k$ the proportion with
$H+\theta k-\lceil H+\theta k\rceil\in D_0$ is at most
$|D_0|+o(1)$ uniformly. Indeed geometric summation gives uniform
decay of every fixed nonzero Fourier coefficient for the irrational
rotation, and continuous majorants give the interval bound.
Complete partial blocks and sum the Gaussian envelope.

There are $O(1+M/\epsilon)$ rounded representatives. Bound the
remaining integrand by the sum over these representatives.
For fixed $R,M,\epsilon$ each $\Xi(R+s,d,b')$ is continuous in
$(s,b')$ by bounded convergence off finitely many floor boundaries.
Pass to subsequences on which $b'$ converges. Upper sums and the
interval estimate control the limiting expectation by $C$ times
the corresponding sum of Lebesgue integrals of the moduli.
The band estimate makes this tend to zero as $R\to\infty$ for
fixed $M,\epsilon$. Let $\epsilon$ decrease to zero and $M$
increase to infinity.
