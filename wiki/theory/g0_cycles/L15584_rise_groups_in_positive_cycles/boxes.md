---
name: theory/g0_cycles/L15584_rise_groups_in_positive_cycles/boxes
desc: |
  Bound coefficient heights and count perturbed intersections
  with multiplicity in a box of individual degree bounds.
  The degrees can grow by an arbitrary common factor.
tags: []
sources: []
created: 2026-12-26T20:35:17Z
updated: 2026-12-26T20:35:17Z
---

# theory/g0_cycles/L15584_rise_groups_in_positive_cycles/boxes

***

These are the algebraic estimates used in
[[theory/g0_cycles/L15584_rise_groups_in_positive_cycles/_proof|the proof of L15584]].
All logs are binary. Work over the algebraic numbers.
For a nonzero list write $h$ for projective logarithmic
height, summing at each rational place the log of the
maximum entry modulus averaged over embeddings of a common
number field into the algebraic closure of the completion.
Use the ordinary modulus and $|p|_p=1/p$. Counting embeddings
shows independence of the field. The product formula follows
by the field norm, giving invariance under common scaling.
Affine height adjoins 1. For polynomials $h_1$ uses the
coefficient sum of absolute values at infinity and the
maximum elsewhere. It is subadditive on products.

## 1. Coefficients outside a smaller space

Suppose a homogeneous linear system in $n$ variables has
row space defined over a fixed number field $P$ and spanned
by algebraic rows of projective heights at most $H$. In the
solution space avoid a subspace of codimension $u\ge1$
also defined over $P$. There is a solution over $P$ outside
that subspace with affine height at most
$$
                2(n/u)(H+\log(2n)+C_P),                         \tag{B1}
$$
where $C_P$ depends only on a fixed rational basis of $P$.

Use the projective height of the maximal minors of any
row basis. It is basis independent and equal for the
annihilator by complementary minors, seen with an identity
block first. Independent spanning rows give minor height
at most $n(H+\frac12\log n)$ by the row norm bound at infinity
and the maximum inequality elsewhere.

Expand the unknowns in the fixed basis of size $e=[P:\mathbb Q]$.
The rational system on $en$ unknowns has minor height at most
$en(H+\frac12\log n+C'_P)$. Indeed over a normal closure
its row space is the direct sum of the conjugate systems,
followed by the change in each variable from rational basis
coefficients to embedding values. To see this, express the
equations over $P$ in the rational basis and then multiply
their components by the invertible embedding matrix.
The direct sum adds heights. In the change of variables
the minors expand with at most $2^{en}$ terms, each using
at most $n$ minors of one fixed matrix. This proves the
bound including the field constant.

The lattice of integer solutions in rank $b$ has covolume
at most $2^{en}$ times two to the minor height. Its basis
minor vector is primitive by saturation and integer basis
extension, and its Euclidean norm is the covolume by the
Gram determinant. Greedily select shortest lattice vectors
independent of preceding ones. The product of their lengths
is at most $b^{b/2}$ times the covolume. Indeed in an
orthonormal frame adapted to the chosen vectors divide
each coordinate by the corresponding length. Every nonzero
lattice vector then has norm at least one by its last
nonzero index. An open cube of side $1/\sqrt b$ injects
modulo this lattice, proving the volume inequality.
At least $eu$ vectors avoid the forbidden space and all
original lengths are at least one. Divide the log bound
on their product by $eu$ and recombine the fixed basis.
Since $b\le en$, the resulting bound gives (B1).

## 2. The box and its incidence polynomial

Fix $N$ affine coordinates in blocks with individual
positive integral bounds $r(l)=r_i$ on coordinates in
block $i$. Put
$$
 S_r=\sum_i r_i,\quad V=\prod_l r(l),\quad
 M=\prod_l(1+r(l)).
$$
Sections are the polynomials on the full box of $M$ monomials
including 1. For any nonempty irreducible affine set $X$
of dimension $d$ write $p_-(X),p_+(X)$ for the least and
greatest products of the bounds over coordinate lists
forming a transcendence basis on $X$. The empty product
is one. We construct $D_X\ge p_+(X)$ and $H_X\ge0$.
For sufficiently large common multiples of the bounds,
holding all ratios and the number of variables fixed,
we will have

* a Zariski dense set of points on $X$ satisfying
  $$
         \sum_l r(l)h(1:x_l)\le H_X/D_X+S_r/8 ,
  $$
* $D_{\rm amb}\le(N+1)^N V$ and
  $D_{\rm amb}+H_{\rm amb}/S_r\le2(N+1)^N V$
  for the full affine space,
* if $Y$ is an irreducible component cut on $X$ by a
  family of sections of $h_1\le H$, with dimension drop
  $q>0$, and all their Taylor coefficients of weights
  $\sum_l a_l/r(l)<\tau$ vanish on $Y$, an integer $b_0$
  satisfying
  $$
  \begin{aligned}
    b_0&\ge\tau^q p_-(X)/p_-(Y),\qquad b_0D_Y\le D_X,\\
    b_0H_Y&\le H_X+qD_X H+D_X S_r/4 .                            \tag{B2}
  \end{aligned}
  $$

We use basic affine algebraic geometry over algebraically
closed fields. Dimension of an irreducible set is the
transcendence degree. Proper inclusion of irreducible
sets drops dimension, since independent coordinates on
the smaller set together with a nonzero function vanishing
there are independent on the larger one. For this last
claim cancel the least power of the function in a relation
and restrict. We use finite irreducible decomposition
by the Noetherian property and the Nullstellensatz.
In particular at an isolated zero the ideal contains
a power of the maximal ideal locally. Irreducibility
persists over algebraically closed field extensions, since
a zero product of nonzero combinations of a vector space
basis would specialize back by the Nullstellensatz.
Products of irreducible sets are irreducible by successive
evaluation of two nonzero functions. Their dimensions add.

### Factor estimate

For a homogeneous polynomial $F$ of degree $l$ in $m$
variables the sum of $h_1$ over its factors with multiplicity
is bounded by $h_1(F)+8l\log(2m)$. At finite places the
maximum norm is multiplicative by reduction. At infinity
use expected log modulus at independent standard circular
complex Gaussians of density $\exp(-|z|^2)/\pi$. This is
additive and bounded above by log coefficient sum plus
$(l/2)\log m$, by the Euclidean norm and concavity.
A torus value reaches at least the largest coefficient
by Fourier integration. For positive degree this is at
least the coefficient sum divided by $m^l$. Normalize
that vector and rotate to the first axis, losing a further
factor $m^{l/2}$ for the leading coefficient in the first
variable. Conditional on the other variables each linear
root factor has expected log modulus at least $-1$.
Indeed the circular average of $\log|z-a|$ at radius $r$
equals $\log\max(r,|a|)$ by the logarithm series away from
equality, and $\int_0^1 2r\log(1/r)\,dr<1$. This gives
integrability and the lower estimate for every factor.
Sum and compare with the upper bound. Constants have
height zero. For arbitrary polynomials homogenize in
one additional variable. Since projective heights are
nonnegative, factors may be dropped.

### Generic sections

Take $d$ generic section rows on $X$, with algebraically
independent coefficients. They cut out a finite positive
number $D_X$ of distinct conjugate points over the rational
function field of the rows. Here are details. The incidence
ring is a polynomial ring over the coordinate ring of $X$
in the nonconstant entries, by solving for the constant
entries. Its dimension is $dM$. To see dominance over the
coefficient space, specialize the rows to polynomials on
a coordinate basis $I$, one per coordinate, each with
$r(l)$ independent generic roots. Near each tuple of
roots the coordinates in $I$ are simple local parameters.
Indeed after localization in these coordinates the ring
is a finite separable field extension. A primitive element
and the expressions for the other coordinates in that
element give a univariate presentation on an open set by
clearing denominators and inverting the discriminant.
Each simple root lifts to formal power series by solving
the linear equation at each homogeneous order.
The chosen sections also have invertible linear part in
these parameters. Thus all solutions lift under independent
formal perturbations of all row entries. The perturbed
entries are independent, giving dominance and the lower
bound $\prod_{l\in I}r(l)$.

Localizing the incidence ring in the row entries now gives
a finitely generated algebraic domain over their function
field, hence a finite separable field. Its degree is $D_X$.
The same univariate presentation shows that on an open set
the solutions specialize distinctly and avoid any prescribed
proper closed subset of $X$, by inverting the norm of a
separating function. Dimension zero uses a single point
with no slicing rows.

In one additional row $U$ take the product of the linear
evaluations at those points and clear denominators to a
primitive polynomial $C_X$. It is irreducible by transitivity
since 1 and all coordinates occur. Every polynomial vanishing
on the incidence with the extra row is divisible by it by
linear division over the generic field and primitivity.
Conversely $C_X$ vanishes on that incidence by the domain
description. Thus row permutations and independent row
scalings preserve it up to scalar. Each row has homogeneous
degree $D_X$. Set $H_X=h_1(C_X)$.

Specialize the first $d$ rows to roots of unity entrywise
on the open set above, also keeping a nonzero specialization
of the polynomial. Such tuples are dense by univariate
root counting. The resulting product in $U$ has height at
most $H_X$. The factor estimate bounds the mean height of
its point monomial lists by $H_X/D_X+8\log(2M)$.
At each place the maximum over the box chooses the full
exponent on exactly those coordinates with modulus above
one, giving the weighted sum of individual heights.
Thus a point satisfying the first assertion exists outside
any prescribed proper subset since $\log M=o(S_r)$.

For the ambient set take $N+1$ generic sections and their
monomial multiples fitting in the enlarged box with bounds
$(N+1)r(l)-1$. A full coefficient minor of size
$J=(N+1)^N V$ is nonzero. Specialize row $a$ to a product
of $(X_l-c_{al})^{r(l)}$ over coordinates with constants
distinct in $a$. In one variable take products omitting
one label times powers of orders below $r(l)$. These form
a basis by reduction modulo the omitted factors. Each tensor
basis element omits at most $N$ labels, so contains one
full row with multiplier in the allowed box. This proves
full rank. Evaluation at a common zero annihilates the
multiples, so $C_{\rm amb}$ divides the minor. Its degree
is at most $J$ and its height is $O_N(J\log(2JM))$ by
determinant expansion and the factor estimate. Since
$\log(2JM)=o(S_r)$ the ambient assertions follow.

## 3. Length at the chosen component

Take a linearly independent spanning sublist of the cutting
sections, of length at most $M$. Form $q$ generic linear
combinations $f_i$ with independent parameter rows. They
isolate $Y$ in $X$ at its generic point. Indeed any larger
component through $Y$ still has an original equation
nonzero on it, so the next generic combination drops its
dimension. Work over the extended parameter field at
the prime of $Y$ in $X$, with local ring $A$. The ideal
$(f)$ contains a power of its maximal ideal by isolation.
Let $L(u)$ be the length of $A/(f)^u$. We first prove
$$
        \liminf_{u\to\infty} q! L(u)/u^q
                      \ge \tau^q p_-(X)/p_-(Y).                   \tag{B3}
$$

Fix a minimizing coordinate basis $I$ on $Y$. Extend the
field of its generic values to an algebraic closure and
localize at one lift of the point of $Y$. Lengths are
unchanged. Nonzero polynomials in $I$ were already units,
and the residue field is finite separable over the field
of parameters and $I$. Each residue-field factor of a
composition series splits into copies of the extended
field, one retained on localization. Field extension and
localization preserve exactness.

In the fiber of $X$ there is a component of dimension
$q$ through this point. Over the field before closure the
generic fiber ring is a domain of transcendence degree $q$.
After extending it embeds into its fraction field tensored
with that closure, a finite product of fields of transcendence
degree $q$. Indeed take a transcendence basis followed by
a separable primitive polynomial. Rational functions extend
to rational functions over the algebraic closure by clearing
each denominator by a finite norm. Factor the primitive
polynomial there. The contractions of the field kernels
have zero intersection and the corresponding images have
the indicated fraction fields. This proves the assertion.

Translate the lift to zero in the remaining affine coordinates.
Order monomials by increasing weight $\sum_l a_l/r(l)$
with lexicographic tie breaking. The first monomials in
the local defining ideal form an upward closed set. There
are $q$ remaining coordinates $J'$ all of whose monomials
avoid it.

Here are details of the dimension argument, including
singular points. At a closed point on an irreducible
$q$-dimensional affine set the dimensions modulo powers
$\mathfrak m^v$ of the maximal ideal grow at least as a
positive constant times $v^q$ for that fixed point.
To see this take a finite normalization over a polynomial
algebra in $q$ variables. Such parameters are obtained
by making a dependence monic in the last generator, subtracting
powers of it from the others that separate all exponents
by radix expansion, and inducting. Center the parameters
at the point and call their ideal $\mathfrak n$.

We recall why completion gives the count. For finite modules
$B\subset C$ over a Noetherian ring the graded submodule
$\bigoplus_i (B\cap\mathfrak n^i C)t^i$ of
$\bigoplus_i\mathfrak n^i C t^i$ is finitely generated
over the ring generated by $\mathfrak n t$ over the base.
Consequently $B\cap\mathfrak n^i C\subset\mathfrak n^{i-c}B$
for a fixed $c$ and $i\ge c$. This preserves injections
on completion, and lifting successive corrections gives
exactness for quotients. A finite presentation then identifies
completion with tensoring by the power series ring.
That ring is Noetherian by lifting generators of the ideal
of lowest homogeneous parts and cancelling successive orders.
The finite domain is torsion free over the polynomial ring
and embeds in a finite free module by clearing denominators.
Its completion is therefore torsion free and splits into
the local completions at points above $\mathfrak n$, by
the Chinese remainder theorem since a power of the radical
is in the extended ideal. Each local summand contains a
free copy of the power series ring. The same graded argument
on that copy gives the stated growth modulo $\mathfrak n^v$
and then modulo maximal ideal powers since a fixed power
of $\mathfrak m$ lies in the extended $\mathfrak n$.
The count descends to the original quotients since completion
preserves them.

At our lift the same lower bound follows by quotienting
onto the component just found. Truncating at weight $v$
retains at least this dimension since discarded monomials
have ordinary degree at least $v$. Row reduction in the
finite truncation counts dimension by the surviving
monomials, since denominators with nonzero constant term
have truncated inverses. If every $q$-subset supported a
first monomial of the ideal, fix one per subset and a
constant larger than every exponent so chosen. At most
$q-1$ exponents in a surviving monomial could reach that
constant. This gives only $O(v^{q-1})$ survivors for fixed
bounds. This proves existence of $J'$.

The list $I\cup J'$ is independent on $X$. A relation
after fixing $I$ would translate into a nonzero polynomial
supported on $J'$ in the ideal. Every $f_i$ has Taylor
weight at least $\tau$ at the lift, even after fixing $I$.
Hence monomials on $J'$ of weight below $u\tau$ are
independent modulo $(f)^u$. Subtracting a lift of an
element of this power cannot change the first term of a
nonzero combination of them. Counting by unit boxes based
at integer floors in the positive simplex gives at least
$(u\tau)^q\prod_{l\in J'}r(l)/q!$ such monomials.
The product is at least $p_-(X)/p_-(Y)$, proving (B3).

## 4. Perturbation and the height of the cut

Put $e=d-q$ and use $e$ additional generic slicing rows
$B$. Consider the nonzero polynomial
$$
                     C_X(f_i+t_i P_i,B,U)
$$
with independent generic perturbation sections $P_i$.
The perturbed rows are independent when the parameters
$t_i$ are inverted. We show that its lowest total degree
part in these parameters is divisible by $C_Y(B,U)^{b_0}$
where $b_0=\lim q! L(u)/u^q$.

At a generic intersection point of $B$ on $Y$, the local
ring of the slice on $X$ has the same lengths modulo
$(f)^u$. Before localization the incidence rings of $X,Y$
merely adjoin the nonconstant entries of the rows as free
variables. Localization at the extended prime extends the
residue field by these variables and preserves lengths.
All nonzero polynomials in the row entries alone are
already inverted by dominance for $Y$. Adjoin perturbation
coefficients, extend the coefficient field to an algebraic
closure $F$, and choose one lift $z$ of this point.
The separable residue-field argument of §3 still applies.
Complete the resulting local ring, writing it as $A_z$.
All the lengths remain unchanged.

Each $P_i$ is a unit there. Map $F[\![t_1,\ldots,t_q]\!]$ to
$A_z$ by $t_i\mapsto-f_i/P_i$. This makes $A_z$ a finite
module. Polynomial lifts of a basis modulo $(f)$ generate
by successive approximation since powers of $(f)$ define
the same topology. For a finite module of rank $b_0$ over
this series ring, the dimension modulo $(t)^u$ is
$$
               b_0\binom{u+q-1}{q}+O(u^{q-1}) .
$$
Indeed take a free submodule on a generic basis, meaning
a basis after passing to the fraction field. The graded
argument of §3 bounds its contribution between the free
counts at $u-c$ and $u$ for fixed $c$. The quotient is
killed by a nonzero series and contributes $O(u^{q-1})$
by counting monomials avoiding multiples of its first
monomial in ordinary degree order. This proves the limit
and identifies it with the integer rank, positive by (B3).

Substitute $t_i=\lambda_i t$ for independent indeterminates
$\lambda_i$. This embeds the series ring into
$F(\lambda)[\![t]\!]$ by lowest homogeneous parts. After
extension to its Laurent series field the finite algebra
has dimension $b_0$. It is a quotient of the affine algebra
of the perturbed intersection on $X$, since the polynomial
lifts span it. The slicing entries are algebraically
independent over the original ground field by the free
perturbation coefficients and the independent rows $B$.
By §2 this intersection splits over an algebraic closure
into distinct points. Thus the quotient gives exactly
$b_0$ distinct points. All reduce to $z$ for an extension
of the $t$-valuation. Each coordinate is integral over
the series ring and some power of its difference from
its value at $z$ lies in $(t_1,\ldots,t_q)A_z$.
This proves the reduction assertion even for a singular
component. To extend the valuation at this step, take a
maximal local ring $B$ in the algebraic closure dominating
the given valuation ring, ordered by inclusion and
contraction of maximal ideals. Unions give upper bounds
for chains. Write $\mathfrak m$ for its maximal ideal.
For $x$ outside $B$ we have $\mathfrak m B[x]=B[x]$,
since otherwise localization at a maximal ideal above
$\mathfrak m$ would enlarge $B$. A relation
$1=\sum c_i x^i$ with $c_i\in\mathfrak m$ makes $1/x$
integral after division by the highest power of $x$ and
the unit $1-c_0$. Thus $E=B[1/x]$ is finite over $B$
and $\mathfrak m E$ is proper. Otherwise a matrix with
entries in $\mathfrak m$ would fix a generating column,
so the determinant of the identity minus that matrix
would be a unit annihilating $E$. Localization now forces
$1/x\in B$ by maximality. This gives a valuation ring.
Values are rational multiples of the uniformizer value
by a polynomial relation with least term value attained
twice.

The product of the linear evaluations in $U$ at these
points divides the perturbed incidence polynomial.
After removing its initial power of $t$, division by the
linear factors remains integral since they are monic in
the coefficient of 1. Reducing gives the evaluation at
$z$ to power $b_0$ as a factor. Conjugacy gives this at
every point of $Y$ sliced by $B$. The extra parameters
are independent over the generic row field of $B$, so
they do not split that generic point field. Primitivity
gives divisibility by $C_Y^{b_0}$ in the polynomial ring.
The independent $\lambda_i$ recover the entire initial
homogeneous part. Degree in $U$ gives $b_0D_Y\le D_X$.

Finally extract any nonzero coefficient in all combination,
perturbation and direction parameters from that part.
The resulting polynomial in $B,U$ retains this divisibility.
The exponents of the combination parameters fix the
multiplicity of **each original equation** in every
summand. Thus the added local coefficient bounds sum to
at most $qD_X H$ in height, even for projective heights.
At infinity expansion adds at most $qD_X\log(M+1)$, as each
substitution has at most $M+1$ options. At finite places
use maxima. By the factor estimate the further cost is
at most $8(N+1)D_X\log(2(N+1)M)$. These last two terms
together are at most $D_X S_r/4$ for sufficiently large
multiples, proving (B2).
