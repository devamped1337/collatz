---
name: theory/models_computation/tao_power_rate/L15386_effective_polynomial_comparison/scales
desc: |
  Bound how many widely separated scales admit a small product
  of local forms without a short integral relation. A tiny frequency
  on selected cells would violate this bound at one sample size.
tags: []
sources: []
created: 2026-12-26T09:56:41Z
updated: 2026-12-26T09:56:41Z
---

# theory/models_computation/tao_power_rate/L15386_effective_polynomial_comparison/scales

***

We need a bound on the **number** of widely separated bad
scales. A bound on the last bad scale would be stronger.
The argument quantifies the construction in the
[[theory/models_computation/L15363_two_confined_power_counts/separation|box proof of L15363]],
specifically (1) to (5), the mixed derivative determinant
and the integral factor bound there. We use those finite
steps only.

## 1. A finite bound

Fix an integer $B\ge2$. Call $h>0$ bad if there is an integer
vector $x$ in some dimension $d\le B$ satisfying both tests
below. Use binary logarithms and $|z|_p=p^{-\nu_p(z)}$.

* Each nonzero integral row $n$ with $nx=0$ has
  $\log_2\|n\|_\infty\ge h/(2B)$.
* Use the coordinates of $x$ at two and three, and replace
  the first coordinate by the sum at infinity. The $3d$
  logs of absolute values at the respective places have
  magnitude at most $4h$ and sum at most $-h/8$.

There are computable integers $H,A,J_*$ depending just on
$B$ such that no $J_*$ bad scales above $H$, in increasing
order, have every ratio of successive scales at least $A$.
Thus any sequence of scales above $H$ increasing at least
twofold contains fewer than
$J_*(1+\lceil\log_2 A\rceil)$ bad ones. Take every
$(1+\lceil\log_2 A\rceil)$th bad one to see this.

### Hyperplanes

In this section all unmarked logs are natural. Set
$$
 \delta=\frac{\log 2}{8},\qquad
 \eta=\frac{\log 2}{4B},\qquad
 \kappa=\frac{\delta}{2B^2},\qquad D_*=2^B,
 \qquad C=100\cdot4^B(B+1)^3.
$$
Take the real coordinates $y=(\sum x_i,x_2,\ldots,x_d)$.
A row on $y$ induces a row of at most twice the height on
$x$, where height means maximum absolute coefficient.
For $h>4B\log_2(2B)$ no nonzero integral row of height at
most $e^{\eta h}$ vanishes on $y$. Dimension one is
impossible by prime factorization.

Use the box with log radii $\log|y_i|$ and congruences on
$x_i$ with the actual orders at two and three. Both coordinate
changes from $y$ are integral unimodular. The point $y$ lies
in the box. The log lattice index is at most $8Bh$, and
exceeds the sum of the log radii by at least $\delta h$.
Use (2) of the box proof for the scaled lattice. Its
successive log lengths lie between $-4h$ and $(8B+4)h$ by
the index bound. After raising lengths below $\sqrt d$ to
$\sqrt d$ the extreme log lengths differ by at least
$\delta h/d-(\log d)/2$. For $h>B\log B/\delta$ some gap
$j$ between successive log lengths is at least $\kappa h$.
The span up to the gap contains the scaled point.

Take $k=d-j$ and $D=\binom{d}{k}\le D_*$. The construction
by minors in the box proof produces a hyperplane in
dimension $D$ with primitive normal of height $>e^{\eta h}$.
Indeed a smaller normal would vanish on every wedge of
$y$ with $k-1$ coordinate vectors, giving a nonzero small
row on $y$ by an appropriate choice of those vectors.
The hyperplane has $D-1$ spanning integral columns. At
infinity bound each row of these columns by a common log
radius. At each prime apply the matrix of minors of the
coordinate change and use the common log bounds from row
divisibility in the box proof. Write $w_{v,i}$ for these
log bounds, $1\le i\le D$, $v=\infty,2,3$. We have
$$
 |w_{v,i}|\le Ch,\qquad
 \sum_{v,i} w_{v,i}\le-\kappa h/2.                           \tag{1}
$$

Here are explicit margins for this use of (3) and (4)
of the box proof. Its projection induction bounds the
upper factor in (2) there by $2^{B^2}$. In (3) the log
loss is thus at most $D_* B^2$. The largest product
of $k$ lengths exceeds the next by a factor at least
$e^{\kappa h}$. Elimination doubles the column bound
at most $D$ times, and integer reduction adds at most
$D$ such bounds in each row. Hence the further log loss
in replacing the largest product by the next one is
at most $D\log(D2^D)$. Taking $h>10C/\kappa$ gives
(1), including its absolute bound by the estimates on
the lengths. The prime matrices and their inverses have
absolute row sums at most $Dd!<e^C$ by taking minors of
matrices with entries $0,1,-1$.

### A polynomial with many vanishing derivatives

Choose an integer $m$ strictly above
$10^4 D_*^2 C^2/\kappa^2$ and put $J_*=B^2m$. Among that
many bad scales choose $m$ with common dimension and gap
index. Denote them in increasing order by $h_i$.
Put $T=h_m$, $r_i=\lceil T/h_i\rceil$, $S=\sum_i r_i$.
Then $T\le r_i h_i\le2T$ and $S\le2mT/h_1$.

In $m$ groups of $D$ variables take the monomials of
degree $r_i$ in group $i$, uniformly and independently
across groups. At each place use its coordinates and add
the weights in (1) with multiplicity. The sum of the three
means is at most $-\kappa mT/(2D)$ by symmetry. Each
variance is at most $4mC^2T^2$. In each coordinate system
require zero coefficients above its mean plus
$\kappa mT/(12D)$. The sum of the three fractions removed
is at most $1728D^2 C^2/(\kappa^2m)<1/2$ by Chebyshev.

There are at most $D^S$ unknowns. The equations have
integer entries of absolute value at most $e^{CS}$ by
expanding the inverse changes. The pigeonhole argument
preceding (5) of the box proof gives a nonzero integral
solution of log height at most $6CS$. In each group
substitute a combination of the spanning columns plus
an error vector, with independent variables. In a
coefficient involving $j_i$ error factors in group $i$,
the log costs above the three weight cutoffs total at most
$$
                 8CS+3C\sum_i h_i j_i .
$$
Indeed at infinity the number of coefficients and the
expansion choices cost at most $2S\log D$ together,
besides height. At a prime, integrality preserves all
divisibilities except those lost by replacing column
entries by errors. Each replacement costs at most $Ch_i$
at each place.

Take $h_1>512CD_*/\kappa$ and put
$\epsilon=\kappa/(128CD_*)$. When
$\sum_i j_i/r_i<\epsilon$, this total is less than
$\kappa mT/(4D)$, using $\sum_i h_i j_i<2T\epsilon$.
The cutoffs sum to at most $-\kappa mT/(4D)$.
A nonzero integer coefficient cannot have negative sum
of local logs. Thus the polynomial has index at least
$\epsilon$ on the product of hyperplanes, in the sense
of the box proof.

### Controlling the determinant at finite sizes

Make the generic substitutions $U_i+t_i V_i$ from that
proof, with all auxiliary entries independent. Index now
means least Taylor weight $\sum_i j_i/r_i$ about the
roots of the normal forms in $t_i$. It is at least
$\epsilon$. For an integral polynomial $G$ put
$P(G)=\log C_G+d_G$, with $C_G$ its absolute coefficient
sum and $d_G$ the sum of the degrees in the individual
variables including auxiliaries. Initially
$P(G)\le20CS$, since the substitution costs at most
$2^S$ in coefficient sum and $d_G\le(2D+1)S$.

Put $\epsilon_m=\epsilon$ and
$\epsilon_{j-1}=\epsilon_j^2/32$ down to $j=2$.
Take an integer $A>16/\epsilon_1$, say a power of two,
and suppose successive ratios are at least $A$.
With $j\ge2$ groups and index at least $\epsilon_j$,
separate the last variable by the mixed derivative
determinant of the box proof. Its rank parameter $s$
satisfies $1\le s\le 1+\deg_{t_j}G$. At each preceding
step the degree bounds and $T$ were multiplied by the
same rank, since a rank-$s$ determinant has degree at
most $s r_i$ in each $t_i$ and so does each factor.
Thus $T\le r_i h_i\le2T$ and $\deg_{t_i}G\le r_i$
still hold in the active groups. The $r_i$ decrease,
so each left derivative costs at most
$$
 \frac{s-1}{r_{j-1}}\le \frac{2h_{j-1}}{h_j}
        \le 2/A<\epsilon_j/4 .
$$
The determinant uses each column once. Its index is at least
$$
 \sum_{b=0}^{s-1}(3\epsilon_j/4-2b/s)_+
      \ge 9s\epsilon_j^2/64,
$$
by integrating the decreasing function. This includes
$s=1$. The two integral factors, with all auxiliary
variables allowed in either, have additive indices
because their lowest-weight Taylor parts multiply.
In weights given by $s r_i$ at scale $sT$, one factor
has index at least $9\epsilon_j^2/128>\epsilon_{j-1}$.
Continue with it. A factor keeping only the last group
passes directly to the one-group estimate since its
index is at least $\epsilon_1$.

The determinant has degree sum at most $s d_G$ and log
coefficient sum at most
$$
 s(\log C_G+d_G\log2)+\log(s!).
$$
This uses divided derivatives, and $\log(s!)\le s d_G$.
By the integral factor bound in the box proof, a factor
has log height at most this bound plus $s d_G\log 2$.
Counting its monomials costs at most another
$s d_G\log 2$. Including its degree sum gives complexity
at most $5sP(G)$ since $2+3\log 2<5$, also for $s=1$.
The ratio of complexity to scale grows at most fivefold.

In one group multiplicity at least $\epsilon_1 r_i$
forces log height at least $\eta h_i\epsilon_1 r_i$,
by taking the leading coefficient in a largest normal
entry's auxiliary variable as in the box proof. Here
$r_i,T$ include all determinant rescalings, so the
final complexity divided by scale is at least
$\eta\epsilon_1$. Its upper bound is
$40Cm5^m/h_1$. Take $H$ above all lower bounds on $h$
and $h_1$, including $80Cm5^m/(\eta\epsilon_1)$.
The contradiction proves the finite bound. All integer
choices may use strict rational upper approximations.

## 2. The frequencies on a selected set

Return to binary logs. Use $K=\log W$, $\theta=\log3$,
$\gamma=1-\theta/2$, $R=\lceil K^{2/3}\rceil$ and fixed
$\sigma,\omega>0$. Partition a fixed number of time
intervals into $n_*$ cells in total, with even endpoints.
Take selected cells in $[\sigma K,\infty)$ and join
touching ones into runs $[s_i,s_i+l_i)$ satisfying
$\gamma s_i\le UK+O(1)$. Lengths and positive gaps
are bounded below by fixed positive multiples of $K$.
Choose $0<\rho<\min(1,\omega/2)$ and an integer $L\ge2$
which is a power of two. At **every** cell start $a$
consider the $J$ windows
$$
 [a,a+T),\qquad T=\rho K L^{-j},\quad 0\le j<J .
$$
Divide each into $B\ge100$ equal half-open slots. A
mark means intersection with a selected half-open cell.
Call a window light if at most $B/100$ slots are marked.
Require at least $J/2$ light windows at each anchor,
where $J/2>J_*(1+\lceil\log A\rceil)$ for this $B$.

Choose $\lambda>0$ with $\lambda K$ below half each
positive run gap and $B\lambda K\le10^{-3}\min T$.
For any integer multipliers, not all zero, satisfying
$|h_i|\le2^{l_i+\lambda K}$, we claim
$$
 \left|\alpha\right|>W^{-U-\omega/4},\qquad
 \alpha=\sum_i h_i3^{s_i/2-R}2^{-s_i-l_i}.                  \tag{2}
$$
For a computable cutoff use effective positive lower
bounds on the fixed margins and proportional lengths,
including each positive gap as a fraction of $K$. Use
upper bounds on the fixed counts and rounding errors.

Take the first run with nonzero multiplier and let $a$
be its start. If (2) fails, divide by $3^{a/2-R}2^{-a}$.
Omitting zeros, the resulting sum of
$h_i3^{u_i/2}2^{-u_i-l_i}$, $u_i=s_i-a$, has modulus
at most $2^{-\omega K/4+\theta R+O(1)}$. For each light
window choose an empty slot wholly in its last tenth
and cut there. No selected run crosses the cut.
The omitted tail costs at most
$n_*2^{-.9\gamma T+\lambda K}$. As $\gamma>1/5$ and
$\min T$ is proportional to $K$, the retained sum has
modulus at most $2^{-.17T}$ for large $K$.

Among the retained runs group those with nonzero
multipliers by maximal strings of consecutive marked
slots. Ignore strings with no such run. Write $a_i,b_i$
for the relative start and end of group $i$ measured
from $a$, and $w_i=b_i-a_i$, using the first and last
participating runs in the group. Then $a_1=0$,
$\sum w_i\le T/100$ and $a_{i+1}-b_i\ge T/B$. The
endpoints are even integers. The group contribution is
$3^{a_i/2}2^{-b_i}H_i$ with
$$
 H_i=\sum_{t\text{ in group }i}
       h_t3^{(u_t-a_i)/2}2^{b_i-u_t-l_t}\in\mathbb Z .
$$
We have $|H_i|\le n_*2^{w_i+\lambda K}$. Its last
term has binary order at most $l_t+\lambda K$. Every
earlier term has order at least $l_t$ plus the preceding
gap, so $H_i\ne0$ and $\nu_2(H_i)\le w_i+\lambda K$.

For $M$ the last $b_i$ take
$x_i=2^{M-b_i}3^{a_i/2}H_i$. The successive orders lie
in $[M-b_i,M-a_i+\lambda K]$ and decrease by at least
$T/(2B)$. In any relation of smaller log height the
last participating term would have uniquely lowest
order. In particular the sum is nonzero. At infinity
its modulus is at most $2^{M-.17T}$. Keep the factors
$2^{M-b_i}$ and $3^{a_i/2}$ at the finite places,
including those of the first coordinate. Replacing
only the first real coordinate by the sum gives total
log at most
$$
 -.17T+b_1+\sum_{i>1}(w_i+\lambda K+\log n_*)\le-T/8 .
$$
Indeed $b_1=w_1$ and $B\log n_*=o(T)$. The tested
integers have log magnitude at most $4T$, which
also bounds their finite-place losses. This gives a
bad scale $T$ at every light window, contradicting
Section 1 once $\min T>H$.
