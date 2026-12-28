---
name: theory/models_computation/tao_power_rate/L15388_relative_height_and_syracuse_decay/_proof
desc: |
  A weighted count in local rings measures the multiplicities
  of successive cuts. A degree bound on coordinate power maps
  makes the costs of these cuts telescope, giving the sparse
  scale count needed for the joint digit estimate.
tags: []
sources: []
created: 2026-12-26T10:36:39Z
updated: 2026-12-26T10:36:39Z
---

# theory/models_computation/tao_power_rate/L15388_relative_height_and_syracuse_decay/_proof

***

We prove [[theory/models_computation/tao_power_rate/L15388_relative_height_and_syracuse_decay/_index|L15388]].
We use [[theory/models_computation/tao_power_rate/L15365_simultaneous_sparse_scales/_proof|the coordinate choice and matching argument of L15365]]
and [[theory/models_computation/tao_power_rate/L15366_joint_syracuse_decay/_proof|the crossing and digit arguments of L15366]].
Sections 2 to 4 below give the relative height estimate.
Section 5 applies it to the scales, and Section 6 transfers
the count to the walk.

## 1. The cost of a dimension drop

Use $k=\overline{\mathbb Q}$ and $\log=\log_2$, with $\ln$
for natural logarithms. The algebra, absolute values, and
heights are those of L15365, proof Section 1. In particular
$h_1$ on a polynomial is the projective coefficient height
using the sum of absolute values at infinity. It is
nonnegative. Constants denoted by $C$ can increase and are
absolute.

L15365, proof Sections 5 and 6, uses $m=2^{36}K^2$ scales for
the matching argument, and at most $4m$ scales in total.
At each scale one block of variables has dimension at most
$K$, so their total dimension $N$ is $O(K^3)$. The proof
allows $4K$ changes of the height bound, each costing
$\exp(O(N\ln K))$ in that bound.

Here we pass from an irreducible variety $V$ to a component
$X$ **within $V$**. We bound the cost by a polynomial in $K$
for each dimension lost, times a ratio of degrees. These
ratios cancel along a chain, and at most $N$ dimensions can
be lost. This gives the bound $\exp(O(N\ln K))$ over the
whole chain. The logarithm of this bound also controls the
number of blocks that fail to split off as individual factors.

## 2. Measuring degree and height by generic linear sections

Here are the facts about linear sections used below, including
the multiplicity in a single cut. Take an irreducible affine
variety $V\subseteq\mathbb A^N$ of dimension $d$. For a row
$U=(U_0,\ldots,U_N)$ let $U(x)=U_0+\sum_{j=1}^N U_jx_j$.
At the generic point $x$ of $V$, choose $d+1$ independent
rows of direction variables and take the constants in the rows
so all vanish at $x$. Let $C_V(U_0,\ldots,U_d)$ denote the
irreducible relation between these rows, with subscripts on
$U$ now indexing whole rows. This is the Chow polynomial in
linear forms. We recall its construction for the estimates.

### Generic projection

For $d$ rows with generic directions, the coordinate algebra
over the direction field is finite over the polynomial ring
in the $d$ intercepts $t_a=-\sum_j U_{aj}x_j$. Indeed the
projective closure of $V$ has dimension $d$, with intersection
at infinity of dimension at most $d-1$. This follows on affine
charts by strict dimension drop, since the original affine
open is dense. No point of that intersection is killed by
all $d$ direction rows. Otherwise its coordinates on a chart
would have transcendence degree at most $d-1$ and one
coefficient of each row would be determined by the others and
that point. This contradicts independence. Apply the power
criterion of L15365, Section 1 to the homogeneous ideal with
the homogenizing coordinate and the $d$ linear forms adjoined.
Some power of each variable belongs to the ideal because the
affine cone of common zeros is just the origin. The memberships
can use homogeneous coefficients over the direction field by
linear algebra. On the affine chart this expresses each
corresponding coordinate power by lower total degrees with
coefficients in the intercept ring. Reduction gives finiteness
and also preserves the bound on total degree if intercepts
are counted with degree one. The intercepts are independent
by dimension. The rank over their field is denoted $D(V)$.
For $d=0$ this degree is one.

The next generic row separates the $D(V)$ conjugate points
of the generic fibre, since the extension is separable and
the new directions are independent. Its intercept therefore
has degree $D(V)$ over the field of the other rows and these
directions. Its monic minimal polynomial is the product of
the new linear forms evaluated at the conjugates, as a
polynomial in the new constant. It is homogeneous of degree
$D(V)$ in that row. Clearing denominators primitively gives
$C_V$, unique up to a scalar. In more detail, over the field
of the first $d$ rows the product is polynomial in the last
directions and monic in the constant. It is irreducible there
by the minimal degree and primitivity. Clearing the denominators
in the first rows now gives a generator of all polynomial
relations by the same primitivity argument. Permuting rows
shows the same degree in each. In the notation with first
rows collected as $\mathbf U$ and last row $L$,
$$
             C_V(\mathbf U,L)=c(\mathbf U)
                         \prod_{j=1}^{D(V)} L(x_j).
             \tag{1}
$$
Here $c$ is the coefficient of the pure power of the last
constant. Distinct varieties of the same dimension have
distinct Chow polynomials up to scalars. Indeed equality
would yield the same generic affine point lists by the
distinct linear factors in (1). A generic point of either
would then satisfy every equation of the other.

For any $d$ algebraically independent coordinate functions
on $V$, the degree over their rational function field is at
most $D(V)$. To see this, let $H(u)$ count the dimension of
functions represented by polynomials of degree at most $u$.
It is unchanged by passing to the direction field. The
reduction in the generic projection expresses these functions
in a fixed finite spanning list with intercept polynomials
of degree at most $u$. Write that list in a field basis of
size $D(V)$ and clear a fixed denominator. This gives
$H(u)\le D(V)\binom{u+O(1)+d}d$. Conversely if the indicated
coordinate projection has degree $D'$, take $D'$ independent
polynomial functions over its field, of degrees bounded by a
fixed $b_0$. Multiplication by monomials of degrees through
$u-b_0$ in the independent coordinates gives
$H(u)\ge D'\binom{u-b_0+d}d$. Compare leading coefficients.

There is a dense set of points on $V$ of affine height at
most $h_1(C_V)/D(V)$. For any prescribed nonempty open,
generic sections in (1) lie in it. This persists on a nonempty
open of the row space. For instance express the finite
separable function field by one primitive element, write
the coordinates and a reciprocal of a function defining a
principal open in that element, and clear denominators.
Avoid their zeros and those of $c$ and the discriminant.
The reciprocal identity ensures that every specialized point
belongs to the required open. Specialize
the $d$ rows there to roots of unity, possible by successive
one-variable root counts. Then $h_1$ of the resulting polynomial
in $L$ is at most $h_1(C_V)$. The sum of the affine heights
of the points is at most this polynomial height. At finite
places use multiplicativity of the coefficient maximum.
Use a common number field containing all specialized
points and coefficients, and average over all embeddings
at each rational place.
At infinity use the mean of the log modulus on unit circles.
For a linear polynomial it bounds the log of its largest
coefficient from below by averaging first in that variable.
For the product it is at most the log of the coefficient sum,
as in L15365, Section 1. The scalar in (1) costs zero globally.
One of the points has the required height.

### A single equation with local multiplicities

Take an integer $a\ge1$ and a polynomial $F$ of total degree
at most $a$ nonzero on $V$, where $d\ge1$. For irreducible
$W\subset V$ of dimension $d-1$ contained in $F=0$ let
$$
 m_W=\operatorname{length}\big(k[V]_{\mathfrak p_W}/(F)\big).
$$
These are finite, as only the closed point of this local ring
remains after imposing $F$. They satisfy
$$
 \begin{aligned}
 \sum_W m_W D(W)&\le a D(V),\\
 \sum_W m_W h_1(C_W)&\le a h_1(C_V)+D(V)h_1(F)
                              +C(N+1)^2 aD(V).
 \end{aligned}                                                \tag{2}
$$
To prove this write $D=D(V)$ and form
$$
              R(\mathbf U)=c(\mathbf U)^a\prod_j F(x_j).
$$
It is rational by symmetry. At the valuation of any irreducible
polynomial in the first rows, the minimum coefficient order
of $C_V$ as a polynomial in $L$ is zero by primitivity. By
(1), after extending the valuation to the splitting field
and using multiplicativity for the linear factors, this says
$$
             v(c)+\sum_j\min(0,v(x_{j1}),\ldots,v(x_{jN}))=0.
$$
Each $F(x_j)$ has order at least $a$ times the corresponding
nonpositive minimum, so $R$ has no denominator. It is nonzero
since all the $x_j$ are generic points on $V$. Scaling a row
leaves the fibre unchanged and gives degree $aD$ in that row.

Fix the direction variables of the $d$ rows and the first
$d-1$ intercepts as indeterminates in a field $E$. Write $t$
for the last intercept. The coordinate algebra $A$ of the
generic projection after these localizations is finite free
of rank $D$ over $E[t]$, by finiteness, the domain property,
and elementary diagonal reduction over a polynomial ring
in one variable. The determinant of multiplication by $F$
is $\prod_j F(x_j)$. Its order at an irreducible $\pi(t)$
is the length of $(A/FA)_{(\pi)}$ over $E[t]_{(\pi)}$, by
the same diagonal reduction.

Each $C_W$ has degree $D(W)>0$ in $t$ by (1) on $W$.
These polynomials stay irreducible and pairwise nonassociate
in $E[t]$ by primitivity in $t$. Take $\pi=C_W$ up to a
unit there. The prime of $W$ survives localization since
the first $d-1$ intercepts are independent on $W$ over the
direction field. The algebra for $W$ after localization
is the field $E[t]/(\pi)$ since the last generic row
separates its conjugates. Thus the extension of the prime of $W$ is a
maximal ideal of $A$ over $(\pi)$. Localizing at this
ideal gives the same length $m_W$ for the quotient by $F$
as over $k[V]_{\mathfrak p_W}$. Indeed adjoining the
independent directions and localizing at the extended prime
are exact and take the old residue field to the new one.
In a composition series of $(A/FA)_{(\pi)}$ as an
$A_{(\pi)}$-module, precisely the factors for this maximal
ideal survive the further localization. Each contributes
one to the length over $E[t]_{(\pi)}$. Hence the determinant
has order at least $m_W$. The factor $c^a$ has no pole.
By primitivity $\prod_W C_W^{m_W}$ divides $R$ in the
full polynomial ring.

Use the coefficient maximum at finite places, with the
Gauss norm in the row variables. In this norm
$\|C_V\|=|c|\prod_j\max(1,\|x_j\|_\infty)$ by (1),
using the sup norm of the coordinates in the extended field.
Thus $\|R\|\le\|C_V\|^a\|F\|^D$.
At infinity specialize the first rows to the unit circles.
Where (1) specializes, the log of $|c|$ plus the sum of
the log maxima of $(1,x_j)$ is bounded by the log coefficient
sum of $C_V$, by the linear factor estimate above. Thus the
corresponding bound holds for $|R|$ on the circles by
continuity. Each coefficient is bounded by the supremum
there. The number of monomials costs at most
$d(N+1)\log(1+aD)$ in log height. Factoring $R$ costs at
most the sum of its individual degrees at infinity by the
mean log proof of L15365, Section 1. For several factors,
use additivity and nonnegativity of the global mean height
and sum the individual degree bounds for all extracted
factors with multiplicities. The combined cost at infinity
is at most $d(N+1)(\log(1+aD)+aD)\le 2(N+1)^2 aD$.
This proves (2). All valuation
extensions here use the valuation-ring argument of L15365,
Section 1. For the finite-place Gauss norms start over a
number field of definition, where the valuations are discrete,
then extend to the algebraic splitting field.

## 3. A weighted local count along a chain of cuts

Give coordinate $j$ weight $1/r(j)$, with $r(j)$ a positive
integer. The normalized derivative $\partial^{[\alpha]}P$
is the coefficient of $u^\alpha$ in $P(x+u)$ in ambient
coordinates and has weight $\sum_j\alpha_j/r(j)$.
Suppose $X\subseteq V$ are irreducible closed affine
varieties and $X$ is a component within $V$ of the common
zeros of a finite family $\mathcal F$. Suppose all normalized
derivatives of every member of $\mathcal F$ of weight
strictly below $\theta>0$ vanish on $X$, including order zero. Put
$t=d(V)-d(X)$, writing $d$ for dimension in this section.
Fix a maximal independent coordinate list $Y$ on $X$.
Use the same $Y$ for every intermediate irreducible
$W$ containing $X$ inside $V$.

There is a positive local number $e_W$ with $e_X=1$.
For $W$ of relative dimension $b=d(W)-d(X)>0$, it satisfies
$$
 e_W\ \ge\ \min_I\prod_{j\in I} r(j),                       \tag{3}
$$
where $I$ ranges over $b$ further coordinates extending
$Y$ to an independent list on $W$. If $F\in\mathcal F$ is
nonzero on $W$, then
$$
                   \theta e_W\le\sum_{U} m_U e_U.           \tag{4}
$$
Here $U$ ranges over the irreducible codimension one cuts by
$F$ in $W$ that contain $X$, and $m_U$ is as in (2) for this
cut. Such an $F$ exists whenever $b>0$ by the component
hypothesis.

### The local number

Set $E=k(Y)$ and $A_W=(k[Y]\setminus\{0\})^{-1}k[W]$.
This freezes the coordinates $Y$. The algebra $A_X$ is a
finite separable field extension of $E$. Fix an embedding
in $\bar E$. This chooses the same lift $\xi$ of the generic
point of $X$ on every $\bar E\otimes_E A_W$. Translate
the remaining coordinates to zero at this lift. Localize
at $\xi$ and let $h_W(L)$ be the dimension over $\bar E$ after
killing all translated monomials of weight at least $L$.
Put $h_W(L)=0$ for $L\le0$. The quotient is finite since it
kills large powers of all variables. Localization does not
affect this truncated calculation, since all functions
nonzero at the lift become invertible. When $W=X$ the local
ring is a field by separability, giving $h_X(L)=1$ for $L>0$.

For $b>0$ we prove
$$
                h_W(L)= e_W L^b/b! +O(L^{b-1}) .
$$
The limit here holds with all other data fixed. Order
monomials by increasing weight, breaking ties by lexicographic
order. The first monomials of nonzero equations in the
translated ideal form an upward closed set under divisibility,
with finitely many generators by finite generation of the
monomial ideal. Truncating and reducing in this order counts
the surviving dimension by the monomials of weight below
$L$ outside that set. Indeed the pivot positions in the
truncated ideal are exactly the possible first monomials
below the cutoff.

Take an integer $M$ above all entries of the finite generator
list. Partition exponent vectors according to which coordinates
are at least $M$ and the exact smaller entries elsewhere.
Each such cell is either entirely retained or entirely
discarded before the cutoff. The free coordinates of a
retained cell must be independent over $k(Y)$ on $W$.
A relation there would give a nonzero translated polynomial
in just these variables, whose first monomial would divide
some monomial of the cell. Thus at most $b$ coordinates
are free. A retained cell with $b$ free coordinates $I$
contributes
$$
          \left(\prod_{j\in I}r(j)\right)L^b/b!
                                          +O(L^{b-1}).
$$
This is the weighted simplex count by enclosing unit cubes,
with bounded translations for the fixed entries and lower
limits. Smaller cells contribute $O(L^{b-1})$.

At least one retained cell has $b$ free coordinates. Here
is a direct check even at a singular lift. Before translating
to the lift, write $A=A_W$ and $Q=\operatorname{Frac}(A)$,
of transcendence degree $b$ over $E$. Work first over $Q$
as coefficient field, with a separate copy of the coordinate
variables. The centre is the diagonal point of $Q\otimes_E A$,
given by multiplication into $Q$. The values in $Q$ are
constants for the translation, while the second factor
still varies.

Choose $b$ coordinates $v_1,\ldots,v_b$ algebraically
independent over $E$. There is a $Q$-algebra map from
$Q\otimes_E A$ to $Q[\![z_1,\ldots,z_b]\!]$ sending each
$1\otimes v_i$ to $v_i+z_i$ and reducing modulo the variables
to the diagonal point. On the second factor first make
this substitution over $E$ in $E(v_1,\ldots,v_b)$, then
extend over its finite separable extension $Q$. Lift a
primitive element with its prescribed constant term by
solving its minimal polynomial degree by degree using the
nonzero derivative. Every nonzero denominator has nonzero
constant term. Restrict to $A$ and use the identity on the
coefficient field. Each displacement
$1\otimes v_i-v_i\otimes1$ maps to $z_i$. The $u$-th
power of the diagonal maximal ideal maps into
$(z_1,\ldots,z_b)^u$. Thus the monomials in the designated
displacements through ordinary degree $u-1$ are independent
modulo that power, giving at least $\binom{u-1+b}b$
independent classes for every positive integer $u$.

The generic truncated dimension cannot decrease at our
chosen lift. The relations through degree $u-1$ are spanned
by translates of finitely many equations over $E$ times
monomials through that degree. Their matrix has entries
polynomial in the centre. Every minor vanishing at the
diagonal vanishes in $A$, so the rank cannot increase
when the centre is specialized to $\xi$. Only the polynomial
relation matrix is specialized. For $u=\lfloor L\rfloor$
all monomials of weight at least $L$ have ordinary degree
at least $u$. Thus $h_W(L)\gg L^b$. This proves the
asymptotic with $e_W>0$ and gives (3).

### Comparing before and after a cut

After freezing and translation, $F$ has no terms of weight
below $\theta$. In the truncation through weights $<L$
its multiples span at most $h_W(L-\theta)$ dimensions.
Thus the truncated quotient by $F$ has dimension at least
$h_W(L)-h_W(L-\theta)$.

For an upper bound, first take a prime filtration of
$k[W]_{\mathfrak p_X}/(F)$ before extension. Such a finite
filtration follows by taking a nonzero element with maximal
annihilator, necessarily prime, in each remaining quotient,
and using the ascending chain condition. Each factor comes
from an irreducible subvariety of $W$ containing $X$ and
lying in $F=0$. Its dimension is at most $d(W)-1$.
The factors of dimension $d(W)-1$ occur with multiplicities
$m_U$, as seen by localizing at each such prime. The frozen
coordinates already belong to the local ring as parameters,
since no nonzero polynomial in $Y$ vanishes on $X$.
Extending fields and localizing at our chosen lift preserves
exact sequences. For each factor this gives exactly the
local ring used to define its count, including every
branch at the chosen lift. Quotienting by the
monomial cutoff is right exact, so the dimension is at
most the sum of the corresponding counts. The lower
dimensional terms contribute $O(L^{b-2})$ when $b\ge2$
and are absent for $b=1$.

Integrate the resulting comparison from $0$ to $B$. The
integral of the lower bound is
$\int_{B-\theta}^B h_W(L)\,dL$, with leading term
$\theta e_W B^b/b!$. The upper bound has leading coefficient
$\sum_U m_U e_U/b!$. Let $B$ tend to infinity. This proves
(4) without subtracting two uncontrolled errors of order
$B^{b-1}$.

## 4. Normalize the degrees for different blocks

Use $s$ blocks of variables, with $N$ coordinates altogether,
ordered by increasing scales $T_i>0$ with rational ratios.
Choose $R>0$ such that $r_i=R/T_i$ are positive integers,
and put $r(j)=r_i$ for coordinate $j$ in block $i$.
Write $r_1$ for the largest block degree and $S=\sum_i r_i$.
Independently of the allowed degree multiple, put
$$
 a_j=\left\lfloor\frac{T_i}{T_1}\right\rfloor
 \quad(j\text{ in block }i),\qquad
              r_1/2\le a_j r(j)\le r_1 .
$$
We use the map $\pi(z)_j=z_j^{a_j}$ on the torus where all
coordinates are nonzero. The floor avoids a height cost
depending on a common denominator of the scale ratios.

For an irreducible $W$ meeting this torus take the closures
of all irreducible components of $\pi^{-1}(W)$ on the torus.
Write $\mathcal P(W)$ for this list. All components dominate
$W$ and have dimension $d(W)$. Indeed the torus ring after
adjoining the roots is free over that of $W$ in the monomial
basis of exponents below $a_j$. It injects into its generic
fibre, a product of separable fields by the nonzero coordinates.
The kernels of these maps to fields intersect in zero and
each contracts to zero on the domain. In particular all
minimal primes dominate and the ring is reduced.

Set
$$
 D^*(W)=\sum_{W'\in\mathcal P(W)} D(W'),\qquad
 H^*(W)=\frac{\sum_{W'\in\mathcal P(W)}h_1(C_{W'})}{D^*(W)}
                                      +(N+1)^2 .
$$
For any maximal independent coordinate list $I$ on $W$,
$$
                     D^*(W)\ge\prod_{j\notin I} a_j.         \tag{5}
$$
Indeed over generic values of the $z_j$ in $I$, the coordinates
$x_j=z_j^{a_j}$ in that list are independent. There is a
generic point of $W$ above them, and each complementary
coordinate has $a_j$ distinct roots. These lifts are counted
by the degrees of the coordinate projections of the components.
In fact
$$
 \sum_{W'\in\mathcal P(W)}[k(W'):k(z_I)]
      =[k(W):k(x_I)]\prod_{j\notin I} a_j .
$$
Sum first over $k(x_I)$ using the free rank $\prod_j a_j$
of the full pullback. Then divide each field degree by
$[k(z_I):k(x_I)]=\prod_{j\in I}a_j$ by independence.
Each projection degree is at most the corresponding generic
linear degree by Section 2 above.

Let $\omega(W)$ be the maximum of $\prod_{j\in I}a_j$ over
these lists $I$. Define
$$
             \mathcal D(W)=D^*(W)\omega(W)/\prod_j a_j .
$$
It is at least one by (5), and equals one for full affine
space. Two useful consequences follow.

**Cuts.** For the cut after block $i$, write $\lambda_i$
for the sum of the dimensions of the projection closures
on the two sides minus $d(W)$, as in L15365 (2a). Then
$$
 \sum_{i<s}\lambda_i
      \ln\frac{\lfloor T_{i+1}/T_1\rfloor}
                  {\lfloor T_i/T_1\rfloor}
                      \le \ln\mathcal D(W).                \tag{6}
$$
Use (5) with a forward greedy list and the product in the
numerator with a reverse greedy list. The latter maximizes
this product, by taking as many coordinates as possible in
every suffix. In a prefix the difference between the list
sizes is $\lambda_i$. Partial summation gives (6).

**Heights.** Choose a component $W'$ in $\mathcal P(W)$ with
$h_1(C_{W'})/D(W')\le H^*(W)$. Its dense small set from
Section 2 may avoid every coordinate hyperplane. Its image
is dense on $W$. In each individual block $i$ the projection
closure therefore has a dense set of affine height at most
$\lfloor T_i/T_1\rfloor H^*(W)$, by the coordinate powers.
In particular $r_i$ times this height is at most
$r_1 H^*(W)$.

### The multiplicity under the torus map

If $U\subset W$ is a codimension one cut by $F$ and both
meet the torus, then for each $U'\in\mathcal P(U)$ the sum
of the multiplicities of $F\circ\pi$ along $U'$ over the
components in $\mathcal P(W)$ that contain it is $m_U$.
This remains true if several components meet along $U'$.

Indeed localize the pulled back torus algebra at the prime
of $U'$, obtaining a reduced local ring $A$. It is flat over
the local ring for $U$ in $W$, by freeness and localization.
Its residue extension after quotienting by the old maximal
ideal is a field, because the fibre is a finite separable
algebra and we have localized at one prime. Write
$f=F\circ\pi$. The extended composition series gives
$\operatorname{length}_A(A/fA)=m_U$. Length is taken over
the new local ring, with no residue degree factor.

Let $D_0=\bigoplus_{P\text{ minimal}} A/P$ and $C_0=D_0/A$,
using the injection from reducedness. This cokernel has
finite length. Indeed the lifted components have dimension
$d(W)$, and $U'$ has dimension $d(W)-1$, so the only
nonminimal prime is the maximal one. At a minimal prime the
injection localizes to an isomorphism of fields. Also $f$
is nonzero on each lifted component by dominance. Thus
multiplication by $f$ is injective on $A$ and $D_0$, giving
$$
 0\longrightarrow C_0[f]\longrightarrow A/fA
 \longrightarrow D_0/fD_0\longrightarrow C_0/fC_0
 \longrightarrow0 .
$$
The two end terms have equal lengths, as kernel and
cokernel of multiplication on $C_0$. Hence the sum of
the lengths on the branches equals $m_U$. The power map
measures ordinary degrees and heights. At nonzero coordinates
it preserves orders of vanishing in the ambient variables.

### The relative estimate

Suppose $X$ is as in Section 3 inside $V$, both meeting the
torus. Suppose the equations have total degree in block $i$
at most $r_i$ and $h_1\le (B+1)S$ with $B\ge1$. We prove
$$
 \mathcal D(X)(H^*(X)+B)\le
  (Cs/\theta)^{d(V)-d(X)}\,\mathcal D(V)(H^*(V)+B).
                                                              \tag{7}
$$
There is equality if $X=V$. Otherwise take $Y$ maximizing
$\omega(X)$ in Section 3. For any intermediate $W$ of positive
relative dimension take an $F\in\mathcal F$ nonzero on $W$.
The total degree of $F\circ\pi$ is at most $s r_1$, and
its height is unchanged since distinct monomials remain
distinct. In particular it is at most $(B+1)s r_1$.
In (2) add $B+(N+1)^2$ times the degree estimate to the
height estimate on every component over $W$. Sum using
the preceding multiplicity argument, retaining all lifts
of each cut containing $X$. This gives
$$
 \sum_U m_U D^*(U)(H^*(U)+B)
         \le Cs r_1 D^*(W)(H^*(W)+B).                        \tag{8}
$$
Only $U$ containing $X$ are kept, so every $U$ used here
meets the torus. The additive term in $H^*$ covers the
coefficient costs of (2).

Starting at $V$, take such a cut at every intermediate
variety until dimension $d(X)$ is reached. Every leaf is
$X$ since all the cuts retained contain $X$, and (4)
ensures the cuts exist. Count paths separately with the
products of their local multiplicities. The sum $M$ of
these products satisfies
$$
 M\ge\theta^t e_V
   \ge(\theta r_1/2)^t\,\omega(X)/\omega(V).
$$
For the second step, every extension $I$ in (3) for $V$
has $\prod_{j\in I} a_j\le\omega(V)/\omega(X)$ and
$r(j)\ge r_1/(2a_j)$. Iterating (8) on the same paths gives
$$
             M D^*(X)(H^*(X)+B)
             \le(Cs r_1)^t D^*(V)(H^*(V)+B).
$$
These inequalities give (7) on changing the absolute constant.
This is the needed telescoping estimate. Neither the number
of paths nor the degree multiple enters its constant.

## 5. The new starting threshold

Use the hypotheses in part A with fixed $\eta>0$.
Suppose there are $s=4m=2^{38}K^2$ scales with rational
ratios, successive natural log gaps at least $C_1K\ln K$, and
$$
                         \ln T_1\ge C_* K^3\ln K .             \tag{9}
$$
Here $C_*$ is absolute. Increase $K_\eta$ depending on $\eta$
after choosing $C_*$.
Use L15365, proof Section 3.1, for each scale. The bound
$B_*=\exp(CK^2\ln(2K))$ is less than $\eta T_i/K$ for all
$i$ under (9) for sufficiently large $K$. **Every** coordinate
of the transformed point $y_i$ is nonzero, since its defining
integral row is nonzero with log norm at most $B_*$. This
ensures the torus hypothesis at every stage below. Use the
proof of (6) in L15365, Section 5, with hypothesis (3)
there replaced by (9) here. Keep $b=K^{20}$ and write
$C_{\rm m}$ for the fixed height exponent there.

In block $i$, L15365 chooses integral coordinate rows
spanning the maximal slope subspace, of dimension
$1\le p_i\le K$. Their values form $y_i$. On that
subspace (4) of L15365 holds with log cost $B_*$, and
Section 3.2 gives the lower bound $1/(8K)$ on the sum
of the mean scores on each nonzero common quotient of a
symmetric power, after dividing scores by the degree.
The bound (9) suffices since the scale size in Section
3 there is used only to ensure the nonvanishing just
verified. The proof of (6) there then uses the slope bound,
the evaluation and coefficient bounds of (4) there, rational
ratios of the scales, and the following height test.

For a multi-index $\alpha$, the normalized derivative
$\partial^{[\alpha]}P$ is the coefficient of $u^\alpha$
in $P(x+u)$. Its weight is $\sum_j\alpha_j/r(j)$.
The index of a nonzero polynomial on a set is the
minimum weight of a normalized derivative nonzero
somewhere on that set. In particular this defines
the index at a point. For any $m$ blocks take a
product $X'$ of irreducible varieties containing
their respective $y_i$ and having dense sets of
affine height at most $H_i$. Suppose
$$
        A_0=K^{C_{\rm m}}\left(B_*\sum_i r_i+\sum_i r_i H_i\right)
                 < R/K^2
$$
with sums here only over those blocks. Then at all
sufficiently large common degree multiples there are
$a\in[1/b,1]$ and a nonzero multihomogeneous polynomial
of those block degrees, of $h_1\le A_0$, with index
at least $a$ at the tuple of the $y_i$ and index at
most $a-1/b$ on $X'$. This is precisely the matching
step. The height test is independent of the multiple.
It is the additional smallness assumption used in
the product formula in L15365, Section 5.3.

### Choosing the components

Set $N=\sum_i p_i\le sK$, $h=4K$, and use the tolerances
$$
 \theta=1/(4b(h+1)(N+1)),\qquad
 \tau_{j,l}=1/(2b)-(j(N+1)+l)\theta
 \quad (0\le j\le h,\ 0\le l\le N+1).
$$
Let $y=(y_i)_{i=1}^s$. Start with $X_{-1}=\mathbb A^N$
and $B_0=B_*$. Choose the components and heights in
increasing order of $j$. At step $j$
use the closed sets $Z_{j,l}$ of L15365 Section 6.1 with
this $B_j$. Namely, for all allowed multipliers $R$ with
$r_i=R/T_i$ integral, impose on $z$ the implications
$$
 \operatorname{ind}_y P\ge a
       \quad\Longrightarrow\quad
 \operatorname{ind}_z P\ge a-\tau_{j,l}
                \qquad(1/b\le a\le1)
$$
for nonzero multihomogeneous $P$ of block degrees $r_i$
and $h_1(P)\le B_jS$. Use only the sets
$X_{j-1}\cap Z_{j,l}$ when choosing components at this
height. They decrease in $l$ and all contain $y$.

Start with a component through $y$ of the last of these sets
and extend backwards at this height by component containment.
Some consecutive pair leaves the component unchanged since
there are $N+1$ transitions. Call that common component
$X_j$. Then $X_j$ is a component **within $X_{j-1}$** of a
finite family of equations of height at most $(B_j+1)S$
and block degrees at most $r_i$, for one common multiplier.
All their derivatives of weight less than $\theta$ vanish
on $X_j$. Use the power argument of L15365,
Section 6.2. In detail, use finite generation on the
conditions at the earlier of the two consecutive indices.
Restore every derivative for each chosen index condition,
raise the underlying polynomials to powers to get a common
degree multiple, and impose the entire index conditions in
the new degrees. Indices are preserved pointwise under these
powers with rescaled degrees, by the nonzero lowest Taylor
power. Under powering $h_1$ grows by at most the same
factor as $S$. Discard zero derivative equations. Each
remaining derivative has total degree at most $r_i$ in
block $i$, by homogeneity before differentiation. Its
binomial coefficients cost at most $2^S$ at infinity
and are integral, adding at most $S$ to $h_1$.
The improvement in the threshold on $X_j$ at the next index
is $\theta$, giving the required vanishing by composition
of normalized derivatives. Only these derivative equations
enter the family for (7). The fixed $X_{j-1}$ is the
ambient variety $V$ there.

### Summing the relative estimates

Set
$$
                  B_{j+1}=K^{C_0}(B_j+H^*(X_j))
                      \qquad (0\le j\le h)
$$
where $C_0>C_{\rm m}+4$ is fixed. The powers $a_i$ in Section 4
are fixed across all heights. In particular $\mathcal D$
and $H^*$ on a common component do not change if the
degree multiple changes. Put
$$
              P_j=\mathcal D(X_{j-1})(B_j+H^*(X_{j-1})).
$$
By (7),
$$
 P_{j+1}\le 2K^{C_0}(Cs/\theta)^{d(X_{j-1})-d(X_j)}P_j .
$$
The initial full space has $D^*=1$ and Chow polynomial the
determinant of the linear rows, of $h_1\le\log((N+1)!)$.
All height terms are nonnegative and $\mathcal D\ge1$.
The dimension losses sum to at most $N$. Also
$\theta^{-1}=O(K^{24})$ and $s/\theta=O(K^{26})$.
Uniformly through $j=h+1$ this proves
$$
 \ln P_j
    \le O(K^2\ln K)+O((h+1)\ln K)+N\ln(Cs/\theta)
    =O(N\ln K)=O(K^3\ln K).                                \tag{10}
$$
In particular (10) bounds both $\ln B_j$ and
$\ln\mathcal D(X_{j-1})$. Here $s\le N\le sK$, so the
first equality to $O(N\ln K)$ holds even in the smallest
total dimension. Thus the same $O(N\ln K)$ log bound covers all
height increases together.

By (6) the sum of the cut ranks at any $X_j$ is bounded by
$O(N\ln K)/(C_1K\ln K-\ln 2)$, since taking each floor
loses at most $\ln 2$ in that log gap. Take $C_1$ large
enough that at most $s/16$ blocks fail to split off at
any one height. Indeed every failure is incident to a
positive cut, and zero cuts split simultaneously as in
L15365 Section 2.4. The bounds in (10) are independent
of $C_1$.

The projection closures in each block are nested and
irreducible. Every strict change costs a dimension.
Thus between some $X_j,X_{j+1}$ at most $N/h\le s/4$
change. Dropping these and the nonsplit blocks at both
ends leaves at least $5s/8>m$ unchanged individual factors.
Choose $m$ of them. They form a common product splitting
off at both ends. For each of
these factors the height $H_i$ needed for matching may
be taken from $X_j$ using Section 4, so
$r_i H_i\le r_1 H^*(X_j)$ at every common multiple.
The allowance in L15365 Section 5 on this sublist obeys
$$
 \begin{aligned}
 K^{C_{\rm m}}\left(B_*\sum_{i\ \mathrm{chosen}}r_i+
                \sum_{i\ \mathrm{chosen}}r_i H_i\right)
 &\le K^{C_{\rm m}}(B_*+m H^*(X_j))S\\
 &\le B_{j+1}S<R/K^2 .
 \end{aligned}
$$
The last inequality follows from (9), (10), and
$S/R\le s/T_1$, with $C_*$ large enough. The matching
polynomial exists at sufficiently large multiples on the
full list. The field constant of L15365 (5) is absorbed
by taking those multiples after the factors are chosen,
as in its Section 5.3.

Complete the polynomial by the $r_i$-th power of a coordinate
nonzero at $y_i$ in each unused block. This preserves its
coefficient height. Each added factor has a nonzero constant
Taylor term at that coordinate. Hence the index at $y$ is
at least $a$. Holding the unused blocks fixed at those of
$y$ gives a point of $X_{j+1}$ with index at most $a-1/b$,
because the common product splits off there. This violates
the required index at least $a-1/(2b)$ at that height.
The contradiction proves (7) of L15365 with (9).

### Removing the starting condition above one

This same proof applies to $s=3m$ blocks, with all constants
still absolute. In particular (10) still holds with
$N\ge 3m$. The retained $5s/8$ individual factors suffice
for the unchanged matching step on $m$ blocks. Now suppose
$4m$ scales start at any $T_1\ge1$. Increase $C_1$ so
$2^{36}C_1\ge C_*$. The last $3m$ start at a scale with
natural log at least $m C_1 K\ln K\ge C_*K^3\ln K$, a
contradiction.
This choice is possible because the constants in (9) and
(10) were independent of the separation constant.

The rational ratio requirement can also be removed from the
list. First run the rational argument with total gain $1/16$
and exclusion parameter $\eta/2$. In L15365, Sections 3.1,
3.2, and 5.1, use slope at least $1/(16K)$ throughout.
The bad thresholds are still $\nu_v-m/(100K)$, with the
same variance bounds and counting constants. The product
formula in Section 5.3 still contradicts a nonzero derivative
since $m(1/16-3/100)/K-90>1/K^2$ for the stated $m$.
For each real $T\ge1$ round up to $T'=\lceil T\rceil$ and
multiply all weights by $T/T'\in[1/2,1]$. These data meet
the two weakened hypotheses at $T'$. Each successive
natural log gap decreases by at most $\ln 2$. Increasing
$C_1$ by one in the real case gives a strictly increasing
rounded list with the required gaps, with $C_1$ still
absolute.

On the grid for any $n\ge1$, restrict just to $T_j\ge1$.
Greedily take the smallest remaining admissible scale and
discard the positions below $\exp(C_1K\ln K)$ times it as
in L15365, Section 7. Each choice costs at most
$1+\lceil C_1 K\ln K/\ln20\rceil$ positions, and there are
fewer than $4m$ choices. This proves the strengthened grid
claim. Some lower cutoff matters. For $x=(1,2)$ the
shortest relation has coefficient norm two. Write $e_i$
for the coordinate forms. At infinity $e_1,e_2-e_1$
have values one. Use the coordinate forms at both finite
places and give just $e_2$ at two weight $1/8$, all
others zero. The inequalities hold whenever
$0<T\le\min(8,K/\eta)$, allowing arbitrarily long
separated lists below one.

## 6. From sparse scales to the joint estimate

We apply the proof of L15366 B with the condition
$H\ge CK^3\ln K$. We detail the uses of $K$ and the rate
in that proof. Throughout this section the notation is
that of the walk in the statement.

### Sparse windows

The sections "Pairs and predictable tests" and "A long group
tests powers of nine" of L15366 give its (1) to (4) for
$0<u\le(\ln n)^3$, independently of the scale count. Here $u$
is the cutoff for the number $W$ of white sites. The proof
of "Producing the forms at a sparse scale" there uses
$T=n20^{-j}\ge\max(\sqrt n,400(t+1))$. Our single condition
and $H\le1+(\ln n)/(2\ln20)$ give $K=O((\ln n)^{1/3})$.
With $B=(\ln n)^5$ and $F=2n^{1/10}B$ we still have
$K(F+B)=o(T)$ uniformly. The omitted sites from single
steps and short groups still total
$O((u+1)(1+n^{1/5}))=o(\sqrt n)$ off the exceptional event
in that argument.

Consequently the construction through L15366 (5) and (6)
applies to every window with fewer than $K$ long group
starts. At most $K$ retained groups, allowing an entering
group, give an integral vector. Its coordinate valuations
at two have gaps at least $\eta T/K$, $\eta=10^{-5}$, so
a smaller relation would have a unique term of least
valuation. The two coordinate bases at two and infinity
and the successive differences with last coordinate at
three have entries in $\{-1,0,1\}$. The individual weights
are in $[-30,30]$ and (6) there gives total weight at
least $1/8$. All these windows thus give admissible scales
in part A on the same path. There are at most $C_2K^3\ln K$
of them. Take the constant in the hypothesis on $H$ large
enough that at least half the windows remain.

### Selection and the prefix bound

In "Selecting observations without looking ahead" of L15366
take $u=c_1KH\ln n$ for a sufficiently small absolute $c_1>0$.
We have $u=O((\ln n)^{7/3})\le(\ln n)^3$ eventually.
On $W<u$ outside the group and increment exceptions there
are at least $KH/2$ eligible entries, and the same predictable
selection gives at least $J_*=\lfloor KH/4\rfloor$ observations.
Their disjoint sites force at least half to fail, since
$c_1$ can be chosen so $u<\alpha P J_*/2$ for the fixed
$\alpha$ and $P\asymp\ln n$ in that argument. The conditional
failure bound $Cn^{-c}$ is used only at the entry dates,
before imposing any of the exceptional event exclusions.
The same union bound over subsets of observations gives
$$
 \Pr(W<u)\ll
    \exp(-c u)+\exp(-c(\ln n)^5)
       +2^{J_*}(Cn^{-c})^{\lceil J_*/2\rceil}
    \ll\exp(-cKH\ln n).
$$
This proves B by L15366 (1). We can increase the lower
threshold on $K$ so that the condition on $H$ guarantees
all the required lower thresholds on $n$.

For $0\le t\le n^{1-\delta}$, $0<\delta<1$ fixed, take
$$
 K=\left\lfloor c_\delta
             (\ln n/\ln\ln n)^{1/3}\right\rfloor .
$$
Here $H\ge a_\delta\ln n-O(1)$ with
$a_\delta=\min(1/2,\delta)/\ln20$. Since
$K^3\ln K\sim c_\delta^3\ln n/3$, choose $c_\delta>0$
with $C c_\delta^3/3<a_\delta/2$. This gives
$KH\ln n\asymp_\delta\Phi(n)$ with the stated power $7/3$.
The small constant matters because the sparse window bound
itself can be of order $\ln n$ here.

### Digits with totals retained

Use L15366, "From primitive frequencies to a digit with
two totals". At precision $n+v$ with $0\le v\le n^{1-\delta}$,
put $b=\lfloor n/10\rfloor$. The split into $n-b$ and $b$
gaps retains both totals. In (9) there the summed first norm
of the differences on the three lifts is
$$
    O\left(n^{3/2}\max_{3\nmid a} B_{b+v,b}(a)
                     +\exp(-c n)\right).
$$
The integer spacing, tail, and Parseval estimates in (7)
to (9) there use no decay rate. For large $n$,
$v\le(b+v)^{1-\delta/2}$ and $\Phi(b+v)/\Phi(n)\to1$
uniformly. Thus B applied to the suffix and the preceding
choice of $K$ give $O(\exp(-c_\delta\Phi(n)))$ after
absorbing the polynomial cost. Combining the two totals
does not increase the first norm. Taking $v=0$ gives
the estimate on $\sum_l\|h_{n,l}\|_1$.

For precision $k\le n$ the further $n-k$ gaps change
only the total, by an independent convolution. The cost
of replacing the last digit there is therefore bounded
by $\sum_l\|h_{k,l}\|_1$. Telescope over $q<k\le n+u$,
using the preceding estimate at the higher precisions.
For any fixed $b_0>0$,
$$
 \sum_{k>q}\exp(-b_0\Phi(k))\le\exp(-b_0\Phi(q)/2)
$$
for large $q$, since $\Phi$ is eventually increasing and
$\exp(-b_0\Phi(k)/2)\le k^{-2}$ eventually. This proves the
extra digit assertion in C.

Finally L15366, "Other norms and the limit", gives
$\sum_l\|h_{n,l}\|_2=O(n)$ independently of the rate.
For $1<p<2$ interpolate the two norms and apply Hölder
over the totals, with exponent $2/p-1$ on the first norm.
The polynomial factor can again be absorbed. The successive
marginal differences are the sums over $l$ of $h_{n,l}$.
Summing their norms by the same tail bound gives the
claimed estimate for the Haar density $\rho$ in part C,
including $p=1$.
