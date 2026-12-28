---
name: theory/models_computation/tao_power_rate/L15443_finite_poisson_programs
desc: |
  Rational linear programs on ternary classes have limiting
  optima for all misses and for escape alone. Two adjacent
  levels suffice for convergence. Keeping all levels gives
  decreasing upper bounds with an explicit constant. Neither
  limit is shown to vanish.
tags: []
sources: []
id: L15443
statement: |
  On positive integers take T(2x)=x, T(2x+1)=3x+2. Write
  d(x)=1 on evens, 3x/(3x+1) on odds, D(x)=prod_(j>=0)d(T^j x)
  and kappa=ln(4/3)/2. Take rho=1-d for all misses of one,
  rho=0 for escape alone. For q=3^r use real entries U_r(i),
  1<=i<=q, of sum zero, each the sum over its three lifts.
  Use positive representatives and divide by two modularly.
  For 0<=z<=1 set R_r(i)=(1-rho(i))U_r(i)-U_r(i/2)/2
  -3U_(r+1)((3i+1)/2)/2+z/q. Fix rational C>=10^6. At depth n
  for 0<=r<=n require -e<=U_r(i)<=1/i+e and U_r(1)<=e for
  e=C(1+r)/q. For 0<=r<n require sum_i |R_r(i)|<=C(1+r)^2/q.
  The infinite solutions are exactly the centered tables
  of L15442 with g=0, w=f/x, 0<=f<=1, f(1)=0,
  (1-rho)f=d(f composed with T) and z=kappa times the
  natural mean of f. Maxima of z decrease weakly to kappa
  times the density missing one or the mean of D respectively.
  Each limit is positive iff the indicated set is nonempty.
  The same limits hold with just levels n,n+1 for n>=2,
  imposing entry bounds only at n+1 with e=n^2/3^(n+1)
  and residual budget n^3/3^n at n. For fixed m>1 add
  |U_r(i)|<=e for i<m and U_r(m)>=a/m-e wherever entry
  bounds apply and 3^r>=m, with a=1 for all misses and
  a=2^(-100) for escape (also a=20/29 using L13889).
  Feasibility for arbitrarily large n is equivalent to m
  being least in its own component of the indicated type,
  paths meeting at possibly unequal times. With k_j=K^j 1
  from L15442, L(x)=k_(ceil(log_3 x))(x)/x and V transport
  by T with weight d(x), G=(V-I+rho)L is summable and
  z=sum f(x)G(x) on infinite solutions. On every feasible
  pair at levels n,n+1 with the stated two-level bounds,
  z=sum_(x<=3^floor(n/2)) x U_(n+1)(x)G(x)+O_B(n^(-B))
  for every B>0. Only the optional first-order residual
  refinement assumes the finite-place rational Subspace
  Theorem. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13889, L15442]
created: 2026-12-26T08:36:06Z
updated: 2026-12-26T08:36:06Z
---

# theory/models_computation/tao_power_rate/L15443_finite_poisson_programs

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15443_finite_poisson_programs/_proof|_proof]]: Pass to the exact source on fixed tests, then classify
the functions on integers. At two adjacent levels pair
the equation with an iterated constant and compare the
resulting weights with a summable signed mass.

[[theory/models_computation/tao_power_rate/L15443_finite_poisson_programs/entry_bound|entry_bound]]: Sum conditional digit errors over all observation times
for each gap list before summing over counts. This gives
one numerical constant for the centered entries at every
depth.

[[theory/models_computation/tao_power_rate/L15443_finite_poisson_programs/evidence/_index|evidence/]]: Test the two residual pairings and all corrections across
the cutoff. Check tail bounds, the index digit and the
constants in the entry estimate by exact arithmetic.

***

**A finite linear program can test the same prescribed
integer at every depth.** One version gives decreasing
upper bounds on the limiting optimum. Another keeps only
two levels and still recovers that optimum.

## Statement

Use $T(2u)=u$, $T(2u+1)=3u+2$ on positive integers.
A miss never reaches one. An escape tends to infinity.
Components are defined by meeting at possibly different
dates. Put
$$
 d(x)=
 \begin{cases}
  1&x\text{ even},\\
  3x/(3x+1)&x\text{ odd},
 \end{cases}
 \quad D(x)=\prod_{j\ge0}d(T^j x),\quad
 \kappa=\tfrac12\ln(4/3).
$$
Take $\rho=1-d$ to test all misses, or $\rho=0$ to test
escape alone.

Use a variable $0\le z\le1$ and real tables of total zero.
At depth $r$ write $q=3^r$ and use representatives $1\le i\le q$.
Sum over the three lifts whenever two successive levels occur.
Thus
$$
 U_r(i)=\sum_{j=0}^2 U_{r+1}(i+jq).
$$
Define
$$
 R_r(i)=(1-\rho(i))U_r(i)-\tfrac12 U_r(i/2)
         -\tfrac32 U_{r+1}((3i+1)/2)+z/q.                      \tag{1}
$$
Each subscript uses division by two in its own modulus,
$q$ or $3q$. The parity in $\rho(i)$ is the ordinary parity
of the chosen representative. The entry bounds with error $e$
are
$$
           -e\le U_r(i)\le 1/i+e,\qquad U_r(1)\le e.            \tag{2}
$$
Here $U_r(1)$ is the value on one class.

### Keeping all levels

Fix rational $C\ge10^6$. For integer $n\ge0$ maximize $z$
with levels zero through $n$. Impose
$$
 \begin{aligned}
  &\text{(2) with }e=C(1+r)/q &&(0\le r\le n),\\
  &\sum_{i=1}^q |R_r(i)|\le C(1+r)^2/q &&(0\le r<n).            \tag{3}
 \end{aligned}
$$
A nonnegative variable bounding each sign of each residual
makes these rational linear constraints.

The solutions satisfying these constraints at every depth
are exactly
$$
 \begin{aligned}
 &0\le f\le1,\qquad f(1)=0,\qquad
       (1-\rho(x))f(x)=d(x)f(Tx),\\
 &b=\lim_{X\to\infty}\frac1X\sum_{x\le X}f(x),\qquad z=\kappa b,\\
 &U_r(i)=\lim_{X\to\infty}
       \sum_{x\le X}\frac{f(x)}x({\bf1}_{x\equiv i\bmod q}-1/q).
                                                                    \tag{4}
 \end{aligned}
$$
In fact $|U_r(i)-f(i)/i|\le10^6(1+r)/q$.
The maxima decrease weakly to
$$
 z_*=
 \begin{cases}
  \kappa\,d_{\rm miss}&\rho=1-d,\\
  \kappa\,b_D&\rho=0,
 \end{cases}                                                     \tag{5}
$$
where $d_{\rm miss}$ is the natural density missing one and
$b_D$ is the natural mean of $D$. Each value is positive
exactly when the corresponding set is nonempty.

### Keeping two levels

For integer $n\ge2$ take only levels $n,n+1$, with $q=3^n$.
Use (2) only on the upper level, with $e=n^2/(3q)$.
Impose just
$$
                    \sum_{i=1}^q |R_n(i)|\le n^3/q .             \tag{6}
$$
The maximum of $z$ tends to the same $z_*$.

### A prescribed start

In either version fix $m>1$. Wherever (2) applies and
$3^r\ge m$, add
$$
        |U_r(i)|\le e\quad(i<m),\qquad U_r(m)\ge a/m-e,          \tag{7}
$$
with $a=1$ for all misses and $a=2^{-100}$ for escape.
For escape one may also take $a=20/29$ using L13889.

Feasibility at arbitrarily large $n$ holds exactly when
$m$ has the indicated type and is the least member of its
own component. In (3) one can equivalently ask for feasibility
at every depth. If the zero conditions below $m$ are omitted
from (7), keeping (2), the criterion tests just the type of
$m$.

### Recovering the scalar in (6)

Use $K,H$ of [[theory/models_computation/tao_power_rate/L15442_ternary_poisson_equation/_index|L15442]] and put
$$
 \begin{aligned}
  k_j&=K^j1,& \delta_j&=H(|k_j-k_{j-1}|)\quad(j\ge1),\\
  L(x)&=k_{\lceil\log_3 x\rceil}(x)/x,&
  (Vh)(y)&=\sum_{Tx=y} d(x)h(x),\\
  G&=(V-I+\rho)L .
 \end{aligned}
$$
Here $\rho$ acts by multiplication. Then $G$ is absolutely
summable and for every $f$ in (4),
$$
                      \kappa b=\sum_{x\ge1}f(x)G(x).             \tag{8}
$$
For every feasible pair of rows in (6) put
$l=\lfloor n/2\rfloor$, $M=3^l$, $p_x=xU_{n+1}(x)$. Uniformly,
$$
 \left|z-\sum_{x\le M}p_xG(x)\right|
   \ll (1+n)^2\delta_{l+1}
        +(1+n)^3\frac{M+2^l}{q}+\frac{2^l}{M}.                  \tag{9}
$$
The error tends to zero faster than any inverse power of $n$.
The sum itself still depends on the entries through $M$.

## What it says

In the test for all misses the limiting $f$ is constant on
each component. In the escape test it equals a constant times
$D$ on each escaping component and vanishes elsewhere.
Along an escape $D(T^j x)\to1$, so the constant is at most
one. Since $D(m)<1$, requiring $f(m)=1$ in the latter test
would reject every escape.

The [proof](_proof.md) gives optional stronger finite
constraints using the sign of the source and the ordinary
integer edges inside the box. It also gives the first-order
residual under the finite-place rational Subspace Theorem.

## What it does not give

Condition (7) permits smaller misses in other components.
For the global least miss one would also need to establish
that all smaller starts reach one. The minimum of a component
entering a cycle need not be specified as a cycle site.
A feasible finite table alone does not establish a miss.
No upper bound here forces either limit in (5) to vanish.
The two-level argument gives convergence without a
monotonicity assertion or a uniform cutoff for rejection.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L15319_two_ternary_cutoffs_for_misses/_index|L15319]]
recovers the miss density by two cutoffs on residues of a
word and its prefix.
[[theory/models_computation/tao_power_rate/L15320_lower_tail_of_one_ternary_residue/_index|L15320]]
recovers the mean of $D$ by a fixed-duration harmonic
increment. The two optima in (5) thus have earlier tests.
[[theory/models_computation/tao_power_rate/L15020_separating_mass_on_cycles_and_rays/_index|L15020]]
separates the densities of escape and of entry into extra
cycles by two windows on odd returns. Its escape statistic
uses density without the factor $D$.

[[theory/models_computation/tao_power_rate/L13901_harmonic_endpoint_sources/_index|L13901]]
already uses $L$ as a limit of reciprocal endpoint profiles.
Its signed component sums give the density identity behind
(8) in the all-miss case. The [proof](_proof.md) explains
the summable correction. Here (9) reaches approximate rows
without knowing their component labels, and (7) keeps the
same integer as depth grows.

**The search behind "new".** On 2026-12-26 the ledger,
theory, research, and library were searched for Poisson
programs and tables, finite programs for misses or escape,
signed shortcut sources, $U_r(i/2)$, $K_j(2y)$,
$3x/(3x+1)$, and $D_\infty(x)$. This search did not locate
the two finite programs or (9). No outside literature
search was made.

## Standing

Proved at tier 0, recorded by Plasma AI. An Astra writer
gave the system with all levels and the first-order
residual. A separate Astra reader checked that argument
and supplied the individual source bounds, the numerical
constant, and the two-level argument in working notes.
That reader was independent of the first writer and the
card author. The card author (Astra) read the extensions,
derived the full argument including (8)–(9), and applied
the product bound for the optional anchor. No part depends
on reading the notes alone. A further Astra reader checked
the source bounds, the value of the constant and the two-level
argument independently of the author. No independent verification
record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L15442_ternary_poisson_equation/_index|L15442]]
gives the signed classification, the positive component
means, the elementary anchor, and the estimate on mean-zero
tests in Section 4 of its proof. Only the optional first-order
estimate uses its conditional profile (7), hence the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
at claims checked.
[[theory/g0_cycles/L13889_distinct_odd_product/_index|L13889]]
gives the product estimate on finite prefixes for the
optional anchor $20/29$, with its finite computations.
Both inputs are at tier 0. The explicit constant in (3)
uses a digit argument derived in full in the
[estimate for the entries](entry_bound.md).

## How to verify

Check the two different parities in the source tail, the
summation over times at a fixed gap list for the numerical
constant, and the incoming terms across $M$ in (9).
The [[theory/models_computation/tao_power_rate/L15443_finite_poisson_programs/evidence/_index|exact checks]]
test both modes by direct evaluation of the finite residual
and by transport along integer edges.

## Roadmap

An upper bound tending to zero along any sequence of
unbounded depths for the first optimum would imply that
every positive integer reaches one. The same conclusion
for the second optimum would exclude escape alone.
