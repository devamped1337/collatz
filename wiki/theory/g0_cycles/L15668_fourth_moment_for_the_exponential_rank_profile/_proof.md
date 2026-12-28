---
name: theory/g0_cycles/L15668_fourth_moment_for_the_exponential_rank_profile/_proof
desc: |
  Two changes of frequency reduce the fourth moment to
  short correlations. Separate their large values by local
  density. For the second mean, count primitive slopes
  in two different pairs of variables.
tags: []
sources: []
created: 2026-12-26T23:16:11Z
updated: 2026-12-26T23:16:11Z
---

# theory/g0_cycles/L15668_fourth_moment_for_the_exponential_rank_profile/_proof

***

For [[theory/g0_cycles/L15668_fourth_moment_for_the_exponential_rank_profile/_index|L15668]]
we prove the transform, the two spacing estimates, and
the restricted mean used below. The differencing follows
the method of O. Robert and P. Sargos in Section 2 of
*A third derivative test for mean values of exponential
sums with application to lattice point problems*,
Acta Arithmetica 106 (2003), 27–39. We prove the
estimates we need.

Put $e(t)=\exp(2\pi i t)$. Write $X^{o(1)}$ in an upper
bound to allow a factor $C_\varepsilon X^\varepsilon$
for every $\varepsilon>0$. All decimal exponents are
exact rationals. In the spacing arguments all lengths
are bounded by fixed powers of a large parameter $M$.
We absorb powers of $\log(2M)$ in $M^{o(1)}$.

## 1. Analytic estimates

On an interval of length at most a constant times $B\ge1$,
if $|f''|\asymp\lambda>0$ then
$$
 \left|\sum_j e(f(j))\right|
       \ll B\sqrt\lambda+\lambda^{-1/2}.                       \tag{1}
$$
For $\lambda\ge1/16$ count terms. Otherwise split the
monotone derivative at distances $\sqrt\lambda$ from
integers. There are $O(1+B\lambda)$ pieces. Each near
piece has length $O(\lambda^{-1/2})$. On each other
piece consecutive increments stay in the same unit
interval and at least $\sqrt\lambda$ from its ends.
Sum by parts using
$$
 e(f(j))=\frac{e(f(j))-e(f(j+1))}
                     {1-e(f(j+1)-f(j))}.
$$
The reciprocal has supremum and total variation
$O(\lambda^{-1/2})$ by monotonicity of the increments
and the cotangent formula. This proves (1), allowing
an endpoint at each cut.

For $|f'''|\asymp\lambda$, $B^{-3}\le\lambda\le1$,
the corresponding estimate is
$$
 \left|\sum_j e(f(j))\right|
       \ll B\lambda^{1/6}+B^{1/2}\lambda^{-1/6}.                \tag{2}
$$
Indeed average shifts by $1,\ldots,U$ with
$U=\lfloor\lambda^{-1/3}\rfloor$, extending the summand
by zero. Cauchy–Schwarz over the enlarged interval and
expansion give a bound for the square of
$$
 \ll \frac B U\left(B+\sum_{1\le h<U}
               \left(B\sqrt{h\lambda}+(h\lambda)^{-1/2}\right)\right)
$$
by (1) on the differences. This gives (2). Both tests
use continuous derivatives, so each derivative bounded
away from zero has one sign.

Here is the transform we need. Let $a<b$ be integers,
$b-a\ll B$, $T\ge1$, and $f$ smooth with
$$
 f''\asymp T/B^2,\qquad |f'''|\ll T/B^3 .
$$
For $k$ in $[f'(a),f'(b)]$ let $f'(x_k)=k$. Then
$$
 \sum_{a\le j\le b} e(f(j))
 =\sum_{f'(a)\le k\le f'(b)}
    \frac{e(f(x_k)-kx_k+1/8)}{\sqrt{f''(x_k)}}
       +O\left(\frac B{\sqrt T}+\log(2+B+T)\right).           \tag{3}
$$
One may conjugate when the second derivative is negative.

To prove (3), weight the two original endpoints by
one half at cost $O(1)$. Fourier series of the periodized
function give the sum of
$I_k=\int_a^b e(f(x)-kx)\,dx$ in symmetric partial sums.
Indeed the periodization has bounded one-sided derivatives
and the value used at the cut is the average of its limits.
Write $c=T/B^2$, $D=f'(b)-f'(a)\ll Bc$.
Every $I_k$ is $O(c^{-1/2})$ by removing the interval
$|f'-k|\le\sqrt c$ and integrating by parts on its
complement. This covers the $O(1)$ outside frequencies
within one of the range.

For the rest outside, integration by parts costs the
two endpoint terms and an integral bounded by a constant
times the difference of the reciprocal distances from
$k$ to the ends of the derivative range. Summing these
differences costs $O(\log(2+D))$, by comparison with
$\sum_{j\ge1}D/(j(j+D))$. For either endpoint the
numerator is independent of $k$ since $a,b$ are integers.
The symmetric sum of the reciprocal denominators also
costs $O(\log(2+D))$. To see this, pair integers on both
sides of that derivative value by distance from its floor.
Beyond $D+3$ the paired terms are $O(j^{-2})$. Changing
the center of the symmetric cutoff by a fixed integer
for this summation does not change the limit.

For an inside frequency write $c_k=f''(x_k)$ and use the
coordinate $u$ of the same sign as $x-x_k$ satisfying
$$
       f(x)-kx=f(x_k)-kx_k+c_k u^2/2 .
$$
We have $|u|\asymp|x-x_k|$ and $du/dx\asymp1$ by the
second derivative bounds. Also $dx/du=1+O(|u|/B)$ and
$|(dx/du)'|\ll 1/B$. Indeed the first estimate follows
by Taylor expansion in $f'(x)-k=c_k u\,du/dx$, and
differentiating that identity gives the second by
$f''(x)-c_k=O(c|u|/B)$. At zero use continuity.
Replacing this Jacobian by one costs
$O(\log(2+T)/(Bc))$ per frequency. Integrate directly
on $|u|\le c^{-1/2}$ and by parts against the quadratic
phase beyond it, using $|u|\ll B$.

The full quadratic integral is $e(1/8)/\sqrt{c_k}$.
For example insert the factor $\exp(-\pi\delta u^2)$
and square the integral, obtaining $1/(\delta-i c_k)$
by polar coordinates. Choose the square root by continuity
from positive real parameters and let $\delta$ decrease
to zero. The tails beyond $|u|=V>0$ on either side
are $O(1/(c_k V))$ uniformly by integration by parts.
Thus extending each endpoint to infinity costs
$O(\min(c^{-1/2},1/|f'(a)-k|))$ or its counterpart at $b$,
with the first alternative at equality. These sum to
$O(c^{-1/2}+\log(2+D))$. The Jacobian errors sum over
$O(1+Bc)$ terms, and
$\log(2+T)/(Bc)\ll c^{-1/2}$ by $B\sqrt c=\sqrt T$.
Restoring the endpoints proves (3).

## 2. Two counts for the integer vectors

Use integer parameters $H,Q,R,N\ge1$, $R\le H/2$.
Take $H<h,h'\le2H$, $0<|r|\le R$,
$1\le n,n'\le N$, and $q,q'$ of the same sign
with magnitudes in $[D,2D)$ for a dyadic $D\le Q$.
The vectors in the large sieve will be
$$
        (r,hq-rn,hq^2+2hqn-rn^2)
$$
and the analogous vector with $h',q',n'$ and the
same $r$. Set $d=n-n'$. Equality of the second entries
and the difference $\Delta$ of the third give
$$
 \begin{aligned}
 hq-h'q'&=rd,\\
 \Delta&=hq^2-h'q'^2+d(hq+h'q')\\
       &=hq(q-q'+2d)+rd(q'-d),\\
 r\Delta&=h(h+r)q^2-h'(h'+r)q'^2 .
 \end{aligned}                                                  \tag{4}
$$
Once $d$ is known, count $n'$ in at most $N$ ways.
It suffices to count positive $q,q'$ since negating
$q,q',d$ preserves (4).

### A prescribed first index

Suppose $|\Delta|\ll H$ and, for the prescribed $h$,
only $O(\xi R)$ shifts $r$ are permitted,
$1/R\le\xi\le1$. Summed over dyadic $D\le Q$, the
number of pairs of vectors with multiplicity is
$$
 \ll M^{o(1)}N\left(\xi RQ+Q^2+RQ^3/H+\sqrt{RH}+R\right).       \tag{5}
$$
Indeed $|d|\ll D$ by the first expression for $\Delta$.
For $d=0$ one has $|q-q'|\ll 1/D$ and $h'$ is fixed
by the first equation, giving $O(\xi R D)$ before $n'$.
Bounded $D$ costs $O(R)$ directly.

For $d\ne0$ and large enough $D$, $|q'-d|\gg D$.
Otherwise $|q'-d|\le c_0D$ would force
$q-q'+2d=q+q'+O(c_0D)$, contradicting the second
expression for $\Delta$ for a small fixed $c_0$.
For fixed $q',d$ there are $O(1+R|d|/H)$ choices
of $q$ by that expression. Each restricts $r$ to
an interval of length $O(\min(R,H/(D|d|)))$ and
a congruence class of spacing $q'/\gcd(d,q')$ by
the first equation. Counting the possible $r$ thus
uses at most a constant times
$$
          1+\frac{\gcd(d,q')}{D}\min(R,H/(D|d|)).
$$
The first term summed with the candidate count
costs $O(D^2+RD^3/H)$. For the other term use
$$
 \sum_{q'\asymp D,\ 1\le |d|\ll D}\gcd(d,q')\ll D^2\log(2D),
 \qquad
 \sum_{q'\asymp D,\ 1\le |d|\ll D}\frac{\gcd(d,q')}{|d|}
                         \ll D\log^2(2D)
$$
by summing first over common divisors. The contribution
against $1$ costs $M^{o(1)}\min(RD,H/D)$, at most
$M^{o(1)}\sqrt{RH}$. Against $R|d|/H$ use the length
$H/(D|d|)$ to get $M^{o(1)}R$. The equation determines
$h'$ uniquely. This proves (5).

### All first indices

Now let $h$ vary and allow $|\Delta|\ll H\Omega$,
where $1\le\Omega\le Q$. For this count suppose
$$
           Q\ll H^2,\qquad Q\ll HR,\qquad H\ll R\sqrt Q .
$$
We claim a total over dyadic $D$ of
$$
                       \ll M^{o(1)} HRQN.                    \tag{6}
$$
This count will be used only with the full outer sum.

For $D\le\sqrt Q$ one has $D\ll H$ and
$|d|\ll D+\Omega/D$ by (4). Given $q,q',d,r$,
the number of possible $h$ is
$O(H\gcd(q,q')/D)$ by the congruence modulo $q'$.
Hence this part costs
$O(HR(D^2+\Omega)\log(2D))$ before $n'$. For the
rest $D>\sqrt Q$, so $|d|\ll D$.

Write
$$
 (h,h',r)=y(x,x',s),\qquad
 (q,q')=g(u,v),\qquad
 \frac{xu-x'v}{s}=\frac d g=\frac j t ,
$$
where $\gcd(x,x',s)=\gcd(u,v)=1$, $y,g,t>0$, and $j/t$ is reduced.
In particular $t\mid s$ and $t\mid g$.
Split $y,g,t,|r|$ into dyadic classes with lower endpoints
$Y,G,T,P$, respectively, and take one sign of $r$.
Write $U=D/G$, so $u,v\asymp U$ and $|j|\ll TU$.
All dyadic parameters are at least one and $U\gg1$.
It is enough to prove $O(M^{o(1)}HRQ)$ per class
before counting $n'$.

First fix $x,x',s$ and a divisor $t$ of $|s|$. The
last line of (4) restricts $u/v$ to an interval
around $\sqrt{x'(x'+s)/(x(x+s))}$ of length
$$
               \ll\frac{|s|\Omega}{(H/Y)G^2 U^2}.
$$
Here $x,x',x+s,x'+s\asymp H/Y$. For two distinct
fractions the determinant of the two numerator and
denominator pairs is a multiple of $|s|/t$. Indeed
$xu\equiv x'v\pmod{|s|/t}$ holds for both pairs.
Multiplying the determinant by either $x$ or $x'$
gives zero modulo $|s|/t$, and $\gcd(x,x',s)=1$.
Thus distinct fractions are separated by
$\gg |s|/(tU^2)$. Each has one primitive representative.
There are $O(G/T)$ choices of $g$ and $O(Y)$ choices
of the factor $y$. The number of divisors of $|s|$ is
$M^{o(1)}$. For completeness, for every $\epsilon>0$,
$a+1\le p^{a\epsilon}$ for all powers of primes
$p\ge 2^{1/\epsilon}$, and at the finitely many smaller
primes a constant per prime suffices. Multiplying gives
the asserted divisor bound. Counting the triples and
the two factors gives a total
$$
 \ll M^{o(1)}\frac{H^2 R}{Y^2}
             \left(\frac G T+\frac{Y\Omega}{H G}\right).    \tag{7}
$$
The factor $Y$ for $y$ is needed even though the
primitive triple is fixed. After division by $HRD$,
the two terms are at most $M^{o(1)}$ times
$H/(TUY^2)$ and $\Omega/D$, respectively.
As $D,\Omega\le Q$, this proves the bound when
$U\ge H/(TY^2)$.

Suppose now $U<H/(TY^2)$, so $U<H$. The exceptional
case $q-q'+2d=0$ has
$\Delta=r(q'^2-q^2)/4$. If $q=q'$ the bound $O(HRD)$
is immediate. Otherwise $|q-q'|\ll H\Omega/(PD)$.
For fixed $q,q',r$ the congruence for $h$ permits
$O(H\gcd(q,q')/D)$ choices since
$D/\gcd(q,q')=D/g\le D/G=U<H$.
For each nonzero difference $l=q-q'$, summing
$\gcd(q',l)$ over the possible $q'$ costs
$O(M^{o(1)}D)$ by summing over divisors of $l$.
The total for these differences is
$\ll M^{o(1)}H^2\Omega/D\ll M^{o(1)}HRQ$
using $D>\sqrt Q$ and $H\ll R\sqrt Q$.

For the other cases fix $u,v,t$ and write
$k=t(u-v)+2j\ne0$, $s=tb$. Then (4) gives
$$
 \begin{aligned}
    xu-x'v&=bj,\\
    |xu k+bj(tv-j)|&\ll t(H/Y)\Omega/G^2,\\
    |k|&\ll T\left(PU/H+\Omega/(G^2U)\right).
 \end{aligned}                                                  \tag{8}
$$
Indeed divide the second expression for $\Delta$ by
$yg^2$ and multiply by $t$. For each $k$ there is
at most one $j$. The ratio $x/b$ lies in an interval
of length
$$
        \ll\frac{T^2 H\Omega}{P G^2 U |k|},
        \qquad |b|\asymp P/(YT).
$$
The determinants of distinct such directions are
multiples of $v$, since $xu\equiv bj\pmod v$
and $\gcd(u,v)=1$. The spacing of ratios is therefore
$\gg U(YT/P)^2$. One ratio determines the primitive
triple $(x,x',s)$ uniquely, since it determines
$x/s$ and $x'/s$ and the sign is fixed.
Thus for each $k$ the number of triples is
$$
     \ll 1+\frac{HP\Omega}{Y^2G^2U^2|k|}.
$$
Count $O(U^2)$ choices of $u,v$, $O(T)$ of $t$,
$O(G/T)$ of $g$, and $O(Y)$ of $y$. The bound on
$|k|$ in (8) counts the nonzero integers with no
additive one needed. The harmonic sum costs $M^{o(1)}$.
Dividing the resulting bound by $HRD$ gives at most
$M^{o(1)}$ times
$$
        \frac{TYU^2}{H^2}
       +\frac{TY\Omega}{G^2 HR}
       +\frac{\Omega}{Y G^2U}.
$$
The first term is at most $1/(TY^3)$ since $U<H/(TY^2)$. The last
is $O(\Omega/D)$. For the middle term use
$T\ll G$, $Y\ll R$, and $U<H$ to obtain
$O(\Omega/(GH))=O(\Omega/D)$. As $D\le Q$ and
$\Omega\le Q$, summing the classes proves (6).

## 3. A restricted mean

Let $I$ be an integer interval of length comparable
to $L$, $F$ a smooth real function there, $f=HF$.
Assume throughout the interval that
$$
 \begin{gathered}
 |f'''|\asymp\lambda,\qquad |f''''|\ll\lambda/L,
                   \qquad |f''|\ll L\lambda,\\
 1\le R\le H/2,\qquad 1\le Q\le N\ll\lambda^{-1/3},
 \qquad N=o(L),\qquad RN\ll HQ,\qquad L\lambda Q\gg1 .
 \end{gathered}                                                 \tag{9}
$$
All lengths, frequencies, and $1/\lambda$ here grow
at most polynomially in $M$. Define
$$
 \begin{aligned}
  E_h&=\max_{I_h\subseteq I}\left|\sum_{m\in I_h}e(hF(m))\right|,
   &S_1&=\frac1R\sum_{r=1}^R\left|\sum_{m\in I}e(rF(m))\right|,\\
  X&=\frac L{\sqrt{QR}}+\sqrt{LS_1/Q}+\sqrt{LN},
   &B_0&=1+\frac1{\lambda H Q^2N}.
 \end{aligned}
$$
Here $I_h$ ranges over subintervals.

In the first case suppose $L\lambda\gg1$. Let
$\mathcal A\subset (H,2H]$ be a set of integers with
$\delta=|\mathcal A|/H$. Partition the band into
consecutive blocks of $R$ integers, allowing a shorter
last block. For a common $1/R\le\xi\le1$ suppose each
block meeting $\mathcal A$ contains between $\xi R$
and $2\xi R$ members of $\mathcal A$. Write
$$
       W=\frac QR+\frac{Q^2}H+\frac{\sqrt{H/R}}Q+\frac1Q .
$$
Then
$$
 \frac1H\sum_{h\in\mathcal A}E_h
 \ll M^{o(1)}
 \left[\delta^{1/2}X+
     (\delta^{1/2}+\delta^{1/4}W^{1/4})L(Q\lambda B_0)^{1/4}\right].
                                                                  \tag{10}
$$
In the second case allow any $L\lambda$ subject to (9)
but suppose $Q\ll H^2$, $Q\ll HR$, and $H\ll R\sqrt Q$.
For the entire band we get
$$
  \frac1H\sum_{H<h\le2H} E_h
       \ll M^{o(1)}\left[X+L(Q\lambda B_0)^{1/4}\right].         \tag{11}
$$

**Differencing.** Set $\mathcal A=(H,2H]\cap\mathbb Z$
and $\delta=\xi=1$ for (11). For (10) we have
$\delta\ll\xi$ and the number of integers within $R$
of $\mathcal A$ is $O(\delta H/\xi)$, since each
occupied block contributes $O(R)$. The same support
bound holds for (11).

Complete each interval sum on a cyclic group containing
$I$, of order comparable to $L$. The absolute Fourier
coefficients of every interval indicator in normalized
counting measure are bounded by the same sequence
of sum $O(\log(2L))$ by the geometric sum formula.
Thus up to this factor it suffices to bound
$$
 \left|\frac1H\sum_{h\in\mathcal A}a(h)
               \sum_{m\in I}e(hF(m)+\alpha m)\right|
$$
for arbitrary $|a|\le1$ and real $\alpha$. The coefficients
absorb the phases that realize each absolute value.

Extend the summand by zero. Average over translations
by $1,\ldots,R$ in $h$ and $1,\ldots,Q$ in $m$.
Cauchy–Schwarz on the two outer variables then bounds
the square by a constant times
$$
           \frac{\delta}{\xi}\frac L{HQR}                      \tag{12}
$$
times the sum of the correlations over $|r|<R$,
$|q|<Q$, with weights $(1-|r|/R)(1-|q|/Q)$.
Indeed the support has size $O((\delta/\xi)HL)$
and each pair of differences $r,q$ occurs
$(R-|r|)(Q-|q|)$ times in the expansion.
Orient the shifts so that the correlation summand is
$$
 a(h)\overline{a(h+r)}
       e\big(hF(m+q)-(h+r)F(m)+\alpha q\big),
$$
where both outer indices lie in $\mathcal A$ and
$m,m+q\in I$.

With (12) included, the common zero shift costs
$O(\delta L^2/(QR))$ and the shifts $q=0,r\ne0$
cost $O(\delta LS_1/Q)$ using $\delta/\xi\ll1$.
At $r=0,q\ne0$ the phase has second derivative of
magnitude $\asymp |q|\lambda$ by (9). Summing (1)
over $q$ costs $O(\delta L^2\sqrt{Q\lambda}/R)$
in the square, using $L\lambda Q\gg1$. This is
absorbed by the squares of the displayed bounds.

For $rq\ne0$ remove $Q+N$ terms from each end of $I$,
then replace $m$ by $m+n$ and average over $1\le n\le N$.
For every $n$ the common shortened interval gives a
shifted interval differing from the original correlation
interval by $O(N)$ points. The total cost with (12)
is $O(\delta LN)$. Taylor expansion of the remaining
phase apart from $\alpha q$ gives the dot product of
$$
 \mathbf x_m=(-f(m)/H,f'(m)/H,f''(m)/(2H)),\qquad
 \mathbf y=(r,hq-rn,hq^2+2hqn-rn^2)
$$
plus a remainder of size $O(\lambda N^3)$ and derivative
in $m$ of size $O(\lambda N^3/L)=O(1/L)$, by (9) applied
also to the Taylor expansion of the derivative. Partial
summation removes the exponential of this remainder at
bounded cost. In detail, its endpoint value is bounded by
one and each derivative coefficient by $O(1/L)$ on an
integral of length $O(L)$. At each integration point
the partial sum uses a common subinterval for $m$ and
coefficients depending on $h,r,q,n$ only. It remains to
bound double sums with arbitrary bounded coefficients
on the $\mathbf y$ side, keeping $h,h+r\in\mathcal A$.

**The double large sieve.** Split $q$ by sign and dyadic
magnitude. Reduce the first two coordinates of $\mathbf x_m$
modulo one, since the corresponding coordinates of
$\mathbf y$ are integers. Up to constant factors the
coordinate bounds are
$$
     \mathbf X=(1,1,L\lambda/H),\qquad
     \mathbf Y=(R,HQ,HQN),\qquad X_iY_i\gg1.
$$
For the second and third entries of $\mathbf Y$ we used
$RN\ll HQ$ and $Q\le N$. Let $B_x$ count pairs of real
vectors within $O(1/Y_i)$ in each coordinate and $B_y$
pairs of integer vectors within $O(1/X_i)$, always with
multiplicities. The square of the double sum is bounded by
$$
                O(L\lambda R H Q^2N\,B_x B_y).               \tag{13}
$$
In the first two tests on the integer side we may require
exact equality.

Here is a proof. Replace each real vector by a translate of
a smooth density $\psi$ of integral one supported in
$|z_i|\le c/Y_i$, by rescaling a fixed bump. With $c$
small its Fourier transform has modulus at least one
half on the $\mathbf Y$ box. Divide each integer-side
coefficient by $\widehat\psi(-\mathbf y)$, using the
Fourier convention $e(-z\cdot\mathbf y)$, so integration
preserves the double sum. The squared norm of the sum
of densities is $O((\prod_i Y_i)B_x)$ by overlap. On
its support, a fixed enlargement of the $\mathbf X$ box,
bound the other squared norm by integrating against a
constant times
$\prod_i\operatorname{sinc}^2(z_i/(C X_i))$,
where $\operatorname{sinc}(s)=\sin(\pi s)/(\pi s)$
with value one at zero and $C$ is large. This weight
majorizes the indicator there. Its Fourier transform is
a product of triangular functions by convolution of
intervals and is supported in $|w_i|\le1/(C X_i)$.
Expansion thus gives $O((\prod_i X_i)B_y)$, with the
two required exact equalities. Cauchy–Schwarz now
gives (13).

The third coordinate on the real side forces the gap
$w$ between two indices to satisfy
$|w|\ll U=1/(\lambda Q N)$ by (9).
For fixed positive $w$ the function
$(f'(m+w)-f'(m))/H$ has derivative of constant sign
and magnitude $\asymp w\lambda/H$. The test on this
coordinate requires it to be within $O(1/(HQ))$
of an integer, leaving at most
$O((1+Lw\lambda/H)(1+1/(w\lambda Q)))$ choices.
Summing and adding the diagonal gives
$$
 B_x\ll L+U+\frac{L\lambda U^2}H+
                  \frac{\log(2M)}{\lambda Q}+\frac{LU}{HQ}
                   \ll M^{o(1)}LB_0 .                         \tag{14}
$$

The integer-side third coordinate allows
$|\Delta|\ll H/(L\lambda)$. For (10), a prescribed
$h\in\mathcal A$ has $O(\xi R)$ possible $r$, since
$h+r$ belongs to one of at most three blocks. Thus
(5) gives
$$
        B_y\ll M^{o(1)}\delta HRQN(\xi+W).
$$
For (11), use (6) with $\Omega=\max(1,1/(L\lambda))$
to get $B_y\ll M^{o(1)}HRQN$. Here $L\lambda Q$
grows as a positive power in the application. If (9)
only gives $\Omega\ll Q$, the proof of (6) is unchanged
upon multiplying the constant in $|\Delta|\ll H\Omega$
and taking $\min(Q,\Omega)$.

Take square roots in (13), sum the logarithmically many
pieces, divide by $N$ from averaging, and multiply by (12).
For (10) this gives, in the original square,
$$
  \ll M^{o(1)}\frac{\delta}{\xi}\delta^{1/2}
             (\xi+W)^{1/2}L^2(Q\lambda B_0)^{1/2}.
$$
Since $\delta\ll\xi$, taking another square root gives
the last term of (10). The second case omits the density
factors, giving the last term of (11). This proves both
mean estimates.

## 4. From the progression to the second transform

For an integer $K\ge2$ put
$$
   A=\frac K{\ln 2},\qquad
   P(t)=\frac1K\sum_{j=0}^{K-1}e(t2^{j/K}).
$$
We prove
$$
        \int_{-K^{1301/801}}^{K^{1301/801}} |P(t)|^4\,dt
                            \ll K^{o(1)}.                     \tag{15}
$$
By symmetry take $t\ge0$. Below one count terms.
For $t\ge1$ apply (3) to $t2^{x/K}$ on $[0,K]$
with $B=K,T=t$, allowing for the last endpoint.
For $t\le K$ there are $O(1)$ dual frequencies
and $|P(t)|\ll t^{-1/2}+K^{-1}\log(2K)$, sufficient
after integration.

On a dyadic band $t\asymp KM$ with
$1\le M\le K^{500/801}$ the dual frequencies are
$n\in[t/A,2t/A]$. At the stationary point
$x_n=A\ln(An/t)$ the phase in (3) is
$$
        ny-An\ln n+1/8,\qquad y=A(1+\ln(t/A)).
$$
The amplitude after normalization is $\sqrt{A/n}/K$,
monotone of size $O((KM)^{-1/2})$. The error
$O((KM)^{-1/2}+K^{-1}\log(2K))$ contributes $O(1)$
to the fourth power integral on the band.

Let $I_0$ be an integer interval in $n\asymp M$
covering the frequencies of the band. Put
$a_n=e(-An\ln n)$ there and zero elsewhere,
$S(y)=\sum_n a_n e(ny)$. Then
$$
 \int_{t\asymp KM}|P(t)|^4\,dt
 \ll 1+\frac{\log^4(2K)}{KM}\int_0^1 |S(y)|^4\,dy .           \tag{16}
$$
Indeed partial summation bounds the main term by a
constant times $(KM)^{-1/2}$ times the maximal
subinterval sum. As in Section 3 complete each interval
on a cyclic group. The common majorant of the Fourier
coefficients bounds even the maximum by a positive
combination of translates of $|S|$, with total weight
$O(\log(2K))$. Use the triangle inequality in the
fourth norm and periodicity, since $dt/dy\asymp M$
and the range in $y$ has length $O(K)$.
For $M\le\sqrt K$, counting additive quadruples of
indices gives $\int_0^1 |S|^4\ll M^3$, sufficient in (16).

For $M\ge\sqrt K$, put
$$
      J=\lceil M^2/K\rceil,\qquad C_h=\sum_n a_n\overline{a_{n+h}} .
$$
Averaging the summands of $S$ over shifts by
$1,\ldots,J$ and using Cauchy–Schwarz over the
enlarged support of size $O(M)$ gives
$$
       |S(y)|^2\ll\frac M J
           \sum_{|h|<J}(1-|h|/J)C_h e(-hy).
$$
Multiply by $|S(y)|^2$ and integrate to get an upper
bound $O((M/J)\sum_{|h|<J}|C_h|^2)$ for its fourth
moment. Since $J\ge M^2/K$, (16) will follow with
right side $K^{o(1)}$ if
$$
             \sum_{1\le h<J}|C_h|^2\ll M^{2+o(1)}.            \tag{17}
$$
The zero shift costs $O(M^2)$, and opposite shifts
have equal modulus.

Treat $h=1$ trivially and use dyadic bands
$H<h\le2H$ with $H\le M^2/K$, allowing a final partial
band. Write
$$
 \sigma=\log_M K\in[1.602,2],\qquad
 H=M^\eta,\qquad \eta=2-\sigma-\rho,\quad\rho\ge0 .
$$
The phase of $C_h$ on its interval is
$A((x+h)\ln(x+h)-x\ln x)$.
Its second and third derivatives have magnitudes
$\asymp KH/M^2$ and $\asymp KH/M^3$, respectively.
Since $0\le\rho\le.398$, (2) with
$\lambda=M^{-1-\rho}$ gives
$$
             |C_h|\ll M^p,\qquad p=5/6-\rho/6.               \tag{18}
$$
The other exponent $2/3+\rho/6$ is smaller. This
suffices in (17) whenever $2p\le\sigma+\rho$.
The remaining closed triangle to check is
$$
      \sigma\ge1.602,\quad\rho\ge0,\quad
                     \sigma+4\rho/3\le5/3.                  \tag{19}
$$

Apply (3) after conjugation, using $B=M$, $T=KH$.
The derivative before conjugation equals $n$ at
$x=h/(\exp(n/A)-1)$. The phase before conjugation
minus $nx$ there equals
$$
  Ah\ln(x+h)=Ah\ln h+hF(n),\qquad
  F(n)=-A\ln(1-\exp(-n/A)).
$$
The dual frequencies have absolute values
$n\asymp KH/M=L=M^{1-\rho}$ and the amplitudes
$\sqrt{x(x+h)/(Ah)}$ are monotone of size
$O(M^{\rho/2})$. Empty or singleton original intervals
cost $O(1)$. Choose a common interval $I$ of length
$\asymp L$ within $n\asymp L$ covering all these dual
intervals on the band. Partial summation gives, with
$E_h$ of Section 3,
$$
              |C_h|\ll M^{\rho/2}(E_h+\log(2M)).              \tag{20}
$$
On $I$ we have $|F^{(j)}|\asymp K/L^j$ for $j=2,3,4$.
Indeed $-\ln(1-\exp(-u))+\ln u$ is analytic near zero,
and $u=n/A=o(1)$. These bounds hold on the entire
real interval containing the indices. In particular
$f=HF$ has the derivative bounds in (9) with
$\lambda=M^{-1+2\rho}$.

## 5. The auxiliary mean

In (10) use $Q,R,N$ equal to the integer parts of powers
of $M$ with exponents
$$
          q_0=.179,\qquad r_0=.219,\qquad n_0=.290 .
$$
The mean $S_1$ over $1\le r\le R$ satisfies
$$
          S_1\ll M^{D_0+o(1)},\qquad
              D_0=\sigma+\rho+q_0-1\ge.781 .                 \tag{21}
$$
To prove this put $\ell=1-\rho$ and
$t(v)=\sigma-3+3\rho+v$. For $r\asymp M^v$ with
$0\le v\le r_0$, $|(rF)'''|\asymp M^{t(v)}$.
Here $-3\ell<t(v)<0$, and (2) gives the pointwise
exponent
$$
        a(v)=\max(\ell+t(v)/6,\ \ell/2-t(v)/6).
$$
The second branch is at most $1/2+(3-1.602)/6=.733$.
For the first branch its excess over $D_0$ increases
with $v$ and decreases with $\sigma,\rho$. It is
nonpositive at $v=r_0$ if $\sigma\ge1.635$ or
$\rho\ge.017$, by inserting the other variable's
lower endpoint. For $v\le.195$, $a(v)+v-r_0<D_0$
even at the lowest $\sigma,\rho$. Thus after division
by $R$ these lower bands, including $r=1$, suffice.

For the remaining dyadic bands use (11) with
$H'=M^v$ the integer lower endpoint, extending the
last partial band since the terms are nonnegative.
The same interval $I$ and function $F$ apply with
$f=H'F$, $\lambda'=M^{t(v)}$. We need only
$$
   1.602\le\sigma\le1.635,\qquad 0\le\rho\le.017,
                  \qquad .195\le v\le.219 .
$$
Use integer parts of powers with exponents
$$
             q'=.520-v,\qquad r'=.137,\qquad n'=.360
$$
for $Q',R',N'$. Here $0<r'<v$, $.301\le q'\le.325$,
$q'<n'<-t(v)/3$, $n'<\ell$, and
$r'+n'<v+q'$. The real spacing conditions hold since
$$
       \ell+t(v)+q'=\sigma-1.480+2\rho>0,\qquad
       t(v)+v+2q'+n'=\sigma-1.600+3\rho>0.
$$
Thus the new $B_0$ is bounded. The three extra
conditions for (11) reduce to
$q'\le 2v$, $q'\le v+r'$, and $v\le r'+q'/2$,
all immediate from the endpoints.

Use (2) again for the auxiliary sum inside (11),
with the pointwise exponent $a(b)$ for
$0\le b\le r'$. The four resulting exponents are
$$
 \ell-(q'+r')/2,\quad
 \ell+(q'+t(v))/4,\quad
 \max_{0\le b\le r'}(\ell+a(b)-q')/2,\quad
 (\ell+n')/2.
$$
The first and fourth are at most $.781$ and $.680$.
The second is $1+(\sigma-2.480)/4-\rho/4$ and
is $.7805<D_0$ at $\sigma=1.602,\rho=0$, increasing
more slowly in $\sigma$ and decreasing in $\rho$.
For the third, $a(b)\le.796$ on this box, so it is
at most $.7475$. This proves (21) by summation over
the dyadic bands.

## 6. Counting the large correlations

Return to (19) and the parameters of (10) preceding (21).
Put $\tau=-1+2\rho$. We have $1/3\le\eta\le.398$,
$\rho\le.0485$, and
$$
 0<r_0<\eta,\qquad q_0<n_0<-\tau/3,\qquad
 r_0+n_0<\eta+q_0,\qquad \ell+\tau=\rho\ge0 .
$$
Thus (9) and $L\lambda\gg1$ hold.
The two losses in (10) satisfy
$$
 \begin{aligned}
 B_0&\ll M^{b_0},&
 b_0&=\max(0,-\tau-\eta-2q_0-n_0)=\max(0,\sigma-\rho-1.648),\\
 W&\ll M^{-z},&
 z&=\min(r_0-q_0,\eta-2q_0,q_0-(\eta-r_0)/2,q_0)
      =1.642-\sigma-\rho .
 \end{aligned}                                                  \tag{22}
$$
The estimate permits negative $z$.

Split $|C_h|\ge1$ into dyadic levels $V\le|C_h|<2V$.
Within one level classify the blocks of $R$ consecutive
indices by the dyadic size of their population on that
level. Use the selected indices in one such class as
$\mathcal A$ in (10), with the population between
$\xi R$ and $2\xi R$ and $\delta=|\mathcal A|/H$.
Equations (10), (20), and (21) give
$$
 \delta V
 \ll M^{o(1)}
  \left(\delta^{1/2}M^{\max(s_0,s_3)}
          +\delta^{1/4}M^{s_3-z/4}\right),                    \tag{23}
$$
where
$$
 \begin{aligned}
  s_0&=\max\left(1-\frac{\rho+q_0+r_0}2,\
                \frac{1+D_0-q_0}2,\ \frac{1+n_0}2\right),\\
  s_3&=(3+q_0+b_0)/4 .
 \end{aligned}
$$
The additive error in (20) is absorbed in the first
term. We have
$$
       2\max(s_0,s_3)\le\sigma+\rho,\qquad
            4s_3-z+2p<3(\sigma+\rho).                       \tag{24}
$$
Indeed $2s_0=\sigma+\rho$, and $2s_3=(3.179+b_0)/2$
satisfies the first comparison on both branches of $b_0$.
For the second, the excess of its left side over the
right side is
$$
          1.537+5/3+b_0-2\sigma-7\rho/3 .
$$
This is largest at $\sigma=1.602,\rho=0$, where it
is $-1/3000$.

If the first term of (23) dominates, squaring after
division by $\delta^{1/2}$ gives
$\delta V^2\ll M^{\sigma+\rho+o(1)}$.
Otherwise $\delta^{3/4}V\ll M^{s_3-z/4+o(1)}$.
Use (18) and
$\delta V^2=(\delta^{3/4}V)^{4/3}V^{2/3}$
with (24) to obtain the same bound. Multiplying by
$H=M^{2-\sigma-\rho}$ now gives $M^{2+o(1)}$ for
each class. The terms below one cost at most $H$.
Summing over the logarithmically many population
sizes, levels, and bands proves (17). Finally (16)
and the low-frequency bound prove (15).
