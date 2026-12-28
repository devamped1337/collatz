---
name: theory/models_computation/L15446_projective_determinant_cover/lower
desc: |
  Integral boxes force the determinant exponent. Cyclotomic
  columns require exponentially many spaces in the field
  degree divided by its logarithm.
tags: []
sources: []
created: 2026-12-26T08:27:02Z
updated: 2026-12-26T08:27:02Z
---

# theory/models_computation/L15446_projective_determinant_cover/lower

***

For the [[theory/models_computation/L15446_projective_determinant_cover/_index|lower bounds of L15446]]
the first construction fixes the field and dimension.
The second lets both grow.

## 1. The budget exponent

Fix $K,n$. Let $S(M)$ consist of the algebraic integers of
$K$ of ordinary modulus at most $M$ at every infinite
embedding. Use $X=S(M)^n$ and zero weights. The integral
lattice has fixed covolume, so $\#X\asymp_{K,n}M^{dn}$,
by covering with translates of a bounded fundamental region.
Hadamard at infinity and integrality elsewhere give
$\mathcal D=(\sqrt n M)^n$ in (1).

Write any $K$-hyperplane as $y\cdot x=0$ with integral
normal $y\ne0$. With $I=\sum_i y_i\mathcal O_K$,
$Y_v=\max_i|\sigma_v y_i|$ at infinity, one has
$$
 H(y)^d=(NI)^{-1}\prod_{v\mid\infty}Y_v^{e_v}.
$$
There are $O_{K,n}(T^{dn})$ hyperplanes with $H(y)\le T$,
$T\ge1$. Indeed $I^{-1}$ has covolume
$\operatorname{covol}(\mathcal O_K)/(NI)$ by the ideal
index formula. The product of balls
$|\sigma_v a|\le C H(y)/Y_v$ has volume a fixed multiple
of $C^d/(NI)$. Take $C$ large in terms of $K$. Half the
radii still give volume larger than the covolume, so two
distinct points there coincide modulo $I^{-1}$. Their
difference gives $0\ne a\in I^{-1}$ in the original balls.
Now $ay$ is integral in a box of radius $CT$, giving the count.

The kernel lattice $\Lambda$ in $\mathcal O_K^n$ satisfies
$$
 \operatorname{covol}\Lambda
 =\frac{\operatorname{covol}(\mathcal O_K^n)}
        {\operatorname{covol} I}
   \prod_{v\mid\infty}\|\sigma_v y\|_2^{e_v}
 \asymp_{K,n}H(y)^d .
$$
Indeed the image ideal is $I$. Append lifts of a lattice
basis of $I$ to a basis of $\Lambda$ and project the lifts
orthogonally to the kernel complement. On this complement
the map $x\mapsto y\cdot x$ has the indicated real Jacobian,
with a squared norm at a complex place. Use
$\operatorname{covol} I=NI\operatorname{covol}(\mathcal O_K)$.

If the box points in this hyperplane have $K$-rank $n-1$,
multiply $n-1$ independent ones by every member of a fixed
integral basis of $K$. They give $d(n-1)$ independent
vectors in the real span, since the embeddings identify
$K\otimes_{\mathbb Q}\mathbb R$ with the product of its
infinite completions. Their parallelepiped has diameter
$O_{K,n}(M)$. Pack its translates about the box points
separately in each coset of this sublattice. Summing over
cosets cancels its index, bounding the number of points by
$O_{K,n}(M^{d(n-1)}/H(y)^d)$. At lower rank projection to
at most $n-2$ coordinates is injective on their span and
gives $O_{K,n}(M^{d(n-2)})$ points.

Enlarge a cover to hyperplanes and remove duplicates.
For $J$ remaining hyperplanes, their heights in increasing
order satisfy $H_j\gg_{K,n}j^{1/(dn)}$. Summing gives
$$
 M^{dn}\ll_{K,n}M^{d(n-1)}J^{1-1/n}+J M^{d(n-2)} .
$$
Either term forces
$J\gg_{K,n}M^{dn/(n-1)}\asymp_{K,n}\mathcal D^{d/(n-1)}$.

## 2. A family of cyclotomic fields

For a large prime $p$ take a primitive $p$th root $\zeta$,
$K=\mathbb Q(\zeta)$, $d=p-1$, and $g$ a generator of
$\mathbb F_p^\times$. Put
$$
 \epsilon=10^{-4},\quad r=\lfloor\epsilon d/\ln p\rfloor,\quad
 n=d-r,\quad s_i=g^i\bmod p,\quad
 S=\{s_0,\ldots,s_{n-1}\}.
$$
Use representatives $1,\ldots,p-1$ of nonzero residues.
For independent fair bits $Z_b$ indexed by $b\in\mathbb F_p$,
form the column
$$
 x_s=\sum_b Z_b\zeta^{bs}\qquad(s\in S).
$$
These are algebraic integers with $H^*(x)\le p$.

Every proper $K$-space has probability at most $2^{-r-1}$.
To see this, take a nonzero linear functional with coefficients
$y_s$ and let $f_b=\sum_{s\in S} y_s\zeta^{bs}$.
Apply the $r+1$ automorphisms $\zeta\mapsto\zeta^{g^j}$
for $0\le j\le r$ to the row $(f_b)_b$. In the independent
additive characters listed in frequency order
$g^0,\ldots,g^{d-1}$, the last nonzero index increases by
$j$ with no wraparound. Independence of characters follows
by summing the geometric progression for each pair.
These rows are independent over $K$. Expressing the $f_b$
in a rational basis of their span would factor the matrix
of conjugates through that basis size. Hence at least $r+1$
of the $f_b$ are rationally independent. Fixing the other
bits leaves at most one assignment of those $r+1$ bits
making $\sum_b Z_b f_b=0$, proving the probability bound.

### The prime over $p$

Put $\pi=1-\zeta$. The shifted cyclotomic polynomial
$\sum_{j=0}^{p-1}(1-X)^j$ is Eisenstein at $p$. It gives
degree $d$ and $|\operatorname{Norm}_{K/\mathbb Q}\pi|=p$.
The ideal $(\pi)$ is therefore prime of norm $p$. Every
$1-\zeta^a$ for $p\nmid a$ has the same norm and is a
multiple of $\pi$, hence generates the same ideal. Their
product for $1\le a<p$ equals $p$, so $\mathfrak p=(\pi)$
is the unique prime over $p$, of orders
$\operatorname{ord}(\pi)=1$, $\operatorname{ord}(p)=d$.
In particular $|z|_{\mathfrak p}=p^{-\operatorname{ord}(z)/d}$.

For $0\le j\le i<n$ take $0\le c_{ij}<p$ with
$$
 c_{ij}\equiv
 \frac{\prod_{h<i}(s_i-s_h)}
      {\prod_{0\le h\le i,\ h\ne j}(s_j-s_h)}
 \pmod p .
$$
Thus $c_{ii}=1$. Taking leading coefficients in Lagrange
interpolation gives $\sum_{j\le i}c_{ij}P(s_j)=0\bmod p$
for polynomials of degree less than $i$. For $0\le b<p$,
the coefficient of $\pi^k$ in $(1-\pi)^{bs_j}$ for $k<i$
is a polynomial in $s_j$ of degree at most $k$ modulo $p$,
since $k!$ is invertible. Consequently the triangular
linear forms
$$
 F_i=\sum_{j\le i} c_{ij} X_{s_j}
 \quad\text{satisfy}\quad \operatorname{ord} F_i(x)\ge i .
 \tag{3}
$$
Indeed the terms of lower degree in $\pi$ have coefficients
divisible by $p$ and $d>i$.

### The unweighted determinant bound

Use every bit assignment. At each infinite embedding the
full list of character sums on $Z_b-1/2$ has squared
Euclidean norm $p^2/4$ by orthogonality. Centering leaves
the selected nonzero frequencies unchanged. Thus each
column has norm at most $p/2$ there. At $\mathfrak p$
the matrix of (3) has determinant one, giving order at
least $n(n-1)/2$ for every determinant. Elsewhere use
integrality. A valid determinant budget has $n$-th root
at most
$$
 \max\{1,(p/2)p^{-(n-1)/(2d)}\}.
$$
The second argument divided by $\sqrt n$ tends to
$e^{\epsilon/2}/2<1$. Hence $\mathcal D=(\sqrt n)^n$
works for large $p$. The hyperplane probability bound
requires at least $2^{r+1}$ spaces.

## 3. Bounds at all infinite places

Use the same matrix over $K$ at every infinite place,
$$
 U_\infty=(p^{-1}\zeta^{-as})_{0\le a<n,\ s\in S}.
$$
For $\sigma_t(\zeta)=\zeta^t$,
$$
 \begin{aligned}
 \sigma_t(U_\infty x)_a
 &=Z_a-\tfrac12-\sum_b h_{t,a,b}(Z_b-\tfrac12),\\
 h_{t,a,b}&=p^{-1}\sum_{s\in\mathbb F_p\setminus tS}\zeta^{s(b-a)} .
 \end{aligned}
$$
The sum over all frequencies is the identity and the
retained frequencies kill constants. Orthogonality gives
$\sum_b|h_{t,a,b}|^2=(r+1)/p$. The moment generating
function of each real or imaginary error component at
argument $u$ is at most $\exp(u^2(r+1)/(8p))$, by
$\cosh z\le e^{z^2/2}$. A modulus above $1/8$ needs
some component of magnitude above $1/(8\sqrt2)$.
Optimizing the exponential bound over $u$ gives probability
at most $4\exp(-p/(64(r+1)))$. As
$p/(64(r+1)\ln p)\to1/(64\epsilon)>2$, summing over
fewer than $p^2$ pairs yields an event of probability
$1-o(1)$ on which
$$
 |\sigma_t(U_\infty x)_a|\le5/8\qquad\text{for all }t,a .
 \tag{4}
$$
The determinant is a Vandermonde times $p^{-n}$ since $a$
is consecutive. Each difference of distinct nodes has
absolute norm $p$. The normalized product is therefore
$$
 \prod_{v\mid\infty}|\det U_\infty|_v^{1/n}
 =p^{-1+(n-1)/(2d)} .
 \tag{5}
$$

For the finite rows we will use scalars $z_h$ of order $h$
and $H^*(z_h)\le p^3$ for $|h|<2d$. For $0\le h<d$ set
$$
 z_h=\sum_{u=0}^h [(-1)^u\binom hu]_p\,\zeta^u
$$
using least nonnegative residues. Then $z_h\equiv\pi^h\bmod p$,
so the order is exact. Integrality and the triangle inequality
give $H^*(z_h)\le p^2$. Use $z_h=p z_{h-d}$ for $d\le h<2d$
and $z_h=1/z_{-h}$ for negative $h$. Inversion preserves
inhomogeneous height by the product formula.

## 4. The two small-solution families

**Twisted.** At $\mathfrak p$ use $z_{-i}F_i$, at the other
finite places use the coordinates. There are at most $3n$
different rows including those at infinity. With zero weights
(3) and (4) give $H_Q(x)\le5/8$ on the good event. By the
triangular determinant and (5),
$$
 \Delta^{1/n}=p^{-1+(n-1)/(2d)+(n-1)/(2d)}
             =p^{-(r+1)/d}\longrightarrow e^{-\epsilon}.
$$
With $\delta=1$ the required inequality holds throughout
$1\le Q\le3/2$ for large $p$. Also $C_0\ge n>3/2$.
Each row at $\mathfrak p$ has inhomogeneous tuple height at
most $p^4$, by factoring the common scalar and using the
integer tuple of size less than $p$. The rows at infinity
have tuple height at most $p$. Bounding a determinant by
the product of the local inhomogeneous maxima of all
distinct rows and the infinite factor $n^{n/2}$ gives
$H_0\le n^{n/2}p^{5n}$. Thus $y=H_0^{1/(3n)}$ is
polynomially bounded. The event of mass $1-o(1)$ requires
at least $(1-o(1))2^{r+1}$ spaces.

**Affine.** Among the good assignments choose one band
$Y\le H^*(x)<6Y/5$ of probability $\gg1/\ln p$. This is
possible by partitioning $[1,p]$ into $O(\ln p)$ such bands.
Use the infinite places and $\mathfrak p$. At infinity take
all exponents $s(v)$ and $C_v=(5/(8Y))^{s(v)}$. At $\mathfrak p$
set
$$
 b=\left\lceil\frac{d(n+1)}{n-1}
           \frac{\ln(6Y/5)}{\ln p}\right\rceil,\qquad
 b_0=0,\qquad b_i=b\quad(i>0).
$$
Use $z_{b_i-i} F_i$, constant $C_{\mathfrak p}=1$,
exponent zero on the first row and $-(n+1)/(n-1)$ on
the others. The exponents have total $n-(n+1)=-1$
and the required local maxima. At infinity (4) suffices.
At $\mathfrak p$ row zero has integral value and each
other row has modulus at most
$p^{-b/d}\le (6Y/5)^{-(n+1)/(n-1)}$ by (3).

The product of determinant roots is
$$
 p^{-(r+1)/d-(n-1)b/(nd)}
 \ge p^{-(r+2)/d}(6Y/5)^{-(n+1)/n}
 \ge 5/(8Y)
$$
for large $p$. Indeed the middle expression times $Y$
tends uniformly to $(5/6)e^{-\epsilon}>5/8$, since
$\ln Y/n\le\ln p/n\to0$. This checks the constant constraint.
Also $b/d\le1+o(1)$ uniformly, so $|b_i-i|<2d$.
The coefficients have heights at most $p^4$ and the row
union has size at most $2n$. Every selected point has
$H^*(x)\le p=d+1$. Using the unconditional hyperplane
probability bound on the chosen event forces
$\gg 2^r/\ln p$ spaces. This and both preceding lower
bounds have the claimed exponential order.
