---
name: theory/models_computation/tao_power_rate/L16104_short_intervals_for_marks_with_sparse_defects/_proof
desc: |
  Compare successive smoothing scales by keeping the near
  resonances in a single quadratic estimate. For the converse
  collect strict arrivals whose target phases fit in one interval.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16104_short_intervals_for_marks_with_sparse_defects/_proof

***

Use the [card](_index.md) conventions and write $e(u)=\exp(2\pi i u)$.
The dyadic defect fractions are $O(2^{-\epsilon j})$ on
$[2^j,2^{j+1})$. Their square roots are summable, so L13806
gives a limiting distribution for every such mark, which has
countable range. Its mean is $d(g)$. Constants below may depend
on the fixed parameters.

## 1. The scale of the rotation

Write $a=\pi^2/(2\gamma^3)$ and
$\zeta=10^{-4}\epsilon$. In the three upper regimes we can
suppose $K$ between fixed positive powers of $h$ by increasing
small $K$ to $h^{\beta_0}$ with fixed $0<\beta_0<b$.
Then $K\le h^b$ eventually. Uniformly for $T_0\ge1$,
$$
 \sum_{1\le k\le T_0}\exp(-ah\|k\theta\|^2/3)
 \le \nu K^\epsilon\left(T_0/K+\sqrt{T_0/K}\right),            \tag{1}
$$
where $\nu=o(1)$ and $\nu\ll h^{-c}$ for some $c>0$
in the strict power range. Also, for any fixed $C_0$,
$$
 \|k\theta\|\le C_0\sqrt{(\ln K)/h},\quad k\ne0
       \quad\Longrightarrow\quad |k|\ge K^{0.7}.             \tag{2}
$$

Indeed $t\ge1$ by the pigeonhole principle. For $\tau>t$
we have $\|q\theta\|\ge c_\tau q^{-\tau}$. The number
of $1\le k\le T_0$ with $\|k\theta\|\le L$ is
$$
 \ll T_0 L+(T_0^\tau L/c_\tau)^{1/(1+\tau)} .
$$
For $L\le1/2$ use the lattice $(k,k\theta-m)$ in the
symmetric rectangle of half-widths $T_0,L$. If it contains
two independent vectors, triangulate the convex hull using
all points, inserting any remaining edge or interior points
by subdivision. Each triangle has area at least $1/2$ by
the determinant and their number is at least the point
count minus two. On a single line count positive multiples
of its primitive vector with first coordinate $q$ by
$\min(T_0/q,Lq^\tau/c_\tau)$. For $L>1/2$ the first
term suffices directly.

Summing shells $j\le\sqrt h\|k\theta\|<j+1$ against
$\exp(-aj^2/3)$ replaces $L$ by $1/\sqrt h$ in this bound.
The powers of $T_0$ lie between $1/2$ and one, so it
suffices to divide by $K^\epsilon$ at $T_0=K$. The ratios
are
$$
 K^{1-\epsilon}/\sqrt h,\qquad
 \left(K^{\tau(1-\epsilon)-\epsilon}/(c_\tau\sqrt h)\right)^{1/(1+\tau)} .
$$
Choose $\tau$ sufficiently near $t$ in the strict power
range, or between $t$ and $1/(1-\epsilon)$ in the third
regime. In the convergent equality case use $\tau=t$
and arbitrarily large $c_\tau$, discarding finitely many
primitive denominators. These lines matter only for $L$
bounded away from zero and cost $O_{c_\tau}(T_0 e^{-c'h})$.
Let $c_\tau$ grow after taking the limit. This proves (1).
For (2) use $\tau>t$ close to $t$ and
$$
 \frac{\max(1-\epsilon,t(1-\epsilon)-\epsilon)}{t}
     \ge (1-\epsilon)^2>0.80.
$$
Both bounds persist on replacing $K$ by smaller resolutions
between fixed positive powers of $h$, with the same $\nu$
in (1), since $\epsilon<1/2$.

## 2. Renewal through the large scales

Use smooth nonnegative probability kernels $w$ supported on
$[-C_0/K,C_0/K]$, with
$$
 \|w\|_\infty+\|w'\|_1\ll K,\qquad
 \|w^{(j)}\|_1\ll_j K^j(\ln K)^{C_j}.
$$
For qualitative limits take $C_j=0$ and allow constants
depending on a fixed smoothing tolerance. Log powers in
the quantitative case can always be absorbed into a smaller
power saving. Define
$$
 f(u)=\int w(v)g(\lceil2^{u+v}\rceil)\,dv,\qquad
 Pf(u)=\tfrac12(f(u-1)+f(u+\theta-1)).
$$
At fixed $w,g$, $f(u)\to d(g)$ by partial summation.
Let $r=1.001\log K$, $Y=2^r$, $\epsilon_1=\epsilon-3\zeta$.
We shall use the same cutoff for kernels with resolution
$D=K$ and $D=K'=K^{0.997}$, using the corresponding
bounds above with $D$ in place of $K$.

For $u\ge r$, any fixed $B>1$, and either resolution,
$$
 |f(u)-Pf(u)|\ll_B(u-\log D)^{-B}+L(u),                       \tag{3}
$$
where $L\ge0$ is smooth and for $q=r+l$, integer $l\ge0$,
$$
 \int_q^{q+1}L\ll2^{-\epsilon_1 q},\qquad
 \sup_{[q,q+1]}L\ll\min(1,D2^{-\epsilon_1 q}),\qquad
 \|L^{(j)}\|_\infty\ll_j D^j.
$$
To verify this, the physical weight at $x$ is
$w(\log x-u)/(x\ln 2)$ with supremum and total variation
$O(D2^{-u})$ and support length $O(2^u/D)$. Replacing
ceil cells by values at integers costs $O(D2^{-u})$ by
variation. Replace $g(x)$ by $g(Tx)$, charging defects.
The even branch gives half the weight at $u-1$. On the
odd branch, $y=(3x+1)/2$ runs through class two modulo three.
Ignoring the half-unit translation costs $O(D2^{-u})$,
leaving the weight at $u+\theta-1$ times $3/2$ on that
class. To remove the class, replace $g(y)$ by $g(T^m y)$
for $m=\lfloor\zeta(u-\log D)/10\rfloor$, again charging
defects. Use L13897 at step one and modulus three on
prefixes of the support of length at least
$2^{(u-\log D)/2}$. Shorter prefixes cost their length.
Partial summation gives the first error in (3).

In $[q,q+1]$ the exceptional sites $z$ in the original
or shifted weight lie in $[2^{q-3},2^{q+4}]$ for large $K$,
and meet a defect within $M=\lceil\zeta(q+2)/10\rceil$
steps. At most
$O(2^M(2^{q+4+M})^{1-\epsilon})\ll2^{(1-\epsilon_1)q}$
do so since there are at most two predecessors per step.
For each such $z$ use smooth bumps at $\log z$ and
$\log z-(\theta-1)$ of width $O(1/D)$ and height
$O(D2^{-q})$, equal to a sufficiently large constant
multiple of that height throughout the possible support.
Take rescalings of a fixed smooth bump, with a further
cutoff equal to one on $[q,q+1]$ and zero outside
$[q-1,q+2]$. Their sum over $q$ gives (3), by the
exception count for the integral, and also counting all
integers in the bump window for the supremum and derivatives.

The sum of expected visits of the walk $n-\theta J_n$
on fair bits to any unit interval is uniformly bounded.
After the first hit a return $l$ steps later requires
$l-\theta J_l\le1$ for a fresh walk, exponentially unlikely
for large $l$. For any bounded $B$ supported on a fixed
compact interval, as $x\to\infty$,
$$
 \sum_{n\ge0}P^n B(x)=
 \sum_{j,m\in\mathbb Z}W_x(j)B(x+j\theta-m)
 +O(\|B\|_\infty/\sqrt x),
\quad
 W_x(j)=\sqrt{\frac{2\gamma}{\pi x}}
        \exp\left(-2\gamma^3(j-x/(2\gamma))^2/x\right).       \tag{4}
$$
Indeed for bounded $u=x+j\theta-n$ and
$z=(j-x/(2\gamma))/\sqrt x$,
$n=x/\gamma+\theta z\sqrt x-u$ and
$j-n/2=\gamma z\sqrt x+u/2$. Stirling gives
$2^{-n}\binom nj=W_x(j)(1+O((1+|z|^3)/\sqrt x))$ for
$|z|\le x^{1/12}$. There are boundedly many $n$ per $j$.
The remaining terms are exponentially small in a power of
$x$ by binomial tails for $n\asymp x$ and exponentially
small in $n$ for $n$ much larger. Smaller $n<x-O(1)$
cannot contribute.

For smooth $B$ the main term is $\sum_k M_k(x)\widehat B(k)$,
with $\widehat B(k)=\int B(u)e(-ku)\,du$ and
$$
 M_k(x)=\gamma^{-1}\sum_{m\in\mathbb Z}
  e^{-ax(k\theta-m)^2}e(kx+(k\theta-m)x/(2\gamma)).
$$
This follows by the Fourier series of the periodized $B$
and Poisson summation of the Gaussian (or periodizing the
modulated Gaussian and integrating its Fourier coefficients).
Thus $M_0=1/\gamma+O(e^{-ax})$, $|M_k|\ll e^{-ax\|k\theta\|^2}$,
and for $x\ge h/3$ the sum of $|M_k|$ over $1\le k\le T_0$
is bounded by a constant times the right side of (1).

Let $\chi$ rise smoothly from zero on $(-\infty,0]$ to one
on $[1,\infty)$. Set $F(u)=f(r+u)$ and
$B=\chi PF-P(\chi F)$, of fixed compact support. For
$x\ge h-r-1$ and every prescribed $A>0$,
$$
 f(r+x)=\sum_{j,m}W_x(j) B(x+j\theta-m)
             +O_A((\ln K)^{-A}),\qquad
 d(g)=\widehat B(0)/\gamma+O_A((\ln K)^{-A}).                  \tag{5}
$$
In fact telescope $(I-P)(\chi F)=B+\chi(I-P)F$.
The final iterate vanishes in the limit by drift. The
first error in (3) sums to $O_B((r-\log D)^{1-B})$
by bounded occupation. Split $\chi(u)L(r+u)$ by a smooth
unit partition centered at integers $l\ge0$, with bounded
overlap and bounded derivatives of every fixed order. For
$l>h/2$ use the exponentially small suprema. Otherwise
apply (4) at $x-l\ge h/3$. The total Gaussian error is
$O((1+\ln K)/\sqrt h)$ by the supremum bounds. For
$|k|\le K^{1+\zeta}$ the transform of a piece is bounded
by its integral, so the main terms total
$O(K^{\epsilon+\zeta}2^{-\epsilon_1 r})$ by (1), power
small since $1.001\epsilon_1>\epsilon+\zeta$. Frequencies
beyond this cutoff cost $O_N(hK^{-N})$ for any $N$
by repeated integration by parts. The same tail estimate
applies to $B$, since differentiation of the convolution
defining $f$ costs the derivative norms of $w$. This proves
the first formula. Send $x\to\infty$ at fixed $h,K,w,g$
to obtain the second by dominated convergence in the
Fourier series and irrationality of $\theta$.

## 3. The two positive measures at the cutoff

For each shift $a_0=-1,\theta-1$ put
$\phi(z)=|\chi(z-a_0)-\chi(z)|$, smooth since the sign
is fixed. With $z=x+j\theta-m+a_0$ define
$$
 \begin{aligned}
 Q(V)&=\sum_{j,m}W_x(j)\phi(z)\int w(v)V(\lceil Y2^{z+v}\rceil)\,dv,\\
 U(V)&=\gamma^{-1}\int\phi(z)\int w(v)V(\lceil Y2^{z+v}\rceil)\,dv\,dz.
 \end{aligned}
$$
Then (5) expresses $f(r+x)-d(g)$ up to the stated errors
as half the signed sum of $(Q-U)(g)$ for the two shifts.
In either measure use $z+v$ for the continuous log coordinate.

For intervals $I$ of length $L\le1$ in this coordinate,
$$
 \begin{aligned}
 (Q+U)(I)&\ll (1+\nu D^\epsilon)L,\\
 (Q+U)(I)&\ll L+\nu D^{\epsilon-1/2}\sqrt L
                      &&(L\ge1/D).
 \end{aligned}                                                \tag{6}
$$
Here and below in quantitative estimates $\nu$ may absorb
fixed powers of $\ln K$ while remaining power small.
For the first line use the density test $\phi(z)w(t'-z)$
at a point $t'$. Its Fourier coefficients are
$O((1+|k|/D)^{-2})$ up to the allowed logarithms. For
the second majorize the $O(1/D)$ enlargement of $I$ by a
smooth bump with coefficients $O(L(1+|k|L)^{-2})$ and
use $\int w=1$. In both cases sum (1) up to the indicated
frequency scale and dyadically above it. For the second
use $1/(DL)\le1/\sqrt{DL}$. This second bound holds
also for an arc of length $L$ under $x+j\theta$ modulo
one with weights $W_x(j)$ or with twice their variance
and unchanged center and integral. Periodize the same
bump, observing that the larger variance decreases the
absolute Fourier majorants.

For bounded $|V|\le1$ the nonzero terms of $(Q-U)(V)$
through $|k|\le K^{1+\zeta}$ have the representation
$$
 \frac1Y\sum_{n\asymp Y} V(n)\sum_k M_k(x)a_k(n)e(-k\log n),
 \qquad \|a_k\|_\infty+\operatorname{Var}(a_k)\ll 1 .          \tag{7}
$$
The zero discrepancy and the omitted tail are smaller
than every inverse power of $K$ by Section 2. To see
(7) integrate the cells $Y2^{z+v}=n-u$, $0\le u<1$.
Apart from a constant unit factor the coefficient is the
integral against $w(v)\,dv\,du$ of
$$
 \frac{Y\phi(\log((n-u)/Y)-v)}{(n-u)\ln 2}
                 e(kv-k\log(1-u/n)).
$$
The supremum plus variation in $n$ is $O(1+|k|/Y)$ by
differentiation. For a difference of kernels of integral
one at $K,K'$ this bound improves to
$O(m_k)$ with $m_k=\min(1,|k|/K')$, by subtracting the
integrand at $v=0$. Its $v$ derivative costs $O(1+|k|)$
in the same norm.

Put $d=\lfloor0.55\log K\rfloor$, $P_0=2^d$. The discrepancy
on every test of the first $d$ parity bits is power small.
Indeed such tests are periodic modulo $P_0$ since shifting
by $2^d$ preserves the word and shifts the endpoint by
$3^{J_d}$. On any interval of $n\asymp Y$ the sum over
these classes of squared phase sums for $e(-k\log n)$ is
$$
 \ll Y+Y^2(1+\ln Y)/(|k|P_0).
$$
Expand in positive gaps $l$ divisible by $P_0$. The first
integer is unrestricted on an interval. The phase difference
has monotone derivative of size $\asymp |k|l/Y^2=o(1)$.
A monotone derivative of absolute value between $\lambda$
and $1/2$ bounds the exponential sum by $O(1/\lambda)$.
Indeed write each term as its difference with the next divided by
one minus the exponential of the increment. The reciprocal
has supremum and total variation $O(1/\lambda)$ by the
cotangent formula. Sum over gaps. Cauchy–Schwarz over
classes and partial summation now cost, per $|M_k|$,
$$
 O\left(\sqrt{P_0/Y}+\sqrt{(1+\ln Y)/|k|}\right).
$$
By (1) the sum of $|M_k|$ up to the cutoff is
$O(K^{\epsilon+\zeta})$, and that of $|M_k|/\sqrt{|k|}$
is $O((1+\ln K)K^{\epsilon-1/2+\zeta/2})$ by dyadic grouping.
Since $P_0/Y\le K^{-0.451}$, this proves the comparison.
Under $U$ a parity event costs at most a constant times its
fair probability by covering the support with full periods,
each containing every word once (each successive bit toggles
upon adding the previous period). Under $Q$ this holds up
to one power saving for the entire event.

## 4. Meeting a defect

For a target $z$ let $A_z^s$ consist of starts reaching $z$
at some date $i$ with every earlier site $b$ steps before
arrival exceeding $2^{sb}z$. Include $i=0$. The date is unique.
Writing $J=J_i(n)$ for the odd count and $U_i$ for the offset,
$$
 z=3^J2^{-i}n+U_i,\qquad
 0\le U_i\le M_s=\frac1{3(2^s-1)} .
$$
Indeed if the last $b$ steps contain $k_b$ odd departures,
strictness forces $3^{k_b}2^{-b}<2^{-sb}$. The departure
$b$ steps from the end, when odd, contributes
$3^{k_b-1}2^{-b}$. For $s_0=1/16$ write $A_z=A_z^{s_0}$,
so $M_{s_0}<8$.

We use the following input from
`paper/parts/p04_backward_tree/first_arrivals_uniform.tex`,
“Strict arrival and its offset”, specifically
`strict_bands_rows`, `strict_bands_measure`, and
`strict_bands_convolution`. For $A_z$ let $D_i^I(J)$
count starts at $(i,J)$ with $U_i\in I$, each of weight
$3^J2^{-i}$. For interval width $0<w=|I|\le1$ and
$m\ge\max(1,24\log(1/w))$, uniformly in $z,I$,
$$
 \|D_m^I\|_1\ll w(1+\log(1/w)),\qquad
 \|D_{m+1}^I-p_1*D_m^I\|_1\ll w m^{-2},                     \tag{R}
$$
with $p_1$ the fair law on zero and one. The first bound
uses convergence to the offset measure at the same cutoff.

For $z\ge20$, $n\asymp Y$ in $A_z$, we have
$i-\theta J=\log(Y/z)+O(1)$. Set
$m=\lceil24(1+\log(1/w))\rceil$. For $i\ge m$
iterate (R). Each atom of the starting row and the later
errors contributes at most a constant times its absolute
mass to this strip over all dates by bounded walk occupation.
Undoing weights costs $O(Y/z)$. For $i<m$ each date allows
boundedly many counts, each giving an interval of length
$O(wY/z)$ in $n$. Thus the number for a given $I$ is
$$
 \ll (1+\log(1/w))(1+wY/z).                                  \tag{8}
$$
Taking unit intervals to cover the offset gives
$\#(A_z\cap[1,N])\ll N/z$ by summing dyadic shells since
$n\ge z$. This argument is independent of the choice of $Y$.

For $z\ge D^{0.3}$ we deduce
$$
 \begin{aligned}
 (Q+U)(A_z)&\ll(1+\nu D^\epsilon)/z,\\
 (Q+U)(A_z)&\ll (1+\log^+(D/z))
       (1/z+\nu D^{\epsilon-1/2}/\sqrt z).
 \end{aligned}                                                \tag{9}
$$
The first follows by (6) on cells of length $O(1/Y)$ and
the count just proved. It gives the second when $z\ge D$.
The continuous integral $U$ alone costs $O(1/z)$. For
$z<D$ under $Q$, rename the summation coordinate of Section 3
as $u=x+j\theta-m+a_0$. For $n=\lceil Y2^{u+v}\rceil$
in $A_z$ put $j'=j+J$. Since $i\le16\log(n/z)=O(\ln K)$,
$W_x(j)$ is bounded by a constant times the wider Gaussian
at $j'$, using $(\ln K)^2=o(x)$. The two expressions for
$\log n$ give
$$
 x+j'\theta+a_0\equiv
 \log(z/Y)+\log(1-U_i/z)+O(1/D)\pmod1 .
$$
Thus $j'$ must land in an arc of length $O(1/z)$.
For fixed $j'$ this congruence also confines $U_i$ to a
bounded number of intervals of length $O(z/D)$ common to
all $i,J$, by inversion on $0\le U_i\le8$. Subdivide and
apply (8) with $w=z/D$, costing
$O((1+\log(D/z))Y/D)$ starts. Each fixes $J$ and hence
$j$, permits boundedly many $m$, and has kernel mass
$O(D/Y)$ apart from the Gaussian. Now use the arc version
of (6) to prove (9).

Let $E$ be the set of changed sites for $g$. For $i\le d$
the relative offset on $n\asymp Y$ is $O(2^d/Y)$ since
$$
 2^i3^{-J_i} T^i n=n+\tfrac13
 \sum_{j<i,\ T^j n\ {\rm odd}}2^j3^{-J_j}.
$$
All sites thus exceed a constant times $K^{0.451}$. At a
hit $y=T^i n\in E$ choose the first minimizer $v$ of
$2^{v/16}T^v n$ up to $i$, and write
$z=T^v n$, $l=i-v$. Then $n\in A_z$ and $y\ge2^{-l/16}z$.
Classify $y\in[R,2R)$ with $R=D2^m$, integer $m$, and put
$L_m=L_0+0.01\epsilon|m|$.

Hits with $l>L_m$ cost $O_\epsilon(\exp(-cL_0))$ plus
a power saving in $K$. Indeed $i-\theta J_i$ must lie
within bounded distance of $\log(Y/R)$, and the last
$l$ steps have at least $15l/(16\theta)-O(1)$ odd
departures by the relative offset estimate. These two
necessary tests use only the first $d$ bits, so apply
the parity comparison to their whole union. At fixed
$m,l$ under fair bits, condition on the suffix count.
Independence and bounded occupation sum the prefix strip
probabilities over $v$ to $O(1)$. The suffix has an
exponential binomial tail because $15/(16\theta)>1/2$.
Sum over $l>L_m$ and then $m$.

For the other hits each $y$ permits $O(2^{L_m})$ possible
$z$, all at least $R2^{-L_m}$ since $T(n)\le2n$. Apply
(9) to those actually possible, using $O(R^{1-\epsilon})$
defects. For $m\ge0$ this costs
$O(2^{2L_m}(1+\nu D^\epsilon)R^{-\epsilon})$.
For $m<0$ it costs
$$
 O\left((1+L_m+|m|)2^{2L_m}
       (R^{-\epsilon}+\nu(R/D)^{1/2-\epsilon})\right).
$$
Here $R\gg D^{0.45}$, so the terms without $\nu$
sum to a power saving at fixed $L_0$. The terms with
$\nu$ sum to $O((1+L_0)2^{2L_0}\nu)$ by geometric decay
on either side. Take $L_0$ large after the main limit,
or a sufficiently large multiple of $\ln\ln K$ for an
error $O_A((\ln K)^{-A})$ when $\nu$ is power small.

## 5. Comparing the two resolutions

At resolution $K$ compare $w$ with $w'=w*b_{K'}$ for
$b_{K'}(u)=K'b_0(K'u)$ and fixed smooth probability bump
$b_0$ supported on $[-1,1]$. This gives the bounds of
Section 2 at $K'$ by differentiating the bump. Both use
the same $r$. In both $Q,U$ replace $g(n)$ by
$$
 V(n)=g(T^d n)\mathbf1_{\{|J_d-d/2|\le0.001d,\ U_d\le K^{0.001}\}}.
$$
Section 4 controls visits to $E$. The discarded words cost
a power saving by Section 3, the binomial tail, and the fair
expectation $\mathbb E U_d=d/4$ (the mean step multiplier
is one and the mean added offset $1/4$). Thus by (5) it
suffices to estimate (7) with the difference coefficients.

Discard $|M_k|<K^{-10}$ at power cost. By (2) the remaining
frequencies and their nonzero differences have absolute
value at least $K^{0.7}$, since their rotation errors are
$O(\sqrt{(\ln K)/h})$. Group retained integers by
$(J_d,T^d n)$. There are
$O((1+d)Y K^{-p})$ groups, $p=0.55(1-0.501\theta)>0.113$,
by the slope and offset bounds. Two members at gap $l$
satisfy
$$
 |l|\le K^{0.001}2^{(1-0.499\theta)d}\ll K^{0.117}.
$$
For fixed $l$, pair admissibility on the common interval
depends only on $n\bmod P_0$ since both offsets and counts
are periodic and equal counts give equal slopes.

By Cauchy–Schwarz the square of (7) is bounded by the group
count divided by $Y^2$ times the sum of squared frequency
sums over the members of each group, omitting the common
$g(T^d n)$ factor. Expand in $k,k'$ and gaps. For $k=k'$
the cost before that prefactor is
$$
 \ll\sum_k |M_k|^2 m_k^2 (Y+Y^2(1+d)/|k|).
$$
The zero gap costs $O(Y)$ per frequency apart from weights.
For other gaps the derivative on any progression of step
$P_0$ is monotone of size $\asymp |k l|P_0/Y^2=o(1)$.
Use the derivative estimate of Section 3, partial summation
for the two coefficients, and sum over at most $P_0$
progressions and then gaps. Since $m_k^2/|k|\le1/K'$,
the normalized diagonal cost is
$$
 \ll(1+d)^2 K^{-p+\epsilon+\zeta}(1+Y/K').
$$

For $k\ne k'$ let $\Delta=|k-k'|$ and
$F(u)=k'\log(u+l)-k\log u$. On the common interval the
second and third derivatives have constant signs and sizes
$\asymp\Delta/Y^2,\asymp\Delta/Y^3$, respectively,
since $|k'l|/Y=o(\Delta)$. The sum of $e(F(n))$ on
any interval there restricted to any set of residues
modulo $P_0$ is
$$
 \ll Y\left(P_0/Y+(1+\ln Y)/\Delta\right)^{1/2}.
$$
Indeed apply Cauchy–Schwarz over residues and expand as
in Section 3. For a positive gap $b'$ divisible by $P_0$
the difference $F(u+b')-F(u)$ has monotone derivative
of size $\asymp\Delta b'/Y^2=o(1)$, giving the estimate.
Partial summation inserts the coefficients at bounded cost.
The square root is $O(K^{-0.225})$. Summing over gaps and
the two frequencies by (1) gives normalized cost
$$
 \ll(1+d)K^{-p+0.117-0.225+2\epsilon+2\zeta}.
$$
Both costs save a power for $\epsilon\le0.105$, since
$Y/K'=K^{0.004}$. This proves that the two means differ
by $o(1)$, or $O_A((\ln K)^{-A})$ in the strict power case.

Iterate at resolutions $K,K^{0.997},K^{0.997^2},\ldots$
until $K^{1+\zeta}\le h^{1/(4(t+1))}$ for the current
resolution. There are boundedly many comparisons, with
all resolutions between fixed positive powers of $h$.
The support constants stay bounded and (1)–(2) persist.
At this last scale $\|k\theta\|\gg |k|^{-(t+1)}$ makes
all nonzero retained modes exponentially small in $\sqrt h$.
Apply (5) directly and truncate the Fourier series as in
Section 2. This proves convergence to $d(g)$ with the
asserted errors.

Split any qualifying integer interval into pieces of sizes
between $X/K$ and $3X/K$ by using as many groups of
$\lceil X/K\rceil$ as possible and distributing the remainder.
At a piece starting at $n_0$, use $u=\log(n_0-1)$.
The exact log weight is proportional to $2^v$ from zero to
the log of the ratio of the last site to $n_0-1$.
This support has length comparable to $1/K$. Smooth by a
probability bump of radius $\lambda/K$ at cost $O(\lambda)$
in first norm by variation. Take $\lambda=(\ln K)^{-A-1}$
in the quantitative case, or fixed and then tending to
zero otherwise. This gives the required derivative bounds
and $u-r\ge h-r-1$. For a factor $h^c$ in the strict
power case decrease $\epsilon$ slightly preserving
$\beta<b$. All uses of the defect count in Sections 2–4
are at cutoffs at least $K^{0.3}$ at the current resolution,
so the slack absorbs $h^c$ for sufficiently small $c$.
L13806 is used only for existence at each fixed mark.
Testing the indicators of subsets of labels proves the
total variation assertion.

## 6. Cost of a strict target

Choose $0<s\le s_0$ small. Uniformly for $y\ge2M_s+4$,
$$
 \#(A_y^s\cap[1,N])\ll_s N/y,\qquad
 \#\{n\le N:\mathbf1_{A_y^s}(n)\ne\mathbf1_{A_y^s}(Tn)\}
       \ll_s(N/y)^\sigma                                      \tag{10}
$$
for some $0<\sigma<1-\epsilon$. There are no defects below $y/2$.

First bound defects. Apart from $y$, a defect requires $Tn$
strict to $y$ in $l-1$ steps but $n\le 2^{sl}y$. Only the
first comparison can fail. The predecessor is odd since an
even one passes. Thus $n\asymp 2^{sl}y$ and $n\ge y/2$.
On $R\le n<2R$ there are $O_s(1)$ lengths $l$. The final
offset is at most $M_s+1/2$, since the remaining strict path
has slope at most one. Hence $2^l/3^{J_l}\asymp R/y$,
leaving boundedly many counts. Each pair confines $n$ to
an interval of length $O_s(R/y)$.

When $\epsilon<1-H_2(1/\theta)$ choose $s$ with
$\sigma=H_2((1-s)/\theta)<1-\epsilon$. For $R/y$ large
take $d=\lfloor\log(R/y)\rfloor<l$. We have
$T^d n\ge2^{-sd}n$ but also $T^d n\le2\cdot3^{J_d}2^{-d}n$
by the relative offset bound. Thus $J_d\ge(1-s)d/\theta-O(1)$.
Cover by boundedly many periods and apply the binomial
bound $O_s(2^{\sigma d})$.

For the remaining $\epsilon\le0.093689$ use L15072 with
fixed positive integer $k$ and exponent $0<\sigma_0<0.906311$. Choose $s$
with $\sigma=\sigma_0+ks<1-\epsilon$. For $D=kd<l$
all sites through $D$ are at least $2^{-si}n$ at date $i$.
Consequently
$$
 2^D3^{-J_D} T^D n
  =n\prod_{i<D,\ T^i n\ {\rm odd}}(1+1/(3T^i n))
  =n+O_s(2^{sD}),
$$
since the reciprocal sum is $O_s(2^{sD}/n)=o(1)$.
Each of at most $O_s(2^{\sigma_0 d})$ pairs $(T^D n,J_D)$
on the covering intervals permits $O_s(2^{sD})$ starts.
In either case bounded $R/y$ costs $O_s(1)$ and dyadic
summation proves the defect bound.

To bound the set itself take the first minimum of
$2^{s_0 i}T^i n$ through the visit, say at $z$ with $l$
steps remaining. Then $n\in A_z$,
$2^{sl}y\le z\le2^{s_0 l}y$, and $T^i z\ge2^{-s_0 i}z$
for $i\le l$. In $R\le z<2R$, $R\ge y$, the same bounded
offset argument leaves $O_s(1+\log(R/y))$ pairs of length
and count, with interval length $O_s(R/y)$ per pair.
The preceding parity test at $s_0$ bounds the number of
sites per interval by $O_s((R/y)^{H_2((1-s_0)/\theta)})$.
The exponent is below one, so $\sum_z1/z\ll_s1/y$.
Use the bound after (8) for $A_z$ to finish (10).

## 7. One witness to failure

Suppose along a sequence there is $Y\to\infty$ at most
polynomial in $h$, $Y\le K$, with
$$
 \min\left(\sqrt h,\inf_{q\ge1}
      (q+\sqrt h\,Y\|q\theta\|)\right)\ll Y^{1-\epsilon}.      \tag{11}
$$
For every integer $y\in[Y,1.02Y]$ prime to three take
integer dates $l$ within $\sqrt h$ of $(h-\log Y)/\gamma$
such that $l-\theta j-h+\log Y\in[0.4,0.6]$ for some
integer $j$. There are $\gg\sqrt h$ by irrational rotation
of $l/\theta$ (finitely many consecutive translates of the
open arc cover the circle). They have $|l-2j|\ll\sqrt h$.
L14147 supplies $\gg X/(Y\sqrt h)$ starts per pair strict
at $s_0$ and hence at $s$. Their offset is below eight, so
they lie in $[X,2X]$. Distinct targets along a common path
would have ratio greater than $2^{1/16}>1.02$. All these
starts are distinct by first arrival, giving $\gg X$.

Split the octave into $\lfloor Y/2\rfloor$ almost equal
integer intervals. Some interval of size $\asymp X/Y$
and at least $X/K$ contains a positive fraction of such
starts among its members. For $x_0$ there, every contributing
target satisfies
$$
 \log y\equiv\log x_0+j\theta+O(1/Y)\pmod1 .
$$
The target phases are separated by $\gg1/Y$ and $j$
ranges over $O(\sqrt h)$ consecutive integers. There are
$O(\sqrt h)$ possible labels. Grouping $j$ modulo any
$q\le\sqrt h$ confines the phases to $q$ arcs of lengths
$O(1/Y+\sqrt h\|q\theta\|/q)$ by stepping by $q$ in each
class. Thus there are also $O(q+\sqrt h\,Y\|q\theta\|)$
labels, trivially so for larger $q$. By (11) they number
$O(Y^{1-\epsilon})$.

Keep at most $\lfloor cY^{1-\epsilon}\rfloor$ labels
contributing the most starts, for a sufficiently small fixed
$c>0$. This retains a positive fraction, depending on $c$
and the constant in (11). Pass to a subsequence with $Y$
at least doubling. Use the indicator of the union of the
$A_y^s$ for all retained targets. Its defects through $N$
number at most
$$
 O_s\left(cN^\sigma
       \sum_{Y\le2N}Y^{1-\epsilon-\sigma}\right)
 \le C N^{1-\epsilon}
$$
by choosing $c$ small. By (10) the density is at most
$O_s(c\sum_Y Y^{-\epsilon})$, arbitrarily small by starting
late. The selected interval means retain their lower bound.

If $K^{1-\epsilon}$ fails to be $o(\sqrt h)$, take
$Y=c_1 h^{1/(2(1-\epsilon))}$ with $c_1$ sufficiently
small on a subsequence. Otherwise a claimed power failure
requires $t>1/(1-\epsilon)$. For $\beta>b$ choose $\tau<t$
with $\tau(1-\epsilon)-\epsilon>1/(2\beta)$, and arbitrarily
large $q$ with $\|q\theta\|\le q^{-\tau}$. For $\beta=b$
and finite lower limit use $\tau=t$ and
$\|q\theta\|\ll q^{-\tau}$. Take
$h_0=q^{1/(\beta(1-\epsilon))}$, $X=\lceil2^{h_0}\rceil$,
$Y=q^{1/(1-\epsilon)}\le h^\beta$. Then
$\sqrt h\,Y\|q\theta\|\ll q=Y^{1-\epsilon}$ as required.
This proves all necessity assertions.
