---
name: theory/g2_divergence/L16174_dispersion_of_squared_slopes/_proof
desc: |
  A determinant in matrix entries gives a large multiplicity at
  small height. A second determinant bounds this multiplicity.
  Applying the resulting scale exclusion to periodic intervals
  bounds the total mass near the fastest growth rate.
tags: []
sources: []
created: 2026-12-27T10:44:12Z
updated: 2026-12-27T10:45:34Z
---

# theory/g2_divergence/L16174_dispersion_of_squared_slopes/_proof

***

For
[[theory/g2_divergence/L16174_dispersion_of_squared_slopes/_index|L16174]]
use the ordinary shortcut map, the odd return $F$, the gap totals $G_m$,
and the squared slope masses $P_m$ of
[[theory/g2_divergence/L16173_pressure_and_peak_height/_proof|L16173, §§1 to 4]].
We use its parity coding, its bound on the mass above a source cutoff, and
its simple-history criterion for minimizing arrivals at a fixed positive
mass level. The argument for separated scales below includes the polynomial
and lattice estimates. Write $\log=\log_2$, $\theta=\log 3$, and
$\beta=\theta-1$.

Put $a=\log m$ and $r=2^{-18}a(a/\log a)^{1/16}$. For $\log a\ge170$,
$$
 \boxed{\displaystyle\sum_{y\in X,\ y\ge(3/2)^m 2^{-r}}P_m(y)\le 2^{1-r}.}       \tag{1}
$$
Here $X$ denotes the positive odd integers. The ratio
$r/(a\log a)=2^{-18}a^{1/16}/(\log a)^{17/16}$ tends to infinity, while
$r=o(m^\delta)$ for every fixed $\delta>0$. The bound leaves open decay at
every fixed exponential base strictly between 1 and $3/2$.

## 5. The scale theorem and its consequences

For integer $h\ge2$ define
$$
 U=2^{32h},\qquad b=(32h)^8,\qquad A=64 b\log b .
$$
Here $b$ is the number of groups in the polynomial argument. Only the
logarithm of $U$ will enter our minimum log scale. Call $t=8^j$, $j\ge0$
integral, exceptional if $\log t\ge A$ and some simple segment of length
$t$ starts at $v\le2^{t/2}$ and consists of at most $h$ contiguous pieces
of periods at most $t/U^2$. A period means equality of letters at that
separation wherever both are present, allowing a partial last period.

**Scale theorem.** There are at most $b(A+1)$ exceptional scales. Sections
6 to 8 give the proof. In particular, the exceptional count is at most
$2^{90}h^{16}\log(32h)$ since $b(A+1)\le513 b^2\log(32h)$.

For a simple length-$N$ history from $x$ write $q_P$ for the minimum piece
count with periods at most $P\ge1$, and
$$
 L=\log\frac{N}{P+1+\log x},\qquad
 h=\left\lfloor\frac1{128}(L/\log L)^{1/16}\right\rfloor .
$$
If $\log L\ge160$, then $h\ge2$, $h\ge (L/\log L)^{1/16}/256$ and
$b(A+1)\le2^{-22}L$ by $\log(32h)\le\log L$. Use scales
$$
 (P+1+\log x)2^A\le t=8^j\le N/2 .
$$
There are at least $(L-1-A)/3-1\ge L/4$. The intervals $[t/4,5t/4)$ of
letters are disjoint and start at sites of log at most $\log x+t/4\le t/2$.
We have $P\le t/U^2$ since $A\ge64h$. Except at exceptional scales each
interval therefore requires at least $h$ interior cuts. Consequently
$$
 q_P\ge (L/5)h\ge 2^{-11}L(L/\log L)^{1/16}.                       \tag{8}
$$
For fixed $0<\gamma<1$, $P\le m^{1-\gamma}$ and polynomial starting sizes,
$L\ge\gamma\log m-1$ at $N=m$ eventually. In particular (8) applies to the
first $m$ shortcut letters of all minimizing histories at any fixed
positive peak level for sufficiently large $m$, by §4 of
[[theory/g2_divergence/L16173_pressure_and_peak_height/_proof|L16173]].

**Derivation of (1).** Each odd shortcut multiplies the label plus one by
$3/2$. At even sites the factor is at most $2/3$. Hence
$$
 x_m+1\le(x+1)(3/2)^{m-(G_m-m)}.
$$
If $x\le2^r$ contributes above the threshold of (1), both $G_m-m$ and
$m-j$, for the first accelerated visit $j$ to the same endpoint, are at
most $(2r+1)/\beta\le6r$ by the bound at $m$ and $j$. In detail,
$\beta(G_m-m)\le\beta m+\log(x+1)-\log(x_m+1)\le2r+1$ and the inequality at
$j$ gives $\beta(m-j)\le2r+1$. We have $\beta>1/2$ and $r\ge1$. Thus the
first $N=\lfloor m/2\rfloor$ shortcut letters are simple and have at most
$12r+1$ constant pieces. Indeed $r\le a^2$ and $12a^2\le2^a$,
$3(2+a^2)\le2^{a/2}$ for $a\ge64$ by direct comparison at 64 and growth
rates. For $P=1$ and $N\ge m/3$, $L\ge a-\log(3(2+a^2))\ge a/2$ and
$\log L\ge160$. Equation (8) gives at least $2^{-13}a(a/\log a)^{1/16}=32r$
pieces, impossible. The real cutoff bound in §2 of
[[theory/g2_divergence/L16173_pressure_and_peak_height/_proof|L16173, §§1 to 4]]
gives $2/2^r$ for the remaining mass. This proves (1).

**Quantitative limit of this use of scales.** Even ignoring integer
rounding, the selection below needs $b$ scales separated by $A$ on the log
axis, with the first log at least $A$. In a history of length $N$ this
requires $\log N\ge bA=512(32h)^{16}\log(32h)$. Only $O(\log N)$ disjoint
tests of the indicated geometric form are available. Thus simply increasing
$h$ in this certificate and adding $h$ cuts per successful test cannot give
a stretched-exponential cutoff. This is a limitation of the displayed
parameters and counting procedure. It gives no lower bound on the true
location of peaks.

## 6. Polynomial lemma for primitive nonlinear equations

Use $h,U,b,A$ of §5. Use $b$ groups indexed by $1\le j\le b$. Suppose
$t_1\ge2^A$, $t_{j+1}/t_j\ge2^A$ with all $t_j$ positive integers. Put
$D=\prod t_j$ and $d_j=q_jD/t_j$ with arbitrary integers $1\le q_j\le h$.
Group $j$ has at most $h^2$ variables. Let $H_j$ be a primitive irreducible
integer polynomial in that group, of degree one in one chosen variable
$z_j$, and coefficient height $h_j$ (maximum absolute coefficient) with
$\log h_j\ge t_j/U$. Retain all other variables as independent $W$. Over
$K=\mathbb Q(W)$ the equation $H_j=0$ sets $z_j=\xi_j\in K$. For a nonzero
integer polynomial $P$ of total degree at most $d_j$ per group, take the
index to be the minimum of $\sum k_j/d_j$ over nonzero terms of its Taylor
expansion in $z_j-\xi_j$ over $K$. Use the sum of absolute coefficients as
norm.

**Lemma.** If $\log\|P\|\le b^2 d_1$, its index is less than 1.

The proof controls the coefficient height of an elimination determinant. We
track the order of its lowest nonzero coefficient under perturbation so
that extra components elsewhere in the zero set cause no loss.

### 6.1. A determinant and its order

We first describe the elementary elimination used below. Work over a field
of characteristic zero. There are $n$ variables, and degree bounds
$d_l\ge1$ in the individual variables. Distinguish $Z=x_j$. Let
$f_1,\ldots,f_n$ be polynomials of those degrees, with a common zero $a$ in
an extension field $E$ containing all coefficients. Assume that in $E[x]$
the only prime ideal contained in the evaluation ideal at $a$ and
containing the $f_i$ is the evaluation ideal itself. Suppose also that all
$f_i$ lie in the ideal generated by $(x_l-a_l)^{r_l}$ over all $l$, where
$1\le r_l\le d_l$.

Introduce an indeterminate $w$. Form the coefficient matrix with rows the
monomials in variables other than $Z$ of individual degrees $<nd_l$, and
columns given by
$$
 x^\nu\left(f_i+w\prod_{l\ne j}(x_l-i)^{d_l}\right),
 \qquad 0\le\nu_l<(n-1)d_l\quad(l\ne j),\quad \nu_j=0 .
$$
There are $R=\prod_{l\ne j}nd_l$ rows. Empty products are 1, including for
the single column when $n=1$. Some square maximal minor $M$ is nonzero. For
the coefficient matrix of $w$ alone, use coordinates of Taylor coefficients
of orders $0,\ldots,d_l-1$ at each of $1,\ldots,n$ in variable $l$. These
are invertible by divisibility by the product of the $n$ powers. The
multiples of $(x_l-i)^{d_l}$ span exactly the coordinates omitting $i$, by
dimension. Taking products, each coordinate tuple omits some common $i$
since it has $n-1$ entries. This proves full rank. Use the corresponding
columns in the full matrix. Their determinant has a nonzero coefficient of
$w^R$. In dimension one this is just $f_1+w$.

**Order claim.** The coefficient of the lowest occurring power of $w$ in
$M$ is a nonzero polynomial in $Z$ divisible in $E[Z]$ by
$$
                    (Z-a_j)^{\prod_l r_l}.                         \tag{9}
$$

Here is a proof, including the behavior under the perturbation. Translate
by $a$ and use variables $u_l=x_l-a_l$. In the polynomial ring localized at
this point each $u_l$ has a power in the ideal of the $f_i$. Indeed if a
power sequence is disjoint from an ideal, an ideal maximal among those
containing the given ideal and disjoint from that sequence is prime. To see
this, the union of a chain still qualifies, so maximality follows by the
maximal principle. If two elements outside it have product inside,
adjoining each separately gives two powers whose product belongs to the
ideal, impossible. Contract such a prime to the polynomial ring to
contradict the hypothesis. Denominators nonzero at the point are invertible
in $E[\![u]\!]$, so the power inclusions hold there too.

We need the following elementary syzygy fact in $A=E[\![u]\!]$. If the
ideal of $n$ elements $f_i$ contains powers of all $n$ variables, every
relation $\sum b_i f_i=0$ is a sum of the pair relations $f_i e_j-f_j e_i$.
For completeness, on the exterior powers of the free module with basis
$e_i$ use the differential deleting each basis factor with alternating sign
and multiplying by the corresponding $f_i$. It squares to zero by pair
cancellation. Its homology (kernel modulo image) in degree one measures
exactly the assertion. Every $f_i$ kills homology since wedging on the left
by $e_i$ gives a homotopy, the two orders of applying wedge and
differential adding to multiplication by $f_i$.

When one adjoins an element $z$ to the list, the complex in degree $k$
consists of old degrees $k,k-1$, with differential
$(v,w')\mapsto(\partial v+z w',-\partial w')$ using the new basis vector
first. Projection onto the second component maps homology onto the kernel
of multiplication by $z$ in old homology of degree $k-1$. Its kernel is the
old degree $k$ homology modulo $z$, as is seen by subtracting boundaries to
eliminate an exact second component.

Consequently adjoining each of the $n$ coordinate powers raises the highest
nonzero homology degree by one, since these powers are already in the
ideal. Degree zero is initially nonzero at the given zero. In the reverse
order, start with the coordinate powers alone. The complex then has
homology only in degree zero by successive injection of each new power on
the quotient by earlier powers, clear from the series monomials. Adjoining
the $n$ original elements raises the highest degree to at most $n$.
Permutation of the basis gives the same complex. Hence the initial highest
degree was zero. This proves the fact.

Write $F_i$ for the perturbed polynomials in the matrix and put
$B=E[\![u,w]\!]/(F_1,\ldots,F_n)$. Multiplication by $w$ is injective on
$B$. In fact if $wq=\sum b_i F_i$, reduce modulo $w$, express the relation
by the pair relations just proved and subtract their lifts using $F_i$. The
remaining coefficients are multiples of $w$, allowing cancellation in the
series ring. The quotient $B/wB$ is finite dimensional by the power
inclusions. Lifts of a basis freely generate $B$ over $E[\![w]\!]$. For
generation expand an arbitrary representative modulo $w$ as a combination
of the lifts plus a combination of $F_i$ and iterate on the remainder after
removing $w$. The resulting sums converge coefficientwise in the
$w$-series. For independence cancel the least common power of $w$ and
reduce modulo $w$.

Pass to the fraction field $E((w))$ and let $S$ be the subspace generated
over its polynomial ring in $Z$ by the row monomials in $B$ after this
scalar extension. Its dimension over the field is at least $\prod r_l$.
Indeed the translated box monomials with exponents $<r_l$ belong to this
span and are independent modulo $w$ by the assumed containment of the $f_i$
in the box ideal. The same cancellation proves independence over the field.


Multiplication by $Z$ on the whole free space has characteristic polynomial
reducing modulo $w$ to a power of $Z-a_j$ since $u_j$ is nilpotent there.
The characteristic polynomial on $S$ divides that polynomial before
reduction. It and its monic cofactor have coefficients in $E[\![w]\!]$,
since minimum coefficient orders add on products by reduction after
scaling, and a monic factor has minimum order at most zero.

The columns of the minor are relations among the row generators of $S$.
Over the field's polynomial ring the quotient by these columns thus
surjects onto $S$. Its characteristic polynomial for multiplication by $Z$
is the determinant up to a field scalar. Indeed row and column Euclidean
operations diagonalize the square matrix by reducing a pivot until it
divides all entries in its row and column, clearing these and iterating.
For a single nonconstant diagonal entry the monomial basis modulo it gives
its monic normalization as characteristic polynomial, and units contribute
1. Thus $M$ is divisible by the monic characteristic polynomial on $S$.
After removing the lowest power of $w$, monic division preserves integral
series coefficients, and reduction proves (9).

### 6.2. Obtaining an isolated system

Suppose the index is at least 1. All divided derivatives in $z$ of weighted
order $<1$ vanish at $\xi$. Here a divided derivative of multi-order $\nu$
divides the ordinary derivative by $\prod\nu_i!$, so integer coefficient
norms increase by at most $2^{\sum d_i}$. Let $I_l$ be the ideal in $K[z]$
of the derivatives of weights $\le l\tau$ with $\tau=b^{-2}$ and
$0\le l\le b$. They all lie in the evaluation ideal at $\xi$ since
$b\tau<1$.

For each $l$ take the largest transcendence degree over $K$ of the fraction
field modulo any prime containing $I_l$ inside that evaluation ideal. These
integers are nonincreasing, between 0 and $b-1$ because $P\ne0$. Thus
consecutive values agree somewhere, say at $l,l+1$. Take a maximizing prime
$\mathfrak p$ for $I_{l+1}$. Choose a maximal algebraically independent
subset of the coordinate images modulo $\mathfrak p$, indexed by $J$, and
denote the remaining indices by $D_0$, $|D_0|=n\ge1$. The other coordinates
are algebraic over $K(z_J)$, so the independent set has the indicated
transcendence degree. Here we use the elementary exchange property of
algebraic independence. If a new transcendental element is algebraic over a
finite independent list, a shortest sublist witnessing this allows one of
its entries to be solved algebraically over the new element and the others,
by reading a cleared polynomial relation in that entry. Repeated exchange
bounds the size of any independent set by that of a generating
transcendence basis.

Over $K(z_J)$ the prime gives an algebraic point $a$ in a finite field
extension, taking the coordinate images in its fraction field. Use $n$
independent generic linear combinations $f_i$ of the derivative generators
of $I_l$, with a fresh indeterminate for every coefficient. Work over that
finite extension with all these parameters adjoined as independent
variables. The point satisfies the isolation hypothesis of §6.1.

To verify it, suppose a strictly smaller prime inside its evaluation ideal
contains all the combinations. In the fraction field modulo this prime the
dependent coordinates have positive transcendence degree over the extended
coefficient field. Otherwise the quotient, generated by algebraic elements
over a field, is itself a field and the prime maximal. If any derivative
generator is nonzero there, one coefficient in each of the $n$ rows is
determined by the remaining parameters and the $n$ coordinates. With $p_0$
parameters this bounds the transcendence degree over the finite extension
before adjoining them by $(p_0-n)+n=p_0$, contradicting positive extra
degree. If they all vanish, contraction to $K[z]$ gives a prime containing
$I_l$ inside $\mathfrak p$ with transcendence degree greater than $|J|$,
again impossible. This proves isolation.

At $a$, the $f_i$ vanish with all divided derivatives in the dependent
coordinates having weights at most $\tau$, because composition gives
multiples of generators of $I_{l+1}$. In particular a monomial with each
exponent at most $\lfloor\tau d_i/n\rfloor$ has weight at most $\tau$, so
no such monomial occurs after translation. This gives the box containment
of §6.1 with
$$
 r_i=\lfloor\tau d_i/n\rfloor+1\le d_i,\qquad
 \prod_{i\in D_0} r_i\ \ge R d_j\,b^{-4b}
$$
for any distinguished $j\in D_0$. The bound follows from
$R=n^{n-1}\prod_{i\in D_0\setminus\{j\}}d_i$ and $n\le b$, since
$\prod r_i/(Rd_j)\ge b^{-2n}n^{-(2n-1)}$.

### 6.3. Separation and height

Let $M_0$ denote the lowest nonzero coefficient in §6.1 before specializing
any of $W,z_J$ or the combination parameters. These are all independent.
For each $i\in J$ its degree in $z_i$ is at most $R d_i$. If $a_j$ is
transcendental over $K$ and depends algebraically on $z_J$, its minimal
equation over $K(z_J)$, cleared to a primitive polynomial in $K[z_J,Z]$,
involves some $z_i$. By (9) that equation divides $M_0$ to order at least
$\prod r_l$. Indeed a minimal polynomial is separable in characteristic
zero by the derivative test, so divisibility at the root iterates after
division. Independent parameters preserve the minimal equation by comparing
coefficients. Clearing contents preserves divisibility by the primitive
factor. The elementary content rule follows by reducing primitive products
modulo each prime, and applies to polynomial rings over a field by
iterating univariate factorization over fraction fields.

Taking $z_i$-degrees gives $R d_i\ge\prod r_l$. It follows that
$d_i/d_j\ge b^{-4b}$. To see that $J$ can exchange $i$ for $j$, observe
that the primitive irreducible equation remains irreducible over
$K(z_{J\setminus\{i\}})$ in $z_i,Z$, and forces $a_j$ transcendental over
that smaller field as it involves $z_i$. More explicitly any equation for
$a_j$ over the smaller field would be divisible by the same primitive
polynomial, impossible by its $z_i$-degree. The involved $z_i$ is algebraic
over the exchanged basis.

Repeating §6.2 and the determinant for this basis gives
$d_j/d_i\ge b^{-4b}$ as well, since the reverse equation involves $j$ by
independence of $J$. This contradicts $2^A/h>b^{4b}$, the minimum
separation of successive degrees being at least $2^A/h$. Thus all dependent
coordinates are algebraic over $K$. Each must equal $\xi_j$, because its
minimal polynomial over $K$ vanishes at the rational evaluation point $\xi$
by containment of $\mathfrak p$.

For the last step $H_j^k$ divides $M_0$ integrally, $k=\prod r_l$, by (9)
and primitivity, keeping all parameters and all variables in $W$. In fact
the linear polynomial in $Z$ over the fraction field has primitive
representative $H_j$ because it is irreducible and involves $Z$.

Here is the coefficient estimate we use. If a polynomial $F$ is the product
of finitely many polynomials, let $e_i$ be its individual degrees in the
scalar variables. Then
$$
 \|F\|\ge 2^{-\sum e_i}\prod_{\text{factors }G}\max |\operatorname{coeff} G|.
$$
In one variable write each factor as its leading coefficient times linear
factors. Such splitting follows by minimizing the modulus of a nonconstant
complex polynomial, which grows at infinity. A nonzero minimum is
impossible since the first nonconstant Taylor term can be made opposite to
the constant by choice of direction and dominates all higher terms near the
point. Each coefficient is bounded by $2^{\deg G}$ times the absolute
leading coefficient times the product of $\max(1,|r|)$ over its roots. The
product of the latter quantities including the leading coefficients is at
most the supremum of $|F|$ on the unit circle. Indeed, replace each factor
$z-r$ for $|r|<1$ by $1-\bar r z$, preserving modulus there, then take the
absolute constant coefficient, bounded by the circle supremum by averaging.
This proves the one-variable inequality with supremum on the left, even for
arbitrary specified coefficients on the right.

In several variables fix all but one on the unit circles, take the
specified coefficient in each factor in that variable, and take the
supremum of the resulting product over the remaining circles. Iterate,
following the exponents of a maximal coefficient of each original factor.
Vanishing specializations cause no problem, and the starting supremum is at
most the norm. This proves the estimate.

Each entry of the matrix in §6.1 has norm at most
$$
 2^{b^2d_1+\sum d_i}\prod_i(1+d_i)+(1+b)^{\sum d_i}.
$$
This counts the divided derivatives, combination parameters and
perturbation. The determinant expansion with $\log R\le b(\log b+d_1)$ and
$\sum d_i\le b d_1$ gives $\log\|M_0\|\le R b^3 d_1$.

To avoid paying for the number of combination parameters, first take any
nonzero coefficient of $M_0$ in those parameters, still divisible by
$H_j^k$. Its individual degrees in the remaining variables sum to at most
$R h^2\sum d_i$, since each group degree is at most $R d_i$. The integral
quotient has a coefficient of magnitude at least one. Thus
$$
 R d_j b^{-4b}t_j/U\le k\log h_j\le R b^4 d_1 .
$$
This is impossible since $d_j t_j\ge D\ge d_1t_1/h$ and
$t_1\ge b^{64b}>hU b^{4b+4}$, using $\log U=32h$. The polynomial lemma
follows.

## 7. Small products at separated scales

In this section let $L$ denote the integral matrix taking a vector to its
first entry followed by consecutive differences (later minus earlier). At a
scale $t\ge2^A$ suppose there is a vector $z\in\mathbb Z^n$, $1\le n\le h$,
satisfying
$$
 \begin{split}
 0<\|z\|_\infty\le2^{6t},\qquad
 H\cdot z\ne0\quad(0\ne H\in\mathbb Z^n,\ \|H\|_\infty\le2^{t/U}),\\
 \prod_{i=1}^n |(Lz)_i|\, |z_i|_2\, |z_i|_3\le 2^{-t/3}.          \tag{10}
 \end{split}
$$
Use $|a|_p=p^{-v_p(a)}$ and $|0|_p=0$. All factors in (10) are nonzero. A
nonzero integer has product of its ordinary and these two absolute values
at least one, so $n=1$ is impossible. We prove that (10) cannot hold at $b$
scales separated as in §6, **allowing different dimensions and different
ranks**.

### 7.1. Short columns and a gap

At one scale define $B_{pi}=v_p(z_i)\log p/t$ for $p=2,3$. Use the diagonal
lattice whose coordinate $i$ is divisible by $2^{v_2(z_i)}3^{v_3(z_i)}$.
Its covolume $V$ has $\log V=t\sum_{p,i}B_{pi}$. Add a common constant to
$\log|(Lz)_i|/t$ to obtain weights $A_i$ summing to $\log V/t$. The
constant is at least $1/(3n)$ by (10) and at most 6, so $0\le A_i\le13$.
Transform the lattice by $\operatorname{diag}(2^{-t A_i})L$. It now has
covolume one and the transformed $z$ has Euclidean length at most
$\sqrt n\,2^{-t/(3n)}\le2^{-t/(4n)}$.

Take independent columns with ordered transformed lengths
$\lambda_1\le\cdots\le\lambda_n$, including a shortest vector, satisfying
$$
 1\le\prod\lambda_i\le (2/\sqrt3)^{n(n-1)/2}\le2^{h^2}.
$$
For general covolume multiply both bounds by it. The lower bound is the
determinant volume bound, obtained by successive orthogonal projection. For
the upper bound, a shortest nonzero vector of length $s$ exists by
discreteness and bounded balls meeting the lattice in finite sets. It is
primitive and extends to a basis by the integer Euclidean algorithm on its
coordinates. Project onto its orthogonal complement, dividing covolume by
$s$. Lift the independent vectors given by induction there and reduce their
parallel components to magnitude at most $s/2$. Each lift has length at
least $s$, hence at most $2/\sqrt3$ times its projected length. This proves
the bounds starting in dimension one.

Write $\mu_i=t^{-1}\log\lambda_i$. Integrality before scaling gives
$\mu_i\ge-13$. Also $\mu_n\le7$. Indeed the transformed diagonal basis has
lengths at most $2^{6t+1}$ since $A_i\ge0$. Some basis member can replace
the last column with nonzero determinant. Its determinant has magnitude at
least one by covolume and at most $2^{h^2+6t+1}/\lambda_n$.

Choose $k<n$ with
$$
 \delta=\mu_{k+1}-\mu_k\ge1/(16n^2),\qquad
 \mu_{k+1}\ge-1/(4n)+1/(16n^2).
$$
The ordered values cover $[-1/(4n),0]$ between their extremes, so one gap
covers at least $1/(4n^2)$ of that interval. In original coordinates $z$
lies in the span $S$ of the first $k$ columns. Replacing any later column
by the transformed $z$ gives determinant bounded by $2^{h^2-t/(16n^2)}<1$,
hence zero. Expand in the column basis.

**Simultaneous row bounds.** In the transformed coordinates eliminate above
the diagonal by subtracting multiples of earlier columns. At each step
permute remaining rows to put a largest remaining absolute entry in the
current column at the pivot. Eliminating this row in later columns at most
doubles the entry bound for each later column, since the other pivot-column
entries are no larger. Thus the resulting columns $w_j$ vanish above row
$j$ and have entries bounded by $2^n\lambda_j$. Each original column $j$ is
$w_j$ plus a combination of earlier $w_i$.

For each $j$ start again from that original column and subtract integer
multiples of the **original** earlier columns in descending order to round
its coefficients of $w_i$, $i<j$, into $[-1/2,1/2]$. This preserves every
initial span and all diagonal divisibilities. Denote the resulting columns
in original coordinates by $v_j$. Let $M$ be $L$ with the pivot row
permutation and also permute the $A_i$ accordingly. Then
$$
 |(Mv_j)_i|\le n2^n\,2^{t(A_i+\mu_{\min(i,j)})},
 \qquad |(v_j)_i|_p\le2^{-t B_{pi}}.                             \tag{11}
$$
Only $w_l$ with $l\le\min(i,j)$ can contribute, because rounding in
descending order leaves the already rounded higher coefficients unchanged.
The finite weights stay in the original order. With $C_i=A_i+\mu_i$ the
ordinary bound has weight $C_i$ for all columns and saves **at least
$\delta$** in each row $i>k$ for each column $j\le k$. We have
$|C_i|,B_{pi}\le26$ and
$$
 0\le\bar C-\bar B_2-\bar B_3= n^{-1}\sum_i\mu_i\le h^2/t          \tag{12}
$$
where bars are row averages.

### 7.2. A determinant in the original dimension

Put $l=n-k$, $N=nl$, $q=\lfloor\sqrt N\rfloor$. Use a matrix $X$ of $n$
rows and $l$ independent variable columns. Take the primitive integer
equation
$$
 H(X)\ \sim\ \det[v_1,\ldots,v_k,X_1,\ldots,X_l],
$$
where the scalar normalization removes the content. Its zero condition is
dependence of the $X$ columns modulo $S$. This equation is irreducible over
the rationals. In coordinates adapted to $S$ it becomes a scalar times a
generic square determinant. A factorization must split the row degrees and
the column degrees, all one, since in each grading both minimum and maximum
degrees add on products. Two nonconstant factors would partition both the
rows and columns into disjoint nonempty sets. A variable from a row
assigned to one and a column assigned to the other could never occur,
whereas every entry occurs. The same reasoning excludes dependence on
unused variables. The equation is linear in any occurring entry of the last
column.

Its height is greater than $2^{t/U}$. Specialize $l-1$ columns to standard
basis vectors leaving a nonzero linear form on the last, possible by
multilinearity. Its coefficients are individual signed minors after the
common normalization, of size at most the height. The form kills $S$ and
hence $z$, so (10) proves the claim.

At the ordinary place write $Y=MX$. Use the determinant $\Delta(Y)$ of its
last $l$ rows. We will impose many factors of $\Delta$ on typical basis
elements, then substitute
$$
 X_a=\sum_{j=1}^n u_{ja}v_j\quad(a<l),\qquad
 X_l=\sum_{a<l}p_a X_a+\sum_{j\le k}c_j v_j+w\sum_{j=1}^n f_j v_j. \tag{13}
$$
All the scalar parameters here are independent indeterminates. Each row of
$Y$ has coefficient bounds as in (11) with ordinary weight $C_i$. In the
determinant the first sum in $X_l$ disappears. Every term in its constant
part in $w$ therefore saves $\delta$ at infinity, since the last column
uses only $j\le k$ in rows $i>k$. Its linear part in $w$ obeys the ordinary
row bounds. This includes $l=1$ with empty first sum. The original $X$ rows
always have the finite divisibilities.

### 7.3. Building the auxiliary polynomial

Suppose we have $b$ examples as in §6. All data of §§7.1 and 7.2 now carry
a group index $j$, suppressed where clear. Use $d_j=q_jD/t_j$ as in §6.
Work with polynomials homogeneous of total degree $d_j$ in the $N_j$
entries of group $j$. Let $M_0$ here be the number of their ordinary basis
monomials.

Within one group of degree $d$, order variables row by row and monomials
lexicographically so that the leading term of $\Delta$ is the diagonal
product $J$. Replace every monomial $Y^e$ by
$$
       \Delta^r Y^e/J^r,\qquad
 r=\min\{e_i:\ i\text{ an entry of that diagonal}\}.
$$
These form a basis by triangularity, with unchanged row degrees. In uniform
counting of original monomials, the probability of
$r\ge r_0=\lfloor d/(2Nl)\rfloor$ is
$$
 \frac{\binom{d-lr_0+N-1}{N-1}}{\binom{d+N-1}{N-1}}
 \ge (1-1/(2N))^{N-1}\ge1/2.
$$
Subtract $r_0$ from every diagonal exponent to count, then compare the
$N-1$ factors. Here $d\ge2^A$, so $r_0\ge d/(4Nl)$. Since $q\ge\sqrt N/2$,
each such successful group saves in units of $D$, at $w$-degree zero,
$$
 \delta r_0 q/d\ge 1/(128 n^2\sqrt N\,l)\ge1/(128 h^4).          \tag{14}
$$
The product basis has independent group counts. The fraction with fewer
than $b/4$ successes is at most $4/b$ since the expected count is at least
$b/2$ and variance at most $b/4$, using the second moment of the centered
count.

For any row weights $a_i$ repeated across the $l$ columns let
$T_a(e)=\sum a_i e_i/d$ with the sum over entries. Its mean is $\bar a$ and
its variance is
$$
 \frac{d+N}{d(N+1)}\left(\overline{a^2}-\bar a^2\right).
$$
Indeed the generating series for exponent vectors is $(1-z)^{-N}$. For one
exponent's first and second falling moments multiply it by $z/(1-z)$ and
$2z^2/(1-z)^2$, respectively, obtained by differentiating that variable's
geometric series. For two different exponents the product moment uses
$z^2/(1-z)^2$. Taking the degree-$d$ coefficients and dividing by
$\binom{d+N-1}{N-1}$ gives $d/N,2d(d-1)/(N(N+1)),d(d-1)/(N(N+1))$, proving
the formula. Thus $q(T_a-\bar a)$ has variance at most $2\cdot26^2$ for any
of our three arrays.

Set $B=b/(4096h^4)$. In the modified ordinary basis retain only products
with at least $b/4$ successes and
$$
                  \sum_j q_j(T_{C_j}-\bar C_j)\le B .
$$
In the original $X$ monomial basis require zero coefficients when
$$
                  \sum_j q_j(T_{B_{pj}}-\bar B_{pj})<-B
$$
for either $p=2,3$. For each weight test the excluded fraction is at most
$2\cdot26^2 b/B^2$ by the variance bound and independence. Thus the
fraction of discarded ordinary unknowns plus finite constraints is at most
$$
                 4/b+6\cdot26^2 b/B^2<1/2
$$
using $b=2^{40}h^8$. The term $6\cdot26^2 b/B^2$ equals $4056/65536$. No
independence between the three tests is needed. In particular more than
half of $M_0$ unknowns remain and fewer than half as many equations as
remaining unknowns occur (if the discarded fraction is $a$, the ratio is at
most $(1/2-a)/(1-a)$).

The conversion to $X$ has integer entries of magnitude at most
$L_0=(2h)^{\sum d_j}$. Indeed each $M$ row has norm at most two, each
determinant has at most $l!\le h^l$ terms, and norms multiply
submultiplicatively. With $R_0=(4M_0 L_0)^2$ choose retained coefficients
from 0 to $R_0$. If their count is $u$, at most
$(2M_0 L_0 R_0+1)^{u/2}<(R_0+1)^u$ images occur under the constraints.
Subtract two choices giving equal images. The nonzero polynomial $P$ so
obtained satisfies every restriction and
$$
 \log\|P\|\le\log(M_0R_0L_0)\le b^2d_1,
$$
since $\log M_0\le h^2\sum d_j$, $\sum d_j\le b d_1$.

### 7.4. Index from the three absolute values

Substitute (13) in each group. Consider any coefficient of the substituted
polynomial with powers $w_j^{a_j}$ satisfying $\sum a_j/d_j<1$. It is an
integer. At the ordinary place each successful group with $r$ determinant
factors saves at least $\delta_j(r-a_j)t_j$ in log magnitude, allowing a
negative bound on savings if needed. Indeed at most $a_j$ of the factors
can use the linear part. All other row weights are unchanged in each
expansion term. By (14) the total saving is at least
$$
 D\left(\frac{b}{512h^4}-26h\right)=D(8B-26h),
$$
because $\delta_j\le26$ and $q_j\le h$. The ordinary log bound is therefore
$$
 D\left(\sum_j q_j\bar C_j+B-8B+26h\right)+b^3 d_1.
$$
To detail the overhead, start with $M_0R_0$ for the sum of modified basis
coefficients. In (13) each entry of $Y$ expands into at most $3h^2$ terms
of coefficient size bounded by (11) with prefactor $h2^h$. Determinant
expansion costs at most $h$ per entry multiplicatively, after dropping the
dependent part of the last column. Thus
$\log(M_0R_0)+\sum d_j\log(3h^4 2^h)\le b^3d_1$ suffices.

At $p$ use the finite constraints in $X$. Integrality of all parameters'
scalar coefficients and (11) give the log bound
$D(-\sum_j q_j\bar B_{pj}+B)$ by divisibility. Combining both with (12),
the log product divided by $D$ is bounded by
$$
 -5B+26h+(b h^3+b^3h)/t_1<0 .
$$
Here $B=2^{28}h^4$ and $t_1\ge b^{64b}$. Thus all these coefficients vanish
by the integer product inequality.

Finally choose in each group an occurring entry $z_j$ of the last column of
$X$. Over the field of the remaining variables the first $l-1$ columns are
independent modulo $S$, since the coefficient of $z_j$ in $H_j$ is nonzero.
At $z_j=\xi_j$ the last column is in their span modulo $S$. Specialize the
parameters of (13) over this field to realize these first columns, the last
column at $\xi_j$, and for its $w_j$ coefficient the standard vector of the
chosen entry. This is possible since the $v_j$ of one group form a basis
and their first $k$ span $S$.

The specialization gives exactly the Taylor expansion in §6. Vanishing
persists, so the index is at least 1. This contradicts the polynomial lemma
and proves the separated-scale exclusion.

## 8. Periodic intervals give the required small products

Take one exceptional segment from §5. Put $P_0=t/U^2$, and use $v_r=T^rv$,
$J_r$ for the odd count before $r$ and $R_r=2^r3^{-J_r}$. Remove any
incomplete final period from each piece, leaving the complete-period
intervals and at most $hP_0$ omitted letters. Set $w=t/U$. Sort the
nonempty intervals by increasing length. While the next length is at most
$256w$, discard that interval and add its length to $w$. The total omitted
length is at most the final $w$, and
$$
 t/U\le w\le257^h t/U<t/\sqrt U .
$$
In particular some interval survives and each surviving length exceeds
$256w$. Use chronological order from now on.

Over one period of length $p$ containing $j$ odd steps the affine rule is
$(3^j z+b')/2^p$. The shift $c=b'/(3^j-2^p)$ makes $z+c$ evolve
homogeneously. The denominator is nonzero and numerator and denominator in
lowest terms have magnitude at most $2^{4P_0}$. Indeed the offset numerator
is a sum of terms $2^i3^{j'}$ with $i<p$, $j'\le p$. Thus each interval
$[s_i,e_i)$ gives a rational number
$$
 X_i=R_{s_i}(v_{s_i}+c_i)=R_{e_i}(v_{e_i}+c_i)\ne0 .
$$
Zero would repeat the first vertex after one period, violating simplicity.
Merge consecutive equal $X_i$ until all neighboring differences are
nonzero. Use the first left and last right shifts for the ends of a merged
interval. The gaps between these intervals, including initial and final
gaps, still have total length at most $w$. Write $n$ for the number of
retained intervals.

Composing the maps across the gaps gives
$$
 X_1=v+q_0,\qquad X_{i+1}-X_i=R_{e_i}q_i.
$$
For a gap of length $l$ and odd count $j$ with numerator offset $b'$, the
increment after division by its initial $R$ is
$b'/3^j+2^l3^{-j}c_{\rm next}-c_{\rm prev}$, with previous shift zero for
the initial gap. Numerator and denominator in lowest terms have magnitude
at most $2^{16w}$. This follows by using the common denominator $3^j$ times
the two shift denominators, $|b'|\le2^{4l}$ for positive $l$, and
$P_0\le w/U$. In particular all nonzero increments have $|v_2(q_i)|\le16w$.

Use the right endpoint at two and the left at three. With $\theta=\log 3$
this gives
$$
 \log |X_i|_2\le-e_i+4P_0,\qquad
 \log |X_i|_3\le\theta J_{s_i}+4P_0.
$$
At infinity $\log|X_1|\le t/2+16w+1$ and
$\log|X_{i+1}-X_i|\le e_i-\theta J_{e_i}+16w$. The combined log product of
(10) on these rational coordinates is therefore at most
$$
 t/2-e_n+\theta\Big(J_{s_1}+\sum_{i<n}(J_{s_{i+1}}-J_{e_i})\Big)
                +16nw+1+8nP_0
 \le -t/2+32hw .
$$
Clear by $3^t$ times the product of the original shift denominators, giving
an integer vector $z$. The power of three cancels at the three places and
the log product increases by at most $4h^2P_0$. Thus it is at most $-t/3$,
using $32h/\sqrt U+4h^2/U^2<1/6$. Also $\log\|z\|_\infty\le6t$ directly
from $R_r\le2^t$, $v_r\le2^{3t/2}$ and the clearing factor.

**Exclusion of small linear relations.** For $i<n$ the increment has
valuation at two in $[e_i-16w,e_i+16w]$, whereas $X_{i+1}$ has valuation at
least $e_{i+1}-4P_0>e_i+16w$. The ultrametric equality for unequal
valuations gives
$$
 v_2(X_i)=v_2(X_{i+1}-X_i).
$$
Hence successive coordinate valuations increase by more than $200w$,
including the final jump. Common clearing preserves the gaps. In a nonzero
integer linear combination of coefficient height at most $2^{2t/U}$, the
first participating term has uniquely smallest valuation, so the sum cannot
vanish. This also holds in dimension one by nonvanishing. This quantitative
step avoids a second application of an approximation theorem to the
increments.

Thus every exceptional scale gives (10). On any finite set of exceptional
scales select the least remaining $t$, remove all remaining scales with log
less than $\log t+A$, and repeat. Each selection removes at most $A+1$
powers of eight. There are fewer than $b$ selections by §7. This proves the
scale theorem, hence (8) and (1).
