---
name: theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/returns
desc: |
  Control coefficient heights to remove multiple poles.
  A common step then repeats a state inside one lap. Zero
  transverse slopes constrain both the exceptional tiles
  and the discrepancy over a full lap.
tags: []
sources: []
created: 2026-12-26T11:42:40Z
updated: 2026-12-26T11:42:40Z
---

# theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/returns

***

We complete [[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/_proof|the proof of L15512]]
using the [[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/poles|slope comparison (19) to (21)]]
and the arithmetic inputs stated there. The common binomial
in (21) accounts only for the squarefree part. We must first
rule out polynomial growth of coefficients along its step.

## A height bound for minimal sums

Use a finite set $S$ of rational places containing infinity.
For $x\in\mathbb Q^\times$ put
$$
                D_S(x)=\prod_{v\notin S}\max(|x|_v,|x|_v^{-1}).
$$
If $x_1+\cdots+x_h=0$ is a sum of nonzero rationals with no
nonempty proper vanishing subsum, put
$H=\mathcal H([x_1:\cdots:x_h])$ and $D=\prod_i D_S(x_i)$.
Then
$$
                         H\ll_{h,S}D^{O_{h,S}(1)}.                \tag{22}
$$

For $h=2$ the ratio is $-1$. For $h\ge3$ view the coordinates
on the relation hyperplane as forms in $x_1,\ldots,x_{h-1}$.
At each place in $S$ omit a coordinate of largest absolute
value. The remaining $h-1$ forms are independent. By the
product formula the product of evaluations at these places
is at most $D^2/H$. Indeed the product over all $h$ coordinates
and places in $S$ is at most $D$, and
$\prod_{v\notin S}\max_i|x_i|_v\le D$. On scaling the first
$h-1$ coordinates to a primitive integer vector the product of
absolute values of the scaling factor over $S$ equals
$\prod_{v\notin S}\max_{i<h}|x_i|_v\le D$. The resulting product
of evaluations is at most $D^{h+1}/H$. The projective height
of these $h-1$ coordinates lies between $H/(h-1)$ and $H$
by the relation.

If $H>D^{2h+4}$ this product is strictly below the inverse
square root of the height of the primitive vector. The
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|rational Subspace Theorem]]
in dimension $h-1\ge2$ for the finitely many choices of
forms yields a finite list of additional rational relations,
one of which holds. Each uses a proper nonempty support
by writing it in the first $h-1$ variables.

For each additional relation partition its terms into
minimal vanishing parts. Include the omitted indices as
singleton blocks. There are at least two blocks and at
least one has size at least two. Within each nonsingleton
block induction applied with the fixed coefficients bounds
the heights of all ratios of original coordinates by a fixed
power of $D$ times a constant. Sum the original coordinates
in each block. These sums are nonzero and form a shorter
minimal vanishing sum by the original hypothesis. Each has
$D_S$ bounded by a constant times a power of $D$. Indeed
factor out one coordinate and use
$D_S(u)\le\mathcal H([1:u])^2$ on the sum of ratios, whose
height is polynomially bounded by clearing their denominators.
Induction on the block sums now bounds all ratios across the
blocks as well. Since $H$ is bounded by the product of the
heights of the ratios to one coordinate, this proves (22).

## Polynomial coefficients

Let $\rho_i$ be distinct positive rational $S$-units and
$R_i$ nonzero rational polynomials. Suppose
$$
                       \sum_i R_i(j)\rho_i^j                      \tag{23}
$$
is expressible as a sum of boundedly many rational $S$-units
on a set of positive upper density of positive integers $j$.
Then every $R_i$ is constant.

Discard the finitely many polynomial zeros. Split each equality
into minimal vanishing parts. The product of $D_S$ over all
terms is at most polynomial in $j$, since the exponential
factors are units and the rational polynomial values have
polynomial height. By (22) every ratio within a part has at
most polynomial height. Two different bases in one part would
contradict exponential growth of the height of their ratio
raised to $j$, since the polynomial factors cost only powers
of $j$. Here positivity excludes a ratio of $-1$.

In the part containing $R_i(j)\rho_i^j$ divide by $\rho_i^j$.
This expresses $R_i(j)$ as a sum of boundedly many $S$-units
of polynomial height, using the ratio bounds again. For
$j\le J$ there are only $O((1+\log J)^{O(1)})$ possible such
sums, by bounding each prime exponent by $O(1+\log J)$.
A nonconstant polynomial takes each value at most its degree
many times, contradicting positive upper density.

## Resolving the progressions

Use the [[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/directions|univariate decomposition]]
of $\mu_+$. For each primitive direction $U$ take a common
positive integer $t$ clearing the rational powers and torsion
in (19) for its factors. In the nonzero slope case use the
common $t$ of (21). With $Z=X^U$ each univariate denominator
divides a product of powers of polynomials
$$
              1-\rho Z^t,\qquad \rho=\lambda^{t\ell}q^{-t\kappa}.
$$
Group numerator exponents modulo $t$ and take partial fractions
in $Z^t$. Apart from a finite Laurent polynomial the series
is supported on finitely many progressions. Relative to
representatives $B'+jtU$ for $j\ge0$, the late coefficients
of each progression have form (23), with positive rational
bases supported at two and three.

Combine progressions on the same coset of the step subgroup
in that direction. Translating the index by an integer and
absorbing a fixed exponent shift by (7) leaves (23) of the
same form. Progressions in different directions intersect at
most once, since two intersections would make their directions
parallel. Thus each late coefficient of (23) is the collected
coefficient of that class in the original series, including
zero at empty positions.

Up to index $J$ there are $O(1+J)$ contributing defect terms
before collection, by the linear count and positive step
weight. Every contribution relative to the chosen representative
is an $S$-unit for a single finite $S$ containing infinity, two,
three, and the primes of the nonzero tile constants. Indeed
it is $c_i\lambda^{E_i}$ times an integral power of $q$.
Consequently a positive proportion of indices have only a
bounded number of contributions. The result for (23) removes
all nonconstant polynomials. Summing the geometric series
and absorbing their start indices, we obtain a finite Laurent
polynomial plus finitely many terms
$$
                  \frac{cX^{B'}}{1-\lambda^{t\ell}X^{tU-t\kappa}},
                  \qquad c\in\mathbb Q^\times.                    \tag{24}
$$
Here $B'=O(N)$ and $tU-t\kappa\asymp N$. These identities
hold for rational functions by clearing the denominators in
the formal series. In particular, when all slopes vanish (12)
gives (1) on the chosen subsequence. Boundary zero always
corresponds to a rotation of the forward departure word.

## Why a common step is impossible

Suppose for some fixed integer $a$ and exponent sequence
$V$ of positive weight in the lattice,
$$
                    (1-\lambda^a X^V)\mu_+
                    \quad\text{has finite support}.               \tag{25}
$$
This would hold by (24) in the nonzero slope case. It would
also hold at zero slope if every step there were the same.

Choose $\eta>0$ larger than every weight in (25) and avoid
all atom weights translated by any integral multiple of
$w([V])$. This excludes only countably many choices. For
$j\ge0$ put $h_j=\lfloor\eta N\rfloor+jV$. In the tail
after weight $\eta$ the classes repeat under translation by
$V$, and coefficients at representatives translated by $V$
are multiplied by $\lambda^a$.

For every fixed $j$, a neighborhood of $h_j/g$ of radius
$\delta_j N$ contains no defects for some $\delta_j>0$ and
all large $N$. Indeed only finitely many labels can occur
near this scaled location by (4), every class survived
collection, and the limiting cut avoids them all. There
$T_i=gi+O_j(1)$ and the increment is $g$. Take a boundary
$b_j=h_j/g+O_j(1)$ with $0\le T_{b_j}-h_j<g$. We claim that
for each fixed $j$, eventually
$$
 q^{T_{b_j}-h_j}\lambda^{E_{b_j}-aj} z_{b_j}
       =q^{T_{b_0}-h_0}\lambda^{E_{b_0}} z_{b_0}.                 \tag{26}
$$
Apply (3) from $b_j$ to $\lfloor(h_j+KN)/g\rfloor$ and
likewise at $j=0$. Choose fixed $K>C/\log(1/q)$ so the two
upper cut limits avoid the atom weights. Multiply the terms
at $j$ by $q^{-h_j}\lambda^{-aj}$ and those at zero by
$q^{-h_0}$. The two finite sums agree after collection,
since both the representative exponents and the cuts translate
by $jV$, and the coefficient ratio is $\lambda^{aj}$. As
in (9) these are exact equalities for the finitely many
labels at the chosen cuts. The remainders are
$O_{j,K}(q^{KN})$ by (6). The difference of the sides of
(26) has denominator dividing a fixed multiple of $b$ for
this $j$ since both exponent offsets are bounded for fixed
$j$. Thus (26) holds exactly.

To find repeated states we need bounded $E_{b_j}-aj$ for
infinitely many fixed $j$, with one bound for all of them.
Take the first class past weight $\eta$ in the order of
actual exponents, with representative $B''$ and coefficient
$c\ne0$. Its translates are the first classes past the
translated cuts, with coefficients $\lambda^{aj}c$ at
$B''+jV$. Their weights are distinct, so the linear count
before collection gives an infinite set of $j$ on which the
number of contributing defects is bounded by a common constant.
For each such $j$ the coefficient rule gives
$$
                c=\sum_i c_i q^{T_i-B''-jV}\lambda^{E_i-aj}
$$
over the defects in that first class. For fixed $j$ these
exponents are eventually fixed integers. In a minimal
vanishing part containing $-c$, at least one term on the right
occurs. The
[[../library/evertse_schlickewei_schmidt_2002_linear_equations_multiplicative_group/theorem_1_1|finite-rank unit equation theorem]]
on the group generated by $2,3,-1,c$ and the nonzero tile
constants bounds its possible values by a fixed finite list.
Independence of $q,\lambda$ therefore bounds $E_i-aj$ for
that term, uniformly on the infinite set.

The defects of the class are consecutive. Their transverse
exponents differ by bounded amounts because regular tiles add
zero and the class has bounded multiplicity. Its first defect
has $E_i=E_{b_j}$, since no other defect intervenes. Indeed
the order of distinct classes agrees with their label order
by $m_j=g i_j+O_j(1)$ and unbounded separation. This proves
the required uniform bound.

Choose more distinct fixed indices from this set than there
are possible pairs $(T_{b_j}-h_j,E_{b_j}-aj)$. For all
sufficiently large $N$ two pairs agree, so (26) repeats a
state. Their tile distance is comparable with $N$ and hence
positive and smaller than $M$. Reading the intervening arc
in forward order contradicts least period. This excludes (25).

All slopes therefore vanish. In (24) the remaining steps
cannot all coincide. Each difference of steps is eventually
constant or diverges in absolute value, so at least two are
distinct eventually. This proves part 3.

## One-sided tilings and full laps

The exponent $e_i$ in (2) is a fixed nonzero rational
multiple of
$$
             |B|k(U)-k(B)|U|
$$
for the tile word $U$. Indeed take the determinant of its
slope vector with the primitive vector of $q$. All slopes
use the same choice of forward maps or inverses. In a
one-sided tiling the nonzero defect exponents are therefore
integers of the same sign. The count of defects before $H$
at $s=1$ tends to infinity since any fixed number of labels
is within $O(N)$ and $H\ge N^2$. This contradicts the bounded
$E_H$ of (20) at zero slope, proving part 2.

Over one lap put $T_*=T_M\asymp M$ and $E_*=E_M$, the same
fixed nonzero multiple of $\Delta_B$ as above. To prove part 1
suppose on a subsequence that $0<|E_*|\ll N$. Run the preceding
argument on that subsequence. For a factor (11) and its selected
root let $y=q^U/\alpha$ as in (16). Outside the fixed $S$ used
there, enlarged to make the coefficients units as necessary,
$$
                       \mathcal G_S(y-1,Q(q))=o(N).              \tag{27}
$$
In fact put the primitive direction first in the original
lattice basis and clear Laurent powers from $Q$. They are
units outside $S$. The cleared polynomial and $f$ in the first
variable are coprime even over the splitting field. A common
root of $f$ annihilating all the rational coefficient polynomials
would make $f$ divide $Q$. A constant after clearing contributes
only $O(1)$. Otherwise use
[[../library/levin_2019_gcd_vojta_blowups/outside_s|Levin's Theorem 3.2]]
with this fixed pair. The basis values have logarithmic height
$O(N)$ and eventually avoid every fixed finite list of proper
translates by independence modulo constants. Taking arbitrarily
small fixed tolerances gives (27), since $y-1$ divides
$f(q^U)$ locally wherever it has positive valuation.

Use (3) for a full lap, $z_M=z_0$, and (12). Then
$(1-q^{T_*}\lambda^{E_*})Q(q)$ is divisible by $P(q)$
outside $S$. Subtracting (27) from the lower mass in (16)
gives
$$
              \mathcal G_S(y-1,1-q^{T_*}\lambda^{E_*})\gg N .
$$
By zero slope take fixed $t$ with $y^t=q^V$,
$V=tU-t\kappa\asymp N$. Reduce $T_*$ modulo $V$ to
$0\le L<V$. At every place in the last gcd both units are
congruent to one to the common precision. Integral powers
and quotients preserve that precision. Consequently
$$
                  \mathcal G_S(1-q^V,1-q^L\lambda^{E_*})\gg N .
$$
Both arguments $q^V,q^L\lambda^{E_*}$ now have logarithmic
height $O(N)$. Apply (15) to $X-1,Y-1$ at those units.
Some fixed exceptional translate contains a subsequence, so
$$
                   q^{iV}(q^L\lambda^{E_*})^j=c
$$
for fixed integers $i,j$ not both zero and fixed $c\ne0$.
If $c\ne1$ then the common mass is bounded by the divisor
mass of the fixed nonzero $c-1$, impossible. Thus $c=1$.
Independence gives $jE_*=0$, hence $j=0$, then $iV=0$,
again impossible. This excludes every bounded ratio
subsequence with nonzero discrepancy and proves part 1.
