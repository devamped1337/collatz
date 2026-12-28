---
name: theory/models_computation/tao_power_rate/L16153_tails_of_the_earliest_visit_and_first_change/_proof
desc: |
  Compare time-one interval and half-line gaps.
  Derive the signed Gaussian kernel from moving
  cuts and subtract the two constant terms.
tags: []
sources:
  - "W. FitzGerald, R. Tribe and O. Zaboronski, arXiv:2107.14504v2, (7)–(10), Theorem 3, Corollary 7 and Section 3.3."
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16153_tails_of_the_earliest_visit_and_first_change/_proof

***

This proves [[theory/models_computation/tao_power_rate/L16153_tails_of_the_earliest_visit_and_first_change/_index|L16153]].
Write FTZ for FitzGerald, Tribe and Zaboronski,
[arXiv:2107.14504v2](https://arxiv.org/pdf/2107.14504v2).
All edge and interval laws below are Brownian limits.
The arithmetic statements enter only through the
two indicated corpus results.

## 1. The interval

For a smooth skew function $k$ set
$$
 \mathcal K[k]\,(x,y)=
 \begin{pmatrix}
 \operatorname{sgn}(y-x)+k(x,y)&-\partial_y k(x,y)\\
 -\partial_x k(x,y)&\partial_x\partial_y k(x,y)
 \end{pmatrix},
$$
with zero sign at equality. This is FTZ (8). For a
bounded interval $I$ write
$$
 \operatorname{Pf}_I(J-pK)=
 \sum_{n\ge0}\frac{(-p)^n}{n!}\int_{I^n}
       \operatorname{pf}\big(K(x_i,x_j)\big)_{i,j=1}^n
                          \,dx_1\cdots dx_n
$$
with two by two blocks and empty term one.
Use increasing right endpoints for a half-line,
as in FTZ (7) and the following paragraph on p. 8.

Let $\phi,\Phi$ be the standard normal density and
distribution function. Write $g_n$ for the centered
Gaussian density of variance $2n$. Take
$$
 k_b(x,y)=-2\int_0^{y-x} g_1(v)\,dv,\qquad K_b=\mathcal K[k_b] .
$$
This subscript denotes the bulk kernel. For $x<y$ the
upper left entry is $\operatorname{erfc}((y-x)/2)$,
and the upper right diagonal entry is $2g_1(0)=1/\sqrt\pi$.
Thus $K_b$ agrees entry by entry with the kernel of
[[theory/models_computation/tao_power_rate/L16147_critical_window_marks/_index|L16147 (3)]].
By [[theory/models_computation/tao_power_rate/L16152_earliest_visits_and_all_ties/_index|L16152 (3)]],
since $R_p$ has no atoms at positive fixed points,
$$
       G_p(u)=\operatorname{Pf}_{[0,u]}(J-pK_b)
                         \quad(u>0).                           \tag{6}
$$

Apply [[../library/fitzgerald_tribe_zaboronski_2023_fredholm_pfaffians/corollary_7|FTZ Corollary 7]]
with $t=1$, density $g_1$ in (9), and fixed $0<p<1$.
It gives $\ln G_p(u)=-a(p)u+\ln c(p)+o(1)$ as
$u\to+\infty$. In (32) the extra term $d$ occurs
only for $p>1/2$. Equations (33)–(35) give (5),
using $-\ln z=d^2$. The series at $p=1/2$ converges
since $h_n=\pi+O(n^{-1/2})$. Indeed it is a Riemann
sum for $(s(1-s))^{-1/2}$ with the two ends omitted.
Monotonicity on each half bounds the error by the
integrals on the first and last cells and $O(1/n)$.
The integral over the unit interval is $\pi$ by
$s=\sin^2 t$. For the other cases the series have
exponentially decreasing tails at fixed $p$.

## 2. The half-line from ordered paths

Reflect the starts about zero. $E_p(u)$ is the
probability of no retained point in $[-u,\infty)$
at time one from dense starts in $(-\infty,0]$ with
zero included. Fixed spatial endpoints can be ignored
since the system has countably many paths with
continuous one-point laws.

### Backward cuts

Start with a finite set of forward points and finitely
many ordered cuts. For coalescing standard Brownian
motions run for one unit, the array of comparisons
of final positions with cuts has the following law.
Move the cuts instead by coalescing standard Brownian
motions for one unit and compare each initial point
to these moved cuts, preserving the same inequality.

Here is a derivation. At integer date $j$ use lattice
sites $x\equiv j\pmod2$, with independent fair arrows
$\xi_j(x)=\pm1$ leading from $x$ to $x+\xi_j(x)$.
A cut $y$ at date $j+1$ lies between sites, of parity
$j$. Move it back to $y-\xi_j(y)$. For any such $x,y$,
$$
 x+\xi_j(x)<y\quad\Longleftrightarrow\quad x<y-\xi_j(y).
$$
Only equality $x=y$ needs checking, when both tests
ask for the negative arrow. Iterating gives all the
comparisons simultaneously. Backward cuts read fresh
arrows at each date, independently at distinct sites,
so have the coalescing walk law as well.

Use $n$ steps scaled by $1/\sqrt n$ in space and
$1/n$ in time, rounding to the appropriate parity.
Independent interpolated walks converge jointly to
independent standard Brownian motions by the ordinary
invariance principle. Indeed the finite-dimensional
limits follow from the central limit theorem on
disjoint increments. Tightness follows from the
uniform fourth moment bound $C|t-s|^2$ on increments,
using the fourth moment $3k^2-2k$ for $k$ steps,
linear interpolation for pieces of length below $1/n$
and the continuous-path moment criterion.

For each finite family with distinct starting points,
form coalescing paths by keeping one prescribed index
at each contact of live indices and having both groups
of followers continue with that index. This gives the required
law by independence of future increments. The first
meeting times of the original independent pairs suffice
to perform the construction, processing them in order
and skipping any pair already missing an index. For
Brownian paths, a difference crosses zero immediately
after first contact almost surely by the strong Markov
property and reflection. Hence first meetings before
time one are continuous under uniform path convergence.
Pairs with no contact on the closed interval have
positive minimum separation. There is no contact
exactly at time one almost surely. Distinct pairs
have no simultaneous first contact, by conditioning
on one pair and using the continuous law of a further
independent path at its positive meeting time. Thus
the coalescing construction has the stated limit.
The lattice parity prevents crossing without meeting
at a vertex. Finally comparisons with fixed points
have no limiting equalities. This proves the array
identity. Repeated cuts may simply be copied.

In particular let $x_1<\cdots<x_{2m}$ delimit
intervals $(x_{2i-1},x_{2i})$. Take increasing
finite starting sets exhausting the dense negative
half-line system. By the array identity and continuity
of probability on decreasing events, the chance of
all intervals being empty equals the probability
for coalescing motions $Z_j$ from the $x_j$ that
for every $i$,
$$
 Z_{2i-1}(1)=Z_{2i}(1)\quad\text{or}\quad Z_{2i-1}(1)>0.       \tag{7}
$$
Indeed a nondegenerate interval with left end negative
contains a point of the dense starting set. A cut at
zero or coinciding with a prescribed starting point
has probability zero. The same statement holds with
adjacent intervals sharing boundary points.

### Void probabilities

Let $r_t$ denote the Gaussian density of variance $t$
and mean zero. For $t>0$ put
$$
 \begin{aligned}
 k_t(x,y)&=-\int_{s<v,\ s<0}
   \big(r_t(x-s)r_t(y-v)-r_t(x-v)r_t(y-s)\big)\,ds\,dv,\\
 F_t(x,y)&=1+k_t(x,y)\qquad (x\le y).
 \end{aligned}
$$
For two ordered starts, $F_t$ is the probability of
(7) at time $t$. Indeed the determinant is the joint
density of an unmerged ordered pair, by swapping the
two paths at contact in the reflected term. Failure
requires the lower endpoint to be negative.

For the full ordered list, (7) at time $t$ has
probability equal to the Pfaffian of the skew matrix
with upper entries $F_t(x_i,x_j)$ for $i<j$.
To see this, $F_t$ solves the two-coordinate heat
equation with generator half the Laplacian by
differentiating the Gaussians at positive times.
Every pairing product therefore solves the corresponding
heat equation in the strict chamber. At an adjacent
tie the two rows agree outside the tied columns, with
mutual upper entry one. Subtracting one row and
column from the other and expanding deletes that
pair with positive sign. The event has the same
recursion. A tied prescribed pair satisfies (7)
automatically. For a tie between neighboring pairs,
the two conditions reduce by order to the one
condition on the outside ends, even when all three
resulting values subsequently agree.

At time zero for distinct coordinates away from zero,
the limiting upper entries are $\mathbf1_{\{x_i>0\}}$
for $i<j$. If $x_1<0$ the first row vanishes. If
$x_1>0$ the Pfaffian is one by first-row expansion.
This is the correct initial event. The solution is
bounded for fixed $m$, since its entries have absolute
value at most one. Run independent motions up to the
first contact or $t-\epsilon$, evaluating this solution
with the remaining time. The heat equation gives a
bounded stopped martingale. As $\epsilon\downarrow0$,
on no contact the limiting values use distinct
coordinates away from zero almost surely. The initial
limits are locally uniform there by Gaussian tails.
At an earlier contact use the deletion recursion,
consistency and the strong Markov property. Induction
from the empty list proves the formula.

### From voids to thinning

At $t=1$ integrate first in $v$ in the formula for
$k_t$ to obtain
$$
 k_e(x,y):=k_1(x,y)=\int_{-\infty}^0
     \big(\Phi(x-s)\phi(y-s)-\Phi(y-s)\phi(x-s)\big)\,ds .       \tag{8}
$$
This smooth skew function has the form FTZ (10)
with $\rho=\phi$. Put $K_e=\mathcal K[k_e]$.

We justify independent marking by the finite
difference argument of
[[theory/models_computation/tao_power_rate/L16147_critical_window_marks/_proof|L16147, proof Section 4]].
Partition a bounded interval $I$ into equal cells
of length $\delta$. Let $B_i$ indicate occupation of
cell $i$ before marking. For $m$ selected cells take
their ordered pairs of ends, repeating shared ends.
Write $G$ for the skew matrix of $F_1$ on these
ends. Then the expectation of the product of those
$B_i$ equals $\operatorname{pf}(J_m-G)$ by inclusion
and exclusion, where $J_m$ is block diagonal with
skew pairs having upper entry one. Indeed expanding
on any subset of the adjacent $J_m$ entries deletes
those whole pairs with positive sign, leaving a
signed void probability on the remaining cells.

In $G-J_m$ replace the second row of each pair by
the first minus the second, divided by $\delta$,
and perform the same operation on the columns.
The Pfaffian is multiplied by $(-1/\delta)^m$,
giving $\delta^{-m}\operatorname{pf}(J_m-G)$.
Off the diagonal the entries tend to the four
entries of $K_e$, by the negative first differences
and the mixed second difference of $1+k_e$. Within
each pair the upper entry is
$-k_e(x,x+\delta)/\delta\to-\partial_y k_e(x,x)$.
Smoothness bounds the entries uniformly, including
for adjacent cells since the shared end uses
$F_1(x,x)=1$.

Expand $\mathbb E\prod_i(1-p B_i)$. For each fixed
$m$ the term from $m$ cells now converges to the
corresponding integral in Section 1 by Riemann sums.
Permuting whole pairs preserves the Pfaffian, giving
the divisor $m!$. For entries bounded by $C$ the
absolute Pfaffian is at most $(C\sqrt{2m})^m$ by
squaring and applying Hadamard's bound. Multiplying
by $|I|^m/m!$ gives summable majorants. The number
of distinct images in $I$ is finite almost surely
by L16152, so the number of occupied cells tends to
that count. Bounded convergence proves the void
formula after independent retention.

Finally take $I=[-u,M]$ and let $M\to\infty$. The
events decrease to the desired half-line void, so
for each real $u$,
$$
       E_p(u)=\operatorname{Pf}_{[-u,\infty)}(J-pK_e).          \tag{9}
$$

**Source conventions.** Formula (36) in FTZ, p. 19,
prints the determinant integral with the opposite
sign. The subtraction here follows from the failure
event in (7) and gives FTZ (10) exactly. Also (37),
p. 20, prints $L\to-\infty$ for $(-L,\infty)$.
We use $L=u\to+\infty$ directly in Theorem 3.
The Gaussian in the remark on p. 13 has integral
$\sqrt2$. In (8) we use the normalized transition
density of variance one, whose autocorrelation has
variance two. These deductions need neither the
inconsistent displays nor the finite Poisson kernel
assertion in FTZ (29).

## 3. The half-line constant

Apply [[../library/fitzgerald_tribe_zaboronski_2023_fredholm_pfaffians/section_3_3|FTZ Theorem 3]]
to (9). The standard Gaussian density $\phi$ is bounded
and continuously differentiable with both $\phi,\phi'$
square integrable. It has finite absolute first and
fourth moments and its autocorrelation is $g_1$.
For $p>1/2$, $d>0$ satisfies
$z\int_{\mathbb R} e^{dx}g_1(x)\,dx=1$. The absolute
first moment of this tilted density and the exponential
moment with weight $e^{d|x|}$ under $\phi$ are finite.
These check the hypotheses in all three cases.
The theorem gives
$$
       \ln E_p(u)=-a(p)u+b_e(p)+o(1).
$$
Indeed the common rate sum is
$\sum_{n\ge1} z^n g_n(0)/(2n)$ and case (iii) adds $d$.

We evaluate the constant from that theorem to compare
with (5). The terms integrating $x$ times a squared
convolution density on the line vanish by symmetry.
The convolution of $n$ copies of $g_1$ is $g_n$ and
for $j,k\ge1$,
$$
 \int_0^\infty\frac{x g_j(x)g_k(x)}{jk}\,dx
             =\frac1{2\pi(j+k)\sqrt{jk}}.
$$
This follows by integrating $x e^{-(j+k)x^2/(4jk)}$.
Thus for $z<1$ the term
$$
 \int_0^\infty \frac{x}{2}
    \left(\sum_{n\ge1}\frac{z^n g_n(x)}n\right)^2 dx
$$
equals $D(z)$ by nonnegative summation, grouping by
$j+k$. At $p=1/2$ the grouped series in Theorem 3(ii)
subtracts $1/(2n)$ before the outer factor $1/2$,
giving $\sum_{n\ge2}(h_n-\pi)/(4\pi n)$ directly.

For $p<1/2$ the remaining term in $b_e(p)$ is
$\tfrac12\ln((1-2p)/(1-p))$. For $p=1/2$ the
remaining term is $\tfrac12\ln2-\tfrac14$.
Subtracting (5) in either case gives
$b_e(p)-\ln c(p)=\tfrac12\ln(1-p)$.

For $p>1/2$, differentiating the Gaussian moment
function and completing the square give
$$
 \begin{aligned}
 d\int_{\mathbb R} x e^{dx}g_1(x)\,dx&=2d^2/z,\\
 \int_{\mathbb R} e^{dx}\phi(x)\,dx&=z^{-1/2},\\
 2z^n\int_{-\infty}^0 e^{dx}g_n(x)\,dx
       &=\operatorname{erfc}(d\sqrt n).
 \end{aligned}
$$
The last expression uses the centered Gaussian shifted
to mean $2nd$ by the tilt. Therefore the three remaining
logarithms and the negative series in Theorem 3(iii)
give
$$
 \begin{aligned}
 b_e(p)-D(z)
   &=\ln\frac{\sqrt{2p-1}}{16p^{3/2}(1-p)^2}
          -\ln(2d^2/z)-\ln(z^{-1/2})-Q(d)\\
   &=\ln\frac{\sqrt{2p-1}}{4\sqrt{1-p}\,d^2}-Q(d).
 \end{aligned}
$$
Again subtracting (5) leaves $\tfrac12\ln(1-p)$.
This recovers the comparison after FTZ (38), p. 20.
Exponentiation proves (1).

## 4. Critical windows

By L16147 (3)–(4), for Brownian interval length $u$
the all-one probability in the arithmetic limit is
$pP_u(p)$ and the all-zero probability is
$(1-p)P_u(1-p)$, where $P_u(s)$ is the expectation
of $s$ to the number of distinct images minus one.
Their sum is the first-change survival probability
in that theorem. By (6), $P_u(s)=G_{1-s}(u)$.
This proves (2), including the extra factor for
the initial domain.

The argument $q=\min(p,1-p)$ yields the term
$(1-q)G_q(u)$, the other term being $qG_{1-q}(u)$.
For $q<1/2$ both rate series have argument $z$
but $a(1-q)-a(q)=d>0$. Their ratio in minority
to majority order gives (4). At $q=1/2$ the
terms are equal. This proves (3), and dividing
(1) by the second formula of (2) gives the
remaining comparison. For a finite target
the visit indicator is unchanged outside the
target, since the first possible visit from
outside the target lies at least one step ahead. All uses of
the arithmetic limit precede these comparisons.
