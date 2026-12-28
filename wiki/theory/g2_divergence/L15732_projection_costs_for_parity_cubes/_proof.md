---
name: theory/g2_divergence/L15732_projection_costs_for_parity_cubes/_proof
desc: |
  Separate the vertices in a fixed prefix and average over
  nested subgroups. Price every matching shift and the
  graph shift to find both sharp lower envelopes.
tags: []
sources: []
created: 2026-12-27T09:59:25Z
updated: 2026-12-27T09:59:25Z
---

# theory/g2_divergence/L15732_projection_costs_for_parity_cubes/_proof

***

We use the weights, budgets and notation in the
[[theory/g2_divergence/L15732_projection_costs_for_parity_cubes/_index|statement]].
All logs have base two. A layer of length zero has
probability one. In a counting norm reciprocal order zero
means the maximum.

## 1. A cube in the exact slice

Write $J_n(x)$ for the number of odd departures in $n$
steps of $T$. The first $n$ parity letters are in bijection
with residues modulo $2^n$. Indeed the first bit fixes the
branch, and on that class the next state runs bijectively
through the residues modulo $2^{n-1}$. For a fixed low
word of length $b$ with $k$ odd letters, increasing the
start by $2^b v$ increases the state at $b$ by $3^k v$.

Fix the dimension $t$. For the moment leave every shift
allowed. Split $n$ consecutive letters into layers
$n_0,\ldots,n_t$. Specify a set of allowed words in
each layer $j$, all of count $k_j$, of fair mass $b_j$.
Use a uniform base. Independently sample direction $i$
uniformly among the multiples of
$2^{n_0+\cdots+n_{i-1}}$ modulo $2^n$, for $1\le i\le t$.
One may keep just a fraction $\delta$ of the allowed
concatenations, by any rule. The chance that all vertices
belong to the retained set is at least

$$
\delta^{2^t}\prod_{j=0}^t b_j^{2^j}.                         \tag{1}
$$

For $t=0$ this is the density. The first layer is common
to all vertices. Condition on an allowed first word.
Write $\delta_w$ for the retained fraction in this fiber.
The remaining base is uniform and the remaining shifts
have their prescribed subgroup laws because multiplication
by $3^{k_0}$ is invertible. The first direction is now
unrestricted. Conditional on all the other directions,
the two parallel faces have independent uniform bases.
Their joint probability is the square of the probability
for one face. Average and apply Jensen, then induction on
the remaining layers and finally Jensen in $\delta_w$.
This proves (1), including empty layers.

Use first every word at each specified count. The mean
cube count on this rectangle of shifts is at least
$2^n\prod_j b_j^{2^j}$. Successive power means bound
the mixed counting norm below by that mean times the
product of side lengths raised to their reciprocal
orders. The directions can be assigned to the layers in
any order, independently of the nesting of the norms.
Assign them in decreasing order of $\rho_i$. Take
$n_j/n\to\omega_j$, $k_j/n_j\to x_j$ on positive layers
and total count tending to proportion $p$. The resulting
lower bound on the normalized log is

$$
\sum_{j=0}^t \omega_j
 \left(1-2^j(1-H(x_j))+\sum_{i=1}^j\rho_{(i)}\right),
\quad \sum_j\omega_j=1,\quad\sum_j\omega_j x_j=p.             \tag{2}
$$

Here $H$ is binary entropy. The binomial coefficient
is within a factor $n_j+1$ of $2^{n_j H(k_j/n_j)}$,
by taking a mode at bias $k_j/n_j$. Round lengths and
counts and then move $o(n)$ letters to fit any prescribed
total of proportion tending to $p$. There is room since
$0<p<1$. A retained fraction $2^{-o(n)}$ costs $o(1)$ in
(2).

The maximum in (2) equals $E_t$ in the statement. For
the upper bound insert the multiplier $u$ for the count
constraint and maximize $H(x)+ux/2^j$ at
$x_j=2^{u/2^j}/(1+2^{u/2^j})$. For equality take a
minimizer of the maximum of the $t+1$ displayed terms
defining $E_t$. It exists because the maximum tends to
infinity at both ends. At a minimum the derivatives
$x_j-p$ of the active terms straddle zero, by the
one-sided derivative test. Choose their convex weights
$\omega_j$ to give zero. This gives equality. In
particular $u>0$ since $p>1/2$.

## 2. Removing collisions

Reserve $2t$ low bits. In pair $i$ for $0\le i<t$
choose the odd position $2i+e_i$ with $e_i\in\{0,1\}$.
For the suffix state $y$ after these pairs the start is

$$
3^{-t}\left(2^{2t}y-\sum_{i=0}^{t-1}3^{t-1-i}2^{2i+e_i}\right)
 \pmod {2^\ell}.
$$

This follows by expanding $T$ on that word. Substitute
$y=y_0+\sum_i e_i w_i$ from a suffix cube at length
$n=\ell-2t$ and count $j_\ell-t$. The starts form a cube
since $2^{e_i}=1+e_i$. Its directions have distinct
valuations $2i$. Any two vertices differ modulo $2^{2t}$
by considering the least differing valuation. Each
direction depends injectively on its own $w_i$, and the
base depends injectively on $y_0$. Thus the suffix
lower bound survives rejection of coincident vertices.
For the tilted version, the product on the exact slice
is $z^{2^t j_\ell}$. Pointwise domination and homogeneity
give the asserted bound.

## 3. Rounding the correction

After $n$ letters write
$U_n(x)=2^n 3^{-J_n(x)} T^n(x)-x$.
It is constant on each residue and equals the sum of
$2^a/3^{J_{a+1}(x)}$ over odd departures $0\le a<n$.
For a rounded lift we need the integer coordinates of
a cube to close as well.

The maximizing biases in (2) are nonincreasing. Within
each positive layer divide the word into blocks of length
$\lceil\sqrt n\rceil$ and one possible shorter block.
Prescribe counts by differences of the floors of the
proportional cumulative count in that layer. This keeps
the exponential rates $b_j$ by the binomial bounds.
Every prefix of length $a$ now has at least $pa-o(n)$
odd departures, uniformly, since the limiting cumulative
profile is concave and lies above its chord. Hence
$0\le U_n\le 2^{o(n)}$ since $p\log 3=1$.

For $t\ge1$ take $N>t(t+1)^{2^t}$ fixed and reserve
$K=tN$ initial letters. Put one odd letter at position
$iN+a_i$ in each block, $0\le a_i<N$. Use the layer
construction in the suffix of length $n=\ell-K$ at
total count $j_\ell-t$. Before rounding, the scaled
correction for the whole word equals

$$
B(y)+\sum_{i=0}^{t-1}D_i(a_i),\qquad
B(y)=\xi_\ell 2^K 3^{-t} U_n(y),\qquad
D_i(a)=\xi_\ell 3^{-1-i}2^{iN+a}.
$$

For a given suffix $y$ color the grid of positions by
the rounded sum minus the rounded $B(y)$ and minus
$\sum_i\lfloor D_i(a_i)\rfloor$. There are at most $t+1$
colors, since rounding commutes with integer translations
and is monotone. A color of density $\eta\ge1/(t+1)$
contains a product of two different positions on each
axis. Indeed choose two positions independently on each
axis. All corners have the color with probability at
least $\eta^{2^t}$, by averaging over the last pair,
squaring and applying Jensen and induction to the
slices. Repetition costs at most $t/N$.

There are boundedly many boxes and colors, and
$2^{o(n)}$ possible rounded values of $B(y)$. Keep one
common choice of the three, retaining a fraction
$2^{-o(n)}$ of the allowed suffixes. On this box the
integer coordinate is a constant plus separate functions
of the positions. Each integer direction is fixed. The
binary base and directions are still injective by the
formula of Section 2 with $2t$ replaced by $K$ and
$2i+e_i$ by $iN+a_i$. Each direction has valuation in
its own block, so every vertex is distinct modulo $2^K$.
Apply (1) with thinning. The case $t=0$ is immediate.

## 4. Paying for a projection

The proof now concerns exactly the numerical constraints
in the statement. Let $\lambda_1\ge\cdots\ge\lambda_t$
lie in $[0,1]$, with endpoints $\lambda_0=1$ and
$\lambda_{t+1}=0$. Define

$$
K(\lambda)=\min_u\sum_{j=0}^t
 (\lambda_j-\lambda_{j+1})F_j(u).
$$

The derivative of $F_j$ is $2^{u/2^j}/(1+2^{u/2^j})-p$.
The weighted average is strictly convex, with its minimum
in $(0,2^t)$ since $1/2<p<2/3$. In particular
$K(\varnothing)=h$. Bounding a maximum by a convex
combination from below gives

$$
E_t(\rho)\ \ge\ K(\lambda)+\sum_{i=1}^t\lambda_i\rho_{(i)}.
                                                               \tag{3}
$$

For an ordered list of prices $v$ use the following
$\lambda=L(v)$.

* In the scalar case replace every price by the mean.
  Empty lists stay empty. This keeps the linear term
  on equal reciprocals.
* In the mixed case the lists below are nonincreasing.
  Keep them for $t<5$. For $t\ge5$ replace the first
  two entries by $1,v_1+v_2-1$. The checks below give
  nonincreasing lists in $[0,1]$ after this change.
  The change adds $(1-v_1)(\rho_{(1)}-\rho_{(2)})\ge0$
  to the linear term on the sorted reciprocals.

The sorted assignment maximizes the pairing by exchanging
inversions. Thus (3) pays at least $\sum_i v_i\rho_i$
in the original axis order, in addition to the constant
$K(L(v))$. Give match $i$ the price

$$
k_i=K(L(k_0,\ldots,k_{i-1}))
$$

and give both graph sides the same price $\mu$ solving

$$
\mu=K(L(k_0,\ldots,k_{d-2},\mu)).                             \tag{4}
$$

We use these equations only through the finite depths
below. The right side is continuous and nonincreasing on
each verified bracket. In fact $F_{j-1}\ge F_j$ by
$(1+x^2)/2\ge((1+x)/2)^2$, and increasing a cumulative
weight $\lambda_j$ moves mass from $j-1$ to $j$.
The same monotonicity holds after either price change.
The derivative sign at the minimizer is not needed for
this monotonicity.

For each piece multiply (3) by its weight times its
width. Its constant pays its own price, and its linear
terms pay for its contributions to the earlier budgets
and, for a graph side, to the opposite side. Multiply the
two graph inequalities by $2^{-d}$. Adding gives the
following lower bound on cost, with no width cap needed.

$$
B(d)=\sum_{i=0}^{d-2}2^{-i-1}k_i+2^{1-d}\mu.                  \tag{5}
$$

It suffices throughout to use nonnegative prices at most
the corresponding $K$ values.

## 5. All depths and both optima

The [[theory/g2_divergence/L15732_projection_costs_for_parity_cubes/evidence/_index|numerical certificate]]
checks (4) by opposite strict signs at the ends of
a rational interval. It bounds each $K$ by bracketing
the zero of the derivative and evaluating the objective
on the whole bracket. Here are lower bounds from (5).
The starred entries use the same price for every
remaining group, justified below.

| Depth | Scalar | Mixed |
| ---: | ---: | ---: |
| 1 | 0.90806610 | 0.90806610 |
| 2 | 0.89660013 | 0.89437820 |
| 3 | 0.89231100 | 0.88676263 |
| 4 | 0.89167514866 | 0.88367611 |
| 5 | 0.89198225 | 0.88333394104 |
| 6 | 0.89231914 | 0.88366423 |
| 7 | 0.89251361 | 0.88387631 |
| 8 | 0.89259756 | 0.88356200* |
| Larger | 0.89224577* | 0.88356200* |

For the scalar tail keep $k_0,\ldots,k_7$ and take
$3/5$ thereafter, including the graph. At dimension
eight the computed $K$ exceeds $3/5$. At dimension
nine the mean price is below $2(1-p)$, and appending
$3/5<2(1-p)$ preserves this inequality. Use (2) with
masses $2p-1,2(1-p)$ at $0,t$ with respective biases
$1,1/2$. This gives constant $2(1-p)$ and pays the
linear term for the scalar order.

For the mixed tail keep $k_0,\ldots,k_6$, all larger
than $7/20$, and take $7/20$ thereafter. At $t\ge8$
the last mass $7/20$ moves to layer $t$, while all
earlier positive masses are on layers through seven.
For this last mass bound $F_t(u)$ from below by the
tangent $1+(1/2-p)u$. This produces the same function
for every such $t$. At $t=7$ split off mass $7/20$ at
layer seven and apply the same tangent there. The
certificate verifies a positive derivative by $u=256$
and a minimum above $7/20$ for this common function.
In each tail all weights after the retained prices sum
to the remaining geometric mass. This proves the
bounds at arbitrary depth.

For attainment take depth four in the scalar model and
five in the mixed model. Use one piece of each group.
At each minimizing $u$ for $K$ put
$r_i=F_{i-1}(u)-F_i(u)$. In the scalar case these
differences decrease. Choose their mean as the common
reciprocal order. Every initial sum of the differences
is at least the corresponding multiple of the mean.
Thus layers zero and $t$ tie at the maximum and carry
all mass. In the mixed case use the differences directly
in dimensions one through three. They decrease and
all layers tie. On a graph side of dimension five take

$$
(\rho_1,\ldots,\rho_5)=(r_2,r_2,r_3,r_4,r_5)
$$

in match order with the graph axis last. Here $r_1<r_2$
and the list is nonincreasing. Layers one through five
tie strictly above zero's value, while layer zero has
zero mass. The price change costs nothing on the equal
first two reciprocals. In all cases the values are in
$(0,1)$ and the objective at this $u$ meets (3) with
equality, including the original price pairing. Dimension
zero has no orders to choose.

Give each graph side width $1/(1+\rho_*)$. Solve the
match equations backwards with equality. The order
comparisons and positivity of all widths are strict
ball checks except for the prescribed ties. This
attains (5) for the envelope and pins down both
constants. Exactly these depths minimize since the
other bounds are strictly larger. The same lower bounds
hold if any piece is charged a larger rate.

**Common width and mean order.** In the scalar case write
$b$ for the common width and $r$ for the common mean
reciprocal order in the groups with axes. The graph
budget gives $b(1+r)\ge1$. The table already gives a
strict lower bound above $0.89198$ except at depth four.

There the dimensions are $0,1,2,4$ with weights
$1/2,1/4,1/8,1/8$, combining the two graph sides.
Use $h$ at zero. At each other dimension take masses
$1-\lambda,\lambda$ on layers $0,t$ in (2), with biases
$y,x=(p-(1-\lambda)y)/\lambda$. Use the following exact
choices.

| $t$ | $\lambda$ | $y$ |
| ---: | ---: | ---: |
| 1 | 1 | 0.70 |
| 2 | 0.92 | 0.85 |
| 4 | 0.83 | 0.95 |

All biases lie in $[0,1]$. Averaging over pieces at
dimension $t$ gives a lower bound per unit width of

$$
 (1-\lambda)H(y)+\lambda(1-2^t(1-H(x)))+t\lambda r.
$$

With the indicated group weights the constant exceeds
$0.89347692$ and the coefficient of $r$ is $179/200$.
Multiplying by $b\ge1/(1+r)$ proves the claim. This
calculation uses only the common means, so the pieces
need not have identical distributions of orders.

## 6. Depth error with the actual local rates

Use a fixed nesting at each dimension and the limsup
log rate $c_t$ with count $\lfloor p\ell\rfloor$.
Changing a reciprocal order by $\eta$ changes the
normalized log norm by at most $|\eta|$ in the cyclic
case. The one-axis norm comparison passes through
the outer norms by monotonicity. For a rounded lift a
direction is the difference of two lifted vertices,
so there are at most $2^{2\ell}$ possible values.
This gives $2|\eta|$ and still gives continuity.

The function $c_t$ is convex in the vector of reciprocal
orders. At any sufficiently large length the norm is
positive by (a). For a fixed nonnegative array and two
order vectors with reciprocals $\rho,\sigma$, the norm
at $\theta\rho+(1-\theta)\sigma$ is bounded by the product
of the respective norms to powers $\theta,1-\theta$.
Indeed, starting at the innermost axis, apply Hölder
at each step to the product of the two preceding bounds.
On one axis with reciprocal $\tau=\theta r+(1-\theta)s>0$
and $0<\theta<1$, the Hölder exponents have reciprocals
$\theta r/\tau,(1-\theta)s/\tau$. A zero reciprocal
uses the maximum. If $\tau=0$ both sides use maxima.
The endpoint weights are immediate. The fixed nesting,
lift and deletion rule ensure that the input array is
the same for all orders. Taking normalized logs and
then upper limits preserves the convexity inequality.

Consequently each group can use one piece with the
mean reciprocal vector, weighting by the fractions
of its total width. This leaves all projected widths
unchanged and does not increase cost, including on the
scalar restriction. Zero widths contribute nothing.
Under the cap we now minimize a continuous function
on a compact set at each depth. Widths one and
reciprocals zero are feasible.

Consider any calculation at depth $d>D$. The groups
after the first $D-1$ matches have total **weight**
$2^{1-D}$. Their original cost is at least $2^{1-D}B$,
where $B=B_s$ or $B_m$ as appropriate. Indeed remove
the axes corresponding to the first $D-1$ matches
and divide these group weights by $2^{1-D}$. This
leaves exactly the budgets at depth $d-D+1$. Dropping
axes cannot increase $E_t$ since it removes layers
from the maximum in (1) of the statement and cannot
increase any surviving sum of largest reciprocals.
Thus each original rate dominates the smaller
envelope by (a), and (b) gives the claimed cost.
No compatibility of actual rates across dimensions
is assumed.

Retain the first $D-1$ matches of a longer calculation
and replace all later groups by two graph sides of width
one and all reciprocals one. Their combined weight is
that of the deleted groups. Each earlier projection
therefore receives at least as much as before. At
dimension $D$, specifying the base and its $D$ immediate
neighbors determines the whole cube, even with the
lift. Hence the full sum is at most
$\binom{\ell}{\lfloor p\ell\rfloor}^{D+1}$, giving
a replacement cost at most $(D+1)h\,2^{1-D}$.

In the mixed case choose reciprocal zero for the last
axis instead. Both graph budgets still hold by width
one. The maximum over the last shift is bounded by
the count for the face omitting that axis. This
pointwise bound holds in any nesting by replacing
the cube function before taking any norm. Summing
over the remaining directions gives at most the
$D$th power of the slice size. Thus the mixed replacement
cost is at most $Dh\,2^{1-D}$. Subtracting the lower
bound $2^{1-D}B$ on the discarded cost and taking the
infimum proves (c). Calculations at depths at most $D$
need no replacement.
