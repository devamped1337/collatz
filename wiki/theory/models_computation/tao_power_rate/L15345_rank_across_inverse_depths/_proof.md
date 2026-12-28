---
name: theory/models_computation/tao_power_rate/L15345_rank_across_inverse_depths/_proof
desc: |
  A recurrence propagates the two end bounds through the
  interior. Complementary minors bound its coefficients, and
  the two endpoint valuations act on the same scalar. A short
  outgoing recurrence gives a further bound across the record.
tags: []
sources: []
created: 2026-12-26T03:30:33Z
updated: 2026-12-26T05:02:01Z
---

# theory/models_computation/tao_power_rate/L15345_rank_across_inverse_depths/_proof

***

Proof of [[theory/models_computation/tao_power_rate/L15345_rank_across_inverse_depths/_index|the rank bounds across inverse depths]].
Use the notation of the statement. In particular
$\rho=3/2$, $q=1/\rho$ and logs are binary. Write $D$ for
the forward shift within a list, except that the scalar
$D$ of the true future statement is written $D_*$ below.

## 1. Shapes and coefficients

For a fixed list, once the columns become dependent the
rank cannot increase as columns are added and rows removed.
Indeed all kernel elements remain relations and shifting one
of maximal degree gives another independent one. Transposition
now shows that full width $w$ implies rank at least
$\min(h,k,w)$ in every shape. Multiplying the list by a
nonzero geometric progression or reversing it preserves
these ranks by diagonal scaling or reversal of rows and
columns.

We use the following coefficient estimate. Take dyadic data
$z_0,\ldots,z_{H+r-2}$ with
$$
  |z_i|\le E w^i,\qquad v_2(z_i)\ge-p-\alpha i,\qquad
  E,w>0,\quad\alpha\ge0,\quad v_2(0)=+\infty .
$$
Let a primitive integral polynomial $P=\sum p_i X^i$ of
degree $r<H$ have its $l=H-r$ successive coefficient shifts
orthogonal to the $r$ independent rows $(z_{i+j})_{j<H}$,
$0\le i<r$. Put
$$
  T_P=\max_i 2^{\alpha i-v_2(p_i)},\quad
  N_u(P)=\sum_i |p_i|u^i,\quad
  \gamma=\alpha+\log w.
$$
Write $V_l(B)$ for the Euclidean volume of the coefficient
vectors of $B,XB,\ldots,X^{l-1}B$, and $M(B)$ for the
absolute leading coefficient times the product over roots
of the larger of one and their moduli. Then
$$
 \begin{aligned}
 M(P(wX))^l&\le V_l(P(wX)),\\
 \log V_l(P(wX))+l\log T_P
   &\le r\left(\log E+p+\tfrac12\log H+\gamma(H-1)\right),\\
 N_u(P)&\le(1+u/w)^r M(P(wX))\qquad(u>0).                     \tag{3}
 \end{aligned}
$$
For $r=0$ use $P=\pm1$.

To prove this, the unweighted data and shift matrices span
orthogonal complements. Their complementary maximal minors
are proportional up to signs, data minors equaling shift
minors times a fixed nonzero rational $I$ up to sign. Reduce
bases to $[I_r,A]$ and $[-A^\top,I_l]$ after a column
permutation to see this. The shift minors have gcd one since
the shifts stay independent modulo every prime. Thus $I$
is dyadic.

Write $a_j=j(j-1)/2$ and $K=a_H+a_r-a_l=r(H-1)$.
Let $i$ be the first index giving $T_P$. The shift minor
on columns $i$ through $i+l-1$ has valuation $l v_2(p_i)$.
Every nondiagonal product uses an earlier coefficient, and
the sum of indices is fixed at $li$, so its valuation is
strictly higher. In the complementary data minor the sum
of indices is $K-li$. Hence
$$
 \log |I|\ge v_2(I)\ge-rp-\alpha K+l\log T_P .
$$
Scale data entry $(i,j)$ by $w^{-i-j}$. By complementary
scaling the new data volume is $|I| w^{-K} V_l(P(wX))$,
as follows by summing squared minors. Hadamard bounds it by
$(E\sqrt H)^r$. Combining gives the second line in (3).

Each orthogonalization residual on the polynomial side is
$P(wX)$ times a monic polynomial, so its coefficient norm
is at least $M(P(wX))$. Indeed reflecting any factor
$X-z$ with $|z|>1$ to $1-\bar z X$ preserves modulus on
the unit circle, hence the coefficient norm, and the new
leading coefficient has modulus equal to the measure.
Multiplying proves the first line. Expanding in roots gives
the last line.

### Divided derivatives

We need a second estimate for the sum of absolute coefficients.
For positive $u$ and integers $d,j>0$ put $H=d+j$ and write
$$
 J_{d,j}(u)=\operatorname{vol}\left(
    \binom ni u^{n-i}\right)_{0\le i<j,\,0\le n<H}.
$$
Use zero when $i>n$. For any polynomial $B$ of degree at
most $d$, apply these divided derivatives at $|z|=u$ to the
first $j$ shifts of $B$. The determinant equals $B(z)^j$ by
changing the monomial multipliers to $(X-z)^i$. The derivative
volume at $z$ equals that at $u$ by row and column phases.
Cauchy-Binet and Cauchy-Schwarz give
$$
 \max_{|z|=u}|B(z)|^j\le V_j(B)J_{d,j}(u).
$$
Passing to $N_u(B)$ costs at most $\sqrt{d+1}$ by Parseval.
The same estimate uses the same shift volume for the reversal
$X^dB(1/X)$, by reversing rows and columns.

For $d\to\infty$, $j/d\to w>0$ define
$$
 \begin{aligned}
 D_0(w)&=\frac{(1+2w)^2\log(1+2w)-2(1+w)^2\log(1+w)}{4w}
             -\frac w2\log w-w,\\
 J_w(u)&=D_0(w)+\tfrac12\log u+
            \left(\tfrac12+\tfrac1{4w}\right)\log\frac{(1+u)^2}{4u}.
 \end{aligned}
$$
For fixed $0<u\le1$ we have
$$
 \frac{\log J_{d,j}(u)}{dj}\le J_w(u)+o(1).                    \tag{3a}
$$
At one there is an exact product
$$
 J_{d,j}(1)^2=\prod_{i<j}\binom{H+i}{2i+1}/\binom{2i}i.
$$
To see this, orthogonalize the functions $\binom xi$ on
$0,\ldots,H-1$. Apply $i$ forward differences to
$\binom xi\binom{x-H}i$. Its new leading coefficient is
$\binom{2i}i/i!$. Summation by parts kills lower powers as
the product vanishes at the first $i$ sites and at
$H,\ldots,H+i-1$. The inner product with $\binom xi$ is
$$
 \sum_{x=i}^{H-1}\binom xi\binom{H-1+i-x}i=\binom{H+i}{2i+1}.
$$
Dividing by $\binom{2i}i$ gives the squared residual.
Stirling's formula and a Riemann sum give $D_0(w)$ in (3a),
by integrating
$$
 (1+w+x)\log(1+w+x)-(1+w-x)\log(1+w-x)-2x\log x-4x
$$
from zero to $w$ and dividing by $2w$.

For the other radii $J_{d,j}(u)=V_d((X-u)^j)$.
The derivative and shift rows are orthogonal and have
complementary minors one on the first $j$ and last $d$
columns respectively. Thus the volumes agree.
By Parseval the squared volume is the Gram determinant of
$1,z,\ldots,z^{d-1}$ on the circle with weight $|z-u|^{2j}$
against normalized arc length. Center the frequencies by
multiplying by $z^{-(d-1)/2}$ on $z=e^{i\varphi}$ with
$-\pi\le\varphi\le\pi$. Separate cosines and sines. With
$x=\cos\varphi$ there are two orthogonal blocks of consecutive
polynomial degrees from zero, of sizes $n_1,n_2$ summing to
$d$ and differing by at most one. The additional weights
against $dx/(\pi\sqrt{1-x^2})$ are $1,1-x^2$ for odd $d$
and $(1+x)/2,(1-x)/2$ for even $d$, by factoring out
$\sin\varphi$ or the half-angle factors. The basis constants
cancel in comparison to radius one.

Put $A=(1+u)^2/(4u)\ge1$ and $x=A(1+y)-1$. The new interval
lies in $[-1,1]$, with
$1+u^2-2ux=u A\cdot 2(1-y)$. Changing to monomials in $y$
costs $A^{2\binom{n_i}2}$ in the determinant of each block.
Apart from $[2(1-y)]^j$ and the constant $(uA)^j$, the
remaining measure has mass at most one. Its quadratic form
with the common weight is at most $O(H^3)$ times the form
for the corresponding block at one on the whole interval.
Indeed for any polynomial $f$ of degree below $n_i$, the
nonnegative trigonometric polynomial
$$
 |f(\cos\varphi)|^2[2(1-\cos\varphi)]^j
$$
has degree at most $2H$. Its maximum is at most $4H+1$
times its unweighted mean by the Fourier coefficients.
Removing neighborhoods of radius $c/H$ around $0,\pi$ modulo
$2\pi$ loses at most half this mean for fixed small $c>0$.
Elsewhere all additional weights are $\gg H^{-2}$. This
proves the form comparison. Taking determinants gives
$$
 J_{d,j}(u)^2\le J_{d,j}(1)^2
       (uA)^{jd} A^{2\sum_i\binom{n_i}2}\,2^{O(d\log H)}.
$$
Since $2\sum_i\binom{n_i}2=d^2/2+O(d)$ this proves (3a).

## 2. The size of independent choices

Use the forward orientation $-L\le i\le R$. For the finite
test take $n=R+J$, shortening the original comparison if
necessary. A failure would persist at greater depths by
appending the same path. Continue all paths to $S^n v$
and put $Y=2^{H_n(v)}S^n v/3^n$. For a permanent winner
take $Y=B$. Put $Q_i=C_i/\rho^i=2^{\ell_i}x_i/3^i$.
On any individual path $Q$ gains $2^\ell/3^{i+1}$ at
a step from label $\ell$ on level $i$.

### Finite comparison

Write $D'=Y/v$. Every reference site through $n$ is at
least $v$, by the value test at each prefix, or since the
multiplier test forces the prefix multiplier at least one
by comparing with the empty path. Hence
$$
 1\le D'\le(1+1/(3v))^n .
$$
Every nonnegative-level gain on a chosen path is at most
$D'/3$. In the value test each such site is at least $v$,
so divide its phase, at most $Y$, by three times the site.
In the multiplier test $2^\ell\le3^i$ by comparing the
remaining path to the terminal. At level zero $2^\ell\le D'$
in either case. Thus at level $-k$ on a path coming through
zero, $2^\ell\le D'2^{-k}$. The total gain on the negative
levels from $i<0$ is at most $D'(\rho^{-i}-1)$.

Put $c_d=C_{R-d}$ and $f_d=G_{R-1-d}=2c_d-3c_{d+1}$.
From $R-d$ onward there are at most $d+J$ nonnegative-level
steps, so
$$
 \begin{aligned}
 0<c_d&\le Y\rho^R q^d,\\
 |c_d-Y\rho^R q^d|&\le D'[(d+J)\rho^R q^d+1].                 \tag{4}
 \end{aligned}
$$
Write $u=R/N$, $u'=u(1-1/W)$ and $w=q^{u'}$ for this
comparison. For $0\le d\le N$ we have
$\rho^R w^d\ge1$ and $d(q/w)^d\le d q^{d/W}=O(W)$.
Thus the error in (4) is at most $E_1 w^d$ with
$E_1=O(D'\rho^R(1+J+W))$, and $|f_d|\le5E_1 w^d$.
Use $E_1\ge1$. Since $N\ge W/\theta$, $v=2^W$ and
$J=2^{o(W)}$ or zero, $\log D'=O((R+J)/v)=o(N)$.
In particular $\log E_1\le\beta R+o(N)$.

### Permanent comparison

Here $0<Q_i\le B$. We have
$$
 B-Q_i\le E_0+\mathbf1_{i<0}\rho^{-i}.                        \tag{4a}
$$
For permanent winners use [[theory/models_computation/tao_power_rate/L15343_critical_records_in_every_escaping_component/_proof|L15343, Sections 2 to 4]].
Write $a=.95$, or $a=.906311$ using the simple path estimate
of [[theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/_index|L14098]]. On every simple escaping path the
reciprocal sum over sites above $X$ is $O(X^{a-1})$, by
dyadic summation. Also $x\le A(x)\le Kx$ for an absolute $K$,
and $A(x)=B3^i2^{-\ell}$ on level $i$. All units at or after
zero are at least $B/K$, by the respective tail comparisons
of $A$ and ordinary value. Hence
$$
 Q_i=B x_i/A(x_i)=B-O(B^a)\quad(i\ge0)
$$
by the product for $A$ along the **individual** future of
$x_i$. Again labels at zero are nonpositive. This follows
immediately for the multiplier test. For the value test
$B/v=1+O(B^{a-1})<2$, and a positive label would force
$x\le B/2<v$. Here use $E_0=O(B^a)$.

From level $-j$ to zero any such path ends at a nonpositive
label. Thus a label at level $-k$ on it is at most $-k$.
The total gain over the negative levels is at most
$\sum_{k=1}^j3^{k-1}2^{-k}=\rho^j-1$. This completes (4a).

For the improved permanent bound with short meetings only
on $R-m-1\le i\le R$, compare the actual and chosen paths at
their meetings. Each gain at a nonnegative level is $O(1)$
since $A(x)\ge B/K$. On this right end,
$$
 |Q_i-v|\le F_0+\mathbf1_{i<0}\rho^{-i},\qquad
 F_0=O(1+\max_{R-m-1\le i\le R}t_i)=2^{o(W)}.                  \tag{5}
$$
We can take $F_0\ge1$ here. The negative term uses the same
geometric sum as above.

## 3. Two end conditions suffice

Use the reversed lists. Write $c_d=C_{R-d}$
and $f_d=G_{R-1-d}=2c_d-3c_{d+1}$. Suppose a fit of order
$m$ exists on $f$. Take a primitive integral $P$ of least
degree $r\le m$ on the **same** $H=N-m$ rows. Then
$(2-3D)P(D)$ kills $c$ on those rows. A fit of order
$m+1$ directly on $c$ would also supply a relation of
degree at most $m+1$ on these $H$ rows.

Either relation extends (2) to all $d$, in the form
$v_2(c_d)\ge-b-\alpha d$. Otherwise align the first minimum
of $v_2(c_d)+\alpha d$ with the last minimum of
$v_2(a_i)-\alpha i$ among the coefficients $a_i$ of the
relation. The offending index is at least $m+1$ from both
ends, so this row is available. Earlier coefficients see
earlier data, and later coefficients lose on their own
weight. The resulting unique term of least valuation cannot
sum to zero. Consequently
$$
 v_2(f_d)\ge-b-\alpha-\alpha d.
$$

Use (3) on $f$ with $p=b+\alpha$. The first $r$ rows of
length $H$ are independent by minimality. Each is orthogonal
to the $H-r$ shifts of $P$, since the starting indices
are at most $H-2$. Below $t=m$, and later $t=m+1$, with
$H=N-t$ and $\ell=H-r$. In both cases $2t<N$ eventually
by the parameter bounds in Section 4.

For a fit on $f$ put $S_j=P(D)c_j$, $0\le j\le N-t$.
Then $S_j=q^jS_0$. There are two possibilities.

* **Nonzero sums.** Dyadicity at the other end forces
  $v_3(S_0)\ge N-t$, and $v_2(S_0)\ge-b-\log T_P$.
  Its absolute value is at least the product of these prime
  powers. Use $|S_0|\le Y\rho^R N_q(P)$ to get
  $$
   \Delta:=\theta L+R-W-b
    \le\theta t+\log(T_P N_q(P))+\log Y-W.                    \tag{6}
  $$
* **Zero sums.** We have $P(q)\ne0$, since division by
  $2-3X$ would otherwise give a smaller relation on the
  same $f$ rows. Thus $|P(q)|\ge3^{-r}$. In the finite
  case (4) with $S_0=0$ gives, after cancelling $D'$,
  $$
   v\rho^R 3^{-r}\le(t+J)\rho^R N_q(P)+N_1(P).              \tag{7}
  $$
  In the permanent case use $B,E_0$ instead of $v,t+J$
  by (4a). For (5) use $v,F_0$. Always $T_P\ge1$ by
  primitivity.

Once the $f$ fit has been excluded, suppose $c$ has a fit
of order $t=m+1$. Its polynomial kills $N-t$ rows on $f$.
By Section 1 the rank on those rows with $t+1$ columns is
at least $m+1$ since $N\ge2m+2$. Thus the kernel has
dimension one. A primitive generator is again of least
degree on those rows. Now all its $c$ sums vanish by
hypothesis. The valuation extension above used exactly the
original two ends, and (5) now covers $d=0,\ldots,m+1$.
This is why the short meeting assumption for costs includes
one extra position. The difference bound alone used it only
through $m$. Apply the zero test again, without (6).

## 4. Strict margins

Put $x=m/W$, $z=m/N$, $u=R/N$, $\gamma_0=1.5-\beta$.
In each case let $\lambda$ be the denominator in the bound
on $m$. We have
$$
 W/N\le\theta-\beta u-\lambda z,\quad
 W/N\le\frac{\theta-\beta u}{1+\lambda x},\quad
 z\le\frac{\theta x}{1+\lambda x}.
$$
The change from $m/N$ to $t/N$ is $O(1/N)$. Throughout,
$(1+\log N)/N=o(1)$ uniformly since $N\ge W/\theta$.

### Finite comparisons

Use $w=q^{u'}$ and $E=5E_1$ as in Section 2. Set
$U=P(wX)$ and $\kappa=t/(N-2t)$. The bounds on $m$ give
$$
 \kappa\le
 \frac{(\theta-\beta u)\,.234}{1+(4.27-2\theta+2\beta u)\,.234}
 +O(1/N)\le K(u)+O(1/N),\qquad K(u)=.295-.142u.
$$
The last inequality uses convexity and the two endpoints.
Thus $\kappa<.3$ eventually. By (3),
$$
 \log(T_P V_\ell(U)^{1/\ell})
 \le\frac r{H-r}
 \left(\log(5E_1)+b+1.5+\tfrac12\log H+(1.5-\beta u')(H-1)\right).
$$
The right side increases with $r$. At $r=t$, divided by
$t$, it is at most
$$
 1.5+(1.5+\beta u)\kappa+o(1)                                \tag{8}
$$
using $\log E_1\le\beta R+o(N)$ and $b=o(W)$.

For an improvement at radius one put
$F(0)=0$, $F(k)=k(.29-\tfrac14\log k)$ for $0<k\le.3$.
Then $1-D_0(1/k)\ge F(k)$. Indeed
$$
 f(k)=2(1+k)^2\ln(1+k)-(2+k)^2\ln(1+k/2)
$$
has $f(0)=f'(0)=0$ and
$f''(k)=3+4\ln(1+k)-2\ln(1+k/2)\ge3$. Thus
$$
 1-D_0(1/k)=\frac{f(k)}{4k\ln2}-\frac k4(1+\log k)
     \ge k\left(\frac3{8\ln2}-\frac14-\frac14\log k\right).
$$
Use $\ln2<.694$. Applying (3a) gives
$$
 \log N_1(U)\le\ell^{-1}\log V_\ell(U)
               +r(1-F(r/\ell))+o(t).
$$
To justify the error, take subsequences with $r/t$ and
$\kappa$ converging. If both limits are positive then
$r\to\infty$ and (3a) applies at the limiting ratio
$\ell/r$, using continuity. Otherwise $rF(r/\ell)=o(t)$
and (3) suffices directly. This includes bounded orders
and $r=0$.

Interpolate coefficient sums by Hölder between radii
$q,1$ and $1,\rho$, using the ordinary root bound at $q,\rho$.
The required radii on $U$ are $q^{1-u'}$ and $\rho^{u'}$.
Since $\log(5/3)<.737$ and $\log(5/2)<1.322$, the terms
beyond $\ell^{-1}\log V_\ell(U)$ in $\log N_q(P)$ and
$\log N_1(P)$ are at most, respectively,
$$
 \begin{aligned}
 r(.737+.263u-uF(r/\ell))+o(t),\\
 r(1+.322u-(1-u)F(r/\ell))+o(t).
 \end{aligned}
$$
We can set $r=t$ in these upper bounds. Indeed for
$k=r/(H-r)$ the derivative of $rF(k)$ is
$F(k)+k(1+k)F'(k)\le(2+k)F(k)\le2.3\cdot.218<.737$,
since $F$ increases in the range.

Using (8), the coefficient of $t$ on the right of (6)
apart from $\log D'$ is thus at most $D_q+o(1)$, with
$$
 D_q=3.822+.263u+(1.5+.585u)\kappa-uF(\kappa).
$$
Here and below $1.584<\theta<1.585$. The first term on
the right of (7) gives this same coefficient when solving
for $W$, with additive error $o(W)$ since
$\log(1+t+J)=o(W)$. The second term gives $D_1+o(1)$,
where
$$
 D_1=4.085+1.5\kappa-F(\kappa)
     +u\left(.322+.585\kappa+F(\kappa)-.584(2+1/\kappa)\right).
$$
This keeps the factor $-\beta R/t=-\beta u(2+1/\kappa)$
with the actual $u$.

By concavity of $F$, $D_q$ is convex in $\kappa$.
At zero the value is at most $4.085$. At $K(u)$ use
$F(K(u))\ge.215-.068u$ by the two endpoints and concavity.
Up to $o(1)$ the resulting upper bound there is
$$
 4.2645+.007575u-.01507u^2<4.266 .
$$
Since $n=R+J\le W+b+\Delta+J$ we have
$\log D'\le n/(3v\ln 2)=o(1)+O(\Delta/v)$.
Thus (6) contradicts $\Delta\ge4.27m$ with $t=m$ even
for bounded $m$. In $D_1$ the coefficient of $u$ is below
$-2.4$ using $\kappa\le.295+o(1)$. The convex base term is
at most $4.085+1.5\cdot.295-.215+o(1)$ by the two endpoints.
Thus $D_1\le4.2645+o(1)$ for $u\ge.02$.

### A projection for small $u$

When $u\le.02$ and all sums vanish, take
$w'=w(1+1/t)$, $y=q/w'$, $U'=P(w'X)$. The least coefficient
norm in Euclidean distance of $U'A$ with $\deg A<\ell$
and $A(y)=1$ is
$$
 \frac{V_\ell(U')}{V_{\ell-1}((X-y)U')}
       \le(1+y)^r V_\ell(U')^{1/\ell}.
$$
The ratio is the distance of $U'$ from the span of the
first $\ell-1$ shifts of $(X-y)U'$. Multiplication by $X-y$
on $H-1$ slots has full volume factor at least one by its
monic minor and operator norm at most $1+y$. Its factor on
the $\ell-1$ shift subspace of $U'$ is at least $(1+y)^{-r}$
by completing an orthonormal basis and using the operator
bound in the remaining $r$ directions. Finally consecutive
shift volume ratios for $U'$ decrease, by translating
the previous approximation in orthogonalization. This
gives the inequality.

Test the $c$ list with $P(X)A(X/w')$, a combination of
available zero sums. Its value at $q$ is $P(q)$. Apply
the error bound $E_1 w^d$ after (4), Cauchy-Schwarz and
$\sum_{i\ge0}(w/w')^{2i}=O(t+1)$. This gives
$$
 Y\rho^R3^{-r}\le O(\sqrt{t+1})E_1(1+q/w)^r V_\ell(U')^{1/\ell}.
$$
Using $w'$ in the coefficient estimate costs $O(1)$ in total
since $r\le t$ and $H/\ell$ is bounded. Also
$\log(Y\rho^R/E_1)\ge W-o(W)$. Interpolating the ordinary
root factors, or using convexity of $\log(1+q^{1-u'})$,
the resulting coefficient of $t$ in the upper bound for
$W$ is at most
$$
 3.822+.263u+(1.5+.585u)K(u)+o(1)
 \le4.2645+.222575\cdot.02+o(1)<4.27.
$$
This completes the zero test since $.234\cdot4.27=.99918<1$.
The error $o(W)$ absorbs the extra column at $t=m+1$.
Taking $n=R=0$ and $b=6$ gives the single terminal result.

### Permanent comparisons

Here $z<.16$ and $\alpha=1.5-u/2$. By (4a) cancelling
the main term gives $|f_d|\le E q^d$ with
$$
 \log E\le\max(\log E_0+\beta R,\beta N)+O(1).
$$
Enlarge $E_0$ to at least one. Use $w=q$, $\gamma=\alpha-\beta$
and set
$$
 g_t=\gamma+\frac{\log E+b+\alpha+\frac12\log N+\gamma t}{N-2t}.
$$
By (3),
$$
 \log(T_P N_q(P))\le(1+g_t)t,\qquad
 \log(T_P N_1(P))\le(\log(5/2)+g_t)t.
$$
Thus (6) gives $\Delta\le(\theta+1+g_t)t$.
For (7), with $E_0=O(B^a)$, the ordinary case gives
$(1-a)W\le(\theta+1+g_t)t+O(1)$. The $N_1$ term is
absorbed here since $t\le.019W+1$, $a\ge.906311$.
With short meetings use $W\le(\theta+1+g_t+.322)t+o(W)$
instead, by (5) and $\log v=W+o(1)$.

For permanent winners use $\alpha=1.5-u/2$ to get
$$
 \theta+1+g_t\le
 3.5-u/2+
 \frac{\max(aW/N+\beta u,\beta)+(\gamma_0-u/2)z}{1-2z}
 +o(1).                                                       \tag{9}
$$
The branch using $\beta$ is below $4.61$ eventually. For
the other branch substitute the first bound on $W/N$.
The resulting coefficient of $u$ has sign given by
$(1-a)\beta-(1-z)/2<0$, so use $u=0$. This yields
$$
 3.5+\frac{a\theta+(\gamma_0-a\lambda)z}{1-2z}
 \le 3.5+a\theta<\lambda
$$
apart from $o(1)$, since $a(\lambda-2\theta)>\gamma_0$.
Thus (6) is impossible even for bounded $m\ge1$, and
$(3/16)(\lambda+.322)<1$ excludes the zero test with short meetings.

For the ordinary zero test use the second bound on $W/N$ in
(9). The coefficient of $u$ is again negative, now using
$\beta(1-a/(1+\lambda c))<(1-z)/2$ with $c=.01,.019$
respectively. Taking $u=0$, then the upper bound on $z$
by monotonicity, gives at most
$$
 g(x)=3.5+\frac{\theta(a+\gamma_0 x)}{1+(\lambda-2\theta)x}
$$
apart from $o(1)$ on the first branch. Now $xg(x)$
increases and $c\max(g(c),4.61)<1-a$ for both choices.
The fixed margin times $W$ absorbs the extra column.
All these numerical comparisons follow from
$1.584<\theta<1.585$ and the
[[theory/models_computation/tao_power_rate/L15345_rank_across_inverse_depths/evidence/_index|rational checks]].
This proves (1) in the two settings.

## 5. Which choices fit

For a fixed terminal let $h_d$ be the duration of the
least normalized cost unit source at depth $d$. By
[[theory/models_computation/tao_power_rate/L14166_duration_of_an_optimal_inverse_path/_proof|L14166, including (4) of its proof]],
$$
 h_d-h_e\le(5/2)(d-e)+6\qquad(0\le e\le d).                 \tag{10}
$$
From $e=0$ this is the main estimate. From $e\ge1$
telescope the stated potential between zero and ten,
which gives the sharper additive term five.
Always use this comparison at a **single** terminal.

For $i<0$ a shortest source to $v$ uses at most
$5(-i)/2+6$ shortcuts. Appending the true path shows
$\ell_i-i\ge-1.5(-i)-6$ for any shortest source to
$S^{t_i}v$. For $i\ge0$ compare to the actual path from
$S^i v$ to get $\ell_i-i\ge0$. The same lower bounds
hold for maximum labels in the permanent problem. They
imply (2), since $\alpha(R-i)$ dominates $1.5(-i)_+$ on
the whole interval by the line between its endpoints.

For a cost minimum to $S^s v$ with $\max(0,i)\le s\le R$,
we have $\ell_i-i\ge-1.5(s-i)-6$ by (10), sufficient in
the finite case. For the smaller permanent slope compare
all cost minima to **this** target, using levels $j=i,\ldots,s$.
Write $k_j$ for their labels relative to $v$, and $P_j$ for
their phases $2^{k_j}x/3^j$. For $s>i$ forwarding each
minimum and applying (10) at positive depths gives
$$
 P_s-P_i\le\frac{2^{k_i+5}}{3^{i+1}}\sum_{a=0}^{s-i-1}2^{\gamma_0 a}
 <\frac{2^{k_i+6+\gamma_0(s-i)}}{3^{i+1}} .
$$
Here $2^{\gamma_0}=4\sqrt2/3>3/2$. For $0\le i<s$ the
left side is at least $2^{H_i(v)}/3^{i+1}$ by the true
first increment. For $i<0<s$ take any inverse continuation
through $v$, giving the lower bound $1/3$. The cases
$i=s$ and $i<0=s$ follow directly. Thus
$$
 \ell_i-i\ge-1.5(-i)_+-\gamma_0(s-\max(0,i))-6.
$$
When $s\le R$, the positive quantity before the six is
bounded by $1.5(-i)_++\gamma_0\min(R,R-i)$. As a function
of $R-i$ this is convex, with chord
$(1.5-\beta R/N)(R-i)$, at most $\alpha(R-i)$ in either
version. For the finite test with $s\le R+J$, allow the
further $\gamma_0 J$ by the same estimate, which used only
$i\le s$ and comparison to a common target. This proves
the menu assertions.

## 6. A true future

Use the general notation from the table, $Y=C_0>0$,
$V=\log Y$, with forward orientation. We prove the three
rows and the outgoing implication together. In the latter
use $M=R$, $w=2/3$, $P_*=8/3$, $Y=v$.

For a true odd path,
$$
 G_i/\rho^i=\frac{2^{H_i(v)}}{3^i}
   =\frac{v}{S^iv}\prod_{j<i}\left(1+\frac1{3S^jv}\right).
$$
The differences are nondecreasing powers of two. Either
hypothesis through $M=O(V)$ gives $F=2$ eventually. For
the floor use $(1+1/(3v))^M<2$. The first row of the
table thus gives the stated result with $D_*=\min(V,R,
\theta L+R-V)$ and $m=\lfloor40D_*/113\rfloor$. The second
row applies at $m=\lfloor3R/8\rfloor$ in the outgoing
setting, since $\theta L+R-V\ge\theta R$ there.

For the shortcut conclusion take $L=0$, $x_i=T^ix$ and
$C_i=3^{E_i}(4x_i+1)$. By direct substitution
$$
 G_i=3^{E_i+1},\qquad
 3^{E_i}/\rho^i=\frac{4x+1}{4x_i+1}
                \prod_{j<i}(1+1/(4x_j+1)).
$$
Now $F=6$ works eventually on the indicated panel.
Take $m=\lfloor .41 V\rfloor$. The third row applies since
$2.57\cdot .41<1.054$. Scaling the whole list by three has
no effect on rank.

### Choosing the common rows

In a table row we exclude a fit on $G$ of order $t=m+1$.
This also excludes that order for $C$ by subtraction.
For the outgoing implication suppose both an order $k$
fit on the right and an order $t=R-k$ fit on $G$.
Write $b=t$ in the table argument and $b=k$ in the outgoing
argument. Thus $V\ge P_*b-O(1)$ in either setting.
Fixed additive losses in the table do not affect this
bound. Throughout $t\le M$ eventually.

For the joined fit take a primitive integral polynomial
$P=X^a Q$ of **least degree** on the same $N-t$ rows,
$Q(0)\ne0$, $d=\deg Q$, $c=t-a-d$. For
$S_j=P(D)C_j$ we have
$$
 S_{j+1}=\rho S_j\quad(-L\le j<R-t),\qquad
 S_{R-t}=\rho^{N-t}S_{-L}.
$$
The last sum is integral, and the first has dyadic
denominator. Thus $3^{N-t}$ divides the last sum.
Also $S_{R-t}=\rho^{R-t}S_0$. Summing increments over the
tested panel gives $Y\le C_i/\rho^i\le Y+iF/3$ through $M$.
If the sums are nonzero it follows that
$$
 \theta L+R-V\le t+\beta a+\log N_\rho(Q)+\log(1+tF/(3Y)).
                                                               \tag{11}
$$
In the zero case $P(\rho)\ne0$ by division by $2X-3$ as in
Section 3. In particular $|Q(\rho)|\ge2^{-d}$.

On $[-L+a,R-c)$ the list $G$ extends uniquely both ways
by $Q$ since both end coefficients are nonzero. This part
contains positive panel data, so $d>0$. The extension has
no shorter recurrence by minimality of $P$ on the fixed
rows. Every consecutive $d$ by $d$ square is nonsingular.
A shorter dependence would give a filtered output obeying
$Q$ with $d$ consecutive zeros, hence identically zero.

We use a portion of the extension of length $h+d$ starting
at $s$, agreeing there with the actual right list.

* For a table row take $s=a$, $h=M-t$, so the last entry
  used has index $M-c-1$.
* For the outgoing implication take $s=0$, $h=R-k$. Since
  $a\le L$ the extension already agrees through $R-c-1$.
  Let an outgoing rule be $A$ of degree $r'\le k$.
  Applying it to the extension gives at least
  $R-c-k=a+d$ consecutive zero outputs. Thus it kills
  the extension and $Q$ divides $A$ by polynomial division
  and minimality. Hence $d\le r'\le k$. The original list
  agrees with the extension on at least the first $k$
  entries. The leading coefficient of $A$ propagates this
  agreement through $R-k+r'-1$ as required.

In both cases $s+d\le b$, $h\ge(1+w)b-O(1)$. If the sums
vanish then
$$
 Q(D)C_{s+j}=0\qquad(0\le j\le h).                            \tag{12}
$$
Indeed start at the sum at zero for a table row, or at the
sum at $-a$ in the outgoing case. Continue using $Q(D)G=0$
on the $h$ overlapping rows. Comparing the terms of the
first row of (12) with the geometric path through $C_s$
gives $Y2^{-d}\le(dF/3)N_\rho(Q)$, so
$$
 V\le d+\log N_\rho(Q)+\log(dF/3).                            \tag{13}
$$

### The same polynomial at several radii

Take $1\le j\le h-d+1$ and $H=d+j$. Use the $d$ rows
of $G$ of length $H$ starting at $s,\ldots,s+d-1$.
Their maximal minors equal, in absolute value, those of the
complementary $j$ shifts of $Q$ times a positive integer
$I$ as in Section 1. It is their gcd by primitivity.
Writing $e_i=\log G_i$ on the panel, we have
$$
 \log I\ge\min_\pi\sum_{i=0}^{d-1}e_{s+i+\pi(i)}               \tag{14}
$$
over all permutations of $0,\ldots,d-1$. Indeed in every
increasing column selection the column of local index $i$
has index at least $i$. All products have the same prime
base and their exponents obey the resulting lower bound by
monotonicity. This is where the single prime is needed.

The complementary scaling calculation of (3) and Hadamard
give
$$
 V_j(Q(\rho X))\le \rho^{d(H-1)}(F\sqrt H\,\rho^s)^d/I .
$$
If $b=k$ stays bounded in the outgoing implication use
$j=h-d+1$. The ordinary root bound gives
$\log N_\rho(Q)\le\beta d+d+o(1)$. The right side of (11)
is at most $\theta(R-k)+k+o(1)<\theta R$, impossible.
The zero case is excluded by (13).

Now take $b\to\infty$. If $d=o(b)$ along a subsequence,
$j=\lfloor wb/2\rfloor$ is available and by the same bound
$\log N_\rho(Q)=O(d)=o(b)$ since $s\le b$. This contradicts
(13), or (11) since $B_*>\theta$ in every row and the
outgoing comparison has a gap of at least $\theta k$ before
including the norm. We may therefore assume $d\gg b$.

Take $j=wd+O(1)$, decreasing by a bounded number of shifts
if necessary. Put $K_d=(\log I)/d^2$, bounded by Hadamard
on the first $d$ by $d$ square. Pass to a subsequence with
$K_d\to K\ge0$. For both $U(X)=Q(\rho X)$ and its reversal
$X^dQ(\rho/X)$, (3a) gives
$$
 \begin{aligned}
 \log N_u(U)&\le P_0+dJ_w(u)+o(d),\\
 P_0&=\beta d+\frac{\beta(s+d)}w-\frac{K_dd}w.
 \end{aligned}                                                 \tag{15}
$$
Here are strict upper bounds on $J_w(u)$ from the
[[theory/models_computation/tao_power_rate/L15345_rank_across_inverse_depths/evidence/_index|rational checks]].

| $w$ | 1 | $2/3$ | $1/3$ | $11/20$ | $41/50$ |
|---:|---:|---:|---:|---:|---:|
| $33/40$ | .530 | | | | |
| $2/3$ | .489 | .249 | .060 | .170 | |
| $2$ | .690 | .435 | | | .556 |

For a table row the right side of (11) is at most
$(\theta+\beta/w+J_w(1)+o(1))b$ since $s=a$ and $a+d\le b$.
This is strictly below the required bound $B_* b-O(1)$.
In the outgoing case it is at most
$\theta(R-k)+(1.367+o(1))k<\theta R$ since $s=0$,
$d\le k$ and $a+d\le R-k$. This leaves only the zero
case. For $w=33/40$ the same upper bound as in (11)
also bounds the right side of (13) up to $o(b)$, and
$P_*=B_*$. This completes the first row.

## 7. The gain from moving the test along the list

For the two remaining rows and the outgoing comparison put
$$
 A_d=\frac{V-d-P_0}d\ge P_*-\theta-\frac\beta w
          +\frac{K_d}w-o(1)\ge A_*+\frac{K_d}w-o(1).
$$
The first inequality uses $s+d\le b$ and $P_*>\beta/w$.
Take $A_*=.204$ for $w=2/3$ and $A_*=.561$ for $w=2$.
By (13) and (15), $\limsup A_d\le J_w(1)$, giving
$K\le.190$ and $K\le.258$ respectively.

Choose $0<l<\min(1,w)$ and $0<r<1$ such that
$$
 J_w(r)+l\log(1/r)<A_*+K/w.                                  \tag{16}
$$
Put $\ell=\lfloor ld\rfloor$, $u_0=d-\ell$. On each row
$j=0,\ldots,h$ of (12) use the center $n=j+u_0$.
Compare the terms of $C$ with the geometric path through
$C_{s+n}$. For $i\le u_0$ the backward error at $s+j+i$
is at most $G_{s+n}$ by summing the backward recursion with
ratio $2/3$ and using monotonicity. For $i>u_0$ the forward
error is at most $d F\rho^{s+j+i}/3$. The main sum has
modulus at least $Y\rho^{s+j}2^{-d}$. Thus
$$
 Y2^{-d}\le\rho^{-s-j}G_{s+n}N_1(Q)
           +\frac{dF}3\sum_{i>d-\ell}|Q_i|\rho^i.
$$
The last sum is at most $r^{-\ell}N_r(X^d Q(\rho/X))$.
By (15) and (16) its contribution is exponentially small
relative to the left side, uniformly in the row. Bound
$N_1(Q)$ by (15) at $u=2/3$ in the original orientation.
For every $u_0\le n\le2d-2$ one can use $j=n-u_0\le h$
since $l<w$. Also $\ell\ge1$ eventually, so all centers
are in the tested panel. Dropping the favorable $\beta s$,
$$
 e_{s+n}\ge\beta(n-u_0)+d(A_*+K/w-J_w(2/3))-o(d).
$$
For $n<u_0$ use $e_{s+n}\ge0$. Hence the affine bound
holds on the whole square after replacing its constant
correction by the minimum with zero. Each permutation in
(14) has index sum $d(d-1)$ apart from the common $s$.
Divide by $d^2$ and take limits to obtain
$$
 K\ge\beta l+\min(0,A_*+K/w-J_w(2/3)).                         \tag{17}
$$

For $w=2/3$ use the two pairs
$(r,l)=(1/3,.087),(11/20,.020+1.715K)$. Both satisfy (16)
since
$$
 .060+1.585\cdot.087<.204,\qquad
 .170+.863(.020+1.715K)<.204+1.5K.
$$
If the minimum in (17) is negative, the first gives
$K>.584\cdot.087+.204+1.5K-.249>K$. Otherwise the
second gives $K\ge\beta(.020+1.715K)>K$.
For $w=2$ take $(r,l)=(41/50,.01+1.72K)$, using
$.556+.287(.01+1.72K)<.561+K/2$. The minimum in (17) is
zero and again $\beta l>K$. All choices are in range by
the bounds on $K$. This proves the table and the outgoing
exclusion. As a fit on $C$ gives one at the same order on
$G$ by subtraction, the outgoing exclusion transfers to
both lists.

### A sharp example and the fixed orbit application

Let $R\ge4$ run through even integers. Take $v=2^{R+1}-1$,
a unit, so indeed $L=R+1$. Then
$S^i v=3^i2^{R+1-i}-1$ through $R$ and all $R$ outgoing
differences equal one. Both forward hypotheses hold.
Put $P(X)=1+3vX-2vX^2$. Since $P(D)C_0=v-vG_1=0$, define
the earlier $C_j$ backwards using $P(D)C_j=0$ from
$j=-1$ down to $-L$. These are integers since $P(0)=1$.
Padding $P$ to order $R$ gives the required cost relation
on all rows through zero. Also $G_{-1}=-v$, and the
$R$ by $R$ square on $G$ starting at $1-R$ has determinant
of modulus $(v+1)^{R-1}$ by adjacent row differences.
Thus the bound $R-k+1$ at $k=1$ cannot be raised here.

On any fixed escaping odd orbit from a unit $x$ take the
least odd site $v=S^j x$ after the last odd site below $X$.
For all large integers $X$ this site lies in $[X,3X/2)$
by the one-step bound at the crossing. All its later odd
sites are at least $v$. Also $v+1\le\rho^j(x+1)$ gives
$j\ge\lceil\log v\rceil$ eventually. Use the genuine
preceding history. The whole $G$ list differs from the
corresponding section of $2^{H_i(x)-i}$ by the single
factor $2^{j-H_j(x)}$. This proves the fixed orbit claim.

## 8. Necessity of the height scale and of some label control

For arbitrary $L,R$ take the $N=L+R$ returns from
$3\cdot2^{N+1}-1$. All gaps are one and all sites are units.
The site after $L$ returns is
$v=3^{L+1}2^{R+1}-1$. This entire path minimizes duration
and normalized cost to its terminal at each available depth,
the latter since it maximizes each summand of the reverse
offset. At $v$ both finite tests pass through $R$. Indeed a
path of $k\le R$ returns has multiplier at most $\rho^k$,
and an arrival to $y=S^R v$ must start at least at
$q^k(y+1)-1$, with equality requiring all ones. Here
$\log v=\theta L+R+O(1)$, yet $G$ is constant.

Conversely, at any unit terminal $y$ and any $N\ge1$ take
a positive $g$ with $2^g y\equiv-2\bmod 3^{N+1}$. Such $g$
are arbitrarily large, since $v_3(4^{3^j}-1)=j+1$ by cubing,
and two has order two modulo three. The unit parent
$(2^g y-1)/3$ is $-1\bmod3^N$, so $N-1$ more inverse gaps
one are possible, with each predecessor plus one equal to
$2/3$ times its child plus one. They remain positive odd
units. This compatible list has $F_i=2^{1-g}$ throughout.
It shows the effect of removing the end label condition.
The [[theory/models_computation/tao_power_rate/L15345_rank_across_inverse_depths/evidence/_index|finite checks]]
also give the mixed example at $127$ from the statement.
