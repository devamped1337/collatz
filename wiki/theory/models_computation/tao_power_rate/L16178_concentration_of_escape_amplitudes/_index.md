---
name: theory/models_computation/tao_power_rate/L16178_concentration_of_escape_amplitudes
desc: |
  Bounded normalized displacements have a power bound on
  concentration away from zero. For base numerator one a
  positive gradient coefficient forces growing bridge energy
  without a reference cycle. Existence of an ordinary escape
  remains open.
tags: []
sources: []
id: L16178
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
  (b) For each a_0>0, uniformly over abs(a)>=a_0 and 0<eps<1,
  the upper natural density of abs(u-a)<=eps is
  O_(F,sup abs(u),a_0)(eps^(1/32768)).
  (c) If c=1 and a_p>0 then eventually
  exp(10^(-10)(ln ln ln N)^2) <= sum over even x<=N of
  abs(u(3x+1)-u(x))^p/x = O(sqrt(log_2 N)).
  The lower bound survives restriction to 2^(M/2-4)<=x<2^(2J+6)
  for J=floor((log_2 N)/10), M=floor(exp(10^(-9)(ln ln J)^2)).
  No reference cycle is required. For unedited c=1 a nonzero
  bounded u exists iff an escape exists, and each such u has
  a_p>0. This last assertion also holds with c=1 edits if
  every escaping component contains a member prime to three.
  [map: shortcut T_c with odd edits]
status: proved
tier: 0
depends_on: [L16176, L16177]
created: 2026-12-27T10:47:04Z
updated: 2026-12-27T10:55:41Z
---

# theory/models_computation/tao_power_rate/L16178_concentration_of_escape_amplitudes

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16178_concentration_of_escape_amplitudes/_proof|_proof]]: Products of the height ratios parametrize bounded displacements on escaping components. Counting strict records bounds the mass in small intervals away from zero and forces positive variance when the gradient coefficient is positive.

[[theory/models_computation/tao_power_rate/L16178_concentration_of_escape_amplitudes/evidence/_index|evidence/]]: Check critical gradient energy on four edited chains and
the record split used to bound concentration away from zero.

***

**The values of a bounded normalized displacement cannot
concentrate around a nonzero amplitude. For $c=1$ this forces
growth of the bridge energy whenever the logarithmic gradient
coefficient is positive, even without a cycle.**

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

**(b) Concentration.** For every $a_0>0$, uniformly over
$|a|\ge a_0$ and $0<\varepsilon<1$,
$$
 \limsup_{X\to\infty}\frac1X
 \#\{1\le x\le X:|u(x)-a|\le\varepsilon\}
 \ll_{F,B,a_0}\varepsilon^{1/32768}.
$$

**(c) Growth for $c=1$.** If $a_p>0$, then eventually
$$
 \exp(10^{-10}(\ln\ln\ln N)^2)
 \le\sum_{\substack{1\le x\le N\\2\mid x}}
       \frac{|u(3x+1)-u(x)|^p}{x}
 \ll_{F,B,p}\sqrt{\log_2 N}.
$$
The lower bound still holds on restricting the sum to
$2^{M/2-4}\le x<2^{2J+6}$, where
$J=\lfloor(\log_2 N)/10\rfloor$ and
$M=\lfloor\exp(10^{-9}(\ln\ln J)^2)\rfloor$.

For the unedited ordinary law a nonzero bounded normalized
displacement exists exactly when some orbit escapes, and each
nonzero one has $a_p>0$. The same holds for $c=1$ with edits
if every escaping component has a vertex prime to three.
This includes the two chain constructions in L16176, even with
finitely many linking edits, since an escaping path eventually
leaves those edits and every later odd departure has output
prime to three.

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
times $d_p^{32768\max(1,2/p)}$.

## What it does not give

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

The cut and capacity estimates require witnesses of two
distinct components. Here the unedited part of a stopped path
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
count using two record thresholds, and the positive variance
implication. No formal proof or verification record is filed.

A GPT-6.3 Astra reader independent of the source writer and
card author checked the argument in the working text. This
reading does not certify the rewritten proof or the numerical
tables.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L16176_growth_of_component_crossings/_index|L16176]]
provides means, the record count, positive component densities
under the unit hypothesis, the variance estimate through
exponent two, and the upper energy bound at every finite
exponent.
[[theory/models_computation/tao_power_rate/L16177_capacity_at_finite_exponents/_index|L16177]]
provides the variance estimate for larger finite exponents.
The proof uses these estimates for bounded functions with
errors of order $1/x$ along unedited odd rows.

## How to verify

In the [proof](_proof.md) check the count of paths meeting
edits, the last minimizer used to split a record, and the
dependence on the distance of the center from zero. From
the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16178_concentration_of_escape_amplitudes/evidence/main.py
~~~

The [finite tests](evidence/_index.md) check record splits,
transport on edited rays, and energy computations. They do
not verify the infinite product on an ordinary escaping path.

## Roadmap

The concentration estimate leaves
[[theory/spine_potential/L529_no_divergent_orbit/_index|L529, exclusion of escape]]
open. An incompatible upper bound for the bridge energy of
every ordinary normalized displacement would exclude a
nonzero one.
