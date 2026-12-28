---
name: theory/models_computation/L15446_projective_determinant_cover
desc: |
  Determinant bounds with separate local weights on each column
  give covers polynomial in dimension at fixed field degree.
  A direct partition recovers the printed small-parameter
  count for a union of spaces. A single space can fail at
  a fixed small parameter.
tags: []
sources: []
id: L15446
statement: |
  Use normalized absolute values on a number field K of degree d,
  H the absolute sup height, H^*(x)=H(1,x), s(v) the normalized
  archimedean degree and zero at finite places. Let n>=2.
  On each nonzero x in X in K^n take finitely supported real
  b_xv of sum zero. Suppose every finite spanning sample of
  nonzero columns has sum_v max_B(ln|det B|_v - sum_(x in B)
  b_xv)<=L=ln D, D>=1, maximizing over bases. Then X is
  covered by (2n)^O(d) (1+L)^2 D^(d/(n-1)) proper K-spaces.
  With zero weights one factor 1+L suffices, or none with
  prefactor (2n)^O(nd). The power of D is sharp for each K,n.
  At finitely many places S including infinity, take independent
  algebraic rows of U_v with individual coefficient heights
  H^*<=H_*, fixed extensions of the places, positive C_v of
  product <=product |det U_v|_v^(1/n), max_i a_iv=s(v),
  sum a_iv<=-xi, 0<xi<=1. S-integral x with
  |(U_v x)_i|_v<=C_v H^*(x)^a_iv, H^*(x)<=max(H_*,n^(2n/xi))
  need at most xi^-1 ((2n)^O(d)+O(n ln ln(4H_*))) spaces.
  For independent K-rows at every v, at most R distinct,
  write Delta=product |det U_v|_v and y=H(all maximal minors
  of the row list)^(1/R). Take fixed finitely supported c_iv
  with local sums zero and sum_v max_i c_iv<=1, 0<delta<=1.
  The union over 1<=Q<max(y,n^(1/delta)) of x in K^n with
  product_v max_i(|(U_v x)_i|_v Q^(-c_iv))<=Delta^(1/n) Q^-delta
  costs delta^-1 ((2n)^O(d)+O(ln ln(4y))) spaces or explicitly
  delta^-1 ((90n)^(nd)+3 ln ln(3y)). A single interval
  [A,2 A^(1+delta/2)), A>=1, costs at most (17n)^(nd).
  For arbitrarily large d and n=d-O(d/ln d), each of the
  three problems needs exp(Omega(d/ln d)) spaces in examples
  with D^(1/n), H_*, or y polynomial in d, respectively,
  xi=delta=1, O(n) rows, and all coefficients in K.
status: proved
tier: 0
depends_on: []
created: 2026-12-26T08:27:02Z
updated: 2026-12-26T08:27:02Z
---

# theory/models_computation/L15446_projective_determinant_cover

[[theory/models_computation/_index|..]]

[[theory/models_computation/L15446_projective_determinant_cover/_proof|_proof]]: Coupled rounding preserves a maximal basis at each finite
place. Counting forms and their values gives a hyperplane
through a controlled fraction of the columns.

[[theory/models_computation/L15446_projective_determinant_cover/evidence/_index|evidence/]]: Check common rounding at the prime two and the interpolation
rows and finite multipliers for ten prime cyclotomic fields.

[[theory/models_computation/L15446_projective_determinant_cover/lower|lower]]: Integral boxes force the determinant exponent. Cyclotomic
columns require exponentially many spaces in the field
degree divided by its logarithm.

[[theory/models_computation/L15446_projective_determinant_cover/small|small]]: Covers for small affine and twisted solutions. A direct
partition of normalized columns gives an explicit bound
for the full small-parameter union.

***

**A determinant bound on finite samples controls the number
of covering spaces even when the local normalization changes
with the column.**

## Statement

Take a number field $K$ of degree $d$ and an integer $n\ge2$.
Use $|x|_v=(Nv)^{-\operatorname{ord}_v(x)/d}$ at finite places
with residue field size $Nv$. At an infinite place raise
the ordinary modulus to $s(v)=e_v/d$, where $e_v=1$ for
real and $2$ for complex places. Set $s(v)=0$ at finite
places. Use the absolute sup height $H$, the product of
local coordinate maxima, and $H^*(x)=H(1,x)$. In extensions
use the same convention with the new degree. All logarithms
are natural.

### 1. A weighted determinant bound

Let $X\subset K^n$. To each nonzero column $x\in X$ assign
real numbers $b_{xv}$, zero outside a finite set of places
which may depend on $x$, with $\sum_v b_{xv}=0$.
Let $\mathcal D\ge1$ and $L=\ln\mathcal D$. Suppose every
finite spanning set $Y$ of nonzero columns from $X$ satisfies
$$
 \sum_v\max_{B\subseteq Y}
 \left(\ln|\det B|_v-\sum_{x\in B} b_{xv}\right)\le L ,
 \tag{1}
$$
where the maximum runs over bases of $K^n$. Then $X$ is
covered by at most
$$
 (2n)^{O(d)}(1+L)^2\mathcal D^{d/(n-1)}
$$
proper $K$-linear subspaces. In particular
$(2n\mathcal D^{1/n})^{O(d)}$ suffice.

When $b_{xv}=0$ throughout, each of the following bounds
also suffices.
$$
 \begin{aligned}
 &(2n)^{O(d)}(1+L)\mathcal D^{d/(n-1)},\\
 &(2n)^{O(nd)}\mathcal D^{d/(n-1)} .
 \end{aligned}
$$
For every fixed $K,n$ there are unweighted examples with
$\mathcal D\to\infty$ requiring
$\gg_{K,n}\mathcal D^{d/(n-1)}$ spaces.

### 2. Small affine solutions

Fix a finite set $S$ of places including all infinite ones.
At each $v\in S$ fix an extension of $|\cdot|_v$ to
$\overline{\mathbb Q}$. Let $U_v$ consist of $n$ independent
algebraic rows $L_i^{(v)}$ whose individual coefficients have
inhomogeneous height at most $H_*\ge1$. Take $0<\xi\le1$,
positive $C_v$, and real $a_{iv}$ with
$$
 \prod_{v\in S}C_v\le\prod_{v\in S}|\det U_v|_v^{1/n},\qquad
 \max_i a_{iv}=s(v),\qquad \sum_{v,i}a_{iv}\le-\xi .
$$
Consider points $x\in K^n$ integral outside $S$ satisfying
$$
 |L_i^{(v)}(x)|_v\le C_v H^*(x)^{a_{iv}}\quad(v\in S,\ 1\le i\le n),
 \qquad H^*(x)\le\max(H_*,n^{2n/\xi}).
$$
A union of
$$
 \xi^{-1}\big((2n)^{O(d)}+O(n\ln\ln(4H_*))\big)
$$
proper $K$-linear spaces covers them. No coefficient degree
bound is needed here.

### 3. Small parameters for twisted heights

At every $v$ take $n$ independent **$K$-linear** rows
$L_i^{(v)}$ of $U_v$. Let their union $\mathcal L$ have
size at most $R$. Take real weights $c_{iv}$ vanishing outside
finitely many places, with $\sum_i c_{iv}=0$ locally and
$\sum_v\max_i c_{iv}\le1$. Put
$$
 \begin{aligned}
 \Delta&=\prod_v|\det U_v|_v,\qquad
 H_0=\prod_v\max_{L_1,\ldots,L_n\in\mathcal L}
                 |\det(L_1,\ldots,L_n)|_v,\\
 H_Q(x)&=\prod_v\max_i\bigl(|L_i^{(v)}(x)|_v Q^{-c_{iv}}\bigr),\\
 y&=H_0^{1/R},\qquad C_0=\max(y,n^{1/\delta}),\qquad 0<\delta\le1 .
 \end{aligned}
$$
The ground-field set
$$
 \bigcup_{1\le Q<C_0}
 \{x\in K^n\mid H_Q(x)\le\Delta^{1/n}Q^{-\delta}\}
$$
is covered by a union of
$$
 \delta^{-1}\big((2n)^{O(d)}+O(\ln\ln(4y))\big)
$$
proper $K$-linear spaces. There is also a separate explicit
upper bound of
$$
 \delta^{-1}\big((90n)^{nd}+3\ln\ln(3y)\big).
 \tag{2}
$$
For any one interval $[A,2A^{1+\delta/2})$ with $A\ge1$,
the corresponding union over the interval costs at most
$(17n)^{nd}$ spaces, even without the restriction $Q<C_0$.

### 4. Lower bounds as the field changes

For arbitrarily large $d$ there are examples in dimension
$n=d-O(d/\ln d)$ requiring $\exp(\Omega(d/\ln d))$
proper spaces in each of the following settings.

* In part 1 one may take zero weights and
  $\mathcal D=(\sqrt n)^n$.
* In part 2 one may take $\xi=1$, $H_*=(d+1)^4$, at most
  $2n$ distinct rows, all over $K$, and retain only points
  with $H^*(x)\le d+1$.
* In part 3 one may take zero weights, $\delta=1$, $R=3n$,
  $y$ polynomially bounded in $d$, and retain only points
  satisfying the inequalities **simultaneously** for all
  $1\le Q\le3/2$.

Except for the fixed-field lower bound in part 1, the implied
constants are absolute.

## What it says

In (1) different bases can maximize at different places.
The weights allow column rescaling, since replacing $x$ by
$\alpha x$ and adding $\ln|\alpha|_v$ to its weight preserves
both the score and the zero sum. The bound contains no
discriminant factor. For small solutions it is polynomial
in $n$ for each fixed field degree. Part 4 excludes a joint
polynomial bound in $n,d$ and the indicated height parameters
even at fixed saving.

## What it does not give

For the twisted problem a space may depend on the point
as well as $Q$. Already with coordinate forms, zero weights,
and $Q=1$, every standard basis vector is a solution.
No single proper space contains them. The result concerns
ground-field points. The lower bounds with varying fields
leave open polynomial dependence on $d$ at fixed $n$.
They do not rule out dependence polynomial in the unrooted
$H_0$ in place of $y$.

## What was on file and what is new

The [[../library/evertse_ferretti_2013_quantitative_subspace/theorem_2_2|small-parameter theorem of Evertse and Ferretti]]
prints the number in (2) with a stronger single-space
quantifier. [[theory/models_computation/growing_burst_arithmetic/L8173_small_twisted_height_full_rank_example/_index|L8173]]
already contradicts that quantifier at $Q=2$. The library
also identifies a defective numerical simplification and
records a separate union argument conditional on a class
estimate. Part 3 proves the **union** bound with the printed
count by a direct partition. It also gives polynomial
dependence on dimension at fixed field degree by (1).
The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/quantitative_scope|rational finite-box calculation]]
concerns a particular choice of forms and weights.

**The search behind "new".** On 2026-12-26 the ledger,
theory, research, and library were searched for projective
and weighted determinant covers, the power $d/(n-1)$,
twisted heights, the printed union count, and cyclotomic
hyperplane bounds. The comparison is internal. It makes
no priority claim.

## Standing

Tier 0, author-recorded. An Astra writer developed the
weighted theorem, applications, and lower bounds. A separate
Astra reader supplied the sharper unweighted counting
argument and the fixed-field sharpness calculation. Other
Astra readers, independent of the working authors and card
author, examined the rounding, selection, local volumes,
small-solution transfers, and cyclotomic construction. The
card author derived these arguments, including the bound
on the rooted height $y$ in part 4, and supplied the
direct partition and numerical bound (2). These readings
confer no independent verification tier.

**Dependency roles.** No earlier claim or quantitative
Subspace Theorem estimate is assumed. Parts 2 and 3 use
part 1 for their polynomial counts. The explicit count
and the lower bounds have separate proofs. The published
statement and its qualifications are comparisons only.

## How to verify

In the [[theory/models_computation/L15446_projective_determinant_cover/_proof|determinant cover]]
check the common rounding and the two orders of conditioning
before counting linear forms. In the [[theory/models_computation/L15446_projective_determinant_cover/small|small ranges]]
check the strict endpoints and the determinant reduction
within an infinite-place class. The [[theory/models_computation/L15446_projective_determinant_cover/lower|lower bounds]]
track the kernel lattice and the simultaneous infinite and
finite tests on the cyclotomic columns. The
[[theory/models_computation/L15446_projective_determinant_cover/evidence/_index|finite checks]]
test rounding and finite-row interpolation.

## Roadmap

The cover and examples are closed at the stated scope.
Whether both logarithms can be omitted for arbitrary
weights with a prefactor polynomial in $n$ at fixed $d$
is not decided here.
