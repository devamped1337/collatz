---
name: theory/g0_cycles/L15892_witness_gaps_and_disjoint_translates/_proof
desc: |
  Code the preceding dates by pairs, singles, and triples.
  Bound two moments of positive kernels on the three blocks.
  Transfer the count of rectangles to disjoint translates
  and to many different gaps at the first mismatch.
tags: []
sources: []
created: 2026-12-27T02:34:37Z
updated: 2026-12-27T02:34:37Z
---

# theory/g0_cycles/L15892_witness_gaps_and_disjoint_translates/_proof

***

For [L15892](_index.md) we first code a short interval of
terminal ranks. We use the sphere projections of
[[theory/g0_cycles/L15564_odd_spread_and_repeated_differences/_proof|L15564, Sections 5–6]].
We need the sum of squares of the record multiplicities.
A bound on their maximum alone would give too few rectangles.
The shape estimate of
[[theory/g0_cycles/L15883_signed_targets_and_shapes_on_short_arcs/_index|L15883]]
enters only in Section 7.

Write $\log=\log_2$, $\theta=\log 3$, $r=2-\theta$,
$s=2\theta-3$, and $\lambda=\log(S_0/4)$. In all rows
$0\le\lambda<s<r$. Denote entropy in bits by $H$, with
$H(x)$ the binary entropy for scalar $x$.

## 1. Lifts and clocks

Use the minimum $m$, maximum $X$, and lifts $Y_j=H_j x$
of the card. Write $e(x)=v_2(3x+1)$, $A=\sum_x e(x)$
over one lap. Doubling advances the rank by $K$, since
each octave contains one lift of each odd site. The map
$Y\mapsto 3Y+H$ permutes the lifts, moving the odd site
forward one step and multiplying its mark by $2^{e(x)}$.
It preserves order. Indeed if $Y_i<Y_j$ and $H_i>H_j$,
then $H_i/H_j<X/m<8$ eventually, so $H_i\le4H_j$.
The gap is at least $H_j$, and injectivity excludes
equality of the images. Thus the map translates ranks.
Its $K$th power multiplies by $2^A$ and the odd sites
form a single orbit. Hence
$$
 Y_{j+A}=3Y_j+H_j,\qquad (A,K)=1 .
 \tag{1}
$$
Multiplying the odd steps and summing log corrections gives
$$
 0<A-K\theta=\sum_x\log(1+1/(3x))=O(K/m).
$$
The error $\log(Y_j/(4m))-j/K$ is periodic modulo $K$.
Starting at zero, each of the first $K$ translations adds
one of these positive corrections less their mean. Hence
the absolute error is $O(K/m)$ at every rank. On any
interval of length $o(K)$ we can rescale all lifts and
marks by one power of two to put its first lift in
$[4m,8m)$. With local ranks $j$ from zero, this gives
$$
                 Y_j=Z2^{j/K}+O(K),\qquad Z\asymp m.
 \tag{2}
$$
The implied constants are uniform even over translates
of the interval.

Take $K^{w+o(1)}$ terminal ranks on such an interval.
Use $t=\lceil\log_3(100mK^{-\eta})\rceil$ previous
departures. For the card $w=1,\eta=0$. We also give the
calculation for fixed $w>0,\eta>0$ with $\beta-\eta>1$
and interval length at most $K^{1-\eta}$.

At date $i$ the rank for terminal rank $j$ is
$j+(i-t)A$, $0\le i\le t$. Cut the interval at changes of
$\lfloor(j+(i-t)A)/K\rfloor$ for all these dates and
keep a cell of maximum population. There are at most
$t+2$ cells. With $q_i$ the common floor, multiply the
lifts and marks at date $i$ by $2^{-q_i}$ and call the
results $Z_i,M_i$. Then $4m\le Z_i<8m$, the marks are
in $\{1,2,4\}$, and for $f_i=q_{i+1}-q_i$ we have
$$
 2^{f_i} Z_{i+1}=3Z_i+M_i,\qquad
 f_i+\log(M_{i+1}/M_i)=e(Z_i/M_i)\ge1 .
 \tag{3}
$$
At $\eta=0$ the terminal diameter is at most $4m$.
At positive $\eta$ it is at most
$8m(\ln 2)K^{-\eta}+O(K)<10mK^{-\eta}$ by the
log profile within one octave. So twice the diameter
is less than $3^t$ in both cases.

The phase $x_i=\{(j+(i-t)A)/K\}$ at any retained reference
rank advances by $A/K\to\theta$ modulo one. It differs
from every other retained phase by $o(1)$ without wrap.
The clock $f_i$ is one below $2-A/K$, two above it,
and two at equality. A mark one requires $Z_i\le X$,
so can occur only at $x_i\le\lambda+o(1)$. Use the whole
low interval $[0,\lambda)$ for exceptional dates.

For these tests we may ignore $o(t)$ boundary dates.
Indeed each fixed nonzero integer frequency has phase
sum $O(1)$ uniformly in the starting phase by the
geometric series and irrationality of $\theta$. Hence
the phases are uniformly distributed, by approximating
continuous functions by trigonometric polynomials and
sandwiching interval indicators. Take fixed neighborhoods
of all endpoints first, then shrink them. This gives
$o(t)$ dates for any vanishing widths covering the phase,
spread, and clock errors. The same applies to a fixed
number of neighbors. At $\lambda=0$ it covers every
possible mark one.

Pair each one-clock date with the following two-clock
date, leaving ordinary single twos. Ones are isolated
since $3/2<A/K<2$. The pair and single counts before
taking triples are $rt+o(t)$ and $st+o(t)$ by telescoping
$q_t-q_0$. At an exceptional date the preceding and next
phases lie respectively in $[r,r+\lambda)$ and
$[\theta-1,\theta-1+\lambda)$ up to $o(1)$. These
intervals and the exceptional interval are disjoint.
Two dates earlier the phase is in $[2r,2r+\lambda)$
up to $o(1)$, below one since $\lambda<s$. Thus the
predecessor is a singleton. Join it to the exceptional
pair. The resulting triples are disjoint and have
outgoing clocks $(2,1,2)$. Freeze every incomplete block
and every block meeting the boundary dates by keeping
a most frequent pattern. This costs a factor $2^{o(t)}$.
Equivalently one can form the ordinary pairs first and
join only complete triples away from the boundary,
freezing any remaining uncertain positions with their
ordinary partners.

The three block lengths $n_3,n_2,n_8$ count letters
of the following kinds, in order. Their proportions
per date are $r-\lambda,s-\lambda,\lambda$ up to $o(1)$.
Omit the last block at $\lambda=0$.

* Pairs have marks $(2,2),(2,4),(4,4)$ by (3).
* Singles have mark two or four.
* Triples have marks $(2l,b,2h)$ with $l,h\in\{1,2\}$,
  $b\in\{1,2,4\}$ and $l\le b\le2h$ by (3).
  The additive term after clearing all three clocks is
  $18l+12b+16h$. Use half of this carry as the letter.

Thus the triple alphabet is
$$
 \mathcal A=\{23,29,31,37,38,46,49,58\}.
$$
Record two words in order. On a pair or single put
a blank at agreement and both letters at disagreement.
On a triple put the signed **integer** difference of
the letters. Its 40 nonzero possibilities each fix all
three signed mark differences, by [enumeration](evidence/_index.md).
There is no assertion of uniqueness modulo 27.

Iterating (3) determines the terminal label modulo $3^t$
from the word, since the initial coefficient is $3^t$
and the terminal multiplier is a power of two. Thus each
word identifies its rank. Likewise a record determines
the signed terminal difference exactly, by the doubled
diameter bound. Removing the common rescaling preserves
this equality. For a nonzero record at least one mark
difference is nonzero and fixes the two distinct ordered
marks on that date. So no rank occurs in both roles.
Within one role the signed terminal difference determines
the partner. Different representations of this record
are therefore disjoint. Equating their differences gives
a proper rectangle. Sorting loses at most a factor 24.

## 2. Two moment bounds on records

Let $N=K^{w+o(1)}$ be the size of the retained code.
We may further keep a largest class with fixed symbol
frequencies on the triples at cost at most $(t+1)^8$.
Use the following properties on each block of length $n$,
on the full alphabet power or on that fixed type.
For its Hamming distance $i$ we have a nonnegative
kernel $W$ such that
$$
 W\succeq {\bf1}{\bf1}^{T},\qquad
 W(x,x)\le2^{nD_q+o(n)},\qquad
 (n\ell_q+o(n)-i)W\succeq0 .
 \tag{4}
$$
Here the order is positive semidefinite and the distance
factor multiplies entries. On $i\le n(\ell_q+\epsilon)$
we will bound $W$ from above by two functions of its
record. The sum of the first over records and the sum
of squares of the second are at most
$$
 2^{n(E_q+o_\epsilon(1))+o(n)},\qquad
 2^{n(C_q+o_\epsilon(1))+o(n)}
 \tag{5}
$$
respectively, with $o_\epsilon(1)\to0$ as $\epsilon\downarrow0$.
Use $D,E,C$ for the sums of these three costs weighted
by the block proportions. The triple costs can be upper
bounds uniform in the type. Suppose
$$
 w>(\beta-\eta)D/\theta,\qquad
 2w-(\beta-\eta)E/\theta>.0005 .
 \tag{6}
$$

Take the product of the three kernels, also denoted
by $W$. It dominates the all-ones matrix by tensoring.
On the code its diagonal costs at most
$N2^{tD+o(t)}=o(N^2)$, since
$t=(\beta-\eta+o(1))\log K/\theta$. Distinct ordered
pairs thus have total weight at least $(1-o(1))N^2$.

A positive fraction of this weight satisfies **all**
the distance bounds at once. To see this, allow an
extra positive semidefinite factor with entries between
one and any fixed constant. The total off-diagonal
weight only increases. By (4), the Schur product rule
(tensor the Gram vectors), and the negligible diagonal,
the weighted mean of each $i/n$ is at most $\ell_q+o(1)$.
Hence $i/n\le\ell_q+\epsilon/2$ has probability at least
some $c>0$ depending only on $\epsilon$, uniformly for
$0\le\ell_q\le1$. Induct on the number of cutoffs with
a probability bound independent of the fixed upper bound
on the extra factor. For the first cutoff multiply by
$(2-i/n)^k$, a Gram power for fixed integer $k$ since
$1-i/n$ is the fraction of agreements. Under this tilt
the remaining cutoffs hold with probability at least
$c'>0$ by induction, starting at one for no cutoffs.
Failure of the first has probability at most
$$
 c^{-1}\left(\frac{2-\ell_q-\epsilon}
                   {2-\ell_q-\epsilon/2}\right)^k
$$
when possible. Take $k$ large enough for this to be below
$c'/2$ uniformly. Undoing the tilt costs at most $2^k$,
which proves the assertion.

Let $\mu_d$ count ordered pairs with record $d$. By the
first bound of (5), those with $\mu_d\le K^{.0005}$
contribute at most $K^{.0005}2^{t(E+o_\epsilon(1))+o(t)}$
on these cutoffs. This is $o(N^2)$ for sufficiently small
fixed $\epsilon$ by (6). Cauchy–Schwarz applied to the
remaining records with the second majorant gives
$$
 N^4\ll_\epsilon
 \left(\sum_{d\ne0,\ \mu_d>K^{.0005}}\mu_d^2\right)
             2^{t(C+o_\epsilon(1))+o(t)} .
$$
The multiplicities here diverge, so counting two different
representations and sorting costs only a constant factor.
Let $\epsilon\downarrow0$ after taking rates. For the
number $F$ of **all** sorted proper rectangles in the
original selection this proves
$$
           F\ge K^{4w-(\beta-\eta)C/\theta-o(1)} .
 \tag{7}
$$
The estimates are uniform over selections of the indicated
size and diameter, since all losses in the cuts, types,
and kernel bounds are uniform.

## 3. Ordinary blocks

Use a sphere of radius $a=\lfloor pn\rfloor$, $0<p<1/2$,
about a chosen central letter on each coordinate. Take
$0<v<p$ in ternary and $v=0$ in binary, with $0<u<p-v$.
Put
$$
 \alpha=\frac{p-v}{1-v},\quad s'=\frac{u}{1-v},\quad
 R=H(v)+(1-v)H(s'),\quad
 L=(\alpha+\sqrt{s'(1-s')})
         \sqrt{\frac{1-v}{1+2\sqrt{s'(1-s')}}}.
$$
Write $B_q(x)=H(x)+x\log(q-1)$. For (4) take
$$
 D_q=\log q-B_q(p)+R,\qquad
 \ell_q=2p-\frac q{q-1}(v+L^2)-\sqrt v\,L .
 \tag{8}
$$
Here and below products of matrices use sums, with the
Schur product explicitly indicated. Recall the construction
from [[theory/g0_cycles/L15564_odd_spread_and_repeated_differences/_proof|L15564, (8)–(11)]].
For $h$ selected coordinates use the antisymmetric unit
vector on the two noncentral letters and on the other
coordinates use the central letter and the symmetric unit
vector. Each selection gives a weight $a-h$ subset space
on $n-h$ places. Let $\Pi_{h,j}$ project onto the sum over
these selections of their degree $j$ layers (degree at
most $j$ orthogonal to degree at most $j-1$). These are
the signed layers there, since the sign products are the
Walsh characters on the noncentral letters of each support.
In binary use only $h=0$ and ordinary subsets.

For $|h-nv|,|j-nu|\le\sqrt n$ in the active dimensions,
put
$$
 M_{h,j}=\binom nh
   \left(\binom{n-h}j-\binom{n-h}{j-1}\right)
       =2^{nR+o(n)},\qquad
 P=\sum_{h,j} a_{h,j}\Pi_{h,j}/\sqrt{M_{h,j}},
$$
using the nonnegative unit eigenvector of Section 6 there.
This is the sphere polynomial there divided by the sphere
size. Thus $\sum_{x,x'}P(x,x')^2=1$. Summing its entrywise
square over all centers after extension by zero and
multiplying by $q^n$ gives the radial kernel $W$ of row
mean one. Indeed the sum over all ordered pairs is $q^{2n}$.
This is the normalization giving (8) in ternary.
The positivity of $W$ and its constant row sum give
$W\succeq{\bf1}{\bf1}^T$.

For binary the cited Section 6 specializes to $p=1/2$,
so check the varying radius. If $w'$ is the intersection
size, multiplication by $2a-i=2w'$ on the orthonormal
basis has matrix $2a^2/n$ times the Gram matrix of the
two-term restriction rows in Section 5 there. The sum
of the two entries in a restriction row tends uniformly
in the box and its neighbors to
$$
            \frac{p+\sqrt{u(1-u)}}{p\sqrt{1+2\sqrt{u(1-u)}}}.
$$
Thus the three entries in an interior multiplication row
sum to $2nL^2+o(n)$. The constant unit vector, losing
only the two boundary rows, gives a largest eigenvalue
$\Lambda\ge2nL^2-o(n)$. With its nonnegative unit vector,
the coefficients of $(2a-i-\Lambda)P$ vanish in the
box and are nonnegative outside. Schur multiplication
by $P$ and averaging give the distance condition of (4).
The diagonal of $P$ is at most
$(\sum M_{0,j})^{1/2}/\binom na$ by Cauchy–Schwarz and
the constant projection diagonals. Each word belongs
to $\binom na$ such spheres. This gives $D_2$ in (8).

### A bound before restricting the distance

Take $c,e>0$, $0<\rho<1$, and $b=\sqrt{c\rho}$.
Use the positive definite one-letter matrix
$$
 T_2=\begin{pmatrix}1&b\\b&c\end{pmatrix},
 \qquad T_3=T_2\oplus[e]
$$
in the central, symmetric, antisymmetric basis for ternary.
Write $m'=p-u-v$, $l'=1-p-u$. For $0<z<\min(m',l')$
put
$$
\begin{aligned}
 \Gamma={}&v\log e+u\log(c-b^2)+m'\log c\\
           &+m'H(z/m')+l'H(z/l')+z\log\rho,\\
 U_2={}&1+c^2, &V_2={}&2b^2,\\
 U_3={}&1+(c+e)^2/2, &V_3={}&b^2+(c-e)^2/4.
\end{aligned}
$$
With $Q$ the coordinate projection onto the sphere,
$QT_q^{\otimes n}Q$ acts on $\Pi_{h,j}$ by the scalar
$$
 e^h(c-b^2)^j\sum_{k=0}^{a-h-j}
   \binom{a-h-j}k\binom{n-a-j}k c^{a-h-j-k}b^{2k}.
 \tag{9}
$$
Indeed, fixing the antisymmetric coordinates contributes
$e^h$. The remaining weight compression depends only on
intersection size, hence is scalar on each layer by the
projection basis of L15564, Section 5. Test it on $j$
alternating pairs $\vert01\rangle-\vert10\rangle$
tensored with the sum of all words of weight $a-h-j$
on the remaining coordinates. This degree $j$ vector is
orthogonal to lower degrees since those monomials miss
a pair. Each alternating pair contributes the determinant,
and on the remaining weight slice the row sum counts
$k$ changes each way. This proves (9).

Retaining $k=\lfloor zn\rfloor$ gives a lower bound
$2^{n\Gamma+o(n)}$ uniformly on the box by the binomial
entropy estimate. The complementary eigenvalues are
nonnegative. Therefore
$$
          0\preceq P\preceq
     2^{-n(R/2+\Gamma)+o(n)} QT_q^{\otimes n}Q .
$$
For $0\le y\le1$ the map $\Phi(X)=(y^i)\circ X$ is
positive by the Schur product rule, since $(y^i)$ is
the tensor power of $(1-y)I+y{\bf1}{\bf1}^T$. Thus
$\operatorname{tr}(P\Phi(P))$ is bounded above by the
same expression with the upper bound in both slots,
using nonnegativity of the trace of a product of two
positive semidefinite matrices in each replacement.
This handles signs in $P$. In the resulting weighted
sum of entrywise squares drop the sphere restrictions.
In the original alphabet basis the one-coordinate sum
is $U+(q-1)yV$, with $U=U_q,V=V_q$ as above. Sum over
centers and average over first words to get
$$
 \sum_i\binom ni(q-1)^i y^i W(i)
 \le q^n 2^{-n(R+2\Gamma)+o(n)}(U+(q-1)yV)^n .
 \tag{10}
$$

### Bounds on records

There are $\binom ni(q(q-1))^i$ records at distance $i$,
and $W(i)\le q^n/(\binom ni(q-1)^i)$ by the row sum.
This proves the first part of (5) with
$E_q=(1+\ell_q)\log q$. For the second take
$$
\begin{aligned}
 C_1'&=2(\log q-R-2\Gamma)+\log(U^2+q(q-1)V^2),\\
 C_2'&=(2+\ell_q)\log q-B_q(\ell_q),\qquad
 C_q=\max(C_1',C_2').
\end{aligned}
$$
Indeed for $x=i/n\le x_0=(q-1)V/(U+(q-1)V)$ use
$y=xU/((1-x)(q-1)V)$ in (10). Isolating this term
and using $\log\binom ni=nH(x)+O(\log(n+1))$ gives
$$
 W(i)\le q^n 2^{-n(R+2\Gamma)+o(n)} U^{n-i}V^i
$$
including $i=0$ by the constant coefficient. Square and
sum over records by the binomial theorem to obtain $C_1'$.
On $[x_0,\ell_q+\epsilon]$ if nonempty the row bound
gives exponent $(2+x)\log q-B_q(x)$, convex in $x$.
The right endpoint costs $C_2'+o_\epsilon(1)$. At $x_0$
the previous estimate is at least the row bound in
exponential rate by
$$
 B_q(x_0)=\log(U+(q-1)V)-(1-x_0)\log U-x_0\log V,
 \qquad U+(q-1)V\ge2^{R+2\Gamma},
$$
the last inequality following from (10) at one. This
proves (5).

## 4. Triple block

Let $\pi$ be the retained type on $\mathcal A$. Use a
positive stochastic matrix $P=(p_{ij})$ indexed by source
letter and center letter, with parameters given below.
For a word $x$ take as centers all $z$ whose joint counts
with $x$ are $n\pi_i p_{ij}+O(1)$, with the same rounding
for every word. Round down and distribute the remaining
units in each row to preserve the row sums $n\pi_i$.
Write $\nu=\pi P$, $H_c=\sum_i\pi_i H(P_{i,*})$.
The number of centers per word is $L=2^{nH_c+o(n)}$.
All centers lie in one type class of size
$M=2^{nH(\nu)+o(n)}$. These multinomial estimates are
uniform even with absent letters by continuity of entropy.

Let $W$ be the Gram matrix of the incidence rows multiplied
by $M/L^2$. Projection onto the constant vector gives
the first inequality of (4), and the diagonal rate is
$D_8=H(\nu)-H_c$. Use
$$
              \ell_8=1-\sum_{i,j}(\pi_i p_{ij})^2/\nu_j.
$$
For each center, concatenate the indicator vectors of
the letters of each incident word. Subtract at each
position the distribution of the source given the center
letter, using the rounded counts. For every incident word
the inner product with the subtracted vector equals that
vector's squared norm, which is $n(1-\ell_8)+o(n)$
since the center masses stay bounded below. The centered
inner products are $n\ell_8+o(n)$ minus distance with a
common error. Extend by zero and sum over centers to
obtain the last part of (4).

For any positive matrix $B$ put
$$
 L(B)=H(\nu)+2\sum_{i,j}\pi_i p_{ij}\log(p_{ij}/B_{ij}),
 \qquad V_d(B)=\max_{i-i'=d}\sum_j B_{ij}B_{i'j}.
$$
Each incidence has the same product of $B$ entries
by its joint counts. Weight both incidences by these
products, sum over all center words to bound the sum
over common centers, then divide out the two products.
This gives, for signed letter differences $d_k$,
$$
             W(x,x')\le 2^{nL(B)+o(n)}
                                 \prod_{k=1}^n V_{d_k}(B).
$$
Consequently for two choices $G,B$ and $0<y\le1$ use
$$
\begin{aligned}
 E_8&=L(G)+\log\left(V_0(G)+y\sum_{d\ne0}V_d(G)\right)
                    -\ell_8\log y,\\
 C_8&=2L(B)+\log\sum_d V_d(B)^2 .
\end{aligned}
$$
For the first sum insert $y$ at each disagreement and
pay at most $y^{-n(\ell_8+\epsilon)}$ on the cutoff.
The second sum simply squares the majorant. The two
majorants can differ because they bound the same kernel.

### Uniform costs

Split off the side $\{23,31,49,58\}$ of mass $x$.
Number the ordered edge classes $0,\ldots,4$ for a source
on this side and $5,\ldots,9$ for a source on the other.
In each list take equality first, then a difference with
three representations on the same side, two on opposite
sides, one on opposite sides, and one on the same side.
Here the count is over the whole alphabet, and the side
condition compares the endpoints. The degrees $w_a$ at
each eligible source and at each eligible destination are
$(1,1,2,2,2,1,2,2,2,1)$. Classes $0,1,4,7,8$ end on
the first side. These facts and the row sums below are
[finite checks](evidence/_index.md).

Use the following entry values by class.

| $a$ | $P$ | $G$ | $B$ |
| ---: | ---: | ---: | ---: |
| 0 | .814296 | .9977172 | .9857285 |
| 1 | .066530 | .0542918 | .1135559 |
| 2 | .044245 | .0280907 | .0835898 |
| 3 | .004776 | .0016442 | .0113359 |
| 4 | .010566 | .0038242 | .0246265 |
| 5 | .800216 | .9968335 | .9844748 |
| 6 | .066038 | .0542586 | .1134115 |
| 7 | .023056 | .0143464 | .0442393 |
| 8 | .009969 | .0033862 | .0240281 |
| 9 | .001658 | .0005532 | .0040196 |

Write $x_a=x$ or $1-x$ according to the source side.
Let $v=\sum_{a\in\{0,1,4,7,8\}}w_ax_a p_a$ be the
first-side center mass and $v_a=v$ or $1-v$ according
to the destination. At a reference $x=t_0$ use
$$
\begin{aligned}
 H(\nu)&\le 2-v\log v(t_0)-(1-v)\log(1-v(t_0)),\\
 \ell_8&\le 1-\sum_a w_a(2r_a x_a p_a-r_a^2 v_a),
 \qquad r_a=x_a(t_0)p_a/v_a(t_0).
\end{aligned}
$$
The entropy bound uses at most two bits within a side
and the tangent to binary entropy. The other follows
by bounding $(\pi_i p_{ij})^2/\nu_j$ below by
$2r_a\pi_i p_{ij}-r_a^2\nu_j$ on each edge. All terms
are now affine in $x$, so check only zero and one.
Use $y=.504,t_0=.525$ for $E_8$, $t_0=.52825$ for $C_8$,
and $H(\nu)\le3$ for $D_8$. The resulting upper bounds
are $1.888118,3.660885,4.923165$ for $D_8,E_8,C_8$
respectively.

## 5. Parameters

Specify the ordinary blocks by
$(p,\sqrt u,\sqrt v,c,\sqrt{1-\rho},e,z)$ in ternary and
$(p,\sqrt u,c,\sqrt{1-\rho},z)$ in binary. Use $e=1$
in binary. Choose column $O$ at $S_0=4$ and interpolate
the displayed parameters as $(1-\xi)P_0+\xi P_1$ otherwise.

| Block | Parameter | $O$ | $P_0$ | $P_1$ |
| ---: | --- | ---: | ---: | ---: |
| 3 | $p$ | .248894 | .195364 | .160231 |
| 3 | $\sqrt u$ | .158052 | .127049 | .119692 |
| 3 | $\sqrt v$ | .077499 | .065437 | .053317 |
| 3 | $c$ | .467887 | .373616 | .326228 |
| 3 | $\sqrt{1-\rho}$ | .682806 | .632658 | .626559 |
| 3 | $e$ | .076084 | .056922 | .039937 |
| 3 | $z$ | .147484 | .131243 | .113355 |
| 2 | $p$ | .390146 | .351766 | .258798 |
| 2 | $\sqrt u$ | .226660 | .234315 | .199889 |
| 2 | $c$ | .736473 | .663496 | .489429 |
| 2 | $\sqrt{1-\rho}$ | .749417 | .756441 | .730217 |
| 2 | $z$ | .169729 | .159594 | .141820 |

For example $C=(r-\lambda)C_3+(s-\lambda)C_2+\lambda C_8$.
The following are strict upper bounds after division
by $\theta$. Use the first six for the card. The last
three also allow shorter intervals of dates.

| $S_0$ | $\xi$ | $D/\theta<$ | $E/\theta<$ | $C/\theta<$ |
| ---: | ---: | ---: | ---: | ---: |
| 4 | $O$ | .230922154 | .666296033 | .803026813 |
| 4.20 | .32 | .295402316 | .665779434 | .858458951 |
| 4.22 | .50 | .302024459 | .665515380 | .864284562 |
| 4.24 | .75 | .310224020 | .664327672 | .870888116 |
| 4.26 | .80 | .313853524 | .665812585 | .875385007 |
| 4.264 | .792 | .314168394 | .666347649 | .876087512 |
| 4.20 | .80 | .306388512 | .659307570 | .863476843 |
| 4.22 | .90 | .311314531 | .660078169 | .868629124 |
| 4.24 | .80 | .311376934 | .663654483 | .871434357 |

For the [rational bounds](evidence/_index.md), reduce
log arguments by powers of two to $1\le y\le2$.
With $z=(y-1)/(y+1)$ the geometric series gives
$$
 0\le\frac12\ln y-\sum_{j=0}^{19}\frac{z^{2j+1}}{2j+1}
       \le\frac{z^{41}}{41(1-z^2)} .
$$
Use the same bound at two for the change of base.
Enclose logs and square roots between outward grid
bounds of step $10^{-15}$ using integer square roots.
Combine the rational bounds for the triple costs before
rounding them to the six decimal places in Section 4.
In (8) bound the numerator and denominator of $L$
separately. Each resulting interval for $\ell_q$ is
inside $(0,1/2)$, so use the lower endpoint for
$B_q(\ell_q)$ and the upper for the linear terms.
These estimates prove (6) at $w=1,\eta=0$ and
$4-3C/\theta>q$ with the rectangle exponent $q$
of each card row.

## 6. Witness edges and the number of gaps

For any sorted rectangle $u<v<w'<z$ of the terminal
ranks, trace its four ranks back by repeated common
subtractions of $A$. If equality of the outer and inner
sums persisted, it would hold on all translates by
coprimality in (1) and doubling. With signs $+,-,-,+$
let $c_a$ be its coefficients at offsets from $u$.
This would give
$$
 0=\sum_{j=0}^{K-1}2^{-j/K}\sum_a c_aY_{j+a}
    =\left(\sum_a c_a2^{a/K}\right)
                            \sum_{j=0}^{K-1}2^{-j/K}Y_j
$$
by periodicity. The polynomial is nonzero of degree
less than $K$, impossible by Eisenstein at two for
$X^K-2$.

At the first failed equality, (1) makes the signed
mark sum equal to minus three times the nonzero signed
label sum. By (2) the ratio of extreme marks is at
most $(1+o(1))X/m<8$. Divide all labels and marks
by the smallest of the four marks. The labels are
integers and the marks lie in $\{1,2,4\}$. A nonzero
multiple of three as a difference of two pair sums
requires a one and a four on opposite sides. Indeed
without one or without four the possible differences
are multiples of two of magnitude at most four or have
magnitude at most two, respectively. If both extremes
occur but only on the same side the other side consists
of two twos. Thus a witness edge exists. Keep both
possible orientations.

We prove a counting bound also for disjoint groups of
terminal ranks, using only rectangles within each group.
Each group lies on a short arc as in (2). Write $N_0$
for the total number of ranks, $F$ for the sum of all
proper rectangle counts. Suppose a fixed positive fraction
of these rectangles have an edge between opposite signs
whose positive rank gap belongs to $B$. Then
$$
          F\ll N_0 |B| \left(|B|+K^{3-\beta+o(1)}\right).
 \tag{11}
$$
Index a positive label difference $d$ also by its group.
Let $m_d(h)$ count representations of that difference
by increasing ranks of gap $h$, and $M_d=\sum_h m_d(h)$.
A common rescaling as in (2) within each group preserves
all comparisons. The derivative in $j$ of
$Z2^{j/K}(2^{h/K}-1)$ is $\gg mh/K^2$. Thus for fixed
$d,h$ all starts are within $O(K^3/(mh))$ by (2).
For a fixed gap there are at most $N_0$ representations
in total. Hence
$$
 \sum_d\sum_{h\in B}m_d(h)^2
 \ll N_0\big(|B|+(K^3/m)\log(2K)\big).
$$
For a fixed $d$ each representation meets at most two
others, since the partner in each role is unique. Thus
there are at least $\binom{M_d}2-M_d\ge M_d^2/8$ disjoint
unordered pairs if $M_d\ge4$. Each yields a rectangle
and a sorted rectangle occurs in exactly two directions,
so $\sum_{M_d\ge4}M_d^2\le16F$.

Charge each retained rectangle to the direction containing
its specified edge. Groups of representations with $M_d<4$
cost $O(N_0|B|)$ in total. For the others apply
Cauchy–Schwarz twice to get
$$
 \sum_{M_d\ge4}M_d\sum_{h\in B}m_d(h)
 \le 4\left(F |B|\sum_d\sum_{h\in B}m_d(h)^2\right)^{1/2}.
$$
This proves (11). The full rectangle count in this last
square root is essential.

## 7. Selecting translates

A shape has sorted offsets $(0,b,c,d)$ from the least
rank. By (2) all shapes lie in the common strip
$$
       |1-2^{b/K}-2^{c/K}+2^{d/K}|\ll K/m .
$$
Thus the shape count is at most $K^{J+o(1)}$ with
$J=\max(48/35,4-\beta)$ by
[[theory/g0_cycles/L15883_signed_targets_and_shapes_on_short_arcs/_index|L15883, the full interval shape bound]]
at $\kappa=0$, using radius exponent $57/35$ on the
uniform Bourgain hypothesis. This applies across the
groups together.

Color every rectangle by its shape, the two positions
of one witness edge chosen in lexicographic order, and
which position has the larger mark. A translate meets
at most sixteen translates of its shape including itself,
since a common vertex specifies one of sixteen offset
differences. Hence a color with at most $K^a$ pairwise
disjoint translates has at most $16K^a$ members by
maximal disjoint selection. All such colors together
cost $O(K^{J+a+o(1)})$ rectangles.

For the single selection on the card put
$f=4-\beta C/\theta$. For the first six rows of Section 5
the [endpoint checks](evidence/_index.md) give
$$
 f>J+a,\qquad
 \min\{(f-1)/2,\ f-4+\beta\}>g .
$$
It suffices to check $\beta=7/3,3$ since each comparison
after separating the maximum and minimum is affine.
By (7) the discarded colors cost $o(F)$. Take $B$ to
be the witness gaps of the remaining colors. Then (11)
with $N_0\le K$ and (7) force $|B|>K^g$ eventually.
Each color used supplies more than $K^a$ disjoint
terminal translates with that same gap and orientation.
The comparison $f\ge4-3C/\theta>q$ proves the count
of rectangles as well.
