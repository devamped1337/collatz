---
name: theory/models_computation/L15422_moving_subspace_scales/_proof
desc: |
  Gap selection and integer column operations give a special
  minor saving. For shears, combining scores before taking
  moments controls the rank across all weight classes.
tags: []
sources: []
created: 2026-12-26T08:27:02Z
updated: 2026-12-26T08:27:02Z
---

# theory/models_computation/L15422_moving_subspace_scales/_proof

***

Use the [[theory/models_computation/L15422_moving_subspace_scales/_index|data and hypothesis (H) of L15422]].
References to the minor page are to the
[[theory/models_computation/L15422_moving_subspace_scales/minors|product bases and rank obstruction]].
We use (H) only through that obstruction.

## 1. The box and the ordered columns

For a full real lattice in coordinates divided by $A_i>0$,
let $D$ be its covolume after division and $\lambda_i$ its
successive minima for the unit sup ball. Thus $\lambda_i$
is the least radius containing $i$ independent lattice points.
We use
$$
 D/d!\le\prod_i\lambda_i\le D .
 \tag{1}
$$
The lower bound follows by expanding the determinant of
independent minimum vectors. Here is the volume argument for
the upper bound. In the scaled coordinates take the flag $F_i$
spanned by the first $i$ such vectors. All lattice vectors
of norm strictly below $\lambda_i$ lie in $F_{i-1}$, by
considering the first occurrence of that minimum. Start with
the open cube of radius $\lambda_d/2$. For $i=d-1,\ldots,1$
shrink each nonempty slice parallel to $F_i$ about its centroid
by the factor $\lambda_i/\lambda_{i+1}$. Slices at this stage
are relatively open bounded convex sets in their planes.
Indeed each is a section of a previously shrunk slice. The
operation is measurable by integration along slices, since
both the slice volume and first moment are measurable.
It preserves inclusion in the previous set and multiplies
volume by $(\lambda_i/\lambda_{i+1})^i$. The resulting set
has volume $\prod_i\lambda_i$. Any difference in $F_i$ of
two of its points has norm strictly below $\lambda_i$, by
the successive diameter bounds in the containing slices.
Thus no nonzero lattice vector is a difference, taking the
least $i$ with the vector in $F_i$. The image modulo the
lattice has the same volume, proving (1).

In original coordinates there is a matrix $W$ of lattice
columns with the same successive spans as the independent
minimum vectors, and a row permutation $\pi$, satisfying
$$
 |W_{\pi(i),j}|\le2^d A_{\pi(i)}\min(\lambda_i,\lambda_j).
 \tag{2}
$$
In scaled coordinates eliminate the columns **in order**,
pivoting on a largest entry of the current residual column.
Each subtraction using a pivot at most doubles the current
sup norm, so reduced column $j$ has norm at most
$2^{j-1}\lambda_j$. Each original column is its own reduced
column plus a combination of earlier reduced columns.
Subtract integer multiples of earlier original columns in
descending order to round those coefficients into
$[-1/2,1/2]$. These integer operations preserve lattice
membership. On pivot row $\pi(i)$ only reduced columns through
$\min(i,j)$ contribute. A geometric sum proves (2).

Set $l=d-k$ at a strict gap. Any $l$-minor is bounded by the
product of the corresponding row bounds from (2) times $l!$.
On rows $I_0=\pi(\{k+1,\ldots,d\})$ any column set other than
$J_0=\{k+1,\ldots,d\}$ saves another factor
$\lambda_k/\lambda_{k+1}$ by using the column bounds instead.
This is the special minor condition at infinity.

## 2. Getting a high span in the fixed-base test

In part (b) form the lattice imposing the divisibilities with
the sum as leading form. Write $\lg=\log_2$. Its scaled
covolume is $2^{N-\sum H_i}$ since the first modulus is prime
to $B$. Discard $N<c_\eta R^{10}$ for a sufficiently large
constant, at a cost of $O_\eta(\ln(2R))$ scales. The witness
gives $\lambda_1\le1$. By (1),
$\lg\lambda_d>\eta N/(2d)$. From the last minimum at most
one to the first above $2^{\eta N/(2d)}$ some consecutive
logarithms differ by at least $\eta N/(2d^2)$. At this gap
$$
 v\in S_k,\qquad \lg\lambda_k\le\eta N/(2d),\qquad
 g_k\ge\eta/(2d^2),
 \tag{3}
$$
since $\lambda_{k+1}>1$. Here $S_k$ and $g_k$ are defined
as in (a) for the present lattice.

Append the negative sum as a coordinate at time $N$.
On the resulting graph above $S_k$, choose coordinate bases
$I,J$ greedily from the left and the right. The first uses
only original coordinates. At a cut after $i$ let $a_i$
be the dimension of the intersection of the spans of the
coordinate forms on the two sides, restricted to the graph.
The right-hand counts in $J,I$ differ by the sum of the
two ranks minus $k$. Consequently
$$
 \sum_J t_i-\sum_I t_i=\sum_{i=1}^d a_i(t_{i+1}-t_i).
$$
The prefix form lies in this intersection. A nonzero value
on $v$ gives $a_i\ge1$.

Evaluate on $k$ independent minimum vectors and write their
wedge on the graph as an integer times a primitive wedge.
If the maximum absolute primitive coordinate is $2^w$, then
$w\le\lg H_2(S_k)+\lg d$ by expansion of the appended row.
The $J$ minor is divisible by the product of its $B^{j_i}$,
including $B^h$ if the appended row is used. The part of
its nonzero primitive coordinate supported on primes dividing
$B$ is at most $2^w$. Thus the common integer multiplier has at least
$\sum_J t_i-w$ bits from these primes. The $I$ minor is
also divisible by $\prod_I m_i$, prime to $B$. Its magnitude
is at most $k!\,2^{\eta N/2}\prod_I A_i$ by (3).
Combining both bounds and the prefix hypothesis yields
$$
 \begin{aligned}
 w&\ge\sum_J t_i-\sum_I t_i-\sum_I H_i-\eta N/2-\lg(k!)\\
  &\ge\eta N/2-\lg(k!),\qquad
 \lg H_2(S_k)\ge\eta N/4 .
 \end{aligned}
 \tag{4}
$$
The loss $w$ is paid once, even for a composite base.

## 3. Scores for one or two leading rows

We now prove (a) and finish (b) together. In (a) put $B=2$,
$\mathcal P=\{3\}$, $m_i=3^{e_i}$, with $s$ leading rows.
In (b) use $s=1$ and the sum form. Take $R$ integral by
rounding up. We may suppose $N\ge R^{10}$. In either case
$M_i=2^{t_i}m_i$ and $D=2^{sN-\sum H_i}$. Put
$x_i=\lg\lambda_i$ and $f=\lg(d!)$. We have
$$
 sN-\sum H_i-f\le\sum_i x_i\le sN-\sum H_i,\quad
 -2N\le x_i\le N,\quad \sum_i|x_i|\le5N .
 \tag{5}
$$
The individual bounds use the coordinate divisibilities and
the axis vectors $2^N M_i$ on their respective axes.
For the negative terms choose a nonzero minor on the
corresponding columns. Its magnitude is at least the product
of the row moduli. Expansion gives
$\sum_i(-x_i)_+\le\sum_i H_i+f$, which proves the last bound
by (1).

In (a) use the stated $\tau$ and put $\kappa=1/16$. In (b)
use $\tau=\eta/(2R^{7/2})$ and $\kappa=\eta/4$. By (3) and
(4), in both cases
$$
 \lg H_2(S_k)\ge\kappa N,\qquad g_k\ge\tau u^{3/2},
 \qquad u=\min(k,d-k).
$$
Put $\beta=d/\sqrt u$ and $q=N\ln 2/\beta$. For the
separated systems estimate use $K=\mathbb Q$, $n=R$, $*=\infty$,
and the matrix (2). At primes dividing $B$ use the same
upper block triangular shear $U$ from the congruences, and
at other primes use the identity.

The weights are $\beta$ times the following scores. Let
$t'_i=N$ on the leading rows and $t'_i=t_i$ elsewhere.
Write $\operatorname{ord}_p$ for the additive valuation.
$$
 \begin{aligned}
 c_{p i}&=-\frac{\operatorname{ord}_p(B)\lg p}{\lg B}
                 \frac{t'_i}{N} &&(p\mid B),\\
 c_{p i}&=-\operatorname{ord}_p(m_i)\lg p/N &&(p\in\mathcal P),\\
 c_{\infty i}&=\frac{\lg A_i+x_{\pi^{-1}(i)}+(d^2+f)/l}{N}.
 \end{aligned}
 \tag{6}
$$
Other scores vanish. In (a) their absolute values are at
most eight by (5) and $e_i\le2N+R$. In (b) they are bounded
in terms of $C$. Thus the envelope sum may be taken $24R$
in (a) and $O_{B,\mathcal P,C}(R)$ in (b). The joint log
height of the finite matrices and inverses is at most $10R$.
All entry bounds follow from the lattice and (2). The real
allowance $d^2+f$ per minor covers $dl+\lg(l!)$. Section 1
therefore gives the required special saving
$\Delta=\tau du\le\beta g_k\le R$.

Writing $b_i=\sum_v c_{vi}$ gives the cancellation
$$
 Nb_i=H_i+x_{\pi^{-1}(i)}-N\mathbf1_{i\le s}+(d^2+f)/l,
 \qquad
 \sum_i|b_i|\le10,\quad
 \frac ld\sum_i b_i\le(d^2+f)/N .
 \tag{7}
$$
These bounds follow from (5). Using the sum before estimating
the variance avoids a loss from the separate large scores.

## 4. Selection and the ranks after the shear

Let $a=1+\#\mathcal P$. Set
$$
 \nu=\tau/(32(a+4)),\qquad m=\lceil K_0/\nu^2\rceil ,
$$
where $K_0$ is a sufficiently large constant depending only
on the fixed data, absolute in (a). Use the reciprocal of
the ceiling of $100n$ times the envelope sum bound divided by
$\nu$ for $\varepsilon$. Use $T_0,\Omega,D'_j$ of (5) on the
minor page with the common height bound $10R$. Discard
$$
 N<N_0=\max\{R^{10},2R D'_j T_0/\kappa,10R^3/\nu\}.
$$
Suppose there are $m$ remaining witnesses whose successive
lengths have ratios at least $R\Omega$. Since $1\le\beta\le R$
this gives the required $q$ thresholds and separation.

Take the bases from Section 1 on the minor page, with
$r_j=\lceil L/q_j\rceil$. Under uniform sampling of the full
tensor basis the blocks are independent. In one block put
$$
 Z=\beta\sum_i b_iD_i/r,\qquad
 Y=\beta\sum_{i\le s}D_i/r,\qquad
 F=\Delta a_0/r ,
$$
using $a_0$ for the designated multiplicity. For sufficiently
large $L$,
$$
 \mathbb E Z\le\nu,\quad \operatorname{Var} Z\le300,\quad
 \operatorname{Var} Y\le6,\quad
 \mathbb E F\ge(a+6)\nu,\quad \operatorname{Var} F\le16 .
$$
For the mean use (7). The row variance coefficient is at most
$3u/d^2$ before multiplication by $\beta^2$. The limiting
mean of $F$ is $\tau du/(1+kl)\ge\tau/2$ and its limiting
second moment is at most $8\tau^2$, since $du/2\le kl\le du$.

Write $V_0$ for the full dimension,
$D_{\rm in}=\sum_jY_j$, $\mu=\mathbb E D_{\rm in}$, and
$T_v=\sum_{j,i}\beta_j c_{vji}D_{ji}/r_j$. Retain
$$
 \sum_j Z_j\le2m\nu,\qquad D_{\rm in}\le\mu+m\nu,\qquad
 \sum_j F_j\ge(a+5)m\nu .
 \tag{8}
$$
The discarded proportion is at most $322/(m\nu^2)$ by
Chebyshev's inequality. Thus at least half remain.

Group these products into classes according to the grid
intervals of width $m\nu$ containing $T_v$ for $v=\infty$
and $v\in\mathcal P$. Denote their upper endpoints by $u_v$
and the sum of these $a$ endpoints by $A$. On each class
take these ceilings, subtracting $(a+5)m\nu$ at infinity.
At the primes dividing $B$ the combined input score is at
most $(a+2)m\nu-A$ by (8). In the inverse shear each occurrence
from a leading row either stays or moves to a nonleading row.
A move lowers the leading degree by $\beta_j/r_j$ and raises
the combined score by at most that much. Kill coefficients
with output leading degree $D_{\rm out}<\mu-m\nu$. This is
one system of equations for all primes dividing $B$. On
the surviving degrees we have the combined ceiling
$(a+4)m\nu-A$. Split it in the proportions
$\operatorname{ord}_p(B)\lg p/\lg B$ of (6). This works even
for a negative ceiling. All ceilings now sum to $-m\nu$.

It remains to bound the sum of the ranks **over classes**.
For a forbidden output row multidegree put
$z=(\mu-D_{\rm out})/(m\nu)>1$. The total weight of moves to
this output is at most $(1+z)m\nu$ by (8). Thus each of the
$a$ input scores determining the class differs from its value
on this output by $O_C((1+z)m\nu)$, with an absolute constant
in (a). Only $O_{a,C}(z^a)$ source classes can reach this
output. In each, the rank charged to the output is at most
the full dimension of that multidegree, since row substitution
preserves the full space. That dimension counts basis products
before selection.

In (a) take $b=2$. In (b) take an even $b\ge\max(2,a)$.
Then
$$
 \mathbb E|D_{\rm in}-\mu|^b=O_b(m^{b/2}).
$$
For $b=2$ use the variance bound directly. In (b) the
independent centered summands have magnitude at most $2R$
and variance at most six. In the expansion only indices
repeated at least twice contribute. The terms on $v$ indices
contribute $O_b(m^v R^{b-2v})$, sufficient since $m\ge R^2$.
Extending the sum over forbidden outputs to all degrees with
this moment, the rank sum is bounded by
$$
 O_{a,b,C}\left(V_0
     \frac{\mathbb E|D_{\rm in}-\mu|^b}{(m\nu)^b}\right)
 \le O_{a,b,C}(K_0^{-b/2}) V_0 < V_0/8 .
$$
Here $z^a\le z^b$ on the forbidden set. Some nonempty class
has rank less than half its dimension. This holds for every
sufficiently large $L$, contradicting the rank obstruction.

We discarded $O(m\ln(2R/\tau))$ scales, including the one
straddling the cutoff, since $\ln T_0=O(m\ln(2R/\tau))$.
Split the other scale indices modulo
$2+\lceil\lg(R\Omega)\rceil$. Each class contains fewer than
$m$ occupied scales, or taking one witness per scale gives
the separated tuple just excluded. This proves (a) and (b),
with the indicated dependence on fixed parameters. The
constants in the moment count are effective by the finite
expansion above. The degree limit was only for a fixed tuple.

## 5. Small rational changes at two primes

For (c) set
$$
 \gamma=1/(4R^3),\quad \Delta=\gamma/R,\quad
 \nu=1/(64R^6),\quad m=\lceil10^6 R^2/\nu^2\rceil .
$$
Take $n=R$, envelope sum bound $100R$, and
$\varepsilon=1/\lceil 10^4R^2/\nu\rceil$. Define $T_0,\Omega$
by (5) on the minor page. Put $q=N\ln 2$. Discard scales
meeting $q<T_0^2/\kappa$. This costs
$O(R^{14}\ln(2R)+\lg(1/\kappa))$ scales. All subsequent
estimates hold for sufficiently large $R$ uniformly in the
stated range of $\kappa$.

The finite conditions define a full lattice in $\mathbb R^d$.
Indeed at $p=2,3$ take the inverse image under $U_p$ of the
product of $p^{\lceil-N b_{pi}/\lg p\rceil}\mathbb Z_p$,
and the standard module elsewhere. These modules are between
two scalar dilates of the standard modules. Clearing a common
denominator, the indices multiply by the Chinese remainder
theorem. Since the matrices have determinant one, the
local volume factors come just from the coordinate powers.
With $A_i=2^{N b_{\infty i}}$ the scaled minima satisfy by (1)
$$
 \sum_i\lg\lambda_i=-N\sum_{v,i} b_{vi}+O(R\lg R).
 \tag{9}
$$
Each log has magnitude at most $20RN$. The axes times
$6^{2RN}$ give the upper bound. For the lower bound a nonzero
coordinate has finite absolute values at most $2^{RN+h}$
at two and three, where $h=\kappa N\exp(-R^{15})$ bounds
the matrix sizes, and is integral elsewhere. Use the product
formula and the real scaling.

A nonzero solution gives $\lambda_1\le1$, and (9) gives
$\lg\lambda_d\ge N/(2R^2)$. From the **last** minimum at
most one to the first with $\lg\lambda_i>\gamma N$, some
$k$ satisfies
$$
 \lg\lambda_k\le\gamma N,\qquad \lambda_{k+1}>1,\qquad
 \lg(\lambda_{k+1}/\lambda_k)\ge N\Delta .
$$
The span $E$ of the first $k$ independent minimum vectors
contains every solution. The middle condition is essential.
For identity finite matrices, zero finite scores, and real
scores $(2,1,-4)$, the first gap already exceeds $N\Delta$
in bits. The first line misses the second coordinate vector.

Suppose $h(E)\le\kappa N$. Write the wedge of the minimum
vectors as $c$ times a primitive integral wedge. Then
$c\in\mathbb Z[1/6]$ because the primitive entries generate
the unit ideal. Hence $\prod_{v=\infty,2,3}|c|_v\ge1$.
At each place evaluate any selected basis on the primitive
wedge. Clearing the single common denominator of the selected
matrix, that denominator and every numerator entry are at
most $2^h$ in magnitude by the joint height with one adjoined.
The nonzero contraction has denominator at most $2^{kh}$
and numerator of magnitude at most
$\binom dk k!\,2^{kh+\kappa N}$. Its log height in bits is
at most $2\kappa N$. At the given place this gives a lower
bound $-2\kappa N$ on the log absolute value. Multiplying the
three determinants and bounding them above by the scores on
the minimum vectors now gives, for every selection,
$$
 \sum_{\rm selected} b_{vi}
 \ge -6\kappa-k\gamma-\lg(k!)/N\ge-1/R^2 .
$$

It remains to exclude too many scales with $h(E)>\kappa N$.
Take $m$ such witnesses with successive ratios at least
$\Omega$. In each block use (2), the given finite scores
and matrices, and replace the real scores by
$$
 b'_{\infty i}=b_{\infty i}
       +(\lg\lambda_{\pi^{-1}(i)}+2R^2)/N .
$$
The integer column operations preserve all finite bounds.
These real scores have magnitude at most $22R$. Section 1
gives the required minor bounds with saving $\Delta$ and
$\ln H_2(E)\ge\kappa q$. The total score is $O(R^3/N)$ by
(9). The joint log height $A_j$ in the minor argument is at
most $2\kappa q_j\exp(-R^{15})$. Thus
$$
 \frac{D'_j}{q_j}\le100R\kappa
 \left(\frac{1+\ln(2R/\varepsilon)}{T_0^2}
                 +2\exp(-R^{15})\right)\le\kappa/T_0
$$
since $\ln T_0=O(R^{14}\ln(2R))$. This comparison uses
each block's own length.

As in Section 4 sample the full tensor basis, now writing
$\mu_v$ for the expected sum of normalized row scores
$\sum_{j,i} b'_{vji}D_{ji}/r_j$, where finite scores are
unchanged. We have $\sum_v\mu_v\le m\nu$ by the row mean.
For $r_j\ge d_j$ the variance of a block score is at most
$(22R)^2$ by (2) on the minor page. The designated saving
per block is at most one with limiting mean
$\Delta/(1+k(d-k))\ge1/(4R^6)$. Thus for large $L$ its
mean is at least $8\nu$. The real score less its saving has
variance at most $1000R^2$ in a block. Keep basis products
with resulting total real score at most $\mu_\infty-5m\nu$.
By Chebyshev the discarded fraction is at most
$1000R^2/(9m\nu^2)<1/2$. At each finite prime in the pair
kill coefficients above $\mu_v+m\nu$. As before the rank
is bounded by the dimension of the forbidden row degrees in
the full space, a fraction at most $(22R)^2/(m\nu^2)$.
The combined rank is below half the retained dimension and
the ceilings sum to at most $-2m\nu$. This contradicts the
same rank obstruction.

Splitting the remaining dyadic indices modulo
$2+\lceil\lg\Omega\rceil$ therefore leaves fewer than $m$
bad scales in each class, giving the asserted bound.
