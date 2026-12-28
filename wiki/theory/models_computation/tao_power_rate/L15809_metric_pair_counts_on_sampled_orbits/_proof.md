---
name: theory/models_computation/tao_power_rate/L15809_metric_pair_counts_on_sampled_orbits/_proof
desc: |
  Estimate the second moment for translated boxes by
  closed walks of frequencies. Use a mesh of sample
  lengths and boxes to pass to almost every multiplier.
tags: []
sources: []
created: 2026-12-27T00:30:17Z
updated: 2026-12-27T00:30:17Z
---

# theory/models_computation/tao_power_rate/L15809_metric_pair_counts_on_sampled_orbits/_proof

***

We first prove the finite estimate (2) in the
[statement](_index.md) and its consequence for boxes.
Use $N$ for the common list length and $g$ for the mean of
the two energy gains. For the application to pairs these are
$n$ and $0.0001-\delta/2$.

## An estimate uniform in the size of the integers

Let $w_d$ count the tuples in $U$ having $|D(\mathbf i)|=d>0$. Then

$$
 \sum_d w_d^2\ll N^{2m-1-g},\qquad M=|\{d:w_d>0\}|\le N^m.
$$

Indeed absolute values cost a factor two. Each signed output
multiplicity is dominated by that for the full Cartesian sample.
Fixing the $m-2$ remaining coordinates and using the triangle
inequality in $\ell^2$ on the translates of the two-coordinate count
costs at most $N^{m-2}$ in norm. The squared norm of the
two-coordinate count is the inner product of the individual
difference histograms, at most $C N^{3-g}$ by Cauchy-Schwarz.
For $U$ empty the estimate is immediate.

For a nonempty set of active frequency coordinates $A\subseteq\{1,\dots,r\}$,
take one sign in each and restrict those coordinates of $h$ to
$H_j\le|h_j|<2H_j$ for positive dyadic $H_j$, fixing the others to
zero. On the positive support of $w$ let
$$
 C_{d,e}=\#\{h,k\text{ in this frequency block}:dh=ek\}.
$$
This real symmetric matrix is positive semidefinite, being a Gram
matrix of counts at each vector frequency. For any integer $l\ge1$,

$$
 \|C\|\le(\operatorname{tr} C^l)^{1/l}
          \ll_{l,\eta,r} M^{1/l}\Big(\prod_{j\in A} H_j\Big)^{1+\eta}.
                                                                  \tag{3}
$$

To prove this, expand the trace as closed walks. Given the starting
positive integer and the $l$ pairs of vector labels, all subsequent
vertices are uniquely determined, because at least one coordinate is
active. At each active coordinate the product of the $l$ positive
absolute $h$ labels must equal the product of the $l$ absolute $k$
labels. There are $H_j^l$ choices on the first side, and
$O_{l,\eta}((2H_j)^{l\eta})$ on the second. Indeed the number of
ordered $l$-factorizations of $n$ is
$\prod_{p^e\parallel n}\binom{e+l-1}{l-1}=O_{l,\eta}(n^\eta)$.
For large $p$ bound the factor by $l^e\le p^{\eta e}$ and for the
finitely many smaller primes absorb the supremum of a polynomial
in $e$ times $p^{-\eta e}$ into a constant. Multiplying the bounds
over coordinates proves (3). There is no dependence on the size of
the orbit integers.

The Fourier coefficient of a torus interval of length $s$ is bounded
by $\min(s,1/|h|)$ for $h\ne0$, and by $s$ at zero. A box has the product
bound. Split positive and negative outputs, reflecting the box and
translation for the latter. For fixed sign, $d$ and frequency
vector $h$, translation of an individual box only multiplies
its Fourier coefficient by a scalar of modulus one. Thus the
absolute value of the coefficient summed over the tuples at
that signed output is bounded by $w_d$ times the product bound.
On squaring and integrating a centered block, only equal
vectors $dh=ek$ contribute. All entries of the counting matrix
are nonnegative, so these absolute bounds suffice. Orthogonality and (3) bound the $L^2$ norm of a centered
frequency block by
$$
 C\|w\|_2 M^{1/(2l)}
 \prod_{j\notin A}s_j
 \prod_{j\in A}\min(s_j,H_j^{-1})H_j^{(1+\eta)/2}.
$$
The dyadic sum of each active factor is $O_\eta(s_j^{(1-\eta)/2})$
by splitting at $1/s_j$. The inactive factor satisfies the same
bound. The triangle inequality and $l\ge m/\eta$ prove (2) upon
squaring. For an elementary justification, first average each
interval indicator against the kernel
$K_L(t)=L^{-1}|\sum_{k=0}^{L-1}e^{2\pi i kt}|^2$ on the circle.
It is nonnegative of integral one, has Fourier multipliers between
zero and one and is $O_\delta(1/L)$ outside distance $\delta$ of
zero by the geometric series. The averaged indicators converge to
the originals off their boundaries and are bounded by one.
Take products, prove the finite Fourier estimate and pass to the
limit. A nonzero integer multiplier makes each boundary null.

## Almost-everywhere transfer

Take $m$ fixed infinite integer lists with the required energy
bounds on every prefix, a fixed integer offset and any prescribed
fixed mask of tuples, omitting output zero. Use an arbitrary
array of translations indexed by tuples, the same for every
prefix. Restrict the mask to the first $N$ positions in each
list. For a fixed box corner $z$ on the torus let each side
start at $z_j$ in a fixed orientation and have length in
$[0,1]$. For almost every vector multiplier,
$$
 \#\{\mathbf i\in U:D(\mathbf i)\alpha+t_{\mathbf i}\in B\bmod1\}
          =V\#U+o(VN^m) .                                     \tag{4}
$$
The error is uniform over sides with product $V\ge N^{-1-b}$
for each $0\le b<g$, and over restrictions to rectangles of
sample indices. Each mask, array and corner has its own
exceptional set. Periodicity transfers the estimate from
the unit cube to real multipliers. We can take a common set
of full measure for countably many choices.

Here are the details. Fix $b<b'<g$ and choose $\eta>0$ so small that
$-g+b'+(2+b')\eta<0$. The normalized second moment after division
by $V^2N^{2m}$ in (2) is then $O(N^{-c})$ for some $c>0$ whenever
$V\ge N^{-1-b'}$. At $2^L\le N<2^{L+1}$, cover the integer
prefix endpoints of the $m$ lists by a mesh of spacing
$\lceil2^L/L\rceil$ from zero through $2^{L+1}$, including the final
endpoint. Take the whole sample length to be $2^{L+1}$ in (2), and
restrict $U$ by these index prefixes. Mesh each side length
geometrically down from one with ratio $1+1/L$ to below
$(2^{L+1})^{-1-b'}$. Keep boxes of product at least
$(2^{L+1})^{-1-b'}$. There are only polynomially many grid tests
in $L$. By the second-moment bound the measure of an error greater
than $V(2^{L+1})^m/L$ in any test is summable in $L$. The measures
of the unions of all later bad events tend to zero.

For large $L$ every desired volume $\ge N^{-1-b}$ has bracketing
grid boxes within a relative factor $(1+1/L)^r$ and above the grid
threshold. Counts on nested prefixes and nested boxes are monotone.
Changing all the index endpoints to their bracketing values changes
the size of $U$ by $O_m(N^m/L)$, even for arbitrary fixed marks.
This gives (4) for index prefixes and then all index rectangles by
inclusion and exclusion. Take a countable sequence $b\uparrow g$.
The same bracketing covers open or closed boundary conventions by
taking strict bracketing lengths. Boundaries at any prescribed fixed
corner are null after the countable union of nonzero integer frequencies.

## The sampled orbit

The sites of an unbounded orbit are all distinct since a repetition
would force eventual periodicity. For the first $n$ sampled sites,
take a containing consecutive prefix of length $N\ll n^{1+\delta}$.
When $\delta>0$ one has $n\ge N^{1-\delta}$ eventually, since
$(1+\delta)(1-\delta)<1$. The first row for a fixed polynomial in
[[theory/models_computation/tao_power_rate/L15808_equal_sums_on_many_polynomial_orbit_segments/_index|L15808]] bounds the energy by $O(n^3 N^{-g})=O(n^{3-g})$. For $\delta=0$
use monotonicity of energy and the full prefix estimate with
$N\asymp n$. Increasing the constant covers the initial prefixes.

Clear the common denominator of $P$ by multiplying the values
by that integer and dividing $\alpha$ by it. This preserves
null sets. Use (4) for the two integer lists of opposite sign
obtained from the same values. Exclude the diagonal and omit
zero differences. Only $O_P(1)$ other pairs have zero difference.
Indeed $P$ is eventually strictly monotone and unbounded in
magnitude, so there are only finitely many ties between distinct
positive integer inputs. Restoring those pairs changes the count
by $o(n^{1-b})$ even with arbitrary translations.

Sum over the $2^r$ orientations at corner zero with common
side length $s n^{-(1+b)/r}$. A constant factor in the volume
threshold is harmless on slightly increasing $b$ in the threshold.
The index intervals leave $|I|\,|J| n^2+O(n)$ pairs in the mask.
This proves (1), including the interval restriction. A countable
union over all positive starts and rational polynomials gives
the simultaneous assertion for each prescribed choice.

## Common shifts on a small set

In dimension one take $F$ as in the statement and denote
its upper box dimension by $d_F$.
For $b'>b$ and $d'>d_F$ sufficiently close to these endpoints, cover
$F$ at dyadic sample scale $n\asymp 2^l$ by at most
$O((l\,2^{l(1+b')})^{d'})$ balls of radius
$2^{-l(1+b')}/l$. Apply (2) on the preceding grids at their centers,
with the side lengths also enlarged and decreased by twice this radius.
For desired widths $\gg 2^{-l(1+b)}$ the added bracketing loss is
$o(1)$ relatively. The summed bad-event measure is bounded by a
polynomial in $l$ times
$2^{l(-g+b'+(1+b')d'+O(\eta))}$, which is summable by choice of
parameters. Here upper box dimension is the limit superior
of the logarithm of the number of balls needed divided by the
logarithm of the reciprocal radius as the radius tends to zero.
Bracketing once more proves uniformity over $z\in F$.
The possible zero differences still cost only $O_P(1)$.
