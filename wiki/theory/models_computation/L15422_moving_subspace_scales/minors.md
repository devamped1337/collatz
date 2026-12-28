---
name: theory/models_computation/L15422_moving_subspace_scales/minors
desc: |
  Product bases of maximal minors give a row variance identity.
  Hyperplane nonvanishing forces high rank for coefficient
  conditions on sufficiently separated blocks.
tags: []
sources:
- Evertse and Ferretti, A further improvement of the Quantitative Subspace Theorem (2013), Proposition 12.1.
created: 2026-12-26T08:27:02Z
updated: 2026-12-26T08:27:02Z
---

# theory/models_computation/L15422_moving_subspace_scales/minors

***

The [[theory/models_computation/L15422_moving_subspace_scales/_index|moving-scale estimates]]
use the following obstruction with unequal dimensions and a
separate coefficient height in each block. The only outside
estimate, (H) on that card, enters Section 4.

## 1. A basis and its row degrees

Take integers $1\le l<d$, $r\ge1$, and let $V_r(d,l)$ be the space of ordinary
polynomials in a $d$ by $l$ matrix $X$ spanned by the products
of $r$ maximal minors $p_I$, where $I$ specifies the rows.
Use characteristic zero. The formula for minors of a product
shows that any invertible row substitution acts invertibly on
this space.

Fix one row set $I_0$. There are bases made up of products such
that the count $a$ of factors $p_{I_0}$ in a uniformly chosen
basis product satisfies, with $h=l(d-l)$,
$$
 \lim_{r\to\infty}\mathbb E(a/r)=1/(h+1),\qquad
 \lim_{r\to\infty}\mathbb E[(a/r)^2]=2/((h+1)(h+2)).
 \tag{1}
$$
Indeed $b_r=\dim V_r$ agrees eventually with a polynomial of
degree $h$. To see polynomiality, take a graded monomial order
in formal variables for the minors. Row reduction of the
homogeneous relations in each degree shows that the monomials
outside the leading monomial ideal count $b_r$. That ideal is
finitely generated. Otherwise one could successively choose
exponent vectors outside the upward closures of the previous
ones, impossible by passing to a nondecreasing subsequence in
each coordinate. Now count the multiples of the generators by
inclusion and exclusion. Each intersection counts the multiples
of one monomial, eventually a binomial polynomial in $r$.

On setting the top $l$ rows equal to the identity, restriction
is injective. This follows by an invertible column operation
on the dense chart with nonsingular top block, since it
multiplies every product by the same determinant power. The
specialized minors include the constant one and all $h$ free
entries up to signs. Each has degree at most one in each entry.
Thus $\binom{r+h}h\le b_r\le(r+1)^h$. Start with the constant
one, multiply the preceding basis by $p_{I_0}$, and extend by
products. Multiplication is injective and no new product has
the designated factor. Hence
$\Pr(a\ge i)=b_{r-i}/b_r$ for $1\le i\le r$. For $0<x<1$
the tail at $\lceil rx\rceil$ tends to $(1-x)^h$. Integrating
the tails against $1$ and $2x$ gives (1).

Let $D_i$ denote the degree in row $i$. In **any** product basis
and for real $u_i$ with mean $\bar u$,
$$
 \mathbb E D_i/r=l/d,\qquad
 \operatorname{Var}\left(\sum_i u_i D_i/r\right)
 =\frac{l(d-l)(r+d)}{d(d^2-1)r}\sum_i(u_i-\bar u)^2 .
 \tag{2}
$$
Products are homogeneous in the rows separately. Thus the
number of basis elements in each row degree is intrinsic, and
row permutation preserves the distribution. The degrees sum
to $lr$, giving the mean.

For the second moments write $A=\mathbb E D_i^2$,
$B=\mathbb E D_iD_j$ for $i\ne j$, and set
$$
 E_{ij}=\sum_a X_{ia}\partial_{ja},\qquad
 F_{ab}=\sum_i X_{ia}\partial_{ib}.
$$
Here $\partial_{ia}$ differentiates in $X_{ia}$. Row changes
show that $E_{ij}$ preserve $V_r$, and column changes give
$F_{ab}=r\mathbf1_{a=b}$ on it. By cyclicity,
$$
 \operatorname{tr}([E_{ij},E_{ji}]E_{ii})
 =\operatorname{tr}(E_{ji}[E_{ii},E_{ij}])
 =\operatorname{tr}(E_{ji}E_{ij})=b_r(A-B)
$$
for $i\ne j$, using $[E_{ij},E_{ji}]=E_{ii}-E_{jj}$.
Subtracting $\sum_{ab}F_{ab}F_{ba}$ from $\sum_{ij}E_{ij}E_{ji}$
cancels the second derivatives and leaves $d-l$ times the
degree operator. Taking the trace, then squaring the total row
degree, gives
$$
 dA+d(d-1)(A-B)=lr(r+d-l),\qquad
 dA+d(d-1)B=l^2r^2 .
$$
For centered $u_i$ the variance is $(A-B)\sum_i u_i^2/r^2$.
Eliminating $A,B$ gives (2). For $r\ge d$ its prefactor is at
most both $1/d$ and $3\min(l,d-l)/d^2$.

## 2. A rank obstruction

Use the heights and hypothesis (H) on the card. Fix integers
$m,n\ge2$, a number field $K$, and one distinguished place
$*$ of $K$. There are $m$ blocks indexed by $j$. In a block
suppress $j$ and take
$$
 1\le k<d\le n,\quad l=d-k,\quad q>0,\quad
 W\in\mathrm{GL}_d(\overline{\mathbb Q}),\qquad
 S=\operatorname{span}(W_1,\ldots,W_k)
$$
where $W_a$ are columns. Require $\ln H_2(S)\ge\kappa q$
with the same $0<\kappa\le1$ in every block. At the other
places $v$ take matrices $U_v\in\mathrm{GL}_d(K)$ from a
finite list. Let $A_j$ bound the log sup height of one and
all entries of these matrices and their inverses **in block
$j$**, in one tuple.

Use row weights $b_{vi}$ at all places including $*$ with
$|b_{vi}|\le C_v$ for an envelope independent of the block,
zero almost everywhere and $\sum_v C_v\le B$, $B\ge1$.
Take a common finite extension $E/K$ containing the entries of
the $W$. For $w$ over $v$ put
$$
 M_w(z)=\ln|z|_w/(q\rho(w/v)),\qquad M_w(0)=-\infty .
$$
Assume the entry bounds
$$
 M_w((U_v W)_{ia})\le b_{vi}\quad(v\ne *),\qquad
 M_w(W_{ia})\le B\quad(v=*).
 \tag{3}
$$
At $*$ choose one set $I_0$ of $l$ rows and $0\le\Delta\le B$.
Let $J_0=\{k+1,\ldots,d\}$. For $w$ over $*$ require
$$
 M_w(\det W_{I,J})\le\sum_{i\in I} b_{*i}
                  -\Delta\mathbf1_{I=I_0}
 \quad (|I|=|J|=l,\ J\ne J_0).
 \tag{4}
$$
The minors on $J_0$ are exempt. These data can vary
between blocks subject to the shared bounds.

For $0<\nu\le1$ take $\varepsilon$ a reciprocal integer with
$0<\varepsilon\le\nu/(100nB)$. Require
$$
 \begin{aligned}
 D'_j&=100n(1+A_j+\ln(2n/\varepsilon)),\\
 T_0&=\frac{n^3}{\nu}(20m/\varepsilon)^{10m},\qquad
 \Omega=4m^2/\varepsilon,\\
 q_j&\ge D'_j T_0/\kappa,\qquad q_{j+1}\ge\Omega q_j .
 \end{aligned}
 \tag{5}
$$
Hold this finite tuple fixed. For large real $L$ put
$r_j=\lceil L/q_j\rceil$ and take a tensor product of product
bases in the $V_{r_j}(d_j,l_j)$. Denote the row degrees by
$D_{ji}$ and the designated multiplicities by $a_j$.

Select any nonempty subset of the tensor basis satisfying
$$
 \sum_j\frac{\sum_i b_{*ji}D_{ji}-\Delta_j a_j}{r_j}\le u_* .
 \tag{6}
$$
At each $v\ne *$ expand in the entries of $Y_j=U_{vj}X_j$.
Impose linear equations setting coefficients to zero so
that every remaining monomial satisfies
$$
 \sum_{j,i} b_{vji}D_{ji}/r_j\le u_v .
 \tag{7}
$$
The ceilings may vary with $L$, vanish outside a fixed finite
set, and have $\sum_v u_v\le-m\nu$.

**Conclusion.** Under (H), for all sufficiently large $L$ the
combined rank over $K$ on the selected span exceeds half its
dimension.

## 3. Small coefficients

Suppose the rank is at most half for arbitrarily large $L$.
Write $V$ for the selected dimension, $t=\sum_j r_j$, and
$Z=\sum_j D'_j r_j$. We have $V\le2^{nt}$ by counting the
choices of row sets. There exists a nonzero solution polynomial
$P$ with coefficient vector $z\in K^V$ in the selected basis
and $\ln H_2(z)\le Z$.

Here is a direct count. Let $A_{vj}\ge1$ be the local joint
maximum entering $A_j$ and take
$$
 B_v=(n!n^n)^{t s(v)}\prod_j A_{vj}^{nr_j}.
$$
At any place $v$ this bounds every coefficient of every
equation, including equations formed at other places. Indeed
each factor after inverse substitution has at most $n!n^n$
terms, each using at most $n$ matrix entries. In the
archimedean estimates use ordinary absolute coefficient sums
before raising to $s(v)$. Put $M=\sum_v\ln B_v$.

Keep $U\le V/2$ independent equations. For $f=[K:\mathbb Q]$
use an integral basis of $K$ and let $C_K\ge1$ bound the sum
of its ordinary moduli at any embedding. Take trial vectors
in $K^V$ with integral-basis coefficients from $0$ to
$X=\lceil4VC_K e^M\rceil$. For each equation the resulting
values lie in the ball of radius $VC_K X$ for the real
$f$-dimensional norm
$$
 \|x\|=\max_{v\mid\infty}|\sigma_v x|/B_v^{1/s(v)}
$$
in the space of infinite embeddings, using one from each
complex pair. Distinct values have distance at least $e^{-M}$
by the product formula, since their difference has finite
absolute values bounded by $B_v$. Packing disjoint balls gives
at most $(1+2VC_K X e^M)^f$ possibilities per equation.
Thus the number of joint values is less than $(X+1)^{fV}$.
The difference of a colliding pair gives $z$ with
$$
 \ln H_2(z)\le M+\tfrac32\ln V+O_K(1)\le Z
$$
for large $L$, since $M\le t\ln(n!n^n)+n\sum_j A_j r_j$.
This uses the field constant only after fixing the blocks.

## 4. From a determinant to a hyperplane

Write $X=(X',y)$ with last column $y$. Consider the normal
$N(X')$ of
$$
 \det[W_1,\ldots,W_k,X',y]=0 .
 \tag{8}
$$
The normals span the annihilator $S^\perp$ for the ordinary
bilinear pairing. In the quotient by $S$, take all but one
member of a basis, omitting each member in turn. The normals
of height below $\exp(\kappa q/(2n))$, including zero,
cannot span it. Indeed $H_2(S^\perp)=H_2(S)$ by complementary
minors, and the height of the wedge of independent vectors
is at most the product of their heights by the Euclidean
volume bound and its finite-place determinant analogue. Thus
$l$ independent small normals would contradict the lower bound
on $H_2(S)$. A functional killing the small normals but not
all normals gives a nonzero polynomial $g(X')$ of degree $l-1$.

For $l>1$ choose a nonzero coefficient $f(X')$ of the current
polynomial expanded in the other variables. On the integer
grid $[1,G]$ in each entry with $G=\lceil8n/\varepsilon\rceil$,
the mean vanishing order of $fg^r$ is at most $2nr/G$.
Indeed the mean for a nonzero polynomial on such a grid is
at most its total degree divided by $G$. Induct on the number
of variables, differentiating in the earlier variables at each
prefix to preserve a nonzero leading coefficient in the last
variable. The cost is the order of that leading coefficient
at the prefix. Add the one-variable multiplicity bound for
the resulting last-variable polynomial. This proves the mean
bound. Since $2nr/G<r$, some grid point has $g\ne0$ and a
normalized derivative of $f$ of order at most $\varepsilon r$
nonzero there. A normalized derivative means the coefficient
of the corresponding power of the increment variables.

Differentiate and specialize, successively in each block.
For $l=1$ there is nothing to fix. We obtain a nonzero $P_0$
of degree $r_j$ in each last column, and each resulting
hyperplane has log height at least $\kappa q_j/(2n)$.
Append zero coordinates to normals to work in dimension $n$,
leaving $P_0$ independent of the extra variables. The height
of the coefficient list satisfies
$$
 \ln H_2(P_0)\le \ln H_2(z)+\ln V+t\ln(n!)+nt\ln(2G)\le2Z .
$$
The coefficient sum per minor costs at most $n!$,
increment extraction uses integral binomial coefficients,
and evaluation uses integers of size at most $G$.

For large $L$, $r_j/r_{j+1}\ge2m^2/\varepsilon$ and
$t\le Z\le2m\kappa L/T_0$. Thus for each padded hyperplane
$T_j$,
$$
 \begin{aligned}
 r_j\ln H_2(T_j)&\ge\kappa L/(2n),\\
 (n-1)(3m^2/\varepsilon)^m(t+\ln H_2(P_0))
 &\le 6nm(3m^2/\varepsilon)^m\kappa L/T_0<\kappa L/(2n).
 \end{aligned}
$$
Apply (H). No nonzero derivative can use an extra variable.
Projecting away the added coordinates therefore gives a point
on (8) in each block where a normalized derivative of $P$
is nonzero. A projected column can be zero. The total orders
$i_j$ in the original blocks obey
$$
 \sum_j i_j/r_j\le3m\varepsilon,\qquad i_j\le(1+\varepsilon)r_j.
 \tag{9}
$$

## 5. Evaluating one coefficient in all completions

The entire locus (8) consists of matrices $WCF$, where $C$
is $d$ by $l$ with first column supported in the first $k$
rows and $F$ is $l$ by $l$. Indeed a nonzero combination of
the column indices gives a vector in $S$, possibly zero.
Complete the coefficient vector to an invertible column
operation, then take $F$ its inverse. All free entries of $C,F$
may be used as indeterminates. By the preceding nonvanishing,
$$
 P\big((W_j C_j F_j+Z_j)_{j=1}^m\big)
$$
has some nonzero coefficient $\alpha\in E$ with the indicated
orders in the increment matrices $Z_j$. The point witnessing
nonvanishing need not have coordinates in $E$.

Above $*$ expand in the selected product basis. For a factor
untouched by increments, expansion in minors gives (4), since
the $J_0$ minor of $C$ vanishes. For a touched factor the $M_w$
bound from the remaining entries of $W$ is at most $nB$.
The old bound was at least $-(n+1)B$, so at most $i_j$ factors
lose at most $3nB$ each. Above any other $v$ first discard
the vanishing coefficients in the expansion (7). Substitution
of $U_vWCF+U_vZ_j$ for the row variables then uses (3),
losing at most $C_v$ in the row weight per increment.

These contributions to $\sum_w\ln|\alpha|_w$ are bounded by
$$
 L\left(\sum_v u_v+(3n+1)B\sum_j i_j/r_j\right)+o(L).
$$
Indeed $\sum_{w\mid v}\rho(w/v)=1$ separately at each place.
Replacing $q_j r_j$ by $L$ in the signed estimates costs
$O(nB\sum_j q_j)$ by (9) and the common envelope. This is
fixed as $L$ grows.

All other contributions together are at most
$$
 \ln H_2(z)+\ln V+2n\sum_j A_j r_j+
 t\big(\ln(n!n^n)+n\ln(4n^2)\big)\le3Z .
$$
To check this, at ordinary places use the inverse substitution
estimate from Section 3, followed by at most $n^2+n$ terms
per entry, with one extra entry of $U_v$ at most. At the
special place an untouched minor has at most
$\binom dl(l!)^2$ terms after grouping the $W$ minors.
A touched minor has at most $l!(dl+1)^l$ terms. Both fit
the displayed numerical allowance per factor. Counting terms
and summing the $V$ basis contributions only costs at infinity,
with weights $s(w)$ of sum one. The coefficient maximum for
$z$ is paid once per place.

The product formula now gives
$$
 0\le mL\big(-\nu+12nB\varepsilon+6\kappa/T_0\big)+o(L)<0
$$
for large $L$. This proves the obstruction.
