---
name: theory/models_computation/tao_power_rate/L16093_components_of_finite_inverse_height
desc: |
  In the binary and ternary extension, finite height gives
  a linear counting law and atomic fixed probabilities above
  exponent one. The squared-weight law splits over these
  components. On the positive integer diagonal finite height
  is equivalent to escape.
tags: []
sources: []
id: L16093
statement: |
  Use X, K_s, P_g, r_g, R_n, R, m, and c=ln(4/3)/2 of L16092.
  On y=(b,z) put g(y)=v_2(3b+1). Apply S(u)=(3u+1)/2^g(y)
  on both coordinates and keep X_0 where all forward gaps
  are finite. Write z_n for the ternary coordinate of S^n y,
  B_n for the product of r_g over the first n steps, B_0=1.
  Let H(y)=lim_n R(z_n)/B_n. Components consist of points in
  X_0 with forward paths meeting at possibly unequal times.
  The ratios are nondecreasing, H(Sy)=r_(g(y)) H(y),
  and H is bounded below by a positive absolute constant.
  In every component E with H finite, for each product cylinder
  A in X, #{y in E intersect A:H(y)<T}/T tends to m(A)/(2c)
  and the full count is O(T) absolutely. For every s>1,
  Z_s(E)=sum_E H^(-s) is finite and H^(-s)/Z_s(E) on E
  is an extremal K_s^*-fixed probability. For sufficiently
  large absolute a, u=aH-sum_(j>=0) 1/(3 B_j) is positive
  and comparable to H with constants depending only on a,
  and u(Sy)=(3u(y)+1)/2^g(y). Outside countably many such
  parameters per E the values are distinct.
  Let M use independent binary forward gaps of probabilities
  3*4^(-g) and independent ternary Haar input m_3. It is
  K_2^*-fixed. Almost surely H is finite and the error after
  n steps is O_y(exp(-d n)) for absolute d>0, although
  E_M[R(z_n)/B_n]=int R_n^2 dm_3=C n+O(1), where C is the
  positive finite integral over m_3 of the ordered sum of
  r_g R(P_g z) r_h R(P_h z) over distinct admitted gaps.
  There are uncountably many disjoint finite-height components.
  Given the component the
  conditional law of M is almost surely H^(-2)/Z_2(E).
  E_M[1/Z_2(E)]=C, T M(H>T) tends to C/(2c), and M given
  H>T tends weakly to m on X.
  For a positive odd integer b, H(b,b) is finite iff the
  positive shortcut orbit escapes to infinity. In that case
  let D be its positive shortcut component, q(x) the product
  of 3v/(3v+1) over all odd departures v on the orbit from
  x in D, k_D=lim_Y sum_(x in D,x<=Y) q(x)/Y. This limit
  exists, k_D>0 and H(b,b)=c k_D b/q(b). [map: odd return S and
  shortcut T(x)=x/2 on evens, (3x+1)/2 on odds]
status: proved
tier: 0
depends_on: [L13778, L13779, L14028, L14150, L16092]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16093_components_of_finite_inverse_height

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16093_components_of_finite_inverse_height/_proof|_proof]]: Exhaust each component by inverse trees. Control large
increments by a mixed moment, sum the square differences
on almost every tree, and condition on its least vertex.
Evaluate the height on positive orbits by first visits.

[[theory/models_computation/tao_power_rate/L16093_components_of_finite_inverse_height/evidence/_index|evidence/]]: Compare transport under the biased law divided by slope
with all inverse branches. Sum equal and unequal gap
pairs separately, including repeats of a whole period.

***

**The squared-weight fixed probability splits into atomic
laws on countable components. Finite height on the positive
integer diagonal would give an escaping orbit.**

## Statement

Use the inverse branches and density of
[[theory/models_computation/tao_power_rate/L16092_fixed_targets_of_the_inverse_gap_chain/_index|L16092]].
Thus $X=(1+2\mathbb Z_2)\times\mathbb Z_3$, $m$ is product
Haar probability with ternary marginal $m_3$, $r_g=3/2^g$,
$c=\ln(4/3)/2$, and $R(z)=\lim_n R_n(z)$ with $R_n=K_1^n1$.
The kernel $K_s$ sums over the simultaneous inverse branches
$P_g u=(2^g u-1)/3$ with $g\ge1$, $2^g z\equiv1\bmod3$,
and weights $r_g^s$.

For $y=(b,z)$ put $g=g(y)=v_2(3b+1)$ and
$$
 Sy=((3b+1)/2^g,(3z+1)/2^g).
$$
Use $X_0$ where this can be continued forever with finite
gaps. A component is a class of paths meeting at possibly
unequal times. Write $z_n$ for the ternary coordinate of
$S^n y$. Define
$$
 B_n(y)=\prod_{i=0}^{n-1}r_{g(S^i y)},\qquad
 H(y)=\lim_{n\to\infty}\frac{R(z_n)}{B_n(y)},\qquad B_0=1 .
$$
The ratios are nondecreasing. The height has a positive
absolute lower bound, may equal infinity, and satisfies
$H(Sy)=r_g H(y)$.

**Counts on a component of finite height.** On each component $E$
where $H$ is finite, for every product cylinder $A$,
$$
 \lim_{T\to\infty}\frac{\#\{y\in E\cap A:H(y)<T\}}{T}
       =\frac{m(A)}{2c},\qquad
 \#\{y\in E:H(y)<T\}\ll T                                       \tag{1}
$$
with absolute bound. For $s>1$, $Z_s(E)=\sum_{y\in E}H(y)^{-s}$
is finite. The probability of masses $H(y)^{-s}/Z_s(E)$ on
$E$ is extremal among the $K_s^*$-fixed probabilities on $X$.
For all sufficiently large $a$ with an absolute lower cutoff,
$$
 u(y)=aH(y)-\sum_{j\ge0}\frac1{3B_j(y)}\asymp_a H(y),
 \qquad u(Sy)=\frac{3u(y)+1}{2^{g(y)}} .                        \tag{2}
$$
These real values are positive, and on a fixed $E$ they
are distinct for all but countably many such $a$.

**A probability on the components.** Let $M$ have independent
forward binary gaps of masses $3\cdot4^{-g}$ and an independent
ternary Haar coordinate. Put
$$
 A_g(z)=r_g R(P_g z),\qquad
 D_2(z)=\sum_{g\ne h}A_g(z)A_h(z),\qquad C=\int D_2\,dm_3 ,
$$
using ordered admitted pairs, and setting absent terms to
zero. In the integral one can work where $R$ is finite.
Then $0<C<\infty$ and $K_2^*M=M$. For some absolute $d>0$,
$$
 \begin{aligned}
 H(y)&<\infty,\qquad H(y)-R(z_n)/B_n(y)=O_y(e^{-dn})
                                  &&\text{for }M\text{-almost every }y,\\
 \mathbb E_M\!\left[\frac{R(z_n)}{B_n(y)}\right]
     &=\int R_n^2\,dm_3=Cn+O(1).
 \end{aligned}                                                  \tag{3}
$$
There are uncountably many disjoint components of finite
height. Given the component $E=E(y)$, the conditional law
of $M$ is almost surely the above probability at $s=2$.
Furthermore
$$
 \mathbb E_M[1/Z_2(E)]=C,\qquad
 T M\{H>T\}\longrightarrow C/(2c),\qquad
 M(\,\cdot\mid H>T)\Longrightarrow m\quad\text{on } X .           \tag{4}
$$

**Integer diagonal.** For a positive odd integer $b$,
$H(b,b)<\infty$ if and only if the positive shortcut orbit
from $b$ tends to infinity. Here the shortcut $T$ halves
evens and sends odds to $(3x+1)/2$. In case of escape,
let $D$ be its component in all positive integers, including
even starts, and let $q(x)$ be the product of $3v/(3v+1)$
over all odd departures $v$ from $x\in D$. Then
$$
 k_D=\lim_{Y\to\infty}\frac1Y
       \sum_{\substack{x\in D\\x\le Y}}q(x)>0,\qquad
 H(b,b)=c k_D b/q(b).                                           \tag{5}
$$

## What it says

Above exponent one there are uncountably many disjoint
extremal atomic laws. At one the fixed law is unique by
L16092. In (4) the high values under the squared weights
recover the first-power law in the limit. On the positive
diagonal the component masses are proportional to
$(q(x)/x)^s$ in case of escape.

## What it does not give

The positive integer diagonal has $M$-measure zero. No
finite-height component is shown to contain any positive
integer. A real coordinate satisfying (2) need not be an
integer or agree with either local coordinate.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L15312_binary_concentration_and_escape/_index|L15312]]
identifies the positive integer part of a fixed law at
$s=8/7$ and characterizes escape using finite sets.
[[theory/models_computation/tao_power_rate/L15548_nonintegral_sites_of_a_dyadic_lift/_index|L15548]]
analyzes a specific dyadic component assuming its height
is finite. Here (1) concerns every finite-height component,
and (3) and (4) exhibit them with full probability under
a specified law. Formula (5) identifies the normalization
of that height in terms of actual positive visitors.

**The search behind "new".** The comparison covers the
ledger and nearby theory pages for binary concentration,
ternary densities, dyadic lifts, inverse heights, and
fixed probabilities, together with the library index.
It gives no outside priority claim.

## Standing

Recorded at tier 0. The GPT-6 card author read the working
argument on inverse height and derived the count, moment
estimate, decomposition, and diagonal identity. The proof
uses a least-height representative to write the conditional
law directly. The estimates listed below were taken as inputs.
No independent verification record is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.** [[theory/models_computation/tao_power_rate/L16092_fixed_targets_of_the_inverse_gap_chain/_index|L16092]]
supplies the pointwise equation, row bound, counts with
cylinder tests, and first-visit identity.
[[theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_index|L13779]]
supplies the density moments and positivity of $C$.
[[theory/models_computation/tao_power_rate/L14028_joint_tails_of_parent_weights/_index|L14028]]
gives the mixed moment and the bounded remainder in (3).
[[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|L14150]]
gives the elementary reciprocal bound on escaping paths.
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]]
gives tightness of the tilted minimum sites in (5).

## How to verify

In the [[theory/models_computation/tao_power_rate/L16093_components_of_finite_inverse_height/_proof|proof]]
check exhaustion by nested trees, the boundary term in
the square sum, and the component masses after a change
of variables. The [[theory/models_computation/tao_power_rate/L16093_components_of_finite_inverse_height/evidence/_index|finite checks]]
test the bias change and the square identity on trit rows.

## Roadmap

The component laws leave open whether the finite-height
set meets the positive integer diagonal.
