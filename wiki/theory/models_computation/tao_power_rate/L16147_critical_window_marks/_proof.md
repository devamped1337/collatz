---
name: theory/models_computation/tao_power_rate/L16147_critical_window_marks/_proof
desc: |
  Compare all paths to a fixed grid and realize each interior
  grid point with an actual start. Restore the elapsed clocks.
  The joint coalescence probabilities on a finite grid solve
  the heat equation and yield the Pfaffian by differencing.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16147_critical_window_marks/_proof

***

Use the [statement](_index.md) and L16146 for the finite-list
law, with the same $F$, the sparse set $D=\{y:\Lambda(y)=y\}$
and label $W$. We first expose enough bits that only a short
interval of odd counts matters.

## 1. The sites after a prefix

Take $c>1/(1-\theta p_*)$, $m=\lceil cL\rceil$, $B=b-m$.
Write $x=2^m v+r$ with $0\le r<2^m$, $\zeta=r/2^m$.
Here $v$ is uniform on the integer octave of exponent $B$,
independent of $r$. At date $m$ each window start has state
$$
       \big(3^j v+\lfloor3^j\zeta\rfloor+d,\ j\big),
                  \qquad j=J_m(y),                               \tag{5}
$$
where $j,d$ are functions only of $r$ and the starting offset.
This follows by lifting by $2^m$, which adds $3^j$ to the
site without changing the count. By L16096(e), the set of
coordinates $(j-m/2)/L$ converges in Hausdorff distance in
probability to $[z_-,z_+]$. The coordinate of $x$ tends in
probability to zero by its binomial law.

We also need $|d|\le 1+L^{12}$ simultaneously with probability
tending to one. Here are details. By L16096(b) with $L/b\to0$,
every path crosses $t-\theta J_t\ge L$ by $m$ with high
probability. At the first crossing put $k=J_t$ and
$u=T^t y-3^k2^{-t}x$. The initial width contributes at most
one. Each odd departure at $i<t$ contributes
$2^{-(t-i)}3^{k-J_i-1}\le1/3$ since $i-\theta J_i<t-\theta k$.
Thus $0\le u\le1+t/3$. At each pair $t,k$ only $O(m)$ integer
sites occur. At this date the set of crossing starts and their
grouping by site for fixed $k$ depend only on $x\bmod 2^t$.
For each such group choose the least offset. Its remaining
parities are fair conditional on that prefix, by the odd slope
$3^k$ on unread bits. The displacement $u$ updates on each bit
$e$ by $(3^e u+e)/2$. The conditional expected square root is
bounded by
$$
                 \frac{1+\sqrt3}{2\sqrt2}\sqrt u+1 .
$$
The coefficient is less than one. The final square root has
conditional mean $O(\sqrt L)$ per representative. Markov's
inequality and a union bound over $O(L^3)$ groups prove the
claim since $d$ differs from the final displacement by less
than one. All conditions just imposed except the choice of $v$
can be tested on $r$.

## 2. Cover and realization

Take $s=\lfloor c_0 b\rfloor$ with $c_0>0$ sufficiently small,
$n=s-m$. Except with probability tending to zero no window
path sees $D\cup F$ by $s$. Indeed L16146, proof (2), gives
$\#\{y\le X:y\in D\}\ll X^{1-\eta}$ for some $\eta>0$.
Sites through $s$ have size at most $2^{b+s+2}$, and at a
given date at most $s$ there are at most $2^s$ inverse images
per site. The union bound gives
$$
              O((s+1)2^{L-\eta b+(2-\eta)s}).
$$
For each fixed finite grid of (5) with exponents $O(\sqrt b)$
and shifts of logarithmic size $O(\sqrt b)$ the same conclusion
through $n$ holds conditionally on $r$, by L16146, proof (3).

Fix a small $a>0$. Enlarge $[z_-,z_+]$ by $a$ at each end and
round the corresponding exponents $m/2+zL$ outwards to integers
$J_0,J_1$. These are nonnegative since $c>1$. For fixed $k$
form the grid
$$
       j_i=J_0+\lfloor i(J_1-J_0)/k\rfloor,\qquad 0\le i\le k,
$$
with sites (5) and $d=0$. At $s$ every actual state is a grid
state except with probability vanishing as first $b$ and then
$k$ tend to infinity. To see this, use
`short_intervals_grid` in
`paper/parts/p02_two_starts/short_intervals.tex`. That lemma
says that with $n$ fair bits the states after $n$ steps from
$$
  3^j V+\lfloor3^j\phi\rfloor+w,\qquad
 0\le j\le D_0,\quad |w|\le H_0,
$$
with initial counts $j$, are covered by the equally spaced
rounded grid in $j$ with $w=0$ in the stated order of limits.
It requires $D_0/\sqrt n$ convergent and finite,
$\ln(2+H_0)=o(\sqrt n)$ and is uniform for $0\le\phi<1$.
Here take $V=3^{J_0}v+\lfloor3^{J_0}\zeta\rfloor$,
$\phi=\{3^{J_0}\zeta\}$, $D_0=J_1-J_0$, $H_0=1+L^{12}$.
Conditional on $r$, $V$ has fair low $n$ bits since $n\le B$
and its multiplier is odd. The first ratio tends to
$\lambda(z_+-z_-+2a)/\sqrt{c_0}$ and the logarithmic condition
holds. Add back $J_0$ to all counts. Section 1 puts the window
in this family with high probability.

Conversely, take any fixed interior coordinate $z$ and
deterministic $j=m/2+zL+o(L)$ integral. Choose a window start
with closest count at $m$, breaking ties by least offset. Its
count differs by $o_{\Pr}(L)$ by Section 1. This selection uses
only $r$. Compare (5) with the grid state of exponent $j$,
$d=0$. In increasing exponent order the two sites are related
by a factor $3^{|\Delta j|}$ and a translation of logarithmic
size $O(L)$ on the good event. The lower site has fair low
$n$ bits conditional on $r$. L14135 bounds the conditional
failure of agreement at $s$ by
$$
            \min\left(1,C\frac{1+|\Delta j|+\sqrt L}{\sqrt n}\right)
$$
there. Its expectation tends to zero. This proves realization
for any fixed finite list of interior points. At $z=0$ use
$x$ itself by the last observation on its count in Section 1.
All comparisons include the counts at $s$.

## 3. Keeping the clocks and the entire image

For each fixed grid, including any fixed extra comparison points,
apply L16146 conditionally on $r$ to (5) with $d=0$. This is
uniform in the phases, since the result holds along every
deterministic sequence of phases and all log shifts are
$O(\sqrt b)=o(B)$. Start the clocks at absolute time $m$ and
initial count $j$. For a residual duration $t$ the time coordinate
changes by the rule
$$
 \frac{m+t-b/\gamma}{\sigma_b}
       =\frac{M_B}{M_b}\frac{t-B/\gamma}{\sigma_B}
                      -\frac{m}{2M_b}.
$$
The count coordinate with numerator $\gamma(j+J_t)-B/2$
and denominator $M_B$ undergoes exactly the same affine change.
Here $M_B/M_b\to1$, and $j/M_b-m/(2M_b)\to 2\sqrt\gamma\,\lambda z$
at limiting coordinate $z$. Translation invariance therefore
gives precisely the Brownian starts of the statement and the
joint label law. Section 2 justifies restoring these absolute
records on all represented paths. Indeed they meet with equal
counts before any visit to $D\cup F$, so the complete records
coincide. Eventual agreement is also preserved in both directions
because a meeting persists.

We give the approximation details. Consistency under deletion
realizes any countable family of coalescing motions on a common
space. For ordered starts a distance $d$ apart, the probability
of distinct images at one is $\operatorname{erf}(d/2)$ by
reflection. The expected number of images on a finite grid of
successive spacings $d_i$ is
$$
                      1+\sum_i\operatorname{erf}(d_i/2).
$$
Indeed the image is ordered. On increasing finite grids dense
in an interval of length $A$ and including both ends this
expectation increases to $1+A/\sqrt\pi$. The full count is
almost surely finite by monotone convergence. Adding any fixed
countable set of further points does not change it, by comparing
the means for the two dense unions. Independent labels can be
shared on this whole image. The probability of missing any image
on a finite subgrid is at most the difference of the two expected
counts, tending to zero with the mesh and the endpoint margins.
Enlarging the interval by total length $d$ similarly adds any
new image with probability at most $d/\sqrt\pi$.

Use the finite outer grid of Section 2, augmented with zero.
As an inner grid take every one of these points strictly inside
the original support and, if necessary, extra interior points
approaching both ends. Add any extra points also to the outer
grid. For fixed $a,k$ the inner grid is realized with probability
tending to one. The permanent partition on both grids converges
jointly by L16146. The limiting probability of an outer class
absent from the inner grid is at most the expected difference
of their Brownian counts, bounded by $O(a)+o_k(1)$ by the
preceding calculation. In this estimate the limits $b\to\infty$
precede $k\to\infty$. The covering failure also tends to zero
in this order.

Consequently, up to a probability with arbitrarily small upper
limit, the actual classes correspond bijectively to the inner
grid classes, with the class of $x$ identified by zero. In fact
the fixed-grid exact agreements ensure consistency even when
an actual path and an inner grid path are represented by different
outer paths in the same permanent class. Ordering the list by
$h$ is continuous on the limiting distinct endpoints for each
fixed partition. The limiting list on the inner grid misses an
image of the original interval with probability tending to zero
as its mesh and endpoint margins vanish. Applying these comparisons
to bounded continuous tests and sending $a\downarrow0$ proves
the list and exact agreement claims.

The extreme images are those of the two boundary starts, proving
the two marginal normals. With $F=\{1\}$ the marks are hits with
probability $\rho$ independently per endpoint. The maximum endpoint
has a continuous law, so the upper clock test gives (2), and testing
only hit labels gives $\mathbb E\rho^{|U|}$ for eventual visits.

## 4. The image count by finite differences

For an even skew matrix write $\operatorname{pf}$ for its
Pfaffian, the sum over pairings with permutation signs and with
the empty value one. In this proof the Fredholm Pfaffian is
$$
 \operatorname{Pf}_{[0,A]}(J-qK)=
 \sum_{m\ge0}\frac{(-q)^m}{m!}
     \int_{[0,A]^m}\operatorname{pf}\big(K(x_i,x_j)\big)_{i,j=1}^m
                     \,dx_1\cdots dx_m .                         \tag{6}
$$
Each entry of the displayed block matrix is a two by two block.
We derive (6) for the Brownian image count without using a
continuum duality theorem.

First take $2m$ ordered starts $x_1\le\cdots\le x_{2m}$.
For $t>0$ write $G_t$ for the skew matrix with upper entries
$g((x_j-x_i)/\sqrt t)$. Then
$$
 \Pr\{\text{each }x_{2i-1},x_{2i}\text{ has merged by }t\}
                             =\operatorname{pf}G_t .               \tag{7}
$$
For a proof, in the strict chamber each pairing product satisfies
the heat equation with generator $\tfrac12\sum_i\partial_i^2$,
since the pairs use disjoint variables and
$\partial_t g(r/\sqrt t)=\partial_r^2 g(r/\sqrt t)$.
At an adjacent tie the corresponding rows coincide outside
their common two columns, with upper entry one between them.
Subtract one row and the same column from the other and expand
the Pfaffian. This deletes the tied pair with positive sign.
The event has the identical recursion. If a prescribed pair
coincides it contributes no condition. If the tie is between
two prescribed pairs, the two outer neighbors must merge, which
by order also includes the middle point. Deletion consistency
then applies in either case. At time zero in the strict chamber
the value vanishes for $m>0$. Run independent motions to their
first meeting, evaluating the heat solution with remaining time.
This is a bounded stopped martingale, first stopping also at
$t-\epsilon$ and then letting $\epsilon\downarrow0$. A meeting
exactly at $t$ has probability zero by the pair law. The boundary
recursion, the strong Markov property and induction from the empty
matrix give (7), including repeated starts.

Partition $[0,A]$ into $n$ cells of length $\Delta=A/n$ for
$A>0$. Let $B_i$ indicate that the two ends of cell $i$ have
distinct images at one. The number of grid images minus one is
$\sum B_i$. For any choice of $m$ cells use the ordered list of
their paired ends, repeating a shared end when two chosen cells
are adjacent. Write $G=G_1$ on this list and $J_m$ for the block
diagonal matrix with upper entry one in each skew pair. Then
$$
              \mathbb E\prod_{\rm chosen} B_i
                           =\operatorname{pf}(J_m-G).             \tag{8}
$$
In fact expansion in the adjacent entries of $J_m$ deletes any
subset of whole pairs with positive sign. A remaining set of $l$
pairs contributes $(-1)^l$ times (7) on those pairs. This is
inclusion and exclusion.

In each pair of $G-J_m$ keep its first row and replace the
second by their difference (first minus second) divided by
$\Delta$. Make the identical column transformation. The
two by two matrix for this operation is
$$
              \begin{pmatrix}1&0\\1/\Delta&-1/\Delta\end{pmatrix}.
$$
The resulting Pfaffian is $\Delta^{-m}$ times (8), since each
transformation contributes determinant $-1/\Delta$ and the sign
change of the original matrix contributes $(-1)^m$.
For cells with left endpoints $x<y$, $r=y-x$, the resulting
off-diagonal block is
$$
 \begin{pmatrix}
 g(r)&(g(r)-g(r+\Delta))/\Delta\\
 (g(r)-g(r-\Delta))/\Delta&
 (2g(r)-g(r-\Delta)-g(r+\Delta))/\Delta^2
 \end{pmatrix}.                                                   \tag{9}
$$
The within-cell upper entry is $(1-g(\Delta))/\Delta$.
These entries are uniformly bounded, including $r=\Delta$,
by the first two derivative bounds on the positive half-line.
They tend to the kernel in the statement at distinct points,
including $-g'(0)=1/\sqrt\pi$ within each pair.

Now expand $\mathbb E\prod_{i=1}^n(1-q B_i)$. For fixed $m$
the sum over sets of $m$ cells from (8) tends to the integral
in (6) divided by $m!$. Indeed (9) gives a Riemann sum with
factor $\Delta^m$, bounded entries and convergence off the
diagonals. Permuting whole pairs preserves the Pfaffian.
If $C$ bounds the transformed entries, the absolute Pfaffian
is at most $(C\sqrt{2m})^m$ by the determinant bound of Hadamard
and $\operatorname{pf}(H)^2=\det H$ for skew matrices $H$.
Thus the series is dominated by the summable bounds
$(|q|AC\sqrt{2m})^m/m!$ for $m\ge1$. Take $n$ through powers
of two. The grid counts increase to $|U|$, and the product
is $(1-q)^{\sum B_i}$. Bounded convergence for $0\le q\le1$
proves (3) with $q=1-p$. At $A=0$ both sides are one.
At $p=0$ all images must coincide, equivalent by order to
coalescence from the two ends. This has probability $g(A)$.

## 5. Reading a mark

For a binary mark take $F$ containing every defect. Then
$f(y)=f(W(y))$ by avoidance up to the first site in $D\cup F$.
Its natural mean is therefore the probability of one under the
natural $W$ law. Given the limiting image list the marks are
independent between entries. All are one with conditional
probability $p^{|U|}$. Equation (3) proves the asserted formula
including the factor $p$ for the first entry. Apply the same
argument to the complementary mark to obtain (4) for a window
of length $2^L$.

More explicitly, the event for this last window is $H\ge2^L$.
Sandwich the strict scaled survival event by these events with
$L$ rounded on either side of $\lambda\sqrt b$. Changing either
endpoint of $I$ by $d$ changes its image with probability at most
$|d|/\sqrt\pi$ by the grid comparison in Section 3. This proves
continuity and the limit at every positive $\lambda$. At zero
the limiting survival is one since $P_0(p)=1$. As $A$ grows the
image count tends to infinity in probability. For any fixed
number of equally spaced starts spanning the interval, the
probability that any adjacent pair coalesces tends to zero.
For $0<p<1$ this proves decay to zero of both terms in (4).
Thus the limiting law is proper.
