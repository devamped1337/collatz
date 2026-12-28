---
name: theory/models_computation/tao_power_rate/L16093_components_of_finite_inverse_height/_proof
desc: |
  Exhaust each component by inverse trees. Control large
  increments by a mixed moment, sum the square differences
  on almost every tree, and condition on its least vertex.
  Evaluate the height on positive orbits by first visits.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16093_components_of_finite_inverse_height/_proof

***

We prove the [[theory/models_computation/tao_power_rate/L16093_components_of_finite_inverse_height/_index|component and height laws]]
using the pointwise formulas of
[[theory/models_computation/tao_power_rate/L16092_fixed_targets_of_the_inverse_gap_chain/_index|L16092]].
Only Sections 3 through 5 need the auxiliary law $M$.

## 1. Scaling and the count

The branch $P_g$ sends odd binary inputs bijectively onto
the odd class with $v_2(3b+1)=g$, of Haar mass $2^{-g}$.
Consequently a finite forward gap list of total $h$ fixes
one odd class modulo $2^{h+1}$. Infinite lists code $X_0$
on the binary side by nested cylinders, in both directions
measurably. On $X_0$ the simultaneous $P_g$ give precisely
the preimages under $S$. Components are countable, as one
can go forward for any finite time and then take a finite
inverse list.

Fix $x\in X_0$, write $x_n=S^nx$ and $g_n=g(x_{n-1})$
for $n\ge1$, and abbreviate $B_n=B_n(x)$. The trit $z_n$
is a unit for $n\ge1$. By the pointwise harmonic identity,
$$
 \frac{R(z_n)}{B_n}
   =\frac{R(z_{n-1})}{B_{n-1}}
    +\frac1{B_n}\sum_{h\ne g_n}A_h(z_n).                       \tag{6}
$$
The equality uses extended nonnegative sums. Two gaps among
one through six at a unit leave units, since two has order
six modulo nine. At least one differs from $g_n$, so by
the unit lower bound of L16092 there is an absolute $d_0>0$
such that
$$
                 H(x)\ge d_0\sum_{n\ge1}B_n^{-1}
                        \ge 2d_0/3.                            \tag{7}
$$
Thus the increasing limit exists and is positive. Shifting
the start gives $H(Sx)=r_{g(x)}H(x)$. Finiteness is constant
on a component.

Now take $H(x)<\infty$ and let $E$ be its component.
There is no repetition on any forward path there, since a
period would have product one by scaling, impossible for
positive length. In the inverse tree of a fixed vertex,
including that vertex, different lists give different
points. Equal endpoints would either give two forward
histories of the same length or a repetition. Put
$$
 \lambda(y)=R(z(y))/H(y),\qquad y\in E ,
$$
where $z(y)$ is the ternary coordinate. Then
$0\le\lambda\le1$, $\lambda(x_n)\uparrow1$ by definition,
and $\sum_{Su=y}\lambda(u)=\lambda(y)$ by scaling.

In the inverse tree of $y$ a list of weight $w_G$ gives
height $H(y)/w_G$. By L16092 (1) with the indicator of a
product cylinder $A$, the tree count below $T$ in $A$
divided by $T$ tends to $m(A)\lambda(y)/(2c)$ and is
bounded by
$$
                     C_1(\lambda(y)+1/H(y)).                   \tag{8}
$$
The trees of $x_n$ increase to $E$. For $n\ge1$, (8)
is bounded absolutely by the unit lower bound and
$\lambda\le1$. This proves the uniform count bound.
For the asymptotic, the difference from the preceding tree
consists of $x_n$ and the trees of $u$ with $Su=x_n$ and
$u\ne x_{n-1}$. Their $\lambda$ terms sum to
$\lambda(x_n)-\lambda(x_{n-1})$. Their $1/H(u)$ terms sum
to at most $3/H(x_n)$ since $\sum_g r_g=3$. The singleton
costs at most $1/H(x_n)$ after normalization. All these
bounds are summable by (7) and $H(x_n)=B_n H(x)$.
We may therefore exhaust the component uniformly in $T$,
proving (1).

## 2. Atomic fixed laws and real coordinates

The lower bound (7) and the linear count prove convergence
of $Z_s(E)$ for $s>1$ by dyadic summation. For each $u\in E$
the mass $H(u)^{-s}$ equals $r_{g(u)}^s H(Su)^{-s}$.
All admitted preimages stay in $E$, proving the fixed law.
Any fixed probability supported on $E$ must satisfy the
same ratios by testing singletons, so normalization forces
this one. In a nontrivial convex decomposition into fixed
probabilities both would be supported on $E$. This proves
extremality.

Write $L(y)=\sum_{j\ge0}1/(3B_j(y))$. By (7),
$L(y)\le C_2 H(y)$ and
$L(y)=1/3+L(Sy)/r_{g(y)}$. For $a>C_2+1$ these identities
and scaling give (2). At different heights, equality of
two real values excludes only one parameter. At equal
heights take a common future. The two products to it must
agree, so the numbers of gaps and their total durations
agree by prime factorization. Equality of the real values
would force equality of the affine offsets. At a fixed
duration $h$ and gap count $k$ the numerator of the offset
in reverse gap order is $\sum_{i=1}^k3^{i-1}2^{h-h_i}$,
with $h_i$ the partial durations. Subtract $3^{k-1}$
and read the last gap by the valuation at two if $k>1$.
Divide by that power of two and repeat. The duration fixes
the first gap. Thus the inverse lists from the common
future coincide, giving the same vertex. Countability
of $E$ proves the parameter assertion.

## 3. A large expectation and a finite limit

On the domain of an admitted branch and for any Borel
subset $F$ of it,
$$
                      M(P_g F)=r_g^2 M(F).                     \tag{9}
$$
Indeed the independent first gap has mass $3\cdot4^{-g}$,
and the ternary branch expands Haar measure by three.
The images partition $X_0$, giving $K_2^*M=M$.

A fixed forward list of length $n$ and product $B$ has
probability $B^2/3^n$. Given the list, $z_n$ is uniform
on its one trit cylinder of depth $n$, by (5) in the
[[theory/models_computation/tao_power_rate/L16092_fixed_targets_of_the_inverse_gap_chain/_proof|proof of L16092]]
with the gaps reversed. Thus the law of $z_n$ weighted
by $1/B_n$ has density $R_n$. The same argument restricted
to $g_n=g$ gives density $L_g R_{n-1}$, where
$L_g f(z)=r_g f(P_g z)$ on the domain and zero elsewhere.
Since $R_n$ is the depth-$n$ cylinder average of $R$,
$$
              \mathbb E_M[R(z_n)/B_n]
                  =\int R_n R\,dm_3=\int R_n^2\,dm_3 .
$$

Write $A=\sum_{h\ge2}A_h$ and $B=A_1$ for the two functions
of [[theory/models_computation/tao_power_rate/L14028_joint_tails_of_parent_weights/_index|L14028]].
For $h>g$, the pair product $A_g(z)A_h(z)$ equals
$4^{1-g}(A_1 A_{h-g+1})(2^{g-1}z)$, including the domains.
Consequently
$$
 D_2(z)=2\sum_{g\ge1}4^{1-g}(BA)(2^{g-1}z),\qquad
 C=\frac83\int BA\,dm_3 .                                     \tag{10}
$$
Here multiplication by two preserves ternary Haar. This
identifies the coefficient in the $Cn+O(1)$ estimate of
L14028 with the positive finite constant of
[[theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_index|L13779 (a)]].
Moreover $D_2$ lies in $L^{1+\epsilon}(m_3)$ for some
$\epsilon>0$. Indeed L14028 gives
$\int BA(1+R)^\xi\,dm_3<\infty$ for some $\xi>0$.
Use $BA\le R^2$, $2\epsilon\le\xi$, and the triangle
inequality in (10). Reduce $\epsilon<1$ so $R$ also
lies in this space by L13779 (b).

Take $0<\delta<\ln3-(4/3)\ln2$, the latter being the
mean log factor under $M$. By the exponential moments
of the gaps near zero, $M\{B_n<e^{\delta n}\}$ decreases
exponentially. Otherwise the reversed list itself forces
$R_n(z_n)\ge e^{\delta n}$. The expected last term of (6)
restricted to $B_n\ge e^{\delta n}$ is thus bounded by
$$
 \int_{\{R_n\ge e^{\delta n}\}}
       \sum_{g\ne h}(L_g R_{n-1})A_h\,dm_3
 \ll \int_{\{R_n\ge e^{\delta n}\}}(3R+D_2)\,dm_3 .
$$
The first bound drops the product restriction after imposing
the cylinder test. The second uses $R_{n-1}\ll1+R$ from
L16092 and $\sum_g r_g=3$. The domain has measure at most
$e^{-\delta n}$ since $\int R_n\,dm_3=1$. Hölder gives
exponential decay. Markov's inequality at $e^{-dn}$ for
sufficiently small $d>0$ now gives summable probabilities
of a larger increment, including the discarded events.
Almost surely every $R(z_j)$ is finite by absolute continuity
and eventually the increments are at most $e^{-dn}$. Summing
the tail proves (3).

## 4. The square identity and conditioning

For $M$-almost every $x$ we claim
$$
                 \sum_{y\in E(x)}D_2(z(y))H(y)^{-2}=1.          \tag{11}
$$
In a finite-height tree the summand equals
$\lambda(y)^2-\sum_{Su=y}\lambda(u)^2$. To telescope,
fix $1<p<2$. For a Haar ternary root $z$, integration over
the cylinders in L16092, proof (5), gives
$$
 \int\sum_{|G|=n} (w_G R(z_G))^p\,dm_3
   =\left(\frac{3^{p-1}}{2^p-1}\right)^n\int R^p\,dm_3 ,
$$
summing over admitted lists. The base is
$\sum_g r_g^p/3$, strictly convex in $p$ and equal to
one at both endpoints. Hence the integrals are summable
by L13779 (b). For almost every root the supremum of
$w_G R(z_G)$ at depth $n$ tends to zero. This applies
simultaneously at all $z_j$ almost surely by Section 3.
In the tree rooted at $x_j$ the sum of $\lambda$ on each
generation is $\lambda(x_j)$. Its sum of squares is at
most this times the supremum of $w_G R(z_G)/H(x_j)$,
which tends to zero. Telescoping thus gives
$\lambda(x_j)^2$ for the whole tree. Increase $j$ to get
(11).

Here is an explicit choice of the variable on which we
condition. On the full-measure set of finite height choose
the least-height vertex in each component, breaking ties
lexicographically by interlaced binary and ternary digits.
The minimum exists with finite multiplicity by (1). The
selector is Borel since comparison with each of the
countably many $P_G S^n x$ on its domain is Borel.
Write $F$ for the Borel set of selected vertices.

Enumerate each component from $v\in F$ by the maps
$v\mapsto y=P_G S^n v$, retaining the first description
of each vertex in a fixed enumeration. Split each domain
further by the list of the first $n$ forward gaps of $v$.
On each resulting Borel piece this is an injective map
with Borel inverse given by the two fixed lists in reverse
composition. Its image is Borel by that inverse and its
domain tests. By (9) the factor for $M$ on this piece is
$$
                 w_G^2/B_n(v)^2=H(v)^2/H(y)^2.
$$
The images partition the finite-height set, since a vertex
belongs to just one selected component. Thus for nonnegative
Borel $f$,
$$
 \int f\,dM=\int_F H(v)^2\sum_{y\in E(v)}H(y)^{-2}f(y)\,dM(v).
$$
Taking tests of the selector alone gives its law
$H(v)^2 Z_2(E(v))\,dM(v)$ on $F$. Dividing the component
sum by $Z_2$ proves the conditional law. The measure $M$
is nonatomic and the components are countable, so there
must be uncountably many of them.

## 5. The high values

The conditional expectation of $D_2$ is $1/Z_2(E)$ almost
surely by (11). Its integral under $M$ is $C$, giving the
first identity of (4).

For a cylinder $A$ let $N_A(u)$ count the members of
$E\cap A$ with height at most $u$. Squeezing between the
strict counts at $u$ and $(1+\epsilon)u$ gives the limit
and bound of (1) with this convention. Then
$$
 T\sum_{\substack{y\in E\cap A\\H(y)>T}} H(y)^{-2}
 =2T\int_T^\infty N_A(u)u^{-3}\,du-N_A(T)/T
 \ \longrightarrow\ m(A)/(2c).
$$
Indeed substitute $u=Tv$ and dominate by the linear bound.
The left side is bounded absolutely. Divide by $Z_2(E)$
and integrate using the conditional law and the finite
expectation just proved. Taking $A=X$ gives the tail
constant and dividing gives the conditional limit on each
cylinder. Uniform approximation gives weak convergence.

## 6. The integer diagonal

A positive trajectory either repeats or eventually leaves
every finite set. All odd returns from a diagonal point
stay on the diagonal. If the trajectory repeats, a full
odd lap has forward product below one since its additive
offset is positive. The $B_n$ then tend to zero, and the
unit lower bound on $R(z_n)$ for $n\ge1$ forces infinite
height.

Suppose instead that $b$ escapes. Its component $D$ consists
entirely of escaping starts. By the elementary reciprocal
bound of [[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|L14150]],
$q(x)$ exists and is uniformly bounded below by a positive
constant on $D$. Let $v$ be an odd site on the path and
write $k_v$ for the mean of $q$ over its visitors, divided
by the cutoff on all starts. On such starts $q(x)=D_x q(v)$
where $D_x$ is the first-visit mark of L16092 (3). Thus
the mean exists, and since $v$ is nonperiodic,
$$
               k_v=q(v)\int D_x\,d\mu_v,\qquad
               R(v)=c v k_v/q(v).
$$
For $v=S^n b$ in ordinary odd notation, the product along
the path gives $B_n=v q(b)/(b q(v))$. Hence
$R(v)/B_n=c b k_v/q(b)$.

The visitor sets for these $v$ increase to $D$. To pass
to means use [[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (a)]].
For any $\epsilon>0$, apart from upper density at most
$\epsilon$, the sites minimizing $2^{i/128}T^i x$ lie
in a fixed finite set. Those of these sites in $D$ all
reach $S^n b$ for every sufficiently large $n$. Thus
the upper density of the omitted part of $D$ is at most
$\epsilon$ for all such $n$. As $0<q\le1$, the full
mean exists and equals $\lim_n k_{S^n b}$. It is positive
already from the unit $Sb$ and its positive $R$.
This proves (5) and the equivalence. Every ordinary odd
member of $D$ meets the path at an odd site. Conversely
every admitted inverse gap at a positive odd integer gives
a positive odd integer. Thus the whole component in $X_0$
through $(b,b)$ is exactly the odd diagonal part of $D$,
as used in the mass formula.
