---
name: theory/g0_cycles/L15881_longer_radius_for_the_exponential_rank_profile/_proof
desc: |
  Localize both frequency changes and the restricted
  mean. Use all three real spacing conditions for the
  inner mean, transforming high gaps once more when
  the harmonic sum is too long for the direct test.
tags: []
sources: []
created: 2026-12-27T02:34:37Z
updated: 2026-12-27T02:34:37Z
---

# theory/g0_cycles/L15881_longer_radius_for_the_exponential_rank_profile/_proof

***

For [[theory/g0_cycles/L15881_longer_radius_for_the_exponential_rank_profile/_index|L15881]] the analytic input beyond the
[[theory/g0_cycles/L15668_fourth_moment_for_the_exponential_rank_profile/_proof|transform, integer count, and large sieve of L15668]]
is [[../library/bourgain_2017_decoupling_exponential_sums_riemann_zeta/theorem_4|Bourgain's Theorem 4]].
We give the common reduction for $0\le\kappa\le3/100$.
Sections 4–6 finish the two cases on this card. The
reduction through Section 3 also serves the
[[theory/g0_cycles/L15882_short_rank_intervals_from_an_auxiliary_mean/_proof|larger range of shortenings]].

Use $e(x)=\exp(2\pi i x)$. An upper bound with a factor
$M^{o(1)}$ allows $C_\varepsilon M^\varepsilon$ for every
$\varepsilon>0$, uniformly in the indicated bands. The
implicit constants can depend on the length bounds. We
may assume $K$ large. Integer lengths specified by powers
are rounded down unless indicated otherwise.

## 1. Two transforms on short intervals

Put $A=K/\ln 2$, $P=K^{-\kappa}$, and take an integer
interval $I\subset[0,K)$ of at most $C KP$ points. Write
$$
   S_I(t)=K^{-1}\sum_{j\in I} e(t2^{j/K}).
$$
We seek a fourth moment $\ll P^3 K^{o(1)}$ for
$|t|\le K^d$, with $3/2<d\le785/482$.

By symmetry use $t\ge0$. Up to $K/2$ the bound
$|S_I(t)|\ll\min(P,1/t)$ suffices by integration.
Indeed the derivative on $[0,K]$ increases between
$(\ln 2)t/K$ and $\ln 2$. The telescoping identity in
Section 1 of L15668 bounds the sum by the supremum plus
variation of the reciprocal of one minus the exponential
of the increment, and an endpoint term. These cost
$O(K/t)$ for $t>0$ by monotonicity. Count terms at zero.
For $K/2\le t\le K$ use (3) there on the actual endpoints,
with scales $K,t$. There are $O(1)$ dual frequencies,
giving $O(K^{-1/2})$ after normalization. Here and below
empty or singleton sums can be bounded directly.

On a dyadic band $t\asymp KM$, $1\le M\le K^{d-1}$,
the same transform has indices $n=t2^{x/K}/A\asymp M$
as $x$ ranges between the endpoints. The stationary point
$x=A\ln(An/t)$ gives phase and normalized amplitude
$$
  ny-An\ln n+1/8,\qquad y=A(1+\ln(t/A)),\qquad
                          \frac{\sqrt{A/n}}K .
$$
The amplitude is monotone and $\ll(KM)^{-1/2}$.
The error $O((KM)^{-1/2}+K^{-1}\log K)$ costs
$O(K^{-1+o(1)})$ in the integrated fourth power.

Divide the band into $O(1/P)$ cells of length $O(PKM)$.
In each cell a common integer interval $D$ of
$O(1+PM)$ points within $n\asymp M$ suffices for the
dual indices, by the variation in both $x$ and $t$.
Let $a_n=e(-An\ln n)$ on $D$ and zero off $D$. Up to
the error above the fourth moment on the band is bounded
by a constant times
$$
 \frac{K^{o(1)}}{KM}\max_D
          \int_0^1\left|\sum_n a_n e(ny)\right|^4dy .       \tag{1}
$$
Indeed partial summation uses the maximal subinterval
sum times the amplitude bound. Complete the indicators
of all subintervals on one cyclic group of order
$\asymp 1+PM$ containing $D$. Their normalized Fourier
coefficients have a common majorant of mass $O(\log(2K))$
by the geometric sum formula. Thus a positive combination
of translates of the absolute full sum bounds the
maximum. Apply the triangle inequality in fourth norm
and periodicity. On each cell $dt/dy\asymp M$ and the
$y$ interval has length $O(PK)$, giving (1) on summing.

For $M\le\sqrt K$ count additive quadruples in $D$
to bound the integral by $O((1+PM)^3)$, sufficient
in (1). Otherwise put
$$
  \sigma=\log_M K,\qquad \omega=\kappa\sigma,\qquad
  J=\lceil M^2/K\rceil,\qquad C_h=\sum_n a_n\overline{a_{n+h}}.
$$
Here $P=M^{-\omega}$ and $J\ll PM$. Shift the sum
in (1) by $1,\ldots,J$ and average before applying
Cauchy–Schwarz over its enlarged support of size $O(PM)$.
The square is at most
$$
  O(PM/J)\sum_{|h|<J}(1-|h|/J)C_h e(-hy).
$$
Multiplying by the original square and integrating
leaves the same weights on $|C_h|^2$. It therefore
suffices that
$$
             \sum_{|h|<J}|C_h|^2\ll M^{2-2\omega+o(1)}.     \tag{2}
$$
Count terms for $|h|\le1$. Use symmetry and dyadic
bands $H<h\le2H$, truncated at $J-1$, with
$$
 \eta=\log_M H=2-\sigma-\rho,\qquad
 \rho\ge0,\qquad L=KH/M=M^\ell,\qquad \ell=1-\rho .
$$
On the intersection of the two index intervals the
phase is $A((x+h)\ln(x+h)-x\ln x)$. Its second
derivative is $-Ah/(x(x+h))$ and its third is
$O(KH/M^3)$. Use L15668 (3) after conjugation at
scales $M,KH$. Before conjugation the frequency is
$n=A\ln(1+h/x)\asymp L$ and subtracting $nx$ gives
$$
         Ah\ln h+hF(n),\qquad F(n)=-A\ln(1-\exp(-n/A)).
$$
The amplitude $\sqrt{x(x+h)/(Ah)}$ is monotone in $n$ and
$\ll M^{\rho/2}$. For any common interval $D'$ covering
the relevant frequencies, partial summation gives
$$
 |C_h|\ll M^{\rho/2}(E_h+\log M),\qquad
 E_h=\max_{I_h\subseteq D'}\left|\sum_{m\in I_h} e(hF(m))\right|
                                                               \tag{3}
$$
over subintervals $I_h$. The squared errors cost
$O(M^{2-\sigma+o(1)})$. If $KH\le M^{17/10}$, take
$D'$ of length $O(L)$ and count terms in (3). This
costs $O(M^{17/5-\sigma+o(1)})$ in (2), sufficient since
$\sigma\ge482/303$ and $\omega\le3/50$.

## 2. Pointwise input and the local mean

Use Bourgain's Theorem 4 for $T^{17/42}\le B\le\sqrt T$
in the form
$$
   \left|\sum_{B/2\le j\le B} e(T\Phi(j/B))\right|
         \ll_\varepsilon B^{1/2}T^{c+\varepsilon},
                  \qquad c=13/84.                           \tag{4}
$$
We assume uniformity for smooth real functions on
$[1/2,1]$ with fixed upper bounds in each derivative
order after subtracting a constant, and a common positive
lower bound for $|\Phi^{(i)}|$ for $i=2,3,4$.
For an interval on a compact positive range at scale
$X$ take $B$ a sufficiently small fixed multiple of $X$,
rounded down. Use boundedly many integer translates
of the indicated block on an enlarged compact range.
Translation and rescaling preserve the derivative
bounds with new constants. Partition overlaps and use
the completion from Section 1 on each block. The
twists $\theta j$, $|\theta|\le1/2$, add $O(B/T)$ to
the normalized first derivative and leave the higher
ones unchanged. Thus (4) applies to subintervals at
a logarithmic cost whenever the indicated scales fit.

For $T=KH>M^{17/10}$ use $X=L=T/M$. Then
$\log_T L>7/17>17/42$ and $L\le\sqrt T$. For
$m\asymp L$ the function $hF(m)$ satisfies these
conditions since
$-\ln(1-\exp(-x))+\ln x$ is analytic at zero and
$L/A=o(1)$. In particular $|F^{(i)}|\asymp K/L^i$
for every fixed positive order $i$. By (3) and (4)
$$
       |C_h|\ll M^{p+o(1)},\qquad p=1/2+c(2-\rho).
$$
Since $2p\le34/21$, this proves the band bound in
(2) unless we are in the closed region
$$
   \sigma\ge1/(d-1),\qquad \rho\ge0,\qquad
           \sigma+\rho-2\omega\le34/21.                     \tag{5}
$$

Split $(H,2H]$ into $O(1/P)$ cells of length $O(PH)$.
On each cell take a common $D'$ of length $\asymp PL$
within $m\asymp L$, possible by varying $h$ through
the cell and $x$ through $D$ in $A\ln(1+h/x)$. Write
$X=PL$, $f=HF$, and $\lambda=M^\tau$, $\tau=-1+2\rho$,
so $|f'''|\asymp\lambda$ and $|f''''|\ll\lambda/L$.
Choose $Q,R,N$ with exponents $q_0,r_0,n_0$ satisfying
$$
 \omega<q_0\le n_0\le-\tau/3,\quad
 0<r_0<\eta-\omega,\quad r_0+n_0\le\eta+q_0,\quad
 n_0<\ell-\omega,\quad \ell-\omega+\tau+q_0>0.                \tag{6}
$$
Our auxiliary mean will be
$$
  S_1=\frac1R\sum_{r=1}^R\left|\sum_{m\in D'}e(rF(m))\right|
                      \ll M^{D_0+o(1)}.                     \tag{7}
$$

On one level $V\le|C_h|<2V$ within a cell, partition
the cell into consecutive blocks of $R$ integers with
a possible short final block. Group the nonempty blocks
by the dyadic size of their level population. In one
class let $\mathcal A$ be the level indices, with
$\delta=|\mathcal A|/(PH)$ and populations between
$\xi R$ and $2\xi R$. Thus $\delta\ll\xi$ and each
$h\in\mathcal A$ has $O(\xi R)$ neighbors of the class
at distance below $R$.

We apply the differencing and double large sieve in
Section 3 of L15668, keeping track of both shorter
lengths. The mean of $E_h$ over $\mathcal A$ with
denominator $PH$ reduces by completion to common sums
on $D'$ with a linear twist and coefficients of modulus
at most one supported on $\mathcal A$. Average over
$R,Q$ shifts of $h,m$ respectively. The enlarged support
has size $O((\delta/\xi)PH X)$ since each occupied block
expands by at most $R$. Thus in the square the factor
multiplying the correlations is
$$
   O\left(\frac{\delta}{\xi}\frac{X}{PHQR}\right)
                  =O\left(\frac{\delta}{\xi}\frac L{HQR}\right).     \tag{8}
$$
For the zero shift, $q=0,r\ne0$, and $r=0,q\ne0$ the
costs including (8) are respectively
$$
   \ll\delta X^2/(QR),\qquad \ll\delta XS_1/Q,\qquad
                         \ll\delta X^2\sqrt{Q\lambda}/R .
$$
For the last use L15668 (1) with length $X$ and
second derivative of size $|q|\lambda$, then sum
using $XQ\lambda\gg1$.

For $rq\ne0$ lose $O(\delta XN)$ in the square by
removing $Q+N$ endpoints on each side and averaging
translations $1\le n\le N$, since each interval loses
$O(N)$ terms. In the phase
$hF(m+n+q)-(h+r)F(m+n)$ discard the Taylor remainder
by partial summation as in L15668. Its size is
$O(\lambda N^3)$ and its derivative $O(\lambda N^3/L)$.
The linear twist contributes only a coefficient. This
leaves the vectors
$$
 (-F,F',F''/2)(m),\qquad (r,hq-rn,hq^2+2hqn-rn^2).
$$
Reduce the first two real coordinates modulo one. In
the third subtract its value at a central point of $D'$
and absorb the constant phase into the coefficients on
the integer side. The widths can thus be taken to be
$$
       (1,1,X\lambda/H),\qquad (R,HQ,HQN),
$$
by (6) and the bound on $F'''$. Each pairwise product
is bounded below. Use L15668 (13) after splitting $q$
by sign and dyadic size. With the two pair counts
$B_x,B_y$ this part of the original square costs at most
$$
 M^{o(1)}\frac{\delta}{\xi}\frac L{HQRN}
         \big(X\lambda R H Q^2 N B_x B_y\big)^{1/2}.          \tag{9}
$$
The real tests use reciprocal integer widths, and
conversely. The first two integer tests require equality.

## 3. The two outer counts and interpolation

The last real test forces the gap $w$ between indices
to be $O(U)$ with $U=1/(\lambda QN)$. For positive $w$
the second coordinate difference of real vectors has
derivative of constant sign and size $\asymp w\lambda/H$.
Its distance to an integer must be $O(1/(HQ))$, giving
$O((1+Xw\lambda/H)(1+1/(w\lambda Q)))$ choices. Hence
$$
 \begin{aligned}
 B_x&\ll X+U+X\lambda U^2/H+\log(2M)/(\lambda Q)+XU/(HQ)\\
    &\ll X M^{b_x+o(1)},\qquad
 b_x=\max(0,-\tau-\eta-2q_0-n_0).
 \end{aligned}
$$
Indeed $X\lambda Q\gg1$ and $\lambda U=1/(QN)$.

For the integer count hold $h$ fixed. By negation
symmetry take $q,q'>0$ of size $D_1$ in one dyadic
band. Put $d'=n-n'$. By L15668 (4) we have
$$
 \begin{aligned}
 hq-h'q'&=rd',\\
 \Delta&=hq^2-h'q'^2+d'(hq+h'q')\\
       &=hq(q-q'+2d')+rd'(q'-d'),\\
 |\Delta|&\ll H/(X\lambda)\le H/P
 \end{aligned}
$$
since $L\lambda=M^\rho$. For $d'=0$ the first two
lines imply $|q-q'|\ll1/(PD_1)$, so this costs
$O(\xi RN(D_1+1/P))$ since $h'$ is determined.
In general $|d'|\ll D_1+1/(PD_1)$. For $D_1$ below
a large constant times $P^{-1/2}$ count $q,q',d',r,n'$
directly for a cost $O(RNP^{-3/2})$.

Above the cutoff, $|d'|\ll D_1$ and $|q'-d'|\gg D_1$.
Indeed if $d'$ is too close to $q'$, the first summand
in the last expression for $\Delta$ has size
$\gg HD_1^2$ and the second cannot cancel it. For
$d'\ne0$ and fixed $q',d'$ that expression gives
$O(1+1/(PD_1)+R|d'|/H)$ possible $q$ by bounding
$|q-q'+2d'|$. Each leaves at most
$$
   O\left(1+\frac{\gcd(q',d')}{D_1}
                   \min(R,H/(PD_1|d'|))\right)
$$
choices of $r$ by the interval restriction and the
congruence modulo $q'$. Summing the product costs
at most $M^{o(1)}$ times
$$
  D_1^2+D_1/P+RD_1^3/H+\sqrt{RH/P}+R/P
$$
before counting $n'$. Indeed the first three costs
come from the additive one. Use the two divisor sums
in the proof of L15668 (5) for the other part. Against
one they give $\min(RD_1,H/(PD_1))$ up to logs, at
most $\sqrt{RH/P}$. Against $1/(PD_1)$ use the length
$R$ and against $R|d'|/H$ use $H/(PD_1|d'|)$.
Since $Q\gg1/P$, summing over classes and first indices
now gives
$$
 \begin{aligned}
 B_y&\ll M^{o(1)}\delta PH RQN(\xi+M^{-z}),\\
 z&=\min\big(r_0-q_0,\ \eta-2q_0,\ q_0-(\eta-r_0+\omega)/2,\
                     q_0-3\omega/2,\ r_0-\omega\big).
 \end{aligned}
$$

In (9), one factor $P$ comes from the volume, one
from $B_x$, and one from $B_y$. Take square roots
and use $\delta\ll\xi$. The contribution to the mean
of $E_h$ with denominator $PH$ is at most
$$
  M^{o(1)}(\delta^{1/2}+\delta^{1/4}M^{-z/4})
               P^{3/4} L(Q\lambda M^{b_x})^{1/4}.
$$
This absorbs the case $r=0,q\ne0$ above. Including
(3) and (7) gives
$$
 \begin{aligned}
 \delta V&\ll M^{o(1)}\left(\delta^{1/2}M^{\max(t_0,t_3)}
                        +\delta^{1/4}M^{t_3-z/4}\right),\\
 t_0&=\rho/2+\max\big(\ell-\omega-(q_0+r_0)/2,\
           (\ell-\omega+D_0-q_0)/2,\ (\ell-\omega+n_0)/2\big),\\
 t_3&=(3+q_0-3\omega+b_x)/4 .
 \end{aligned}
$$
Here the endpoint cost absorbs the transform error.
Thus it suffices to prove (6), (7), and
$$
  2\max(t_0,t_3)\le\sigma+\rho-2\omega,\qquad
  4t_3-z+2p\le3(\sigma+\rho-2\omega).                         \tag{10}
$$
Indeed if the first term dominates, square after dividing
by $\delta^{1/2}$. Otherwise use
$\delta V^2=(\delta^{3/4}V)^{4/3}V^{2/3}$ and the
pointwise estimate for $V$. Either way
$\delta V^2\ll M^{\sigma+\rho-2\omega+o(1)}$.
Multiplying by $PH$ and summing $O(1/P)$ cells gives
the desired bound (2), allowing logarithmically many
levels above one, population classes, and dyadic bands.
Terms below one cost at most $O(J)$.

## 4. The auxiliary mean for the two radii

Use the following two rows.
$$
\begin{array}{c|c|c}
  d & \kappa & s\\ \hline
  785/482 & 0 & 482/303\\
  57/35-11\kappa/35 & [0,1/250] & 35/22
\end{array}
$$
In either case (5) imposes $\sigma-\omega/2\ge s$.
Choose
$$
 q_0=2s-3,\quad r_0=2-s-q_0,\quad n_0=3/10,\quad
                D_0=\sigma+\rho+q_0-1-\omega .
$$
We prove (7) with these parameters. For
$r\asymp M^v$, $0\le v\le r_0$, write
$$
 t(v)=\sigma-3+3\rho+v,\qquad
 a(v)=\max(\ell+t(v)/6,\ \ell/2-t(v)/6).
$$
Here $|(rF)'''|\asymp M^{t(v)}$ with
$-3\ell<t(v)<0$. By L15668 (2) at length scale $L$,
the inner sum of (7) is $O(M^{a(v)})$. Through
$v=2/11$ this suffices since $a(v)+v-r_0<D_0$,
including the term $r=1$. Section 6 gives the exact
arithmetic for these and the remaining comparisons.

For larger bands take $H'=M^v$ the integer dyadic
lower endpoint and extend any final partial band by
positivity. We bound the full band mean at denominator
$H'$. Put $\lambda'=M^{t(v)}$ and
$$
 \begin{aligned}
 b&=11s-17,\qquad q'=b-v,\qquad
 r'=2-2(s+q_0-1)-q',\qquad n'=b-r',\\
 Q'&=\lfloor M^{q'}\rfloor,\qquad
 R'=\lfloor M^{r'}/2\rfloor,\qquad N'=\lfloor M^{n'}\rfloor .
 \end{aligned}
$$
For $2/11\le v\le r_0$ these satisfy
$$
 \begin{gathered}
 0<r'<v,\qquad 0<q'\le n'\le-t(v)/3,\qquad
 n'<\ell-\omega,\qquad \ell-\omega+t(v)+q'>0,\\
 r'+n'=v+q'=b,\qquad
 q'\le2v,\qquad q'\le v+r',\qquad v\le r'+q'/2.             \tag{11}
 \end{gathered}
$$
In particular $R'N'\le H'Q'$ for large $M$. The cutoff
$2/11$ ensures $q'\le v+r'$ even for $b=1/2$.

Use Section 2 again with $H'F$ and primed parameters,
now over the entire $H'$ band, still on $D'$ of length
$\asymp X=PL$. In (8) use $X/(H'Q'R')$, since there is
no restriction in $h$. The recentered third coordinate
has width $O(X\lambda'/H')$ and the Taylor remainder
still has bounded variation because $X\ll L$.
The integer count is
$\ll M^{o(1)}H'R'Q'N'$ by L15668 (6), since the last
three comparisons in (11) are its size requirements
and $\Omega=\max(1,1/(X\lambda'))\ll Q'$.
We show next that the real count is $\ll LM^{o(1)}$,
allowing the whole length $L$.

Consequently the analogue of (9) gives a contribution
to the unsquared mean
$\ll M^{o(1)} L^{1/4}X^{3/4}(Q'\lambda')^{1/4}$.
This absorbs the $r=0,q\ne0$ shift. For the new auxiliary
sum inside this estimate use the pointwise bound $a(w)$
with $0\le w\le r'$. The four costs in the mean have
exponents at most
$$
 \ell-\omega-(q'+r')/2,\quad
 \ell-3\omega/4+(q'+t(v))/4,\quad
 \max_{0\le w\le r'}(\ell-\omega+a(w)-q')/2,\quad
 (\ell-\omega+n')/2 .                                       \tag{12}
$$
All four are at most $D_0$. This gives (7) on summing
the bands, subject to the real count.

## 5. The three conditions on a real pair

Let $\|x\|$ denote distance to the nearest integer.
The diagonal costs $O(L)$. By symmetry take positive
gaps $w$ and put $g_w(x)=F(x+w)-F(x)$. The tests are
$$
 |H'g_w''(m)|\ll1/(Q'N'),\qquad
 \|g_w'(m)\|\ll1/(H'Q'),\qquad \|g_w(m)\|\ll1/R'.
$$
The first implies $w\ll M^{-t(v)-q'-n'}$. Work in
dyadic bands $w\asymp W=M^\alpha$, allowing constant
factors at the ends. For $x\asymp L$,
$$
     g_w'(x)\asymp KW/L^2,\qquad -g_w''(x)\asymp KW/L^3 .
$$
The second test requires $g_w'(m)=k+O(M^{-b})$ for
some integer $k$. By monotonicity the count per gap is
$\ll(1+KW/L^2)(1+M^{-b}L^3/(KW))$. For $W\le M^b$
the resulting costs $W,KW^2/L^2,M^{-b}L^3/K,LWM^{-b}$
are each $O(L)$.

Now let $b\le\alpha\le-t(v)-q'-n'$. Both quantities
added to one grow as fixed powers, so $k\asymp KW/L^2$.
For each such $k$ solve $g_w'(X_w)=k$ on an enlarged
interval $X_w\asymp L$ for every real $w$ on the band.
To justify this, put
$$
 w=Wy,\qquad \chi=kL^2/(AW),\qquad T=AW/L .
$$
Here $\chi,y$ stay in compact positive intervals.
Uniformly on compact positive rectangles in $x,y$,
$$
 \frac{g_{Wy}(Lx)-kLx}{T}
           =-y/x-\chi x+O(W/L+L/A).                         \tag{13}
$$
The analytic expansion of Section 2 gives this with
any fixed number of derivatives, since the logarithmic
difference is $-\ln(1+Wy/(Lx))$ and the regular part
has difference $O(W/A)$. Both errors after scaling tend
to zero. The limiting stationary point in $x$ is
$\sqrt{y/\chi}$ and the second derivative is strictly
negative. Take a compact interval containing all these
points in its interior. The derivative has opposite
signs at the ends, giving existence and uniqueness
for large $M$. Implicit differentiation gives, smoothly
in $y$,
$$
 G_k(w)=g_w(X_w)-kX_w,\qquad
          \phi(y)=G_k(Wy)/T=-2\sqrt{\chi y}+o(1).
$$

Since $|m-X_w|\ll M^{-b} L^3/(KW)$ and $km$ is an
integer, Taylor expansion of $g_w(x)-kx$ at $X_w$
converts the last test to
$$
       \|G_k(w)\|\ll M^{-r'}+M^{-2b}L^3/(KW)\ll M^{-u},
                     \qquad u=\alpha-b.                    \tag{14}
$$

For integers $1\le j\le M^u$ write $T_j=jT$,
$T\asymp M^g$, $g=\sigma-1+\rho+\alpha$. We claim
$$
   \left|\sum_{w\asymp W}e(jG_k(w))\right|
      \ll M^{o(1)} W^{1/2} T_j^c \le M^{b+o(1)}.            \tag{15}
$$
The numerical conditions are
$$
  42\alpha>17(g+u),\qquad 42(g-\alpha)>17g,\qquad
                   \alpha/2+c(g+u)\le b.                    \tag{16}
$$
If $W\le\sqrt{T_j}$ use (4) at scale a small constant
times $W$. The first condition gives the lower length
test and $\phi$ meets all derivative requirements by
(13).

For $W>\sqrt{T_j}$ make a third transform, L15668 (3),
on the integer endpoints with scales $W,T_j$. Indeed
$\phi'<0,\ \phi''>0,\ \phi'''<0$ with magnitudes bounded
below. Write the negative dual frequencies as $-n$
and set $U_j=T_j/W$, $z'=n/U_j\asymp1$. The phase divided
by $T_j$ is, apart from an additive constant, the
stationary value of
$$
    \phi(y)+z'y,\qquad \phi'(y)=-z'.
$$
It tends smoothly to $-\chi/z'$, since the limiting
stationary point is $y=\chi/(z')^2$. Here one first
enlarges the compact positive range of $z'$ containing
the dual interval, then that of $y$ to contain all the
stationary points in its interior. The same derivative
argument as for (13) applies with positive curvature.
The transformed phase therefore meets (4) at scale
a small constant times $U_j$. The upper test follows
from $U_j<\sqrt{T_j}$ and the lower test follows from
the second inequality in (16), as $U_j/T_j^{17/42}$
is smallest at $j=1$.

The amplitude is monotone by the sign of $\phi'''$
and has size $O(W/\sqrt{T_j})$. Partial summation and
(4) thus give the first bound in (15) since
$(W/\sqrt{T_j})U_j^{1/2}=W^{1/2}$. The error
$O(W/\sqrt{T_j}+\log M)$ fits the same estimate.
The third inequality of (16) finishes (15).

Take $J_0=\lfloor c_0M^u\rfloor$ with a sufficiently
small fixed $c_0>0$. The weight
$|J_0^{-1}\sum_{l=1}^{J_0}e(lx)|^2$ is bounded below
by a positive constant on the window in (14), by the
geometric sum formula. For bounded $M^u$ count all
$w$ directly. Otherwise the coefficients of this weight
are nonnegative and sum to one, with constant term
$1/J_0$. By (15) the count per $k$ is
$\ll W/M^u+M^{b+o(1)}\ll M^{b+o(1)}$. Multiplying by
$O(KW/L^2)$ choices of $k$ and $O(M^{-b}L^3/(KW))$
choices of $m$ per $k,w$ gives $\ll LM^{o(1)}$.
This proves the real count on summing over bands.

## 6. Rational comparisons

For clarity here are the finite checks behind the proof.
Use $\omega$ as a coordinate. For each $s$ take the
endpoints $k$ of its $\kappa$ interval in Section 4.
With $l=s/(1-k/2)$ and $h=(34/21)/(1-2k)$ test
$$
 (\sigma,\rho)=(l,0),\ (h,0),\ (l,(h-l)(1-2k)),\qquad
                       \omega=k\sigma .
$$
These give all vertices of (5) in the indicated range.
Indeed off both ratio faces a vertex would require
$\rho=0$, $\sigma-\omega/2=s$, and
$\sigma+\rho-2\omega=34/21$ together, impossible since
$s<34/21$ and $\omega\ge0$. At fixed ratio the section
is the triangle displayed.

Split maxima and minima into their affine comparisons.
For each vertex substitute $v=0,2/11$ for the small
bands and $v=2/11,r_0$ for the rest. For the latter
test $w=0,r'$ in (12) and $\alpha=b,-t(v)-q'-n'$
in Section 5. Test both endpoints even if reversed, so
the affine comparisons on each endpoint graph suffice.
Explicitly for Section 5 the additional tests beyond
(16) are
$$
 \begin{aligned}
 \max(b,\sigma+2b-2\ell,3\ell-\sigma-b)&\le\ell,\\
 \alpha&<\ell,\qquad \sigma-2\ell+\alpha>0,\qquad
                      3\ell-\sigma-\alpha-b>0,\\
 r'&\ge u,\qquad 3\ell-2b-\sigma-\alpha\le-u .
 \end{aligned}
$$
Substitution gives (6), (11), $b_x=0$, and
$-3\ell<t(v)<0$. The minimum right side minus left side
in the first comparison of (10) is zero. The other
margins are as follows. For (12) subtract each entry
from $D_0$.

| Comparison | $s=482/303$ | $s=35/22$ |
| --- | ---: | ---: |
| $D_0-a(v)-v+r_0$ through $2/11$ | $455/19998$ | $313/16467$ |
| (12), first and second | $0$ | $0$ |
| (12), third | $35/3636$ | $731/65868$ |
| (12), fourth | $617/6666$ | $1/11$ |
| (16), last | $1/2121$ | $1/132$ |
| (10), second | $38/2121$ | $526/115269$ |

The [[theory/g0_cycles/L15881_longer_radius_for_the_exponential_rank_profile/evidence/_index|rational checks]]
give the substitutions, including the strict length
tests in (16). This proves (7), hence (2) and the
stated moment on summing (1).
