---
name: theory/g0_cycles/L15528_signed_differences_of_exponential_labels/_proof
desc: |
  A quadratic residual gives a bounded polynomial basis.
  Interpolate on each irreducible factor and sum the cost
  of short integer linear forms near the tangent slopes.
tags: []
sources: []
created: 2026-12-26T11:34:20Z
updated: 2026-12-26T11:34:20Z
---

# theory/g0_cycles/L15528_signed_differences_of_exponential_labels/_proof

***

We prove [L15528](_index.md) directly. All integer points in
the proof are pairs of indices. The labels need not be integral.

## 1. From a difference to a curve

Write $a_*=\max(\delta,1/2+\delta/4)$. Exchange the two indices
if necessary to take $D=Y_b-Y_c>0$. The model spacing is
$\asymp m/K$, which exceeds the error by a factor tending to
infinity. Thus $b>c$ and every contributing gap $g=b-c$ satisfies
$$
 q=KD/m\asymp g.
$$
For fixed $g$ the derivative in $c$ of
$Z(2^{g/K}-1)2^{c/K}$ is $\asymp mg/K^2$. An error of $O(K)$
allows $O(1+K^3/(mg))$ integral starts. Summing gives
$O(q+K^\delta K^{o(1)})$, enough for $q\le K^{a_*}$.

Henceforth $q=K^{1-z}>K^{a_*}$, with $-O(1/\log K)\le z<1-a_*$.
Each pair gives an integer point $(x,y)=(c,b)$ with
$$
 \begin{aligned}
 |y-F(x)|&\le H,\qquad F(x)=K\log_2(2^{x/K}+D/Z),\\
 H&=\max(1/K,C K^2/m)=K^{-1+\delta+o(1)} .
 \end{aligned}                                                     \tag{1}
$$
Indeed the error in $2^{b/K}$ is $O(K/m)$, so a fixed large
$C$ suffices. There is at most one integer $y$ per $x$ for large
$K$. Put $w=q/K^2$. On $[0,K/10]$ we have
$$
 1-F'\asymp q/K,\quad F''\asymp w,\quad
 |F'''|\ll w/K,\quad |F^{(4)}|\ll w/K^2 .
$$
These follow from $F'=2^{x/K}/(2^{x/K}+D/Z)$ and
$F''=(\ln 2)F'(1-F')/K$.

### A count by exponential sums

Summing over integers $0\le x\le K/10$, the number of points
in (1) is
$$
 O\big(KH+K/q+(Kq)^{1/3}\big).                                  \tag{2}
$$
To prove this put $U=\lfloor w^{-1/3}\rfloor$, write
$E(t)=\exp(2\pi i t)$, and convolve the indicator of the arc
$\|t\|\le H+1/U$ on $\mathbb R/\mathbb Z$ with
$U^{-1}|\sum_{j=0}^{U-1}E(jt)|^2$. On $\|t\|\le H$ the convolution
is bounded below by a positive constant. The kernel is
$\gg U$ on $[-1/(2U),1/(2U)]$ by the geometric sum formula.
The constant coefficient costs $O(KH+K/U)$ after summing at
$F(x)$. The remaining Fourier coefficients vanish for
$|r|\ge U$ and are $O(1/|r|)$ otherwise.

For $1\le r\le c_0 K/q$ with $c_0$ small, the successive
increments of $r(F(x)-x)$ are increasing and lie between
$-1/2$ and $-c_1 rq/K$ for some $c_1>0$. Thus
$\sum_x E(rF(x))\ll K/(rq)$. In fact for a phase with increments
$s_x$, write each term as the difference of the next and current
terms divided by $E(s_x)-1$, and sum by parts. The reciprocal has size and
total variation $O(K/(rq))$ on these increments, by
$1/(E(s)-1)=-1/2-(i/2)\cot(\pi s)$.

For $c_0 K/q<r<U$ put $\alpha=rw=o(1)$. The increments of
$rF(x)$ increase in steps comparable to $\alpha$. Split them
by nearest integer into $O(1+K\alpha)$ consecutive groups.
In each group $O(1/\sqrt\alpha)$ increments lie within
$\sqrt\alpha$ of that integer. On either side summation by
parts as above costs $O(1/\sqrt\alpha)$. Thus the whole sum is
$$
 \ll K\sqrt\alpha+1/\sqrt\alpha
 =\sqrt{rq}+K/\sqrt{rq}\ll\sqrt{rq}.
$$
Weighting both ranges by $1/r$ costs $O(K/q+\sqrt{Uq})$,
which proves (2).

The exponents in (2) are $\delta+o(1),z,(2-z)/3$.
As $z<1-a_*\le a_*$ this proves the claim unless
$$
 \delta<2/3,\qquad z<1/2-3\delta/4.                            \tag{3}
$$

## 2. A bounded polynomial basis

Choose a sufficiently small fixed $\sigma>0$ in terms of
$2/3-\delta$. Divide the horizontal range into consecutive
intervals of length $R$, allowing a shorter last one. Use
$$
 \begin{aligned}
 R&=K^{1/2+z/4-\delta/4-\sigma},&
 h&=wR^2=K^{-(z+\delta)/2-2\sigma},\\
 s&=R/K,& e&=H/h,\\
 S&=Rh,& Q&=\sqrt{H/w}.
 \end{aligned}
$$
Here $R\to\infty$, $s,h\to0$, and $H=o(q/K)$ since
$z+\delta<1/2+\delta/4$. Also
$$
 e=K^{-1+3\delta/2+z/2+2\sigma+o(1)},\qquad
 s^2/e=K^{-2\delta-4\sigma+o(1)},\qquad
 Q/R=\sqrt e,\quad Qh=S\sqrt e=K^{-2\sigma+o(1)} .
$$
The first exponent without $2\sigma+o(1)$ is at most
$-3/4+9\delta/8<0$. In particular $e\to0$ and $s^2=o(e)$.
We have $Q\gg1$ from $H\ge1/K$ and $q\ll K$.

At the left endpoint $x_0$ put $p=F'(x_0)$ and
$$
 u=\frac{x-x_0}{R},\qquad
 v=\frac{y-F(x_0)-p(x-x_0)}h.
$$
Taylor expansion gives $v=a u^2+b_0s u^3+O(s^2+e)$ on (1),
with $a=F''(x_0)/(2w)\asymp1$ and
$b_0=KF'''(x_0)/(6w)=O(1)$. Consequently the polynomial
$$
 \zeta=\frac{v-a u^2-\gamma u v}{e},\qquad
 \gamma=(b_0/a)s,
$$
is bounded on these points, as are $u,v$. The term $\gamma uv$
removes the cubic error without increasing the degree past two.

For total degree at most $n$ let $\mathcal X_n$ be the column
of ordinary monomials in $x,y$, and put
$$
 \mathcal B_n=(u^i v^j\zeta^r)_{i=0,1,\ j,r\ge0,\ i+j+2r\le n},
 \qquad \mathcal X_n=A_n\mathcal B_n .
$$
This is a basis. In $u,v$ its terms of greatest $u$-degree are
$(-a/e)^r u^{i+2r}v^j$, one for each ordinary monomial.
The affine change is triangular by total degree and then by
the exponent of $v$. Thus
$$
 \begin{aligned}
 |\det A_n|&=S^{B_n}(e/a)^{C_n},\\
 B_n&=\binom{n+2}3,\qquad
 C_n=\sum_{r=1}^{\lfloor n/2\rfloor}\binom{n-2r+2}2 .
 \end{aligned}                                                   \tag{4}
$$
Here $B_n$ sums either ordinary exponent. For $C_n$, count the
basis elements having at least $r$ factors of $\zeta$ for each
$r$. In particular $C_n-C_{n-1}=\sum_{i=0}^n\lfloor i/2\rfloor$
while $B_n-B_{n-1}=n(n+1)/2$. Hence $C_n=B_n/2+O(n^2)$.

Fix a sufficiently large integer $l$ depending on $\sigma$.
At any $\binom{l+2}2$ points from the interval, the ordinary
evaluation determinant is integral with absolute value
$$
 \ll_l S^{B_l}e^{C_l}
 \le (S\sqrt e)^{B_l}K^{O(l^2)}=o(1).
$$
Indeed $|\log_K e|=O(1)$ and $B_l$ grows cubically. Thus the
full evaluation matrix has a rational kernel, also when there
are fewer points than columns. For a nonempty set take a
nonzero vanishing polynomial, factor over $\mathbb Q$, and
clear content and denominators. At most $l$ primitive
irreducible factors cover the points.

## 3. Interpolation on a factor

Let $P$ be one such factor of degree $d\ge2$ and let $M$ be the
maximum absolute coefficient of $P$ in $\mathcal B_d$. We show
that the number of its integer points under consideration is
$$
 \ll_{d,\epsilon} K^\epsilon
 \max\left(1,\frac{(S\sqrt e)^d}{M}\right)^{1/d^2}               \tag{5}
$$
for every fixed $\epsilon>0$. The proof needs a polynomial
lower bound for $M$. For now, $M\gg_d h^d$ suffices. In the
original variables the linear parts of $u,v$ have coefficients
$O(1/R),O(1/h)$. The quadratic part of $\zeta$ has coefficients
$$
 \ll 1/(eR^2)+s/(eRh)=w/H+1/(KH)\ll1 .
$$
Only the top parts of terms of weight $d$ can contribute to
degree $d$. Their coefficients are $O_d(h^{-d})$, while at
least one top coefficient of $P$ is a nonzero integer.

### Lower bounds for minors

Let $n\ge d$ be fixed, to be chosen large, and put
$$
 N=\binom{n+2}2,\qquad L=\binom{n-d+2}2,\qquad k=N-L.
$$
Write $P\mathcal B_{n-d}=C\mathcal B_n$. Then
$$
 \max_{|I|=L}|\det C_I|\gg_n M^L,                               \tag{6}
$$
where subscripts select columns. To see uniformity, normalize
$P$ by $M$. Reduce products using
$a u^2=v-\gamma uv-e\zeta$, with weights $1,1,2$ on
$u,v,\zeta$. This decreases the exponent of $u$ and never
increases weight. For $e>0$ the equation eliminates $\zeta$,
so this computes the desired coefficients. They are continuous
in $a,\gamma,e$ and the normalized coefficients even at
$e=\gamma=0$ with $a>0$.

If the normalized maximum tended to zero on a sequence, pass
to limits of the coefficients and $a\to a_0>0$. In the limit
$v=a_0u^2$, and the algebra is $\mathbb R[u,\zeta]$. The
reduced monomials become $a_0^j u^{i+2j}\zeta^r$, which remain
independent for $i=0,1$. The normalized limit is therefore
nonzero. Its multiplication map remains injective, contrary
to the vanishing of all maximal minors. This proves (6).

At $k$ integer points on $P=0$ let $E$ have rows of evaluations
of $\mathcal B_n$. The corresponding matrices for ordinary
monomials satisfy
$$
 E_x=E A_n^t,\qquad C_x=A_{n-d} C A_n^{-1},\qquad E_x C_x^t=0 .
$$
Both $E_x,C_x$ are integral. The $L$-rowed minors of $C_x$
have greatest common divisor one. Modulo every prime, $P$
is nonzero by primitivity and its multiplication stays
injective, even if the degree drops.

If $E_x$ has rank $k$, its maximal minors agree up to signs
and one common nonzero rational multiplier $\lambda$ with
the complementary minors of $C_x$. Indeed reorder columns
and row reduce to $C_x\sim[I,B]$, $E_x\sim[-B^t,I]$.
Expansion in the identity columns gives the complementary
signs. The greatest common divisor just proved forces
$\lambda$ to be integral. For any $L$-by-$N$ matrix $T$,
expanding by the top $k$ rows gives
$$
 \det\begin{pmatrix} E\\T\end{pmatrix}\,\det A_n
 =\det\begin{pmatrix} E_x\\T A_n^t\end{pmatrix}
 =\pm\lambda\det(C_x A_n T^t)
 =\pm\lambda\det A_{n-d}\det(C T^t).
$$
Taking coordinate selector rows for $T$ and using (4) and (6),
full rank implies
$$
 \max_{|I|=k}|\det E_I|
 \gg_n M^L S^{-(B_n-B_{n-d})}e^{-(C_n-C_{n-d})}.               \tag{7}
$$

### Upper bounds along real arcs

We give the details ensuring constants depend on degrees and
the fixed box for $u,v,\zeta$, independently of coefficients.
Two coprime plane polynomials of bounded degrees have boundedly
many common points. Indeed their resultant in one variable
is a nonzero polynomial of bounded degree in the other, by
the Sylvester determinant. At each possible abscissa the two
specializations cannot both vanish identically, since this
would give a common vertical factor. Over $\mathbb Q$ an
algebraic abscissa would give its minimal polynomial as a
factor. If both polynomials involve only the abscissa, they
have no common root.

Work in the $u,v$ plane with $\zeta$ the quadratic above.
Factor the transformed $P$ over $\mathbb C$. A component
distinct from its conjugate has only boundedly many real
points by intersection. Rescale each remaining factor $G$
to be real. Remove its singular points, which are bounded
in number by intersection with a nonzero partial derivative.
On the smooth part use the tangent operator
$$
 \mathcal D=G_v\partial_u-G_u\partial_v .
$$
Cut at vertical tangencies and box faces, and at ties between
the magnitudes of $\mathcal D u,\mathcal D v,\mathcal D\zeta$.
For each possible largest coordinate derivative, say that of
$t$, also cut at zeros of the numerators of the derivatives of
all coordinates through order $k+1$ formed with
$(\mathcal D t)^{-1}\mathcal D$. Use this test only where
$\mathcal D t\ne0$. Every test is polynomial of bounded
degree after clearing denominators. Ignore tests identically
zero on the component. Intersection now bounds the number
of cut points in terms of $n$ alone.

For a nonvertical component cut also at the vertical lines
through these points. Between cuts, the implicit function
theorem continues each graph in $u$ until it encounters a cut
or the boundary of the compact box. In fact an interior end
has a limit point there, and at a regular nonvertical limit
the graph continues. There are at most $\deg G$ graphs over
each intervening interval, by taking a vertical section.
A vertical component is a line and one starts with $v$
instead. Thus apart from $O_n(1)$ points we obtain $O_n(1)$
arcs parametrized by a coordinate $t$ with largest absolute
tangent derivative. That derivative is nonzero. The other
two coordinates have slopes of magnitude at most one and
derivatives through order $k$ of constant sign and monotone
in $t$, allowing zero.

Divide each parameter interval dyadically from both ends
into parts of length $L_0$ comparable to their distance from
the nearer end. Stop once the end lengths are at most $K^{-3}$.
Each end contains at most one integer point since the inverse
affine map from $u,v$ has linear norm $O(R+h)=O(K)$. There
are $O(\log K)$ other parts. On each, the $j$th derivative
of a coordinate is $O_j(L_0^{1-j})$ for $1\le j\le k$.
For $j>1$, take the $(j-1)$st finite difference of the bounded
first derivative toward the side on which the absolute
$j$th derivative increases, with step a small constant times
$L_0/j$. Its absolute value is at most $2^{j-1}$. Its repeated
integral expression bounds it below by the absolute $j$th
derivative at the starting point times the step to power
$j-1$. Rescaling the part to unit length therefore bounds
all derivatives through order $k$ of the basis entries by
constants depending only on $n$ and the box.

For $k$ points on a subinterval of relative length $\xi$ we
get $\max|\det E_I|\ll_n \xi^{k(k-1)/2}$. Replacing rows by
successive divided differences at the parameter nodes gives
bounded entries by the mean value theorem. Restoring the rows
multiplies the determinant by the Vandermonde product.
By (7) we may therefore split each part into
$$
 O_n\left(1+
 \left(\frac{S^{B_n-B_{n-d}}e^{C_n-C_{n-d}}}{M^L}
 \right)^{2/(k(k-1))}\right)
$$
subintervals so that the evaluation rank on each is below
$k$. The ordinary rational kernel then has dimension greater
than $L$, giving a vanishing rational polynomial of degree
at most $n$ outside the multiples of $P$. Irreducibility
over $\mathbb Q$ and the intersection argument in the original
variables give $O_n(1)$ points there.

Finally $k=dn+O_d(1)$ and
$$
 B_n-B_{n-d}=dL+O_d(n),\qquad
 C_n-C_{n-d}=dL/2+O_d(n),\qquad
 \frac{2L}{k(k-1)}=\frac1{d^2}+O_d(1/n).
$$
The second estimate follows by summing the one-step differences
after (4). Since $|\log_K S|+|\log_K e|=O(1)$ and $M\gg_d h^d$,
the positive part of $\log_K((S\sqrt e)^d/M)$ is bounded.
Thus the exponent errors cost $K^{O_d(1/n)}$ after taking
the maximum with one. Taking $n$ sufficiently large for
$d,\epsilon$ absorbs these and the logarithmic partition count
into $K^\epsilon$. This proves (5).

## 4. The top degree and the tangent slope

In the top homogeneous part of $P$ make the substitution
$$
 x=QU,\qquad y=pQU+V/Q .
$$
Let $W$ be the length of a shortest nonzero vector of the
determinant-one lattice
$$
 \{(Q(A+pB),B/Q):A,B\in\mathbb Z\}.
$$
Then $W\ll1$. For $Q\ge1$ partition the unit interval into
$\lceil Q\rceil$ equal parts and compare the fractional parts
of $jp$ for $0\le j\le\lceil Q\rceil$. Otherwise use
$(A,B)=(1,0)$. A shortest vector is primitive, so complete
it to a lattice basis by Bézout and subtract multiples of it
from the second vector. The latter has perpendicular component
of magnitude $1/W$ and parallel component at most $W/2$ in
magnitude. Thus the basis matrix and its inverse have entries
$O(1/W)$.

The vectors are the coefficients in $U,V$ of a unimodular
pair of integer linear forms in $x,y$. The top form of $P$
in that pair has a nonzero integer coefficient. Recovering
it from the coefficients in $U,V$ costs at most $O_d(W^{-d})$.
Hence the latter have maximum norm $\gg_d W^d$.

In the other direction the linear parts of $u,v$ become
$(Q/R)U$ and $V/(Qh)$. The quadratic coefficients of $\zeta$
are bounded by a constant times
$$
 Q^2/(eR^2)+s/(eRh)=1+1/(KH)\le2 .
$$
Since $Q/R=\sqrt e=o(1)$ and $Qh=S\sqrt e=o(1)$, the top
coefficients in $U,V$ are $O_d(M/(S\sqrt e)^d)$. This gives
$M\gg_d W^d(S\sqrt e)^d$. By (5) the contribution of a
nonlinear factor is
$$
 \ll_{d,\epsilon}K^\epsilon\max(1,W^{-1/d})
 \le K^\epsilon\max(1,W^{-1/2}).                                \tag{8}
$$

## 5. Summing over the intervals

For each interval select a shortest vector. For a small
dyadic $V_0$, count those with $W\le V_0$ and $A+B\ne0$.
Since $Q\gg1$, we may take $B>0$ and $V_0/Q<1/2$. Then
$$
 B\le V_0 Q,\qquad |A+pB|\le V_0/Q,\qquad
 0<|A+B|\ll Bq/K+V_0/Q .
$$
More precisely the last upper bound is $C Bq/K+V_0/Q$.
Existence of a nonzero integer forces $CBq/K>1/2$, giving
$O(Bq/K)$ choices without an additive one. For fixed $A,B$,
the derivative $F''\asymp w$ permits
$O(1+V_0/(QBwR))$ left endpoints. Summing gives
$$
 \ll \frac qK V_0^2 Q^2+\frac K R V_0^2
 =(KH+K/R)V_0^2 .
$$
Thus (8) summed on $V_0/2<W\le V_0$ costs
$O_\epsilon(K^\epsilon(KH+K/R)V_0^{3/2})$, summable over
these ranges. Values of $W$ bounded away from zero cost
$O_\epsilon(K^\epsilon K/R)$.

For $A+B=0$ we have $W\gg Qq/K$. Since
$Q=K^{(z+\delta)/2+o(1)}$, (8) summed in this case costs
$$
 \ll_\epsilon K^{\epsilon+o(1)}(K/R) K^{(z-\delta)_+/4}
 \le K^{1/2+\delta/4+\sigma+\epsilon+o(1)} .
$$
Here $z\ge-O(1/\log K)$.

It remains to consider lines. A vertical line contributes
at most one point. A nonvertical rational line with $N_0\ge3$
points and slope $a_1/b_1$ in lowest terms has horizontal
separations at least $b_1$. Take the first, a middle, and
the last point, with consecutive gaps $\gg N_0 b_1$. The
second divided difference of $F$ is $\asymp w$ by (1) and
the derivative estimate, while that of the line vanishes.
The perturbation costs $O(H/(N_0 b_1)^2)$, giving
$N_0 b_1\ll Q$. Also
$$
 |a_1/b_1-F'(x_0)|\ll wR+H/b_1=o(q/K).
$$
So $a_1\ne b_1$ and each denominator gives $O(b_1 q/K)$
numerators by integrality as above. Each slope occurs in
$O(1+Q^2/(b_1 R))$ intervals by monotonicity of $F'$.
There are $O_l(1)$ factors per interval. These lines cost
$$
 \ll_l\sum_{b_1\ll Q}\frac{b_1q}K
       \left(1+\frac{Q^2}{b_1R}\right)\frac Q{b_1}
 \ll_l KH\log K ,
$$
using $Q/R=o(1)$. Lines with fewer points cost $O_l(K/R)$.

Finally $KH=K^{\delta+o(1)}$ and
$K/R=K^{1/2-z/4+\delta/4+\sigma}$. For each fixed $\sigma$
choose $l$, then for each $\epsilon$ choose the interpolation
degrees for the finitely many $d\le l$. Let $K$ grow with all
these choices fixed, then let $\epsilon,\sigma$ tend to zero.
This gives the stated exponent uniformly in $D$.
