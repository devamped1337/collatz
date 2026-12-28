---
name: theory/models_computation/tao_power_rate/L15365_simultaneous_sparse_scales/_proof
desc: |
  One local length limits dependence across all block cuts.
  Weight estimates on polynomial quotients and a geometric
  average over derivative orders give three matching expansions.
  A nested sequence of components forces a contradiction on
  enough separated scales.
tags: []
sources: []
created: 2026-12-26T09:34:15Z
updated: 2026-12-26T09:34:15Z
---

# theory/models_computation/tao_power_rate/L15365_simultaneous_sparse_scales/_proof

***

We prove [[theory/models_computation/tao_power_rate/L15365_simultaneous_sparse_scales/_index|the two scale bounds of L15365]]
directly. All constants denoted by $C$ may increase and are
absolute. Write $\log=\log_2$, keeping $\ln$ for natural logs.

Use one block of variables per scale $T_i$. We will take block
degrees $r_i$ with $r_iT_i=R$ independent of $i$. This makes
each block contribute on the same scale to the product formula.
The local bases can differ. We therefore build three polynomials,
one in each choice of bases, and make their low derivatives
agree. At the given integer point, the inequalities on the
linear forms then force all those derivatives to vanish.

The difficulty is to arrange agreement without forcing the same
vanishing everywhere on a given algebraic set. We do this on
products of many factors with small points. First we show how
such factors arise, even with only the separation in (7).

## 1. Algebra and heights

We work over $k=\overline{\mathbb Q}$ unless extending the field
explicitly. We recall the algebra used in the proof.

### Polynomial zero sets

Ideals of polynomial rings in finitely many variables over a
field are finitely generated. On adjoining one variable, the
ideals of leading coefficients in each degree, allowing zero,
increase and stabilize. Lift generators through the first
stable degree and reduce the leading term successively. This
proves the assertion by induction. Consequently descending
chains of closed sets stabilize. Repeated splitting of a
reducible set gives finitely many irreducible components, the
maximal irreducible closed subsets.

Over any algebraically closed field, a polynomial vanishing on
all zeros of an ideal has a power in that ideal. Indeed a field
finitely generated as an algebra over the ground field must equal
it. Choose a maximal algebraically independent subset of the
generators. Inverting one nonzero polynomial in these makes all
the others integral over the localized polynomial ring, by
clearing leading coefficients. In an integral extension that
is a field the base is a field too, by the monic equations for
inverses. With any independent generator this is impossible,
since infinitely many shifts of it cannot all divide the
inverted polynomial. Thus every maximal ideal gives a point.
Adjoin a new variable times the given polynomial equal to one.
The resulting system has no zero, hence generates the unit
ideal. Substitution of the reciprocal and clearing denominators
prove the power assertion.

In particular, at an isolated point powers of the translated
coordinates belong to the localized ideal. Before applying
the power assertion, multiply by a polynomial nonzero there
and vanishing on the other components. The same powers then
belong to the ideal in formal series at the point.

An irreducible set has a domain as coordinate ring. Its
dimension is the transcendence degree of the fraction field.
Strict inclusion between irreducible sets lowers dimension.
Lift independent coordinates on the smaller one and adjoin a
nonzero function vanishing there. A dependence would give one
on the smaller set after cancelling the lowest power of that
function. The closure of a coordinate projection is irreducible
with dimension the rank of the retained coordinates, where
rank means transcendence degree.

Products of irreducible sets are irreducible. Write a nonzero
function on a product as a sum of functions on the first factor
times linearly independent functions on the second. The first
coordinates where the resulting function on the second factor
is nonzero form a nonempty open set. Intersect two such opens
to test products of nonzero functions. Independent coordinate
lists on the two factors also stay independent together, by the
same argument with monomials. Dimensions therefore add.

Irreducibility persists on extending an algebraically closed
field. In fact a pair of nonzero elements with zero product in
the extended coordinate ring would involve finitely many basis
vectors of the original ring as a vector space. Their products
give a finite system in the coefficients with two nonvanishing
conditions. Adjoin reciprocals to these conditions and apply
the maximal ideal argument to specialize back. We use the same
specialization for rank conditions throughout.

### Absolute values and coefficient heights

Use the absolute values of the statement, also at other primes
with $|p|_p=1/p$. We will also extend the order in a Laurent
series variable $t$ to an algebraic closure. Here is a common
justification for the valuation extensions.

Starting with the discrete valuation ring in its field, choose
a maximal local ring $B$ in the extension dominating it. The
ordering uses inclusion with contraction of maximal ideals,
and unions of chains are upper bounds. Let $\mathfrak m$ be
the maximal ideal of $B$. For $x\ne0$ outside $B$ we must
have $\mathfrak m B[x]=B[x]$, or localization at a maximal
ideal over $\mathfrak m$ would enlarge $B$. Write
$1=\sum_{i=0}^d c_i x^i$ with $c_i\in\mathfrak m$.
Dividing by $(1-c_0)x^d$ shows that $x^{-1}$ is integral.
The finite module $B[x^{-1}]$ cannot equal its product by
$\mathfrak m$. Indeed on any such finite module a generating
column is killed by a matrix equal to the identity modulo
$\mathfrak m$, whose determinant is a unit. Thus maximality
gives $x^{-1}\in B$.

This is a valuation ring. Divisibility orders the multiplicative
group modulo its units. For an algebraic element two terms of
a polynomial equation must share the least valuation, so its
value is a rational multiple of that of the base uniformizer.
Normalize using this uniformizer. At all but finitely many
rational primes an algebraic number different from zero and
its inverse are integral at every embedding, by their monic
equations.

For a nonzero algebraic list $a$ in a number field $P$ of
degree $e$, set
$$
 h(a)=\sum_v\frac1e\sum_{\sigma:P\hookrightarrow
                 \overline{\mathbb Q_v}}
           \log\max_j|\sigma a_j|_v .
$$
Use all rational places, and $\mathbb C$ at infinity. Passing to
a larger field leaves this unchanged by counting embeddings.
For a single nonzero number the sum vanishes, by taking the
norm and factoring a rational number. This product formula
makes $h$ projective. Affine height means $h(1,a)$. A rational
list in primitive integral coordinates has projective height
equal to the log of its largest absolute entry.

Write $h_1(P_0)$ for the projective height of a nonzero
polynomial's coefficient list, with the sum of absolute values
at infinity in place of the maximum. In its affine version use
the larger of this sum and one, and adjoin one at finite places.
Products cost at most the sum of the heights. For a subspace
use $h$ of the maximal minors of a row basis. The annihilator
has the same height by complementary minors, as seen in a chart
with an identity block.

Here is the factor bound we need. If $A^a$ divides $P_0$ for
an integer $a\ge1$, then
$$
 a h_1(A)\le h_1(P_0)+\sum_j\deg_j P_0.
$$
At infinity replace the log coefficient sum temporarily by the
mean log modulus on the product of unit circles. In one variable
the mean for $z-\alpha$ is $\log\max(1,|\alpha|)$, by the
logarithm series inside the circle, factoring out $\alpha$
outside, and taking a radial limit at a boundary root. Near the
boundary root the negative part is bounded by a constant plus
the absolute log of angular distance, which is integrable.
For a polynomial of degree $d$ with mean log modulus $m$,
factorization now bounds the coefficient of $z^j$ in modulus
by $2^m\binom dj$.
In several variables iterate this inequality, taking logs and
averaging out each variable. The means are finite by induction.
The positive part is bounded, and the one-variable mean is
bounded below by the log modulus of the leading coefficient
almost everywhere. The exceptional zeros have measure zero by
successive one-variable root counts. Thus the log coefficient
sum is between the mean and the mean plus the sum of degrees.

At finite places the coefficient maximum is multiplicative,
by normalizing and reducing modulo the maximal ideal. With the
means at infinity the resulting global height is additive and
nonnegative. Compare at all places with a successive leading
coefficient and use the product formula. Apply this to
$P_0=A^a(P_0/A^a)$ and use $a\deg_j A\le\deg_j P_0$ to get
the bound.

## 2. Elimination with one multiplicity for all projections

Take $N\ge1$ coordinates in $s$ blocks $V_i$ with integer bounds
$r_i\ge1$. Write $r(j)$ for the bound in coordinate $j$ and
$S=\sum_i r_i$. A normalized derivative $\partial^{[\alpha]}$
takes the coefficient of $u^\alpha$ after translation by $u$.
Its weight is
$$
 |\alpha|_r=\sum_{j=1}^N \alpha_j/r(j).
$$

Consider a finite family of nonzero polynomials of degree at
most $r(j)$ in each $X_j$ and $h_1$ at most $H\ge0$. Let $Z$ be a
component of their common zero set. Suppose all the normalized
derivatives of each equation of weight strictly below $\theta$
vanish on $Z$, with $0<\theta\le1$.

We prove three estimates. We may use the same
$$
 E=\exp\big(CN\ln(2N/\theta)\big)                         \tag{1}
$$
throughout by taking $C$ large enough.

**Equations.** Let $Y$ be a maximal independent coordinate list
on $Z$. For a remaining coordinate $X_j$ take its minimal
equation over $k(Y)$, cleared to a primitive polynomial $A(Y,U)$
in $U$ over $k[Y]$. Then
$$
 \begin{aligned}
 \deg_{Y_b} A&\le E r(b)/r(j),\qquad \deg_U A\le E,\\
 h_1(A)&\le E(H+S)/r(j).
 \end{aligned}                                           \tag{2}
$$

**Cuts.** Write $d(I)$ for the rank on $Z$ of a coordinate
list $I$ and $V$ for the whole list. Order the blocks by
decreasing $r_i$. At each cut $i<s$ put
$\lambda_i=d(V_{\le i})+d(V_{>i})-d(V)$. Then
$$
 \sum_{i<s}\lambda_i\ln(r_i/r_{i+1})
 \le N\ln\big((N+1)N/\theta\big).                        \tag{2a}
$$

**Points.** If $Z$ is a product of its projection closures on
a block $V_i$ and its complement, the factor on $V_i$ has a
Zariski dense set of points of affine height at most $E(H+S)/r_i$.

When $q=N-d(V)=0$, the component is the whole space.
The first estimate is empty, all cuts have $\lambda_i=0$,
and roots of unity in all coordinates give the dense set.
Assume $q\ge1$.

### 2.1. The generic point and its length

First divide each input equation by one of its nonzero
coefficients. Take $q$ linear combinations $f_1,\ldots,f_q$
of these equations with separate indeterminate coefficients.
Use the same array for every choice of $Y$.
Denote the field over $k$ generated
by this array by $k'$ and the extended prime of $Z$ by
$\mathfrak p\subset k'[V]$. Extension by indeterminates and
localization preserve the domain modulo this prime. We claim
that the local ring
$$
 \mathcal R=k'[V]_{\mathfrak p}/(f_1,\ldots,f_q)
$$
has finite length $M$ satisfying, for every $Y$,
$$
 \prod_{l\notin Y}\frac{\theta r(l)}q
 \ \le M\le\prod_{l\notin Y}(q+1)r(l).                    \tag{2b}
$$
In the products, membership refers to the coordinate index.

Fix $Y$ as indeterminates. The other coordinates of the
generic point of $Z$ are algebraic over $k(Y)$. On inverting
nonzero polynomials in $Y$ the coordinate ring of $Z$ is a
field, since it is a domain generated by finitely many
algebraic elements over $k(Y)$. Over an algebraic closure the
resulting points are isolated among the original common
zeros. Indeed the radical ideal is the intersection of the
component primes by the power criterion in Section 1. The
other components miss the generic point by a separating
polynomial. Localization and extension of fields preserve
the intersection, and the finite field extension for $Z$
splits by separability.

At a chosen lift of this point to the algebraic closure,
adjoin the coefficients for the combinations successively.
Each positive dimensional component through the point left by
the preceding combinations has some original equation nonzero
on it. Thus the next combination does not vanish identically on
that component, by independence of its coefficients over the
preceding algebraically closed field. Strict inclusion lowers
dimension. Starting in $q$ variables we obtain isolation after
$q$ combinations. This works simultaneously for every $Y$,
since no specialization of the coefficients is needed.

The ring before quotienting in $\mathcal R$ already inverts all
nonzero polynomials in $k'[Y]$. Regard it as a local ring in
the complementary variables over $k'(Y)$. Its residue field
$F_0$ is finite separable over $k'(Y)$. Extend to an algebraic
closure and localize at one lift. The old maximal ideal extends
to the new one, since $F_0$ splits into a product of copies of
the algebraically closed field and localization selects one.
For the maximal ideal $\mathfrak m$ of $\mathcal R$, each
successive quotient
$\mathfrak m^a/\mathfrak m^{a+1}$ is finite dimensional over
$F_0$. The operation preserves exact sequences by field
extension and localization, so it preserves these dimensions
over the respective residue fields.

In the new ring the dimensions eventually vanish by isolation.
Hence some $\mathfrak m^a=\mathfrak m\,\mathfrak m^a$, which
forces $\mathfrak m^a=0$ by finite generation and the determinant
argument of Section 1. This proves finite length and identifies
$M$ with the dimension at any one lift, with no factor for the
degree of the projection. Formal series at this point give the
same quotient since it is already killed by a power of the
maximal ideal. Indeed both rings modulo that power consist of
the same truncated polynomials. Further field extension of the
formal calculation also preserves this dimension.

Write $R_l=r(l)$ for the $q$ complementary bounds and $z_l$
for these coordinates translated to the lift. The ideal in
formal series has no monomial terms of weight below $\theta$,
by the assumed derivative vanishing on $Z$. The monomials
with exponents $\alpha_l<\theta R_l/q$ therefore survive
independently. This gives the lower bound in (2b), even with
each factor rounded up.

### 2.2. Separating the $M$ points

Perturb each combination to
$$
 G_a=f_a+tP_a
$$
where the $P_a$ use all monomials in the complementary
coordinates of individual degrees at most $R_l$, with fresh
independent coefficients. Work over an algebraically closed
field $F$ containing the fixed lift and these further
indeterminates. We show that over an algebraic closure of
$F((t))$ there are $M$ distinct solutions reducing to the
chosen point. Only existence of these solutions is needed.

First, all relations among the $f_a$ in $F[\![z]\!]$ are sums of
multiples of $f_a e_b-f_b e_a$, with $e_a$ the free basis
vectors. To see this, form the complex $C$ on their exterior
powers. The differential deletes each basis vector in turn,
multiplying by the corresponding $f_a$ with alternating signs.
It squares to zero, and the differential composed with wedging
by $e_a$, plus the reverse composition, is multiplication by
$f_a$. Thus the ideal kills all homology. In particular it
contains powers $z_l^{b_l}$ by isolation, and they kill all
homology too.

Let $D$ be the same complex for these $q$ powers. It has only
degree-zero homology, the quotient by the powers. Indeed,
adjoining a power appends a shifted copy of the previous
complex with connecting map multiplication by that power.
The multiplication is injective on the previous quotient,
by expansion in the remaining variables. A positive-degree
cycle can thus be cleared in the shifted copy first, then in
the old one. This proves the assertion by induction.

Use the total complex of $C\otimes D$, with the $D$ differential
signed by $(-1)^{\deg C}$. In degree above $q$ a cycle's term
of highest $C$ degree is a $D$ cycle of positive $D$ degree.
Subtract a boundary to remove that term and proceed downwards.
Thus total homology vanishes above $q$. If the highest nonzero
homology of $C$ had degree $i>0$, place a representative in
bidegree $(i,q)$. Its $D$ differential is a $C$ boundary, since
the powers kill homology. Cancel it by a term in
$(i+1,q-1)$ and continue. Each next obstruction is a $C$ cycle
in degree above $i$, hence a boundary. This gives a total cycle
of degree $i+q$ which cannot be a boundary, by its term of top
$D$ degree. This contradiction proves vanishing in positive
degrees of $C$. Degree one is the asserted relation property.

In $F[\![t,z]\!]/(G_1,\ldots,G_q)$ multiplication by $t$ is
injective. Given $tB=\sum_a C_aG_a$, reduce modulo $t$.
Express the resulting relation as above, and subtract its lift
using $G_a e_b-G_b e_a$. Now all coefficients are divisible by
$t$, so cancellation proves injectivity.

Lift a monomial basis of the $M$-dimensional quotient at $t=0$.
It freely generates the new quotient over $F[\![t]\!]$. Successive
reductions modulo $t$ give spanning by summing the coefficients
and the equation multipliers in $t$-adic series. For independence
divide out the lowest power of $t$ and reduce again.

Inverting $t$ now gives a finite algebra of dimension $M$
generated by the coordinates. At any solution of the perturbed
system the Jacobian is nonsingular. Indeed the coefficients of
the $G_a$ are algebraically independent over the unperturbed
field with $t$ adjoined. At a solution all $q$ constants are
expressible in the other coefficients and the $q$ coordinates.
Singularity would impose one further polynomial relation on
this latter list, impossible by transcendence degree. The
relation is nontrivial by specializing the linear parts to the
identity and the higher terms to zero.

Over the algebraic closure the finite algebra splits into
local factors. There are only finitely many points since each
coordinate satisfies a polynomial. The intersection of the
maximal ideals is nilpotent by finite generation and the power
criterion. Apply the Chinese remainder theorem to large powers
of the maximal ideals. In each factor the linear terms of the
$G_a$ at the point force the maximal ideal to equal its square,
hence to be zero. This gives $M$ distinct solutions. The
translated coordinates at each solution have positive
$t$-valuation. They are integral by the finite free module,
and a power of each belongs to $t$ times that module.

### 2.3. A determinant and its multiplicity

Return to the original complementary variables $X_l$,
without translation. Fix $j$ among them and use an extra
variable $U$. Take coefficient columns on the monomial box
$$
 0\le\alpha_l\le D_l=(q+1)R_l-1,\qquad
 J=\prod_l(D_l+1).
$$
Use all monomial multiples of each $G_a$ and of
$B=(U-X_j)^{R_j}$ fitting this box by their degree bounds.
For $B$ the bounds outside $j$ are zero.

There is a nonzero square minor $\Delta$ of size $J$. At
$t=1$ specialize each $G_a$ to a product of factors
$(X_l-c_{al})^{R_l}$, one per coordinate. This is possible
using the free coefficients of $P_a$. Give $B$ the last
label and specialize $U$ as well. Multiply $B$ by artificial
factors in the other coordinates for this argument only.
Choose all $q+1$ constants distinct in each coordinate.
In one coordinate the products omitting one factor, times
powers from $0$ to $R_l-1$, form a basis through degree $D_l$.
Reduction modulo each factor leaves just one list times a
unit, so independence follows. A tensor product of these
basis elements omits at most $q$ labels across all variables.
It therefore contains all the factors of one label. It lies
in the span of the corresponding columns, since the multiplier
fits the remaining degrees. For the last label this includes
the artificial factors in the multiplier. This proves full rank.

At the $M$ solutions from Section 2.2, the evaluation rows on
the box are independent. For any one solution $w$, telescope
by changing one coordinate at a time to write
$$
 G_a(X)-G_a(w)=\sum_l (X_l-w_l)D_{al}(X).
$$
The divided difference in column $l$ has degree at most
$R_l-1$ in $X_l$ and at most $R_b$ in any other $X_b$.
Thus the determinant of $(D_{al})$ has individual degrees at
most $qR_l-1$. It vanishes at every other solution by the
nonzero displacement vector in its kernel, and is nonzero at
$w$ by the Jacobian. These separating polynomials give the
independence and hence $M\le J$. This proves (2b).

Complete the evaluation rows to a row change independent of
$U$ over the valued field. Each new evaluation row annihilates
the columns from the $G_a$ and has a common factor from $B$.
Consequently
$$
 \prod_w (U-X_j(w))^{R_j}\quad\text{divides}\quad\Delta
$$
over that field. The product is monic with integral
coefficients for the $t$-valuation. Divide the **original**
$\Delta$ by its initial power of $t$, then divide by the
monic product in $U$. The quotient is integral by monic
division, regardless of the valuation of the row change.
Reduction shows that the initial coefficient in $t$ of
$\Delta$ has the generic $j$-th coordinate as a root of
multiplicity at least $M R_j$. This argument allows identical
$j$-th coordinates at distinct perturbed points.

The irreducible $A$ of (2) remains irreducible over $k(Y)$
extended by the free parameters. By conjugacy and separability
the initial coefficient is divisible by $A^{M R_j}$ over
that field, hence in the polynomial ring by primitivity.
Here clearing denominators uses the fact that products of
primitive polynomials are primitive, by reduction at each
irreducible divisor. Extract any nonzero coefficient in all
the free parameters. Divisibility persists, as $A$ contains
none of them.

Write $P_0(Y,U)$ for that coefficient. It has individual
degrees at most $Jr(b)$ in $Y_b$ and $JR_j$ in $U$. We have
$$
 h_1(P_0)\le C J\big(H+NS+\log(2J)\big).
$$
Indeed a fixed parameter monomial
specifies how often each original equation is used, with total
at most $J$. For a specified term the local bound comes from
the corresponding product of input coefficient norms. Taking
a coefficient in the complementary variables cannot increase
those norms. At infinity add at most $J!$ permutations and
at most $(2J+2)^J$ assignments of labels to the entries of each
permutation, since at most $J$ free labels occur in the fixed
monomial. The coefficient sums for the $B$ columns cost at
most $2^{JR_j}$. At finite places maxima suffice. Summing logs
gives the displayed bound, independent of the number of input
equations.

Apply Section 1's factor bound with $a=MR_j$. The sum of
individual degrees of $P_0$ is at most $JNS$. Also
$$
 \frac{J}{M}\le\big(q(q+1)/\theta\big)^q,\qquad
 \log J\le N\log(N+1)+NS.
$$
After division by $MR_j$ this gives the height bound in (2).
The degree estimates follow by the same division.

### 2.4. Cuts and small points

Choose maximal independent lists $I_+$ and $I_-$ greedily in
forward and reverse block order. In the prefix through $i$
the first has $d(V_{\le i})$ coordinates and the second has
$d(V)-d(V_{>i})$. Their difference is $\lambda_i\ge0$.
Use the lower bound of (2b) for $I_-$ and the upper bound for
$I_+$. Cancelling the common length gives
$$
 \frac{\prod_{l\in I_+}r(l)}{\prod_{l\in I_-}r(l)}
 \le\big(q(q+1)/\theta\big)^q .
$$
The log of the left side, in natural units, equals the sum
in (2a) by partial summation. This proves (2a).

A cut with $\lambda_i=0$ splits $Z$ as the product of the two
projection closures, by containment and equality of dimension
in an irreducible product. All such splits hold together, by
projecting the other product identities to either side of a
first split. Call a block an individual factor if it splits off
from all other blocks. If $\ln(r_i/r_{i+1})\ge G>0$ for every
$i<s$, at most
$$
 \frac{2N\ln((N+1)N/\theta)}{G}
$$
blocks can fail to be individual factors. Indeed each failure
is adjacent to a cut with positive integer $\lambda_i$.

For an individual factor take a maximal independent list of
its coordinates and complete it using the complementary
factor. The minimal equations on the factor remain irreducible
over the enlarged parameter field by independence. Thus (2)
applies to those equations in their own variables.

Specialize the independent coordinates of the factor to roots
of unity, avoiding the zero sets of all leading coefficients.
Such tuples are dense by successive one-variable root counts.
They lift to a dense set on the factor. To see this, invert
those coefficients, making the coordinate ring integral over
the localized polynomial ring. Any point of this base lifts.
Localize at its maximal ideal and take a maximal ideal upstairs.
Its contraction is maximal by integrality, so it lies over the
chosen point. To avoid a further proper closed subset, take
a nonzero function vanishing on it and invert also the nonzero
constant term of a cleared minimal equation of that function.
This removes only a proper closed subset of the base.

At each lift a dependent coordinate satisfies a specialized
equation of projective height at most $h_1(A)$. Its affine
height is at most $1+h_1(A)$. At finite places a root of
modulus above one is bounded by the largest coefficient modulus
divided by that of the leading coefficient. At infinity twice
this ratio suffices by the geometric sum. Sum the logs and
apply the product formula to the leading coefficient. The free
coordinates have height zero. Adding the dependent coordinate
bounds and increasing $C$ in (1) gives the claimed
$E(H+S)/r_i$. This also covers a factor of dimension zero.

## 3. Choosing coordinates at one scale

Take the data of an admissible scale $T$. We use
$$
 \ln T\ge C_\eta K^4\ln K                                \tag{3}
$$
with a sufficiently large constant specified by the estimates
below. Work first in the space of forms over $k$. At place $v$
let $F_{v,t}$ be the span of forms of weight at least $t$. These
nested subspaces give a filtration. On a subspace $U$ use the
intersections with $U$. The degree at $v$ is the sum of the
weights of a basis adapted to this filtration, each vector
carrying its largest filtration index. Equivalently it is
$$
 -30\dim U+\int_{-30}^{30}\dim(U\cap F_{v,t})\,dt.
$$
Use the sum over the three places for the degree and divide by
$\dim U$ for the slope when $U\ne0$.

### 3.1. A rational subspace of largest slope

The maximum slope $\mu$ exists since the possible dimension
lists are finite. The whole space gives $\mu\ge1/(8K)$. The
degree of a sum plus that of the intersection is at least the
sum of the two degrees, by the dimension formula applied
inside each filtration space. Thus the sum of two maximizers
is again a maximizer. The maximizer $W$ of greatest dimension
$p$ is unique. It is rational by conjugation of its reduced
basis. The maximum does not increase over $\mathbb C$, by
specialization of the finitely many rank conditions.

We use the log height allowance
$$
 B_*=\exp\big(C K^2\ln(2K)\big).
$$
We may enlarge $C$ to absorb polynomial factors in $K$.
Describe $W$ by a row matrix in a chart with an identity
minor. Impose that its intersection dimensions with
the filtration spaces are at least their observed values.
These are upper bounds on ranks after stacking the rows with
the appropriate original forms. Any solution would have slope
at least $\mu$ and dimension $p$, so the chart point is unique.

The defining minors have size at most $K$, with at most $K^2$
variables, each in only one entry. Their individual degrees
are at most one, and each nonzero minor has $h_1\le\log(K!)$
by expansion. Apply (2) to the point with all bounds one and
$\theta=1$, omitting identically zero minors. Each rational
chart entry satisfies a linear minimal equation and has affine
height at most $\exp(C K^2\ln(2K))$. A chart without variables
needs no estimate.

Clear denominators to take independent integral rows spanning
$W$. Use them as the new coordinate forms and write $y$ for
their values at $x$. The rows have log maximum entry at most
$B_*$. We have $B_*<\eta T/K$ by (3), so $y$ is a nonzero
integer point in $p$ variables.

At each place take a rational basis of $W$ adapted to the
induced filtration. In the new coordinates these are forms
$L$ of weights $w$ with
$$
 \log|L(y)|_v\le -Tw+B_*.                               \tag{4}
$$
Indeed intersect each original filtration space with $W$ by
solving linear systems, and extend bases successively from
higher to lower weights. Each selected row of weight $w$ is a
combination of original forms of weights at least $w$.
Coefficients in both descriptions are obtained by minors
and ratios of minors in dimensions at most $2K$. Clearing
denominators and expanding determinants multiply the log bounds
by at most polynomial factors in $K$. Thus $B_*$ can cover the
joint affine coefficient height of all three rational bases
and the cost of applying the combinations at each place,
including the sum at infinity. This proves (4).

### 3.2. A lower bound that survives quotients

Give $W$ its three induced filtrations. On the degree $r$
symmetric power use the spans of monomials of total weight
at least $t$ in each local basis. The spans are intrinsic,
since changes of adapted basis use only equal or higher
weights. On a quotient take images of these spans.
We claim that on **every nonzero common quotient** the
three mean weights sum to at least $r\mu$. Here a mean
counts each weight with its multiplicity in an adapted basis.

First work over $\mathbb C$ in $W$. We show that one Hermitian
inner product can make the sum over $v$ of the operators
$$
 -30I+\int_{-30}^{30}\operatorname{Proj}_{W\cap F_{v,t}}\,dt
$$
arbitrarily close in operator norm to $\mu I$. Enumerate the
induced flag spaces by $F$ with positive coefficients $b_F$
equal to the lengths of their intervals, counting all three
places. Put $\beta=\mu+90$. We have
$$
 \sum_F b_F\dim F=p\beta,\qquad
 \sum_F b_F\dim(F\cap U)\le\beta\dim U
$$
for every $U\subset W$.

Suppose first that every nonzero proper $U$ gives strict
inequality. Fix a Euclidean structure and bases for the
spaces $F$. Over complex changes $g$ of absolute determinant
one minimize
$$
 \sum_F b_F\ln\operatorname{vol}(gF),
$$
using the square root of the Gram determinant of each
transformed basis. This function tends to infinity if the
singular values escape compact sets. Indeed pass along any
such sequence to a convergent subsequence of the right
singular frames. Order log singular values
$l_1\le\cdots\le l_p$ with sum zero. Write $U_j$ for the span
of the first $j$ limiting frame directions. In the limiting
coordinates of each basis, select independent rows greedily
from the last direction to the first. The resulting nonzero
minor uses $\dim(F\cap U_j)$ rows through $j$, by the rank of
projection off $U_j$. Before diagonal scaling this minor
stays bounded away from zero. Its contribution gives
$$
 \ln\operatorname{vol}(gF)\ge
 l_p\dim F-\sum_{j<p}(l_{j+1}-l_j)\dim(F\cap U_j)-O(1).
$$
Use $p l_p=\sum_{j<p} j(l_{j+1}-l_j)$. Summation over $F$
bounds the objective below by
$$
 \sum_{j<p}(l_{j+1}-l_j)
 \left(j\beta-\sum_F b_F\dim(F\cap U_j)\right)-O(1).
$$
Each bracket is positive, while $l_p-l_1$ tends to infinity
along the escaping subsequence. This proves compactness of
sublevel sets. Dimension one is immediate throughout.

At a minimum vary $g$ on the left by $\exp(tA)$ for traceless
Hermitian $A$. Differentiating the Gram determinants gives
$\sum_F b_F\operatorname{tr}(A\operatorname{Proj}_{gF})=0$.
Hence the sum of weighted projections is scalar, with value
$\beta I$ by trace. Pull back the inner product by $g$.

If some proper nonzero $U$ has equal slope, $U$ and $W/U$
both satisfy the same inequalities and equality on their
whole space, with intersections and images, respectively.
For a quotient subspace use its preimage and subtract the
equality on $U$. By induction choose inner products on the
two parts with arbitrarily small error. Identify the quotient
with a complement and take an orthogonal sum. Apply a linear
map shrinking $U$ by a common positive factor tending to zero
and fixing the complement. Each transformed $F$ tends to the
direct sum of its intersection and image, by choosing a basis
starting in the intersection and rescaling those first
vectors. Projections converge as well. Pulling back proves
the required approximation.

For the induced symmetric tensor inner product, use an
orthonormal adapted basis at each place. The weight operator
there is the sum of the operators on the $r$ tensor positions
restricted to symmetric tensors. This follows on the
symmetrized monomials, which have eigenvalues the sums of the
weights. The sum over places is thus arbitrarily close to
$r\mu I$. Identify a common quotient with the orthogonal
complement of its kernel. Compressing a flag projection to
this complement gives eigenvalues in $[0,1]$ and rank at most
the dimension of the image flag. Its trace is therefore at
most that dimension. Integrate this comparison for filtration
levels from $-30r$ to $30r$, including the scalar term
$-30rI$, and sum over places. Dividing by the quotient dimension
and letting the metric error tend to zero proves the claim.
This also proves it over $k$ since extending scalars preserves
all the ranks.

## 4. A small solution outside a subspace

Let homogeneous linear constraints on $L$ unknowns have row
space defined over a fixed number field $P$ of degree $e$.
Suppose rows of projective height at most $A$ span it over
$k$. These rows may have coefficients outside $P$. Within
the solution space forbid a $P$-subspace of codimension at
least $u\ge1$. There is a solution over $P$ outside it with
affine height
$$
 \le C(L/u)\big(A+\log(2L)+C_P\big),                    \tag{5}
$$
where only the additive $C_P$ depends on the field and the
chosen rational basis of $P$.

Choose independent spanning rows of height at most $A$. Minor
expansion bounds the row space height by $L(A+\log(2L))$,
with height zero for the zero space. Now take a row basis over
$P$ and write the unknowns in the fixed rational basis of $P$.
Equating all components gives a rational system on $eL$
unknowns. Over a normal closure, the equations are equivalently
the direct sum of all conjugate systems applied to the
embeddings of the unknowns. Indeed the matrix of embeddings
of a rational basis is invertible by separability, as seen by
using powers of a primitive element and a Vandermonde matrix.

The direct sum adds the $e$ minor heights. Changing from basis
coordinates to embeddings adds at most $O_P(L)$, since the
matrix consists of $L$ identical blocks of size $e$. At every
place its minors are zero or products of block minors. Use the
largest block minor modulus including one to the power $L$,
and at infinity allow also $2^{eL}$ terms per minor expansion.
Hence the rational row space and its kernel have height at most
$$
 eL\big(A+\log(2L)\big)+O_P(L).
$$

The integral lattice in this kernel has covolume equal to the
Euclidean length of its primitive vector of maximal minors.
Indeed it is saturated, so a basis extends to a unimodular
basis by integer row and column elimination. In this elimination
the Euclidean algorithm clears a pivot row and column, reducing
a pivot whenever a nondivisible entry occurs there, and then
one proceeds in the remaining rectangle. Saturation makes
every nonzero diagonal entry a unit. Thus the minors are
primitive, and their squared sum is the Gram determinant.
Their Euclidean length is at most $2^{eL}$ times their largest
absolute entry.

In lattice dimension $d_0$ take successive shortest vectors
outside the spans already selected. Denote their nondecreasing
lengths by $\lambda_1,\ldots,\lambda_{d_0}$. Use orthonormal
coordinates along the successive spans and divide coordinate
$j$ by $\lambda_j$. If the last nonzero coordinate of a
lattice vector has index $j$, its original length is at least
$\lambda_j$ and every active coordinate is divided by at most
$\lambda_j$. After scaling the minimum length is thus at least
one. The open cube of side $1/\sqrt{d_0}$ injects modulo the
scaled lattice, giving
$$
 \prod_j\lambda_j\le d_0^{d_0/2}\operatorname{covol}.
$$
At least $eu$ of the selected vectors lie outside the forbidden
rational space. Each length is at least one. Use the shortest
of those outside, taking the log product bound divided by
$eu$. Recombining the fixed basis increases affine height by
at most a field constant, since the coordinates are integers
bounded by the length. Using $d_0\le eL$ proves (5).

## 5. Three polynomials with matching derivatives

Take
$$
 m=2^{36}K^2,\qquad b=K^{20}
$$
and $m$ admissible scales with rational ratios satisfying (3).
Use the transformed integral points $y_i$ in $p_i\le K$
coordinates from Section 3. Choose positive integer degrees
$r_i$ with $r_iT_i=R$. We may take arbitrarily large common
multiples. Put $S=\sum_i r_i$. For a nonzero polynomial of
these block degrees define its index on a nonempty set $X$
to be the minimum $|\alpha|_r$ of a normalized derivative
nonzero somewhere on $X$. At a point this is the least weight
in its Taylor expansion. Taking a positive integral power
while scaling the degrees accordingly preserves the index.
At each point the lowest weight part has nonzero power.

Suppose $X=\prod_i X_i$ is a product of irreducible closed
sets, with $y_i\in X_i$, and each $X_i$ has a dense set of
points of affine height at most $H_i$. Write $y=(y_i)$.
For an absolute $C$ large enough, put
$$
 A_0=K^C\left(B_*S+\sum_i r_iH_i\right).
$$
Assume $A_0<R/K^2$. This test is independent of the common
multiple. We prove that for all sufficiently large multiples
there are $a\in[1/b,1]$ and a nonzero polynomial $F$,
homogeneous of degree $r_i$ in each block, with
$$
 \operatorname{ind}_X F\le a-1/b,\qquad
 \operatorname{ind}_y F\ge a,\qquad h_1(F)\le A_0.          \tag{6}
$$
The threshold on multiples may depend on $X$.

### 5.1. Counting by order and weight

Write $V_i$ here for the homogeneous polynomials of degree
$r_i$ on block $i$. Let $J_i(k)$ be the subspace whose
normalized derivatives of orders less than $k$ vanish on
$X_i$. Thus $J_i(0)=V_i$ and $J_i(r_i+1)=0$. At each place
choose a basis adapted both to order and to the weight
filtration of Section 3. To do so, in $J_i(k)/J_i(k+1)$
adapt to the images of the intersections of $J_i(k)$ with the
weight spaces. Lift within those intersections. Summing the
counts through all $k$ gives the right dimensions in every
weight space by telescoping, proving simultaneous adaptation.

Label each basis vector by its order $k$ and its score, the
filtration weight divided by $r_i$. Its expansion in monomials
of the local linear forms uses only terms of weight at least
$r_i$ times that score. For counting, give it mass
$2^{-bk/r_i}$ and normalize. The order counts and normalizing
sum are independent of the place. This law is a mixture of
uniform laws on initial segments $k\le l$ with the same
mixture coefficients at all places. Indeed write each mass
as a telescoping sum of successive differences, using zero
after $r_i$, and multiply each difference by the initial
segment size before normalizing. The segment represents a
weight-adapted basis of $V_i/J_i(l+1)$. This quotient is
nonzero since $y_i\ne0$ belongs to $X_i$. Section 3.2 shows
that the three expected scores in each block sum to at least
$1/(8K)$.

At each fixed place sample these basis vectors independently
across the $m$ blocks. Write $\nu_v$ for the expected sum of
scores there. Then $\sum_v\nu_v\ge m/(8K)$. Call a product bad
at $v$ if its score sum is below $\nu_v-m/(100K)$. Each score
lies in $[-30,30]$, so by the variance bound
$$
 \Pr(\text{bad at }v)\le\frac{900\cdot100^2K^2}{m}
 <\frac1{4096}.
$$

The distribution of $D=\sum_i k_i/r_i$ is the same at all three
places. Write $Z$ for the common sum of $2^{-bD}$ over
the product basis. To bound its tail take
$l=\lfloor r_i/(4m)\rfloor$ in a block. The fraction with
order at most $l$ is at least
$$
 \frac{\binom{l+p_i-1}{p_i-1}}{\binom{r_i+p_i-1}{p_i-1}}
 \ge (4m)^{-K}.
$$
Indeed move $y_i$ linearly to the first coordinate vector.
Monomials of degree at most $l$ in the other coordinates,
completed to degree $r_i$ in the first, are detected separately
by those derivatives at this point. For each $j\ge1$ the
factor $(l+j)/(r_i+j)$ is at least $1/(4m)$, and the product
is empty for $p_i=1$. Consequently
$$
 Z\ge 2^{-b/4}(4m)^{-mK}\prod_i\dim V_i,\qquad
 \Pr(D>1/2)\le2^{-b/4}(4m)^{mK}=o(1).
$$
Here $mK\ln(4m)=o(b)$ as $K$ grows.

For $1\le j\le b$ let $J(j)$ and $J_0(j)$ count basis products
through $D\le j/b$ and $D\le(j-1)/b$, respectively. Write $U(j)$
for the sum over places of the bad counts through $D\le j/b$.
Using ordinary counts, we get
$$
 \begin{aligned}
 \sum_j 2^{-j}J(j)&\le 2Z,\\
 \sum_j 2^{-j}U(j)&\le 6Z/4096,\\
 \sum_j 2^{-j}J_0(j)&\ge Z/8.
 \end{aligned}
$$
For each product the first two bounds use the geometric tail
starting at $\max(1,\lceil bD\rceil)$. For the last, retain
$D\le1/2$, of mass at least $Z/2$, and use just the term
$j=\lceil bD\rceil+1$ of weight at least $2^{-bD}/4$.
Since $2/64+60/4096<1/8$, some $j$ gives
$$
 J_0(j)>J(j)/64+10U(j).
$$
Fix it and put $a=j/b$, $J=J(j)$, and $J_0=J_0(j)$.
This choice allows $a=1/b$ and $a=1$.

### 5.2. From counts to matching conditions

In the tensor product of the $V_i$, quotient by the space of
polynomials with all derivatives of weight $\le a$ vanishing
on $X$. Thus the discarded nonzero polynomials have index
**strictly greater** than $a$. This quotient has dimension $J$,
with basis the indicated products. Indeed for each $k$ the
order $k$ derivatives on $X_i$ give an injection from
$J_i(k)/J_i(k+1)$ into lists of functions. Tensor products of
these injections remain injective on the product set. One
can test independence by evaluating successively in the
separate blocks. In a nonzero combination take a list of
block orders with minimal $D$ among the terms present. The
derivatives of these orders detect the terms with this list.
Every other list of at least this weight has larger order
in some block, so vanishes under those derivatives. Products
of weight $D>a$ vanish under all tested derivatives. This
proves the assertion. With cutoff $a-1/b$ the same construction
gives the smaller quotient of dimension $J_0$.

At each $v$ use the monomials in the rational local bases
of (4) whose total score, the sum of their weights divided
blockwise by $r_i$, is at least $\nu_v-m/(100K)$. Their images
in the first quotient span a space of dimension at least
$J-J_0/10$. Indeed the good basis products through $D\le a$
already have this rank, and expand in these monomials. Choose
a maximal independent list of the monomial images at each
place. No coefficient bound for the simultaneously adapted
bases is needed.

On the chosen monomials take unknown coefficients to form
$F_2,F_3,F_\infty$. Require equality of their images in the
first quotient. The $L\le3J$ unknowns satisfying this system
identify with the intersection of three subspaces there,
of dimension at least $J-3J_0/10$. Forbid the subspace whose
common image maps to zero in the smaller quotient. Its
dimension is at most $J-J_0$, so the codimension within the
solutions is at least $7J_0/10$. We may take
$u=\lceil J_0/2\rceil$ in (5), with $L/u\le384$.

### 5.3. Heights and the product formula

Fix a number field $P$ containing coefficients for defining
equations of the $X_i$. It is independent of the degree
multiple. The matching and forbidden conditions are both
defined over $P$. Indeed the rows for equality or vanishing
of derivatives at all points span a space invariant under
automorphisms of $k$ over $P$. Its reduced basis is fixed,
hence over $P$. The rows at products of the dense small points
already span, since equality there implies equality throughout
by polynomiality, one variable block at a time. Those points
can themselves lie outside $P$.

Each nonzero such row has projective height at most
$$
 C\left(B_*S+\sum_i r_iH_i\right).
$$
For each embedding use maxima including one, first of all
form coefficients in each block and then of all entries of
the corresponding point. Raise both to the block degree.
They bound each contribution to a normalized derivative of
a monomial. At infinity include $(2K)^S$ for the choices in
expanding the translated factors. At finite places the
multinomial coefficients are integral. The maxima control
the whole row, and their log costs sum to the stated bound.

Take the multiple large enough that $C_P\le S$. Since each
block has at most $K^{r_i}$ monomials, $\log(2L)\ll KS$.
Apply (5) and retain the affine height bound on the **joint
list in the local monomial bases**. Expanding the three
polynomials in the coordinate variables also costs at most
$O(B_*S+\log(2L)+S\log K)$ in addition to that height,
using (4)'s coefficient bounds and the sum of absolute values
at infinity. Thus all these heights together are bounded by
$A_0$ after choosing its absolute exponent sufficiently large.
Put $F=F_\infty$. The forbidden space was avoided, giving
$\operatorname{ind}_X F\le a-1/b$ and in particular $F\ne0$.

For each $\alpha$ of weight at most $a$, the three values
$\partial^{[\alpha]}F_v(y)$ coincide, since $y\in X$. Suppose
their common value $\gamma$ is nonzero. At a place above
$v\in\{2,3,\infty\}$ use the representation $F_v$. Write
$\alpha_i$ for the part in block $i$. In the coefficient of
$u^\alpha$ in $F_v(y+u)$, each term replaces exactly
$|\alpha_i|$ factors in block $i$ by linear form coefficients.
The sum of the remaining weights, with each block multiplied
by $T_i$, is at least
$$
 R\left(\nu_v-\frac{m}{100K}-30|\alpha|_r\right).
$$
Indeed $T_i=R/r_i$ and each removed factor has weight at most
30. No division by a form value occurs. Apply (4) to the
remaining factors. The gains apply at every embedding since
their values are rational.

More explicitly, at embedding $w$ let $C_w$ be the maximum
of $1$ and the moduli of all entries in all three unexpanded
coefficient lists. Use the same convention for $A_{iw}$ with
all rational linear form coefficients of block $i$. Besides
the negative of the last display, an upper bound for
$\log|\gamma|_w$ costs
$$
 B_*S+\log C_w+\sum_i r_i\log A_{iw}
$$
and at infinity also $\log L+S\log(2K)$ from summing terms.
At every other prime we have the bound
$|\gamma|_w\le C_w\prod_i A_{iw}^{r_i}$ by integrality of
$y$ and of the multinomial coefficients. Thus after averaging
over embeddings and summing over places the positive costs
are together at most $A_0$, increasing its fixed exponent
once for all. The product formula would give
$$
 0\le -R\left(\frac{m}{8K}-\frac{3m}{100K}-90a\right)+A_0<0,
$$
since $A_0<R/K^2$ and $m=2^{36}K^2$. This is impossible.
All tested derivatives vanish at $y$, so its index is even
strictly above $a$. This proves (6).

## 6. Excluding many separated scales

Suppose we can keep $s=4m=2^{38}K^2$ admissible scales in
increasing order with rational ratios and successive ratios
at least $\exp(C_1K\ln K)$. Assume (3) throughout. Use all
the transformed blocks from Section 3. Put $N=\sum_i p_i$,
so $s\le N\le sK$. Let $R$ vary over **all** positive
multipliers for which $r_i=R/T_i$ are integers. In this
section $S=\sum_i r_i$ always uses all $s$ blocks at the
current multiplier.

### 6.1. Parameters and nested sets

Set
$$
 h=4K,\qquad b=K^{20},\qquad
 \theta=\frac1{4b(h+1)(N+1)}.
$$
Use (1) with this $N$ and $\theta$. Then
$\ln E=O(K^3\ln K)$. The successive $\ln(r_i/r_{i+1})$ are at
least $C_1 K\ln K$, since $r_i/r_{i+1}=T_{i+1}/T_i$.
Fix $C_1$ so large that every component satisfying Section 2's
hypotheses has at most $s/16$ blocks failing to split off
individually. This works uniformly by Section 2.4 since
$\ln((N+1)N/\theta)=O(\ln K)$ and $N\le sK$.

Take an absolute $C_3$ sufficiently large for (6) as detailed
below and put
$$
 B_j=B_*(K^{C_3}E)^{j+1}\qquad(0\le j\le h).
$$
For $0\le l\le N+1$ define
$$
 \tau_{j,l}=\frac1{2b}-\big(j(N+1)+l\big)\theta .
$$
These tolerances stay in $[1/(4b),1/(2b)]$. Define a closed
set $Z_{j,l}$ by the following requirements on a point $z$.
Consider every nonzero polynomial $P_0$ over $k$ homogeneous
in the blocks of degrees $(r_i)$ for any allowed $R$, with
$h_1(P_0)\le B_j S$. For every $1/b\le a\le1$ impose
$$
 \operatorname{ind}_z P_0\ge a-\tau_{j,l}
 \quad\text{if}\quad \operatorname{ind}_y P_0\ge a.
$$
Each requirement sets normalized derivatives of strictly
smaller weight than the threshold to zero. All sets contain
$y$. They decrease in lexicographic order of $(j,l)$ since
tolerance is nonincreasing and height allowance increases
at each new $j$.

### 6.2. Persistence at a fixed height

Start at the last set with an irreducible component through $y$.
Work backwards, each time taking a component of the preceding
set containing the component already chosen. Such a component
exists by irreducibility and finite decomposition. At any fixed
$j$ the chain has $N+1$ transitions in $l$, so some transition
$l_j$ to $l_j+1$ leaves the component unchanged. Call the common
component $X(j)$. They form one nested chain as $j$ increases.

We check Section 2's hypotheses on $X(j)$. A finite subfamily
of the derivative equations defining $Z_{j,l_j}$ suffices by
finite generation of ideals. Include all derivatives required
by each selected polynomial and threshold. The full zero set
satisfies these further equations, so the zero set is unchanged.

Raise the selected polynomials to positive integer powers to
put them at a single common multiplier $R$. Indeed all allowed
multipliers have rational ratios. For each selected pair of
polynomial and threshold, impose the entire index condition
for the powered polynomial in the new degrees. This preserves
the set since the index is unchanged at every point. The
$h_1$ bound persists by subadditivity with the rescaled $S$.
The equations are now normalized derivatives of these
polynomials. Each nonzero equation has individual degree
at most $r(i)$ in coordinate $i$, using the coordinate
notation of Section 2, and $h_1\le(B_j+1)S$. The binomial
factors cost at most $2^S$ at infinity.

All these equations vanish on $X(j)$ with every derivative
of weight strictly below $\theta$. Indeed the original
threshold for $z$ increases by $\theta$ at $l_j+1$, where
the same component persists. The powered polynomials obey
the increased threshold there too. Successive normalized
derivatives compose to an integer multiple of the normalized
derivative with the summed orders.

Section 2 now gives the asserted bound $s/16$ on failures to
split, and for each individual factor in block $i$ it gives
dense points of affine height at most
$$
 H_i=E(B_j+2)S/r_i .
$$
The empty defining family gives the whole space and the same
conclusions. The value $S/r_i=T_i\sum_l 1/T_l$ is independent
of the common multiplier.

### 6.3. Persistence between two heights

The projection closures of the $X(j)$ on any block $i$ are
nested irreducible sets. At most $p_i$ transitions strictly
decrease that closure. Among $h=4K$ transitions there is
one, from $j$ to $j+1$, with changes in at most
$N/h\le s/4$ blocks. Discard those blocks and the at most
$s/16$ failures to split at each end. This retains at least
$5s/8$ unchanged individual factors. Choose $m=s/4$ of them,
with index set $I$. Their product $X'$ splits off from both
components. In particular every point of $X'$ occurs in
$X(j+1)$ with all other coordinates fixed at those of $y$.

Apply (6) to the selected factors with the $H_i$ from $X(j)$.
Use sufficiently large multiples admissible on the whole list.
The allowance in (6) satisfies
$$
 \begin{aligned}
 K^C\left(B_*\sum_{i\in I}r_i+\sum_{i\in I} r_iH_i\right)
 &\le K^C\big(B_*+mE(B_j+2)\big)S\\
 &\le B_{j+1}S .
 \end{aligned}
$$
Choose $C_3$ above larger than $C+4$, which suffices for all
large $K$ since $m=2^{36}K^2$. We have uniformly
$$
 \ln B_h=O(K^4\ln K),\qquad S/R=\sum_i1/T_i\le s/T_1 .
$$
Thus (3) with a sufficiently large $C_\eta$ gives
$B_h S<R/K^2$. The constants in the separation and growth
bounds were fixed independently of the actual dimensions
and fields. The field constant in (5) is absorbed by taking
large multiples only after choosing the factors. This leaves
the smallness test unchanged.

Obtain $F,a$ from (6). In each unused block multiply $F$ by
the $r_i$-th power of a coordinate nonzero at $y_i$.
The resulting polynomial has the full degrees and unchanged
coefficient height. The extra monomial has nonzero constant
Taylor term at the unused coordinates of $y$, so the index
at $y$ remains at least $a$. The same reasoning at a point
of $X'$ witnessing its smaller index, with unused coordinates
as above, gives index at most $a-1/b$ there. But the extended
polynomial qualifies at height $j+1$, which demands index
at least $a-1/(2b)$ throughout $X(j+1)$. This contradiction
proves
$$
 s_{\rm list}<2^{38}K^2                                \tag{7}
$$
for the original list, since any longer list would contain
the required $4m$ scales.

## 7. Passing to the grid

On the grid $T_j=n20^{-j}\ge\sqrt n$ all ratios are rational.
Enlarge $C_\eta$ by a factor of two for the common statement.
Then $\ln n\ge C_\eta K^4\ln K$ implies the size condition
used in the proof of (7) at every such scale. Select the
smallest admissible remaining scale and discard with it the
admissible scales less than $\exp(C_1K\ln K)$ times it.
Repeat until none remain. Each selection accounts for at most
$1+\lceil C_1 K\ln K/\ln20\rceil$ grid positions, and the
selected scales satisfy (7). Hence for an absolute $C_2$,
$$
 \#\{j\ge0:T_j\ge\sqrt n,\ T_j\text{ admissible}\}
 \le C_2 K^3\ln K.                                      \tag{8}
$$
This applies to any sublist, with no consistency assumption on
the data chosen at different positions.
