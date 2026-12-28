---
name: theory/models_computation/tao_power_rate/L16202_transport_with_one_pin
desc: |
  Normalized displacements have a uniform concentration bound
  of exponent 1/23 away from zero. At base numerator one a
  single prescribed value on an escaping component with a unit
  witness forces logarithmic power growth of bridge energy.
  A cyclic pin eventually makes transport infeasible.
tags: []
sources: []
id: L16202
statement: |
  On positive integers take c in {-1,1,5,7,17}, d=abs(c), and
  S={x:gcd(x,d)=1}. Start from T_c(2n)=n and T_c(x)=(3x+c)/2
  on odd x. Allow edits only at odd departures, requiring positive
  integer outputs F(x) with F(x) in S iff x in S. Use finitely
  many edits, or for c=1 allow bounded 2F(x)-3x on edited rows
  covered by a finite set and finitely many chains of positive
  integers z with next z' >= 4z/3 and bounded 2z'-3z.
  Components identify F-paths meeting at possibly unequal dates.
  Take bounded real u satisfying u(Fx)=beta(x)u(x), with beta
  one on even x and 3x/(2F(x)) on odd x. Fix real 1<=p<infinity.
  (a) u vanishes on cyclic components. On components escaping
  to infinity, A(x)=product over j>=0 of beta(F^j x) is bounded
  above and away from zero uniformly, and A(x)u(x) is constant
  per component. The natural mean d_p of abs(u)^p exists.
  For a_p=d^p d_p/(2*3^p) and a finite K_p,
  sum_(x<=N) x^(p-1) abs(u(Fx)-u(x))^p = a_p ln N+K_p+o(1).
  (b) For each a_0>0 and 0<eps<1, limsup as X tends to infinity
  of the supremum over abs(a)>=a_0 of the fraction through X
  with abs(u-a)<=eps is O_(F,sup abs(u),a_0)(eps^(1/23)).
  (c) If c=1 and a_p>0 then eventually
  (log_2 N)^(1/500) <= sum over even x<=N of
  abs(u(3x+1)-u(x))^p/x = O(sqrt(log_2 N)).
  The lower bound survives restriction to 2^(M/2-4)<=x<2^(2J+6)
  for J=floor((log_2 N)/10), T=floor((log_2 J)/100),
  M=floor(2^(201T/500)).
  No reference cycle is required. For unedited c=1 a nonzero
  bounded u exists iff an escape exists, and each such u has
  a_p>0. Both conclusions also hold with c=1 edits if
  every escaping component contains a member prime to three.
  (d) For c=1 and one fixed pin u(z)=1 minimize bridge cost
  sum w abs(u(x)-u(y))^p on even x to y=3x+1 with w=1/x,
  over real voltages with transport on retained rows. Either
  retain all transport rows and x<=N for bridges, or retain
  only rows and bridges with both endpoints in [1,N].
  On a cyclic pin component the minimum is eventually infinite
  by infeasibility. If the full component C(z) escapes and
  contains a vertex prime to three, the minimum B_p eventually
  lies between (log_2 N)^(1/500) and O(sqrt(log_2 N)).
  With the same pin and transport, the separate minimum of
  the gradient sum in (a) over retained rows through N, divided
  by ln N, tends to the coefficient in (a) for g=A(z)/A on
  C(z) and zero elsewhere.
  (e) On a feasible finite active quotient take one scalar per
  unforced transport component, normalized at z on its component
  s. Let H map scalars to oriented voltage drops, keeping loops
  of unequal multipliers. B_1=max lambda for H^t I=lambda e_s
  and abs(I)<=w. For p>1, B_p positive finite, p'=p/(p-1),
  B_p^(-1/(p-1))=min sum w^(1-p') abs(I)^p' for H^t I=e_s.
  [map: shortcut T_c with odd edits]
status: proved
tier: 0
depends_on: [L16200, L16201]
created: 2026-12-27T11:50:59Z
updated: 2026-12-27T11:55:10Z
---

# theory/models_computation/tao_power_rate/L16202_transport_with_one_pin

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16202_transport_with_one_pin/_proof|_proof]]: Counting strict records bounds concentration away from zero. On the pinned escaping component this forces positive variance even after clipping the free competitors.

[[theory/models_computation/tao_power_rate/L16202_transport_with_one_pin/evidence/_index|evidence/]]: Check one-pin capacity, gradient energy on four edited chains and
the record split used to bound concentration away from zero.

***

**The values of a bounded normalized displacement cannot
concentrate around a nonzero amplitude. For $c=1$ pinning
one value to one on an escaping component containing some
vertex prime to three forces growing bridge energy, even
with all other transport amplitudes free.**

## Statement

On positive integers take $c\in\{-1,1,5,7,17\}$, $d=|c|$,
and $\mathcal S=\{x\ge1:\gcd(x,d)=1\}$. Start with $T_c(2n)=n$
and $T_c(x)=(3x+c)/2$ for odd $x$. The actual map $F$ may
change finitely many odd departures. All outputs must be
positive integers, with $Fx\in\mathcal S$ exactly when
$x\in\mathcal S$.

For $c=1$ we also allow infinitely many odd edits. Require
$2Fx-3x$ bounded on the edited rows and cover those rows by
a finite set and finitely many sequences of positive integers
with $z_{i+1}\ge4z_i/3$ and bounded $2z_{i+1}-3z_i$.
Two starts are in the same component if their forward
$F$-paths meet, possibly at different times.

A normalized displacement is a bounded real function $u$
satisfying
$$
 u(Fx)=\beta(x)u(x),\qquad
 \beta(x)=
 \begin{cases}
  1&2\mid x,\\
  3x/(2Fx)&2\nmid x.
 \end{cases}
$$
Put $B=\sup_x|u(x)|$ and fix a real $1\le p<\infty$.

**(a) Transport and gradient.** On a component containing a
cycle, $u$ vanishes. On escaping components the product
$$
 A(x)=\prod_{j\ge0}\beta(F^j x)
$$
converges and is bounded above and away from zero by constants
depending only on $F$. There the transport law is equivalent
to constancy of $A(x)u(x)$ on each component. The mean
$d_p=\lim_{X\to\infty}X^{-1}\sum_{x\le X}|u(x)|^p$ exists.
With $a_p=d^p d_p/(2\cdot3^p)$ and a finite constant $K_p$,
$$
 \sum_{x\le N}x^{p-1}|u(Fx)-u(x)|^p
 =a_p\ln N+K_p+o(1).
$$

**(b) Concentration.** For every $a_0>0$ and $0<\varepsilon<1$,
$$
 \limsup_{X\to\infty}\sup_{|a|\ge a_0}\frac1X
 \#\{1\le x\le X:|u(x)-a|\le\varepsilon\}
 \ll_{F,B,a_0}\varepsilon^{1/23}.
$$

**(c) Growth for $c=1$.** If $a_p>0$, then eventually
$$
 (\log_2 N)^{1/500}
 \le\sum_{\substack{1\le x\le N\\2\mid x}}
       \frac{|u(3x+1)-u(x)|^p}{x}
 \ll_{F,B,p}\sqrt{\log_2 N}.
$$
The lower bound still holds on restricting the sum to
$2^{M/2-4}\le x<2^{2J+6}$, where
$J=\lfloor(\log_2 N)/10\rfloor$ and
$T=\lfloor(\log_2 J)/100\rfloor,\quad M=\lfloor2^{201T/500}\rfloor$.

For the unedited ordinary law a nonzero bounded normalized
displacement exists exactly when some orbit escapes, and each
nonzero one has $a_p>0$. The same holds for $c=1$ with edits
if every escaping component has a vertex prime to three.
This includes the two chain constructions in L16200, even with
finitely many linking edits, since an escaping path eventually
leaves those edits and every later odd departure has output
prime to three.

**(d) One pin.** Fix $c=1$, a positive integer $z$ and
$N\ge z$. A bridge runs from an even $x$ to $y=3x+1$ with
weight $w_e=1/x$. Use either cutoff.

* Keep all transport rows and only bridges with $x\le N$.
* Work in $[1,N]$, keeping only transport rows and bridges
  whose two endpoints are inside.

Let $B_p(z,N)$ be the minimum of
$\sum_e w_e|u(x)-u(y)|^p$ with $u(z)=1$ and the transport
equations on retained rows. Allow arbitrary real values,
without a bound on the free amplitudes. Infeasibility gives
$+\infty$.

If the full component $C(z)$ contains a cycle, the constraint
is eventually infeasible. If $C(z)$ escapes and contains a
vertex prime to three, then for either cutoff eventually
$$
 (\log_2 N)^{1/500}\le B_p(z,N)\ll_{F,z,p}\sqrt{\log_2 N}.
$$
The witness need not be $z$ itself. In the latter case put
$g(x)=A(z)/A(x)$ on $C(z)$ and zero elsewhere. With the same
constraints, separately minimize the sum in (a) over retained
transport rows departing through $N$. This minimum divided by
$\ln N$ tends to $d_p(g)/(2\cdot3^p)$, where $d_p(g)$ is the
mean of $|g|^p$.

**(e) Weighted dual.** On a feasible graph keep only retained
transport components meeting a bridge or the pin. On each
component not forced to zero write $u(x)=\alpha_x v_{C_x}$
using its positive transport multipliers. Here $C_x$ denotes
the retained component, $s=C_z$ and $\alpha_z=1$. A forced
zero contributes zero. Write $H$ for the matrix taking the
free component scalars and the pin scalar to the drops
$\alpha_x v_{C_x}-\alpha_y v_{C_y}$. Retain quotient loops
with unequal multipliers. With $e_s$ the pin coordinate vector,
$$
 B_1(z,N)=\max\{\lambda:H^{\mathsf{T}} I=\lambda e_s,\quad
 |I_e|\le w_e\ \text{for every }e\}.
$$
If $p>1$ and $0<B_p(z,N)<\infty$, put $p'=p/(p-1)$. Then
$$
 B_p(z,N)^{-1/(p-1)}
 =\min_{H^{\mathsf{T}}I=e_s}\sum_e w_e^{1-p'}|I_e|^{p'}.
$$

## What it says

Writing $q_x=xu(x)$ gives $q_{2x}=2q_x$ and
$2q_{Fx}=3q_x$ on odd rows. On a single escaping component
one can set $A(x)u(x)=1$ and set $u$ to zero elsewhere.
The coefficient $a_p$ is then comparable to the component
density, with constants depending on the law and $p$.

A cycle of positive basin density gives a zero set for
comparison with a nonzero displacement. Even in its absence,
zero limiting variance at positive $d_p$ would force almost
all values into every neighborhood of a fixed nonzero mean.
Part (b) excludes this. With $B=c=1$, the proof gives a lower
bound for the variance by a positive law-dependent constant
times $d_p^{23\max(1,2/p)}$.

The lower bound in (d) uses the variance within $C(z)$.
Clipping the free voltages can violate transport, but it
leaves the prescribed component unchanged and introduces
only a bounded multiple of $1/x$ error on unedited odd rows.
This suffices for the variance comparison. For the separate
gradient minimum every other component may be set to zero.

## What it does not give

The unit condition matters. Starting at $r_0=11$, let
$r_{i+1}$ be the odd one of $(3r_i\pm1)/2$. Change only the
rows $3r_i\mapsto3r_{i+1}$ in the ordinary law. The component
$\{2^k3r_i:k,i\ge0\}$ has finite reciprocal mass and no bridge
heads. The mode supported there has bounded bridge energy.
No finite observation of feasibility proves escape.


The concentration bound excludes neighborhoods of zero from
its uniformity. A whole cycle basin can carry the value zero.
No separation of rates between binary labels of cycles and
escapes follows. A positive coefficient for the ordinary law
is not established.

## What was on file and what is new

For the ordinary law on an escaping component,
[[theory/models_computation/tao_power_rate/L14316_product_measure_on_components/_index|L14316]]
describes the distribution of the product $A$ by a Hausdorff
measure comparison.
[[theory/models_computation/tao_power_rate/L15460_fourier_decay_of_first_visit_marks/_index|L15460]]
studies Fourier decay of the corresponding marks. Here the
bounds cover edits and allow different constants $A(x)u(x)$
on different components.

The two-pin capacity bound uses witnesses of two distinct
components. Here the unedited part of a stopped path
limits the possible integer predecessors of a prescribed
amplitude. This gives concentration control without a second
component, followed by the bridge bound at every fixed finite
exponent.

**Search scope.** The comparisons here use the repository
ledger and related claim statements. They make no external
priority claim.

## Standing

Proved, tier 0. The argument comes from working notes on
component crossings and normalized displacements. The card
author derived the product bound, the harmonic expansion, the
count with separate height and length thresholds, the
pin variance estimate, the dual and the gradient minimum.
No formal proof or verification record is filed.

A GPT-6.3 Astra reader independent of the source writer and
card author checked the working argument using the common
mean and variance estimates, including the clipping step,
transpose constraint and limit on expanding boxes. The
reader did not replay the numerical examples.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L16200_logarithmic_growth_of_crossings/_index|L16200]]
provides means, the record count, positive component densities
under the unit hypothesis, the variance estimate through
exponent two, and the upper energy bound at every finite
exponent.
[[theory/models_computation/tao_power_rate/L16201_capacity_on_short_scales/_index|L16201]]
provides the variance estimate for larger finite exponents.
The proof uses these estimates for bounded functions with
errors of order $1/x$ along unedited odd rows.

## How to verify

In the [proof](_proof.md) check the count of paths meeting
edits, the last minimizer used to split a record, and the
dependence on the distance of the center from zero. For the
one-pin bound, check the variance on the retained component
and the loop contributions to the transpose. From the
repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16202_transport_with_one_pin/evidence/main.py
~~~

The [finite tests](evidence/_index.md) check record splits,
transport on four edited rays through 127, and energy
computations. They do not verify the infinite product on an ordinary escaping path.

## Roadmap

The concentration estimate leaves
[[theory/spine_potential/L529_no_divergent_orbit/_index|L529, exclusion of escape]]
open. An incompatible upper bound for the bridge energy of
every ordinary normalized displacement would exclude a
nonzero one.
