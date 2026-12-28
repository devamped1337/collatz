---
name: theory/models_computation/tao_power_rate/L15557_cost_of_crossing_a_cutoff
desc: |
  Between separate components the least logarithmically averaged
  first norm of the cutoff error is 2 ln 3 / ln(4/3) for currents
  with a scaled p moment on each octave, p greater than one.
  The same bound is attained after subpolynomial averaging in
  the site label. Deleting one edge gives a separated example.
tags: []
sources: []
id: L15557
statement: |
  Use T(2n)=n and T(2n+1)=3n+2 on positive integers. Fix positive
  m,v. On the full graph, or for (m,v)=(5,1) after deleting 5->8,
  use real currents j on x->Tx, zero on a deleted edge, satisfying
  j(y)-sum_(Tx=y) j(x)=b(y) everywhere for b=delta_m-delta_v.
  Require sup_(X>=1) X^(-1) sum_(X<x<=2X) |X j(x)|^p finite
  for some p>1. Let R_X be the same divergence for j 1_(x<=X)
  minus b, extended by zero to the other integers. Fix any
  measurable positive integer H_X with ln H_X=o(ln X).
  Set S_X(y)=sum_(0<=h<H_X) R_X(y-h)/H_X. Over these currents
  the minimum of liminf_(Y->infinity) (1/ln Y) integral_1^Y
  sum_(y in Z) |S_X(y)| dX/X is zero if m,v are in one weak
  component and 2 ln 3 / ln(4/3) otherwise. The same current
  attains this value as a limit for every such H. For distinct
  components use the diffuse current of L15556, without its
  optional Subspace Theorem clause. For H_X=1 the sparse current
  of L15556 has sum_y |R_X(y)| tending to two in that case.
  [map: positive shortcut T]
status: proved
tier: 0
depends_on: [L14135, L15556]
created: 2026-12-26T11:48:49Z
updated: 2026-12-26T11:48:49Z
---

# theory/models_computation/tao_power_rate/L15557_cost_of_crossing_a_cutoff

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15557_cost_of_crossing_a_cutoff/_proof|_proof]]: A logarithmic average of a signed current puts equal weight on
the two parities. A truncated logarithm determines that weight.
Test the cutoff error by a component sign times a height sign,
and use coalescence to handle short translates.

[[theory/models_computation/tao_power_rate/L15557_cost_of_crossing_a_cutoff/evidence/_index|evidence/]]: Check the first-norm contraction and the signed crossing
integral exactly on finite paths after deleting the arrow
out of five. Check the mean square of parity averages on
complete blocks.

***

**A strict saving below $2\ln 3/\ln(4/3)$ for a single admissible
current between $m$ and one would force $m$ to visit one.**

## Statement

Take $T(2n)=n$, $T(2n+1)=3n+2$ on positive integers. Fix $m,v>0$
integral. Use the whole graph or, for $(m,v)=(5,1)$, the graph
with the arrow $5\to8$ deleted. Connectivity ignores direction.
A current $j(x)$ assigns a real number to each arrow $x\to Tx$,
zero on a deleted arrow. Require
$$
 \partial j(y)=j(y)-\sum_{Tx=y}j(x)=b(y),\qquad
 b=\delta_m-\delta_v,
$$
and, for some $p>1$,
$$
 \sup_{X\ge1}\frac1X\sum_{X<x\le2X}|Xj(x)|^p<\infty .             \tag{1}
$$
Set $R_X=\partial(j\,1_{x\le X})-b$, extended by zero to
$\mathbb Z$. For any measurable positive integer function $H_X$
with $\ln H_X=o(\ln X)$, including $H_X=1$, put
$$
 S_X(y)=\frac1{H_X}\sum_{0\le h<H_X}R_X(y-h),\qquad
 C_Y(j)=\frac1{\ln Y}\int_1^Y\sum_{y\in\mathbb Z}|S_X(y)|\frac{dX}X .
$$
Then
$$
 \min_j\liminf_{Y\to\infty}C_Y(j)=
 \begin{cases}
  0 & \text{in one component},\\
  \ln 3/\kappa & \text{in distinct components},
 \end{cases}
 \qquad \kappa=\tfrac12\ln(4/3).
$$
One current attains the value as a limit for all these $H$.
In distinct components take the diffuse construction of
[[theory/models_computation/tao_power_rate/L15556_ordered_series_of_signed_currents/_index|L15556]].
In the same case its sparse comparison gives $\|R_X\|_1\to2$
without (1).

## What it says

On the full graph two starts are connected exactly when their
orbits meet, allowing different dates. Indeed meeting is an
equivalence relation containing every edge, and a meeting gives a
path. The orbit of one cycles through one and two. In the deleted
example, visiting five is constant across every surviving edge
and separates five from one.

The norm counts the absolute mass left at each site after signed
contributions have been combined and averaged. The sharper price
under (1) comes from the absolute logarithmic lengths of both
kinds of edge. Membership in every $\ell^p$ for $p>1$ and ordinary
convergence on every residue class still allow the smaller price
two before averaging in the site label.

## What it does not give

The lower bound is on a logarithmic average. It gives no such
pointwise lower bound at each cutoff. The construction gives no
strict saving for an arbitrary prescribed start against one.

## What was on file and what is new

[[theory/g2_divergence/L14500_critical_current_nonattainment/_index|L14500]]
optimizes a weighted quadratic cost on edges for prescribed
imbalance. Its leading coefficient need not be attained by a
global current. [[theory/models_computation/tao_power_rate/L14322_squared_cost_of_progression_currents/_index|L14322]]
charges the square of a positive part for nonnegative currents.
Here the cost uses the first norm of a signed residual and the
minimum is attained even with averaging in the site label.

**The search behind "new".** On 2026-12-26 the ledger, theory,
research, and library pages were searched for signed currents,
flows, dipoles, crossing costs, cutoff residuals, $Dg(y)$,
$\partial j$, and forms of $\ln 3/\kappa$. The search found neither
this optimum nor the averaging assertion there. No outside
literature search or claim of priority is made.

## Standing

Recorded at tier 0. An Astra writer supplied the crossing argument
in working notes. A second Astra reader independent of the writer
and the card author read the full argument. The author read and
derived the proof, using averages of finitely many parity bits for
the parity limit. No independent verification record is filed.

**Dependency roles.** [[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
at count offset zero bounds disagreements after a positive
translation. The lower bound at $H_X=1$ uses no such estimate.
[[theory/models_computation/tao_power_rate/L15556_ordered_series_of_signed_currents/_index|L15556]] supplies the two positive incoming
currents and the sparse comparison. Only the existence, signs,
divergences, and octave bounds for the positive currents enter
attainment. Both inputs are used at tier 0. Their statements
and the indicated construction were read. The underlying
coalescence and strict arrival estimates are taken as inputs.

## How to verify

In the [[theory/models_computation/tao_power_rate/L15557_cost_of_crossing_a_cutoff/_proof|proof]] check the sign of the
logarithmic increment, the two values of the separating test,
and the estimate for each translation before averaging.
The [[theory/models_computation/tao_power_rate/L15557_cost_of_crossing_a_cutoff/evidence/_index|finite checks]] compare
the two ways of counting crossings, including the deletion.

## Roadmap

For a prescribed pair $(m,1)$ a current of smaller lower limit
would prove a meeting. The cancellation tests in L15556 alone
cannot provide that saving on the deleted graph.
