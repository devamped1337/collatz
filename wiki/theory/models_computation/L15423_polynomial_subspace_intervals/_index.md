---
name: theory/models_computation/L15423_polynomial_subspace_intervals
desc: |
  Conditional polynomial counts of intervals and covering
  spaces for large values of the twisted-height parameter.
  They give polynomial bounds for two fixed systems of
  simultaneous inequalities. The interval locations remain unknown.
tags: []
sources:
- Evertse and Ferretti, A further improvement of the Quantitative Subspace Theorem (2013), Proposition 9.2.
- Evertse and Ferretti, A further improvement of the Quantitative Subspace Theorem (2013), Proposition 12.1.
id: L15423
statement: |
  Assume (H) of L15422 and (M), the upper bound in Evertse and
  Ferretti (2013), Proposition 9.2. For n>=2 use normalized
  absolute values on a number field K. At each v take n
  independent forms over K, at most R distinct in all, with
  finitely supported real weights c_iv of local sums zero and
  sum_v max_i c_iv<=1. Let H_Q be the absolute twisted height,
  the product of local maxima |L_i(x)|_v Q^(-c_iv), extending
  weights by relative local degrees. Let Delta be the product
  of local determinant moduli, H_0 the height of all maximal
  minors of the row list. For 0<delta<=1 and
  Q>=C_0=max(H_0^(1/R),n^(1/delta)), take all algebraic x
  with H_Q(x)<=Delta^(1/n) Q^(-delta). Let T be the smallest
  proper maximizer of w(V)/(n-dim V), where w sums the least
  weights of restricted row bases. Put omega=ln(3R)/delta,
  M=n^7 delta^-2 ln(3R), Lambda=ln(2n omega).
  Parameters admitting a point outside T lie in O(M Lambda/
  ln omega) intervals [A,A^omega), A>=C_0. From one list of
  O(M Lambda/delta) proper spaces defined over K, one member
  contains the entire solution set at each Q.
  For 0<xi<=1 put F=xi^-3 ln(3RD) ln(2n^2 ln(3RD)/xi).
  At finitely many places take independent algebraic rows,
  at most R distinct. With individual coefficient heights
  and degrees <=H_* and D, impose |L_i(x)|_v<=C_v Y^a_iv
  on S-integral x, S including infinity, Y=H(1,x),
  max_i a_iv=s(v), total <=-xi, product of positive C_v
  <=product of |det U_v|_v^(1/n). Above max(H_*,n^(2n/xi))
  O(n^11 F) proper K-spaces cover all such x.
  With whole row heights and degrees <=H_* and D, impose
  |L_i(y)|_v/||y||_v<=|det U_v|_v^(1/n) H(x)^a_iv on all
  K-conjugates y of nonzero algebraic x for a_iv<=0 of
  total -n-xi. At H(x)>=max(H_*^(1/(3RD)),n^(n/xi)),
  O(n^10 F) proper K-defined spaces cover the solutions.
  Exponents are fixed and the count constants are absolute
  and effective.
status: proved
tier: 0
depends_on: [L15422]
created: 2026-12-26T08:27:02Z
updated: 2026-12-26T08:27:02Z
---

# theory/models_computation/L15423_polynomial_subspace_intervals

[[theory/models_computation/_index|..]]

[[theory/models_computation/L15423_polynomial_subspace_intervals/_proof|_proof]]: A strict gap gives a short span of high height. Rank
estimates charged once per form rule out a long sequence
of separated parameters.

[[theory/models_computation/L15423_polynomial_subspace_intervals/evidence/_index|evidence/]]: Enumerate subspaces over four prime fields and test the
Jacobian of four incidence determinants over the integers.

[[theory/models_computation/L15423_polynomial_subspace_intervals/height|height]]: Rank equations isolate the distinguished space with a
nonsingular Jacobian. A mixed determinant forces a short
span outside that space to have large Euclidean height.

[[theory/models_computation/L15423_polynomial_subspace_intervals/inequalities|inequalities]]: A common twist gives the affine and absolute applications.
Their different coefficient hypotheses lead to different
costs for counting conjugate forms.

***

**Polynomially many proper spaces suffice for large solutions
of one fixed system, conditional on two estimates for
algebraic points.**

## Statement

Use the normalized absolute values, $s(v)$, extension powers
$\rho(w/v)$, and heights of [[theory/models_computation/L15422_moving_subspace_scales/_index|L15422]].
Write $H^*(x)=H(1,x)$ and use natural logarithms. Assume
the hyperplane nonvanishing hypothesis (H) there and the
upper product bound (M) below.

### Fixed systems and (M)

Take a number field $K$, $n\ge2$, and, at each place $v$,
an ordered basis of linear forms $L_i^{(v)}$ over $K$ in $n$
variables. Let $U_v$ have these rows and $\mathcal L$ be their
finite union. Put
$$
 \Delta=\prod_v|\det U_v|_v,\qquad
 H_0=\prod_v\max_{L_1,\ldots,L_n\in\mathcal L}
                      |\det(L_1,\ldots,L_n)|_v .
$$
Let the real weights $c_{iv}$ vanish outside finitely many
places. For $Q\ge1$ and $x\in\overline{\mathbb Q}^n$ set
$$
 H_Q(x)=\prod_v\prod_{w\mid v}\max_i
   |L_i^{(v)}(x)|_w Q^{-\rho(w/v)c_{iv}},
$$
taking any finite extension containing $x$. The extension
rule gives the same product in every larger field. It is
invariant under nonzero scaling and the action of
$G_K=\operatorname{Gal}(\overline{\mathbb Q}/K)$, which
permutes the extending places in a normal field.

Let $\lambda_i$ be the infimum of $\lambda$ such that the
algebraic points of $H_Q\le\lambda$ span a space of dimension
at least $i$ over $\overline{\mathbb Q}$. Hypothesis **(M)**,
the upper inequality of [[../library/evertse_ferretti_2013_quantitative_subspace/proposition_9_2|Evertse and Ferretti, Proposition 9.2]],
is that for all these data
$$
 \prod_i\lambda_i\le2^{n(n-1)/2}\Delta Q^{-\sum_{v,i} c_{iv}} .
$$
It allows arbitrary total weight.

### Intervals and spaces

Now fix the system. Suppose $R\ge\#\mathcal L$,
$\sum_i c_{iv}=0$ at each $v$, and
$\sum_v\theta_v\le1$ for $\theta_v=\max_i c_{iv}$.
For a linear space $V$ over $\overline{\mathbb Q}$ define
$w_v(V)$ as the minimum sum of weights on a selection of
rows restricting to a basis of $V^*$. Put $w(V)=\sum_v w_v(V)$.
Take a proper space $T$ maximizing
$w(V)/(n-\dim V)$, choosing one of smallest dimension.
It is unique and defined over $K$.

For $0<\delta\le1$ write
$$
 \begin{aligned}
 \mathcal X(Q)&=\{x\in\overline{\mathbb Q}^n\mid
                   H_Q(x)\le\Delta^{1/n}Q^{-\delta}\},\\
 C_0&=\max(H_0^{1/R},n^{1/\delta}),\qquad
 \omega=\delta^{-1}\ln(3R),\\
 M&=n^7\delta^{-2}\ln(3R),\qquad
 \Lambda=\ln(2n\delta^{-1}\ln(3R)).
 \end{aligned}
$$
Then the real $Q\ge C_0$ with $\mathcal X(Q)\not\subseteq T$
are covered by $O(M\Lambda/\ln\omega)$ intervals
$[A,A^\omega)$ with $A\ge C_0$. There is a list of
$O(M\Lambda/\delta)$ proper linear spaces defined over $K$
such that **one member contains the whole of $\mathcal X(Q)$**
for each $Q\ge C_0$. The member may depend on $Q$.
The constants here and below are absolute and effective.

### Two applications to simultaneous inequalities

Fix a finite set $S$ of places of $K$. At each $v\in S$
choose a fixed extension of $|\cdot|_v$ to $\overline{\mathbb Q}$.
Here the $n$ independent rows of $U_v$ may be algebraic
over $K$, with at most $R$ distinct rows in all. Put
$$
 A_v=|\det U_v|_v^{1/n},\qquad
 \Lambda_D=\ln(2n^2\xi^{-1}\ln(3RD))
$$
for $D,H_*\ge1$ and $0<\xi\le1$. In each system the exponents
$a_{iv}$ are fixed.

**Affine.** Include every infinite place in $S$. Each
individual coefficient has inhomogeneous height at most
$H_*$ and degree over $K$ at most $D$. Suppose $C_v>0$,
$\prod_{v\in S} C_v\le\prod_{v\in S} A_v$,
$\max_i a_{iv}=s(v)$, and $\sum_{v,i}a_{iv}\le-\xi$.
Take $x\in K^n$ integral outside $S$ satisfying
$$
 |L_i^{(v)}(x)|_v\le C_v H^*(x)^{a_{iv}}\quad(v\in S,\ 1\le i\le n).
$$
Those with $H^*(x)>\max(H_*,n^{2n/\xi})$ lie in a union of
$O(n^{11}\xi^{-3}\ln(3RD)\Lambda_D)$ proper $K$-linear
spaces.

**Absolute.** Here $S$ can omit infinite places.
Each **whole row** has inhomogeneous height at most $H_*$
and generates an extension of $K$ of degree at most $D$.
Take $a_{iv}\le0$ of total $-n-\xi$. Require for
$x\in\overline{\mathbb Q}^n\setminus\{0\}$
$$
 \frac{|L_i^{(v)}(\sigma x)|_v}{\max_j|(\sigma x)_j|_v}
       \le A_v H(x)^{a_{iv}}
 \quad(v\in S,\ 1\le i\le n,\ \sigma\in G_K).
$$
Those with $H(x)\ge\max(H_*^{1/(3RD)},n^{n/\xi})$ lie in
a union of $O(n^{10}\xi^{-3}\ln(3RD)\Lambda_D)$ proper
linear spaces over $\overline{\mathbb Q}$ defined over $K$.

## What it says

The number of spaces grows polynomially in dimension at
fixed saving and logarithmically in the form count up to
a further logarithm. No separate power of the field degree
or number of places occurs. In the absolute application
each conjugacy orbit fits in one space at its parameter.
This allows descent to $K$ without multiplying the count.

## What it does not give

The estimate gives no location for the last exceptional
interval and no cutoff for points in $T$. Changing the forms
or exponents changes the system. A reduction of one
multiplicative inequality to many simultaneous systems can
cost additional factors. The count gives no uniform bound
for that reduction or for varying orbit data.

## What was on file and what is new

The cutoff, exceptional space, and interval width match
[[../library/evertse_ferretti_2013_quantitative_subspace/theorem_2_3|Evertse and Ferretti's Theorem 2.3]].
The counts there and in the [[../library/evertse_ferretti_2013_quantitative_subspace/theorem_2_1|large-parameter list theorem]]
include $4^n$. The absolute application keeps the threshold
and all-conjugate premise of [[../library/evertse_ferretti_2013_quantitative_subspace/theorem_3_1|their Theorem 3.1]].
For instance, [[theory/g0_cycles/L13500_fast_height_crossing_count/_index|L13500]]
uses a count of that kind with a fixed excess. No such
application is assumed here. The polynomial count comes
from using products of maximal minors, grouping conditions
by form, and treating $S+T$ directly for a short span $S$.
A separate rank calculation bounds the height of $T$.

**The search behind "new".** On 2026-12-26 the ledger,
theory, research, and library were searched for twisted
heights, polynomial Subspace Theorem counts, successive
infima, Grassmannians, and the $n^7\delta^{-2}$ dependence.
This is a comparison with the material on file, with no
external priority claim.

## Standing

Tier 0, author-recorded. An Astra writer developed the
interval estimate and applications in working text.
Different Astra readers, independent of the writer and
card author, examined the mixed determinant, column
reduction, rank and interval counts, and the two transfers.
The card author derived the argument here, including the
scalar approximation and both transfers, and supplied the
tangent and elimination proof for the height of $T$. A
separate Astra reader checked this height argument. The
sharper published height bound is unnecessary. These
readings confer no independent verification tier.

**Dependency roles.** [[theory/models_computation/L15422_moving_subspace_scales/_index|L15422]]
supplies the height conventions, (H), and the
[[theory/models_computation/L15422_moving_subspace_scales/minors|minor basis and separated-system obstruction]]
with $m$ blocks of dimension $n$ and a finite distinguished
place. (H) uses [[../library/evertse_ferretti_2013_quantitative_subspace/proposition_12_1|Proposition 12.1]]
for the last columns. (M) uses
[[../library/evertse_ferretti_2013_quantitative_subspace/proposition_9_2|Proposition 9.2]]
at parameter $Q$ in dimension $n$ and at $e$ in dimensions
$2\le t\le n$ for the triangular approximations. Both
published statements were checked against the journal.
Neither source proof was verified. All three conclusions
are conditional on these hypotheses.

## How to verify

Check the [[theory/models_computation/L15423_polynomial_subspace_intervals/height|exceptional-space height argument]]
first, including the case $S+T$ is the whole space. In the
[[theory/models_computation/L15423_polynomial_subspace_intervals/_proof|interval proof]]
check the pivot order, extension powers, and the one rank
charge per form. In the [[theory/models_computation/L15423_polynomial_subspace_intervals/inequalities|applications]]
track the difference between coefficient and row degrees.
The [[theory/models_computation/L15423_polynomial_subspace_intervals/evidence/_index|finite tests]]
check the incidence and tangent calculations on a family
of flags.

## Roadmap

The conditional bounds are closed for fixed systems.
