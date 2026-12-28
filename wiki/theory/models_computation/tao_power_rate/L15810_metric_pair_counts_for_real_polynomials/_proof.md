---
name: theory/models_computation/tao_power_rate/L15810_metric_pair_counts_for_real_polynomials/_proof
desc: |
  Bound the energy of rounded values. Compare nearby
  real frequencies in Fourier blocks or average over
  one coefficient before selecting the multiplier.
tags: []
sources: []
created: 2026-12-27T00:30:17Z
updated: 2026-12-27T00:30:17Z
---

# theory/models_computation/tao_power_rate/L15810_metric_pair_counts_for_real_polynomials/_proof

***

We prove the [statement](_index.md) using the first
fixed-polynomial row of [[theory/models_computation/tao_power_rate/L15808_equal_sums_on_many_polynomial_orbit_segments/_index|L15808]]. In (a) we need a version
of its proof with integer parts. In (b) we use its estimate
on a monomial. We give the one-coordinate case of the
trace argument in the proof of [[theory/models_computation/tao_power_rate/L15809_metric_pair_counts_on_sampled_orbits/_index|L15809]], equation (3),
and adapt the passage to boxes and index rectangles
from equation (4) there. All logarithms below are natural
unless marked otherwise. Implicit constants may depend
on all fixed data at the step in question.

## Rounding the polynomial values

Write $E(A)$ for the number of equal ordered two-term sums
in a list $A$, with multiplicity by index. This is also
the sum of squares of the signed difference counts.
We first show that for any fixed nonconstant real polynomial
$P$,
$$
              E((\lfloor P(X_i)\rfloor)_{i<n})
                            \ll n^{3-g}.                       \tag{3}
$$
Rounding can create new identities, so the exact energy
estimate alone would not justify (3).

Here are the modifications to the proof of [[theory/models_computation/tao_power_rate/L15808_equal_sums_on_many_polynomial_orbit_segments/_index|L15808]]. Use its
first row on $M\ge N^{1-\delta}$ retained sites of one
segment of $N$ distinct sites, with $K=N^g$ and $A=1.04$.
We show the same bound $O(M^3/K)$ on the rounded list.
Use the integer labels
$$
              p(x)=\lfloor P(x)\rfloor-\lfloor P(0)\rfloor.
$$
Their fibers have bounded size depending on $P$, since
$|P'|$ is bounded below by a positive constant on a monotone
tail. Removing the inputs below any fixed threshold costs
$O_P(M^2)$ identities by fixing three entries. On the tail
reflect the labels if needed to make them positive, and
keep one input per label. In the contradiction argument
an energy at least $M^3/K$ therefore leaves
$\gg_P M^3/K$ identities. These initial operations concern
only the proof of (3).

Apply the popular difference and compatible pair construction
of [[theory/models_computation/tao_power_rate/L15808_equal_sums_on_many_polynomial_orbit_segments/_index|L15808]] to those distinct labels. It uses only exact
additive identities on positive reals. The labels in the
selected factor-four band come from $O_P(1)$ dyadic input
bands since $|p(x)|\asymp_P x^d$, $d=\deg P$. Choose a
most populated band $[Y,2Y)$ after removing the vertices
with too many incompatible partners. The neighborhood
bound there gives $\gg_P M/(K(\log N)^2)$ inputs
in this band. In particular $Y>N^{1.045}$ for large
$N$. Otherwise the occupation estimate of [[theory/models_computation/tao_power_rate/L15808_equal_sums_on_many_polynomial_orbit_segments/_index|L15808]], used
through $2N^{1.045}$, bounds their number by
$$
         O(N^{0.99275}+N^{0.49}(1+\log N)^2),
$$
since $1.045\cdot0.95=0.99275$. This is too small because
$1-g-\delta\ge0.9998$.

Use the notation of the geometric selection and entropy
recurrence in that proof. Set $w=x/Y$ and let $R(w)$
be $P(Yw)-P(0)$ with the same choice of sign as the labels,
divided by its largest absolute scaled coefficient. The scale
is $\asymp_P Y^d$. Use the same division and reflection
on $p(x)$ to obtain the actual output $z$. Thus
$$
          z=R(w)+O_P(Y^{-d})=R(w)+o(N^{-1.0401}).
$$
The smooth $R'$ and $(wR')'$ have constant sign and
magnitude comparable to one on $[1/2,3]$, by dominance
of the leading term. Use the fixed-polynomial choices
$s=t=T_*=W_0=1$ of [[theory/models_computation/tao_power_rate/L15808_equal_sums_on_many_polynomial_orbit_segments/_index|L15808]]. Keep the rescaled integer
labels, including their exact differences, everywhere
in the graph and the random variables.

We check the uses of smoothness. At cell width $h=N^{-a}$,
$0\le a\le1.04$, the time blocks, deletions, and separated
slopes refer to the inputs and are unchanged. In particular
$q\le N^{1/2}$ and the two deletion exponents are at most
$0.99$ and $0.999795$, strictly below $1-g-\delta$.
An output interval of length $r_0$ pulls back after enlargement
at both ends by $O_P(Y^{-d})$. The input interval estimate
therefore still gives $O_P(N(r_0+1/q))$ surviving sites.
This covers both the terminal bound and conditioning on the
last partner in the recurrence.

Let $m$ be the final number of outputs, $B_*=N/m$, and
$L_*=\max(1,|E_0|/m)$ for the compatible differences $E_0$.
The graph bounds (4) of [[theory/models_computation/tao_power_rate/L15808_equal_sums_on_many_polynomial_orbit_segments/_index|L15808]] give
$$
 B_*\ll_P K N^\delta(\log N)^2,\qquad
 B_* L_*\ll_P K^2 N^\delta(\log N)^{10}.
$$
With $\rho=1/q$ the alternative input has ratio
$\lambda\exp(O(\epsilon))$ to the original input, where
$\epsilon=N^{-\max(a,0.51)-0.0001}=o(h)$ and
$\rho\ll|\lambda-1|\ll B_*\rho$. The actual output gap
between alternatives satisfies
$$
       D_*=R(\lambda w)-R(w)+O_P(\epsilon+Y^{-d}).
$$
The smooth difference has derivative of constant sign
and magnitude comparable to $|\lambda-1|$, by using
$(wR')'$ between $w$ and $\lambda w$. Thus a given gap
cell and slope confine $w$ to an interval of width
$O_P(h/\rho)$, giving $O_P(1)$ cells of the actual output
at width $h/\rho$. The $O(B_*)$ slope count follows from
spacing, and $|D_*|\ll_P B_*\rho$ still holds.

All remaining entropy comparisons use exact differences
of the chosen labels and the same conditional pools.
In particular the two observations $X-Z,Y-Z'$ have
difference $(X-Y)+(Z'-Z)$ exactly, with letters now
denoting the random outputs of [[theory/models_computation/tao_power_rate/L15808_equal_sums_on_many_polynomial_orbit_segments/_index|L15808]]. Thus its recurrence
(5) has the same loss $3\log(B_*L_*)+O_P(1)$. Its first
row takes at most 62 updates, since the update uses
only the rotation denominators and $T_*=1$. The final
lower bound for $\log m$ has coefficient of $\log N$
at least
$$
       1.04-372(g+\delta/2)-g-\delta
       \ge 1.04-374/10000>1
$$
up to an $O_P(\log\log N)$ additive loss. This contradicts
$m\le N$ and proves the rounded segment estimate.

An unbounded deterministic orbit cannot repeat a site.
Take a containing orbit prefix of length
$N=\lceil C n^{1+\delta}\rceil$ for a sufficiently large
fixed $C$. If $\delta>0$, then $n\ge N^{1-\delta}$
eventually since $(1+\delta)(1-\delta)<1$. Use $M=n$.
For $\delta=0$ bound by the full prefix energy with
$N\asymp n$. This proves (3). Directly using [[theory/models_computation/tao_power_rate/L15808_equal_sums_on_many_polynomial_orbit_segments/_index|L15808]] on
$P(x)=x^k$ gives the same estimate for the integer powers.

For part (a), in any sample prefix of length $N$ let
$w_u$ count masked pairs with $\lfloor|y_{ij}|\rfloor=u$.
We obtain
$$
                     E_N=\sum_{u\ge0}w_u^2\ll N^{3-g}.          \tag{4}
$$
Indeed let $w_{u,d}$ also specify the signed difference $d$
of the two integer parts. Bounded $c_{ij}$ allow only
$O(1)$ choices of $d$ at each $u$. Cauchy-Schwarz gives
$$
             E_N\ll\sum_{u,d}w_{u,d}^2
                   \le\sum_d\left(\sum_u w_{u,d}\right)^2,
$$
and the last expression is bounded by (3). Restricting
the mask can only decrease the bin counts.

## Fourier estimates on real multipliers

Work on a fixed compact multiplier cube $Q$. For any finite
sum of exponentials of real vector frequencies $\xi_\nu$,
$$
 \int_Q\left|\sum_\nu a_\nu e^{2\pi i\alpha\cdot\xi_\nu}\right|^2
 d\alpha
 \ll_Q\sum_{m\in\mathbb Z^r}
       \left(\sum_{\xi_\nu\in m+[0,1)^r}|a_\nu|\right)^2 .     \tag{5}
$$
Majorize the cube indicator by a constant times the product
over coordinates of $(1-(x/R)^2)_+^3$ for fixed large $R$.
Two integrations by parts give one-dimensional transform
decay $O_R((1+|\xi|)^{-2})$. In the expansion the weight
between two unit cubes is thus bounded by a product of
summable inverse-square sequences in their index differences.
Use $2ab\le a^2+b^2$ on their masses to obtain (5).

For $|y|\ge\lambda>0$, the image of measure on $Q$ under
$\alpha\mapsto\alpha y+t\bmod1$ has density $O_{Q,\lambda}(1)$.
In each coordinate a period count gives $O_Q(1+1/|y|)$.
This transfers torus $L^1$ errors without assuming the
image is uniform.

For a box with lengths $s_j$ and volume $V$, smooth its
indicator by convolution in each coordinate with
$$
 K_L(x)=L^{-1}\left|\sum_{d=0}^{L-1}e^{2\pi i d x}\right|^2 .
$$
The kernel is nonnegative of mass one, with Fourier
multipliers in $[0,1]$ vanishing at $|d|\ge L$. The
geometric sum gives $K_L(x)\ll\min(L,1/(L\|x\|^2))$,
where $\|x\|$ is distance to the nearest integer.
Translating an interval by $x$ changes it in $L^1$ by
at most $2\|x\|$. Integrating and telescoping the product,
using its unchanged coordinate masses, gives torus error
$$
                    O_r(V\log(2L)/(L\min_j s_j)).              \tag{6}
$$

In the smoothed count subtract $V$ for each pair, removing
the constant Fourier term. Group the remaining modes $p$
by nonempty support $A$, signs of active coordinates,
and dyadic sizes $H_j\le|p_j|<2H_j$ for $j\in A$.
Also separate the two signs of $y$. Each term has
vector frequency $yp$ and coefficient of magnitude at most
$$
               \prod_{j\notin A}s_j
                   \prod_{j\in A}\min(s_j,H_j^{-1}),           \tag{7}
$$
by integration on each interval. Translations affect only
the phases. In (5) for a single block we may therefore
use (7) squared times the number of ordered encounters
in the same unit frequency cube.

## Parallel labels for part (a)

Use any subset of the masked pairs in a parent prefix of
length $N$, imposing the cutoff for now. Put
$L=\lceil N^{3(1+g)/4}\rceil$. By (4) the number with
$|y|\le8L$ is at most
$$
            ((8L+2)E_N)^{1/2}\ll N^{2-(1+g)/8}.
$$
Their centered contribution has $L^1(Q)$ norm
$O_{Q,\lambda}(VN^{2-(1+g)/8})$. For the larger frequencies
the total smoothing error in $L^1(Q)$ is bounded by
$O_{Q,\lambda}(VN^2\log(2L)/(L\min_j s_j))$ by (6).

Let $S$ be the centered smoothed sum on these larger
frequencies. We show
$$
 \int_Q |S|^2
 \ll_Q E_N\left(\log(2L)V+
             \log^2(2L)V^2\sum_{j=1}^r s_j^{-2}\right).        \tag{8}
$$
Within one block let $yp,y'q$ be in the same unit cube.
For $i,j\in A$,
$$
          |y|\,|p_iq_j-p_jq_i|\le |q_i|+|q_j|<2L .
$$
Since $|y|>8L$, each integer minor vanishes. The labels
are parallel with the same coordinate signs.

For fixed labels $p,q$, one active coordinate already
bounds the number of ordered data pairs by $O(E_N)$.
Indeed, $1/2\le|p_j/q_j|\le2$ and
$\big||p_j|\,|y|-|q_j|\,|y'|\big|\le1$ imply
$\big||p_j/q_j|u-v\big|\le4$ for the magnitude bins $u,v$.
Each bin has boundedly many partners in each direction.
Sum $w_u w_v$ using $2w_u w_v\le w_u^2+w_v^2$.

Write $a=|A|$. For $a\ge2$ the number of parallel
ordered label pairs in the block is
$O_r(\log(2L)\prod_{j\in A}H_j)$. Indeed write
$p=dv,q=ev$ in one primitive signed direction, with
$d,e>0$. On a dyadic range $D\le d<2D$ we have
$d/2\le e\le2d$, hence $O(D^2)$ choices of $d,e$.
Every active $v_j$ is nonzero and has magnitude at most
$2H_j/D$. The number of directions is at most
$O_r(D^{-a}\prod_{j\in A}H_j)$, including when one
coordinate has no choice. Sum $D^{2-a}$ over the dyadic
ranges. For $a=1$ use $H_j^2$ label pairs.

Take square roots in (5) and sum norms over the blocks.
Splitting at $1/s$ gives
$$
 \sum_{H\ {\rm dyadic}}\min(s,H^{-1})\sqrt H\ll\sqrt s,
 \qquad
 \sum_{H\le L,\ H\ {\rm dyadic}}\min(s,H^{-1})H\ll\log(2L).
$$
Use the first sum for $a\ge2$, with $s_j\le\sqrt{s_j}$
on inactive coordinates. For support $\{j\}$ use the
second sum with inactive product $V/s_j$. Squaring and
summing over the finitely many support and sign choices
proves (8). This last case accounts for the shortest-side
condition in the statement.

## Averaging one coefficient for part (b)

Write $\nu=(i,j)$ and $d_\nu=X_i^k-X_j^k\ne0$.
For dyadic $N,H$ use **all** off-diagonal pairs in the
parent prefix of length $N$ and positive integer labels
$H\le l<2H$. Put
$$
 R(w)=\#\{(\nu,l): l d_\nu=w\}.
$$
For every $\epsilon>0$,
$$
                \sum_w R(w)^2
                    \ll_\epsilon N^{3-g+\epsilon}H^{1+\epsilon}.
                                                                    \tag{9}
$$
Here is the integer trace calculation. The multiplicities
of the signed integers $d_\nu$ have squared norm
$O(N^{3-g})$ by the monomial bound following (3). On their
support the matrix counting label pairs $l d=l'd'$ is
positive semidefinite, being the Gram matrix of the
indicator vectors of the sets of products at each $d$.
Its quadratic form on the multiplicities is the left side
of (9).

For a positive integer $t$, the trace of its $t$th power
counts closed walks with a label pair per edge.
The starting vertex and labels determine the entire walk.
The two products of $t$ labels must coincide since all
vertices are nonzero. Given the $H^t$ choices on one side,
there are $O_{t,\epsilon}(H^{t\epsilon})$ choices on the
other. In fact the number of ordered positive factorizations
of $m$ into $t$ factors is
$\prod_{p^e\parallel m}\binom{e+t-1}{t-1}\ll_{t,\epsilon}m^\epsilon$.
For large primes the factor is at most $t^e\le p^{e\epsilon}$.
For each remaining prime its polynomial growth in $e$ costs
a bounded factor beyond $p^{e\epsilon}$. Since there are
at most $N^2$ starting vertices, taking the $t$th root
of the trace with $t\ge2/\epsilon$ bounds the operator
norm by $O_\epsilon(N^\epsilon H^{1+\epsilon})$. This
proves (9).

Now let $C_{N,H}(u)$ count the ordered pairs of terms with
$$
            |l y_\nu(u)-l' y_{\nu'}(u)|\le1.
$$
The coefficient of $u$ inside the absolute value is
$z=l d_\nu-l'd_{\nu'}$. For each fixed integer $z$ the
number of terms is at most (9), by Cauchy-Schwarz on $R$
and its translate. On any fixed bounded interval of $u$
the measure per term is $O(1/(1+|z|))$, including $z=0$.
Sum up to $|z|\le N^4H^2$ at a logarithmic cost. The
remaining terms cost $O(1)$ altogether since there are
at most $N^4H^2$ terms. For every $\eta>0$, taking
$\epsilon<\eta/2$ in (9) and using Markov's inequality
gives for almost every $u$
$$
               C_{N,H}(u)\ll_{u,\eta}
                         N^{3-g+\eta} H^{1+\eta}              \tag{10}
$$
on all dyadic $N,H$. Indeed the exceptional measures
are summable on this double grid, and finitely many
exceptions can be absorbed in the constant. Use increasing
bounded intervals and countably many $\eta\downarrow0$.
This full-measure set depends on the orbit, the dates,
$k$ and the prescribed array $v_{ij}$. It precedes any
choice of mask, translations or corner.

Fix such a $u$ and impose $|y_\nu|\ge\lambda$. On a
Fourier block, apply (10) in one active coordinate,
using the common sign of the labels there. In each other
active coordinate one label confines the other to an
interval of length at most $2/\lambda$. Thus for any
submask the number of same-cube encounters is at most
$$
           O_{u,\eta,\lambda,r}
                 \left(N^{3-g+\eta}\prod_{j\in A}H_j^{1+\eta}\right).
$$
Use (5), (7), and the dyadic sum
$$
       \sum_H\min(s,H^{-1})H^{(1+\eta)/2}
                       \ll_\eta s^{(1-\eta)/2}
                     \qquad(0<\eta<1).
$$
Summing norms and squaring gives the bound
$$
             O_{Q,u,\eta,\lambda}(N^{3-g+\eta}V^{1-\eta})     \tag{11}
$$
on the integral of the squared centered count. The bound
is independent of the smoothing order. Letting that order
tend to infinity gives (11) for the original count as
well, by (6) and boundedness for each fixed finite mask.

## Small frequencies in part (b)

For $k\ge2$ or $b(r-1)<1$ we can include even arbitrarily
small frequencies. Use (11) at cutoff one. We bound the
rest before any choices that may depend on $u$. Choose
$b<b'<g$ with $b'(r-1)<1$ when $k=1$, put $V_0=N^{-1-b'}$,
and take
$$
   W_N(u)=\sum_{\nu:\ |y_\nu(u)|<1}
                   \min\{V_0^{-1},|y_\nu(u)|^{-r}\}
$$
over the full off-diagonal prefix. Exclude the countable
set of $u$ making any $y_\nu(u)=0$. Changing variables
term by term and splitting the integral at $V_0^{1/r}$
gives
$$
 \int_{\mathbb R} W_N(u)\,du
 \ll_r (1+\log N)V_0^{-1+1/r}
                         \sum_\nu |d_\nu|^{-1}.                \tag{12}
$$
The logarithm allows $r=1$. Sort the distinct positive
sampled integers as $z_1<\cdots<z_N$. For $a>l$,
$$
              z_a^k-z_l^k\ge (a-l)a^{k-1}.
$$
Hence the reciprocal sum is at most
$2\sum_{a=2}^N a^{1-k}(1+\log a)$, which is
$O(N\log(2N))$ for $k=1$ and $O(\log^2(2N))$ for $k\ge2$.
In the first case $(1+b')(1-1/r)<1$, and in the second
this exponent is below two. Thus (12) is $O(N^{2-\xi})$
for some $\xi>0$. Markov's inequality gives
$W_N(u)\le N^{2-\xi/2}$ eventually on dyadic $N$ for
almost every $u$. Again countably many rational $b'$
suffice before the later choices. Intersect this set
of coefficients with the one for (10) whenever we use
the small-frequency estimate.

For these $u$ and $V\ge V_0$, a small-frequency hit has
integral over $Q$ at most
$$
      O_Q(\min(1,V|y_\nu|^{-r}))
       \ll_Q V\min(V_0^{-1},|y_\nu|^{-r})
$$
by the period count. The nominal volume term satisfies
the same bound. This gives $L^1(Q)$ error
$O_Q(VN^{2-\xi/2})$ for the small part of any submask.

## Simultaneous limits

We now prove (1). In (b) fix a coefficient $u$ as above.
In either case now fix the mask, translations and corner.
All exceptional sets of multipliers below are for these
fixed data. Take a compact cube $Q$ and use dyadic
parent lengths $N$. Fix $b<b'<g$, and in (a) also
$h<h'<g$. Use rational upper exponents satisfying the
strict inequalities needed above. Test boxes with
$V\ge N^{-1-b'}$, in (a) also
$\min_j s_j\ge N^{-(1+h')/2}$.

In (a) the two first moments divided by $VN^2$ are
$$
        O_{Q,\lambda}\left(
             N^{-(1+g)/8}+\log(2N)N^{-(1+g)/4}\right).
$$
By (4) and (8) the second moment divided by $V^2 N^4$
is $O_Q(\log^2(2N)(N^{b'-g}+N^{h'-g}))$.
In (b) the same normalization in (11) costs a power
$-g+b'+(2+b')\eta<0$ on taking $\eta$ small. Any restored
small part has the first moment bound just proved.

Use a mesh of sample prefix endpoints of spacing
$\lceil N/\log N\rceil$ from zero through $N$, including
both endpoints, in each index. Mesh the side lengths
downward from one in ratio $1+1/\log N$ to below
$N^{-1-b'}$. Retain the boxes passing the tests above.
At each prefix pair restrict the original mask to these
two prefixes. The number of tests including orientations
is polynomial in $\log N$. Markov's inequality on each
part at threshold $VN^2/\log N$ gives a summable total
exceptional measure over dyadic $N$. The measures of
the unions of all later exceptions tend to zero.

For $N/2\le n\le N$, bracket the original counts by nested
prefixes and boxes. The strict slack in the exponents
keeps the bracketing grid points within the tested range.
The prefix changes alter the mask size by $O(N^2/\log N)$
and the box volume changes by $O_r(V/\log N)$. Thus the
main terms change by $O_r(VN^2/\log N)$. Use strict
brackets at moving faces and take the full circle at
length one. The fixed faces are null for each nonzero
frequency and there are only countably many pairs.
Inclusion and exclusion now give the result for all
sample intervals $I,J$. Exhaust the multiplier space
by compact cubes. Countably many upper exponents cover
all the stated ranges without claiming uniformity at
their open endpoints.

## Restoring pairs and passing to cubes

In (a) without inner errors a nonconstant polynomial
has derivative bounded away from zero in absolute value
on a monotone tail. Apart from finitely many pairs,
distinct positive integer inputs then have output gaps
bounded below by a positive constant. Indeed a fixed
early input has only finitely many partners in a bounded
output range. In degree at least two the absolute derivative
tends to infinity. Even with bounded errors only finitely
many pairs then have $|y_{ij}|<1$. In (b) with
$v_{ij}=R(X_i)-R(X_j)$ use the same separation argument
for $uX^k+R(X)$, nonconstant except for at most one $u$.
In each case the finite exceptions cost $O(1)=o(Vn^2)$
even if some frequencies vanish.

Include corner zero among the fixed tests. Use its $2^r$
orientations with sides $s n^{-(1+b)/r}$. A slight increase
of the volume exponent absorbs $s^r$. In (a) take the side
exponent slightly above $b$ as well. This works since
$r\ge2$, including equality. In (b) preserve $b(r-1)<1$
when needed. The orthants give (2), counting a shared
face only once. The full mask has
$\#U_n=|I|\,|J|n^2+O(n)$ uniformly. Countable intersections
give the simultaneous data assertions.

For the compact set in (a), fix $b$ and $F$ before taking
the exceptional set of multipliers for this assertion.
Choose $d'>\dim_{\rm box}^{+}F$ and $b'>b$ so close that
$$
              (1+b')d'/r < g-b'.
$$
Set $h'=b'$. At dyadic length $N$ cover $F$ by
$O(a_N^{-d'})$ sup balls of radius
$a_N=N^{-(1+b')/r}/\log N$. Test cubes centered at the
negatives of the net points, with the same prefix grids
and a geometric mesh of radii of ratio $1+1/\log N$
between $N^{-(1+b')/r}$ and $1/4$, including its endpoints.
These boxes pass both enlarged thresholds. The extra
test count costs the power $(1+b')d'/r$ and logarithms.
The normalized second moment saves $g-b'$ up to logarithms,
and both first moments save more since $g\le1/10000$.
Summability persists. For each fixed $s>0$ the desired
radius eventually exceeds the minimum grid radius by
a factor tending to infinity. At a nearest net point
strictly bracket this radius decreased and increased
by $a_N$. Both volume errors are relatively $o(1)$,
uniformly over the shifts. This proves the last assertion
without excluding a separate null set for each moving face.
