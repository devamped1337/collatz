---
name: theory/g0_cycles/L15584_rise_groups_in_positive_cycles/_proof
desc: |
  Encode each selected rise window by positive integers with
  large total weight at three places. Match derivatives of
  polynomials across the places and cut in one degree box.
tags: []
sources: []
created: 2026-12-26T20:35:17Z
updated: 2026-12-26T20:35:17Z
---

# theory/g0_cycles/L15584_rise_groups_in_positive_cycles/_proof

***

We prove [[theory/g0_cycles/L15584_rise_groups_in_positive_cycles/_index|L15584]].
Logs are binary except $\ln$. We first extract a positive
vector at each exceptional scale. The rest of the proof
bounds how many separated scales can supply these vectors.

## 1. The minimum and the error over a lap

Let $X=\min x_i$, $H=\log(X+1)$, $S=\sum a_i$ and $P$
be the total number of rises. All sites are at least three,
since 1 is fixed. Multiplication gives
$$
 0<\lambda=S\ln2-p\ln3
 =\sum_i\ln(1+1/(3x_i))<p/(3X),\qquad X+1<p/(2\lambda).
$$
By [[theory/g0_cycles/L14700_two_sided_log_bound/_index|L14700(a)]],
$H<52+(98/19)\log p<13(t+3)$ for $t\ge3$. For $t\le2$
use $\lambda\ge\ln(1+3^{-p})>3^{-p}/2$ to get the same
final bound. Also $2p-P\le S\le p\log(10/3)<7p/4$, so
$P>p/4$. Each nonrise is a strict fall. Starting at $X$
we begin with a rise and finish with a fall.

A group of $k$ rises from $x$ to $x'$ has
$2^k(x'+1)=3^k(x+1)$. Thus $k+1\le\log(x+1)$, and
the next group's starting log height is less than
$\alpha\log(x+1)$. Consequently
$$
 P<H(\alpha^m-1)/g,\qquad p<56(t+3)\alpha^m.                  \tag{1}
$$
Indeed if $X\ge128$ then $S/p<\alpha+1/(384\ln2)<1.6$,
so $P>2p/5$ and $2.5\cdot13/0.584<56$. Otherwise $H\le7$
and $4\cdot7/0.584<48$.

Since the $p$ sites are distinct positive integers, on
**any** subinterval of the lap the sum of the log corrections
$\log(1+1/(3x_i))$ is at most
$(1+\ln p)/(3\ln2)<t+2$. This uniform estimate will let
us select groups without a bound on the total group count.

Part (d) already follows. The first group has length
less than $H$, so $p/4<P\le m R k_{\min}^{\beta}\le
m R H^\beta$ under the first condition. For the second,
a rise adds $g$ to log height. A fall loses strictly less
than $a_i-\alpha$ since
$2^{a_i}(x_{i+1}+1)=3(x_i+1)+2^{a_i}-2$.
Following the lap from any group start back to the minimum
shows that its log height is below $H+mp^{1-z}$.
Thus $p/4<P<m(H+mp^{1-z})$. If $mH\ge p/8$ use
$H<13(t+3)$. Otherwise $m^2p^{1-z}>p/8$, as required.

**Finite paths.** For (e) through (g) restart with
$H=\log(x_0+1)$, without using the minimum estimate.
A run of $q$ rises starting at $x$ still has
$q+1\le\log(x+1)$ even if the path ends there. Keep a
running bound $H+gP'$ after $P'$ rises. A long group
multiplies this bound by at most $\alpha$, and each
short rise adds $g$. Charging all additions first gives
$$
                 H+gP\le\alpha^{b_k}(H+gR_k).
$$
For $v\ge1$ the ratio on the left to $H+gR_k$ exceeds
$2^{v-1}$ since $g>1/2$. Hence $b_k>1.504(v-1)$ by
$3^{306}<2^{485}$ and $(485/306)^{1504}<2^{1000}$.

The first group starts at log height at most $H$, proving
the length assertion of (g). From any group start through
the end there are at most $b_1$ subsequent fall blocks.
Thus its length is strictly less than
$H_e+b_1P^{1-z}$, where $H_e=\log(x_N+1)$.
Summing gives $P<b_1 H_e+b_1^2P^{1-z}$, proving (g).

**Profile components.** For (h) return to the cycle,
writing $H_{\min}=\log(X+1)$. Since $1<S/p<2$, the
profile decreases strictly on rises and increases strictly
on falls. A highest point within a component starts a rise,
so each segment qualifies for (e) through (g). A single
cyclic group cannot enter another component after leaving
one. Thus each long group counted on a segment comes from
a different cyclic long group.

Go forward from $X$ to a global profile maximum at distance
$i<p$. The halving sum along this arc is at least $iS/p$.
Since $S/p>\alpha$, the gain in log site is at most the
sum of the log corrections on the arc. This also bounds
the gain in $\log(x+1)$,
because the initial site is least. The sum is below
$(1+\ln p)/(3\ln2)<\ell$. Now
$H_{\min}<13(t+3)\le13(\ell+2)$ gives the first bound.
For $t\ge3$ use $H_{\min}<52+(98/19)\log p$ for the
second. For $t\le2$ use $X+1<p3^p$ instead.

## 2. A window and its three bases

Use a window with $J$ rises preceding it and $(\rho-1)J$
rises in it. Include all steps from the first such rise
to just after the last. Restart the indices at zero and
write $T$ for this length in odd returns, $E_j=\sum_{i<j}a_i$,
$u_j=\log(x_j+1)$ and $W_j=2^{E_j}3^{-j}(x_j+1)$ in this
local numbering. Then
$$
 \begin{aligned}
 u_0&\le H+gJ,\qquad u_j\le H+\rho gJ,\\
 2T-(\rho-1)J&\le E_T\le\alpha T+u_0+t+2,\\
 W_{j+1}-W_j&=2^{E_j}3^{-j-1}(2^{a_j}-2),\qquad
 W_T/W_0\le 2^{t+3}.
 \end{aligned}                                                   \tag{2}
$$
The upper bounds in the last two lines use the product
from §1 retaining the ratio of the first and last sites.
Changing the terminal site $x_T$ to $x_T+1$ costs a factor
at most two.

Select whole groups after clipping to the window. Use the
nonempty pieces of the complement in the **step** interval
$[0,T)$. Every such piece $[i,j)$ includes a fall, including
at either boundary. Put $B=E_j-E_i$ and let $r$ be its
number of omitted rises. Iterating the increment in (2) gives
$$
 W_j-W_i=2^{E_i}3^{-j}C,\quad C\in\mathbb Z,\qquad
 \frac C{2^B}=
 \sum_{i\le l<j}(1-2^{1-a_l})
          \prod_{l<v<j}\frac3{2^{a_v}}
 \in[1/2,4(3/2)^r].                                              \tag{3}
$$
The last fall alone gives the lower bound. For the upper
bound only falls contribute and their numbers of later
falls are distinct. Sum the geometric series of ratio $3/4$.

Use as coordinates $Z$ the initial $W_0$ followed by the
increments (3). They are positive, sum to $W_T$ and
$z=3^T Z$ is integral. For $v=\infty,2,3$ take the usual
modulus and $|u|_v=v^{-v_v(u)}$ at the finite places.
Use the coordinate forms except at two, where the first
coordinate is replaced by the sum. Give a basis form $L$
weight $w=-\log|L(z)|_v/J$. Here and below signs of basis
forms do not matter. If there are $h$ pieces and $R_0$
omitted rises, then
$$
 -J\sum w\le u_0-E_T+\sum\log C
       \le u_0-(\rho-1)J+\alpha R_0+2h .                         \tag{4}
$$
Indeed the common scaling by $3^T$ cancels. At two the
sum saves $E_T$ bits. In each piece its real log is
$E_i-\alpha j+\log C$ and its two finite logs sum to at
most $-E_i+\alpha j$. Subtracting the piece lengths in
bits from $E_T$ leaves the selected rise count.

The finite weight ranges are at most
$(\alpha T+u_0+t+3)/J$ by the sum bound. The real range
is at most $(H+\rho gJ+t+4)/J$, since (3) gives
$W_j-W_i\ge W_j/(2(x_j+1))$. In particular the following
data are available, with $d\le K$ coordinates.

* For (a) use $\rho=3$, $J\ge\max(3900(t+3),10000K)$
  and take every group in a window with at most $K$ groups.
  There are at most $K-1$ pieces. We have $u_0<0.589J$
  and $T<2.59J/0.415$. The total weight exceeds $1.40$,
  and the local ranges are bounded by $(1.77,10.5,10.5)$.
* For (b) put $\delta=(\rho-1)-g-\alpha(\rho-1)(1-\theta)>0$.
  Take the covering groups, so $h\le K-1$. Require
  $J\ge \max(3900(t+3),2(13(t+3)+2K)/\delta)$.
  The total weight is at least $\delta/2$. All three ranges
  are at most $D=10\rho$, by $T<\rho J/0.415$.

**Path windows.** For (e) and (f) with $\rho=3,4$,
replace both $t+2$ and $t+3$ in (2) by
$U=\log(2T+1)/2$. Indeed the step identity gives
$W_{j+1}/W_j\le1+1/x_{j+1}$. The sorted targets are
at least $2i+1$ for $1\le i\le T$, and
$(1+1/(2i+1))^2<(2i+1)/(2i-1)$. Multiply and use
$E_T=\alpha T+u_0-u_T+\log(W_T/W_0)$.

Require $J\ge\max(300H,10000K)$ and $K\ge2$.
Then $u_0<0.589J$ and
$0.415T<(\rho-1+0.589)J+U$. If $T\ge10J\ge200000$
then $U<T/10000$, a contradiction. Hence $2T+1<20J$
and $U<J/1000$. Both log comparisons hold at the stated
lower endpoints and persist since the log divided by
the argument decreases there. Thus
$T<(\rho-1+0.590)J/0.415$. The finite weights are at
most $(\alpha T+u_0+U)/J$ by the positive coordinate
sum. The real range is at most $(H+\rho gJ+U+1)/J$.
With at most $K$ coordinates, (4) now gives the following.

* At $\rho=3$ with at most $J/500$ omitted rises we have
  the same gain and ranges as in (a).
* At $\rho=4$ with at most $3J/4$ omitted rises the gain
  exceeds $1.22$ and the ranges are at most $(2.36,14.4,14.4)$.
  We use gain $1.20$ in the threshold calculation in
  [[theory/g0_cycles/L15584_rise_groups_in_positive_cycles/counts|counts §6]].

## 3. Passing to a space of largest slope

For each place let $F_a$ be the span of the basis forms
of weight at least $a$ in the complex space of linear forms.
Use intersection on subspaces and image on quotients.
Degree is the sum over places of all jump weights counted
with dimension, slope is degree divided by nonzero dimension.
For bounds $[-B,B]$ on all weights, the contribution at a
place on $U$ is
$$
 -B\dim U+\int_{-B}^B\dim(U\cap F_a)\,da .
$$
Thus degrees add in an exact sequence with these induced flags.

Write $e_1,\ldots,e_d$ for the coordinates and $e_0=-\sum e_i$.
Each basis omits a single index. Under the map from
$\mathbb C^{d+1}$ given by these forms the kernel is the
constant line. Lift any subspace $U$ to its full inverse
image $W$. Choose a basis of $W^*$ among its coordinate
restrictions and partition all indices by the first nonzero
entry of their restriction in this basis. Every restriction
is nonzero because of the constant line. There are
$\dim W$ classes, and restriction on any set of indices
has rank at least the number of classes met, by triangularity.

Replace $W$ by the space constant on each class. This keeps
dimension and can only decrease all those ranks. For a set
of basis indices the intersection dimension downstairs
equals the kernel dimension of restriction to its complement
upstairs, since the omitted index is in the complement.
Thus no degree decreases. A largest slope is attained by
a partition. On the maximizing space no subspace has larger
slope, and the slope $\mu$ is at least the original total
weight divided by $K$.

The class sums of forms excluding the class of the omitted
index give an adapted basis with weights the class minima,
by the same kernel calculation. Use sums excluding the class
of 0 as coordinates. Their evaluations form a positive
integral point $y$. The local forms are coordinates or
the negative total, with the same range bounds on weights.
At every place
$$
                  \log |L(y)|_v\le -J w(L)+L(K) .                \tag{5}
$$
Here $L(K)$ denotes the numerical function in the statement.
The estimate follows by adding at most $K$ original forms.
Finite weights are nonnegative.

**Quotients of homogeneous polynomials.** Give monomials of
degree $r$ in a local basis their summed weight, and use the
spans through each lower threshold. On every common nonzero
linear quotient the three mean weights sum to at least $r\mu$.

Here is a proof. Choose a Hermitian metric on the linear
forms such that the sum of the three operators
$-B I+\int {\rm Proj}_{F_a}\,da$ is arbitrarily close to
$\mu I$ in operator norm. To justify the choice, first
suppose all proper nonzero subspaces have smaller slope.
List the flag spaces $F$ with interval lengths $c_F$,
separating places, and fix a basis of each. Minimize
$\sum c_F\log{\rm vol}(AF)$ for $|\det A|=1$, using the
square root of the Gram determinant of each transformed basis.

For compactness pass along an escaping sequence to convergent
right singular frames. Order log singular values
$l_1\le\cdots\le l_d$ of sum zero, now using $d$ for the
dimension after partition. In the limiting frame choose
independent rows of each basis greedily from last to first.
The selected minor stays away from zero before scaling.
It uses $\dim(F\cap V_j)$ rows among the first $j$, with
$V_j$ the first $j$ limiting directions, by projection to
the remaining coordinates. Its contribution bounds the log
volume below by
$$
 l_d\dim F-\sum_{j<d}(l_{j+1}-l_j)\dim(F\cap V_j)-O(1).
$$
The objective is thus at least
$\sum_{j<d}(l_{j+1}-l_j)(j\mu-\deg V_j)-O(1)$, tending
to infinity if the singular range diverges. Bounded singular
range gives compactness. At a minimum, varying on the left
by $\exp(tA')$ for traceless Hermitian $A'$ gives zero trace
pairing with the sum of projections weighted by $c_F$, by
differentiating the Gram determinants. Hence that sum is
scalar. Subtract $3B I$ and take traces to identify $\mu I$.
Pull back the metric.

If a proper nonzero subspace has equal slope, it and the
quotient have the same property of no larger slope, by
additivity and preimages. Induct from dimension one and
use the orthogonal sum of the resulting metrics after splitting
off a complement. Shrink the subspace relative to that
complement. Each flag tends to the direct sum of its
intersection and image, as seen by extending a basis of
the intersection. This gives the required approximation.

In orthonormal adapted bases the eigenvalues are the weights.
Changing adapted bases preserves the monomial flags by
expansion. On symmetric tensors of degree $r$ the induced
operators are sums over the $r$ slots. Their three-place sum
approximates $r\mu I$ with at most $r$ times the error.
Identify a quotient with the orthogonal complement of its
kernel. The trace of a compressed flag projection is at most
the dimension of its image there, by its rank and eigenvalues
in $[0,1]$. Integrating for bounds $[-rB,rB]$, taking mean
traces and sending the error to zero proves the assertion.

## 4. Matching local thresholds

Fix $K\ge2$ and write $\ell=L(K)$. Use $m_0$ separate
points from §3 at scales $J_i$. Give block $i$ homogeneous
degree $r_i=R/J_i$ for a sufficiently divisible common
multiple $R$. Work over the algebraic numbers. Suppose
each point $y_i$ lies on an irreducible affine set $X_i$.
Use the following parameters.

| Case | $m_0$ | $D_f$ |
| --- | --- | --- |
| (a) | $\lceil29K^2/5\rceil$ | $10.5$ |
| (b) | $\lceil(24D K/\delta)^2\rceil$ | $D$ |

Here $D_f$ bounds each finite weight. In the original
coordinates this follows from §2 and it persists under
taking class minima. Write
$$
 M_0=0.432K,\quad v=\left\lceil\max(2,4D_f/M_0)\right\rceil,\quad
 b=4v\big((K-1)m_0\lceil\log(4vm_0)\rceil+12\big),\quad
 \Delta=1/(1000b).
$$

Filter the homogeneous forms in each block by the subspaces
$U_i(k)$ whose Taylor coefficients of orders below $k$
vanish throughout $X_i$. A Taylor coefficient is a normalized
derivative, divided by the multi-index factorial. The
filtration ends with $U_i(r_i+1)=0$. At each place take
a basis adapted both to this filtration and the weight
flag. In each successive quotient lift an adapted basis
for the images of intersections with the weight flag
within those intersections. Dimension counting gives the
two adaptations. These bases can be algebraic by linear
elimination. Label each element by its order $k_i$ and
by its weight divided by $r_i$, called its score.

Within each block assign probability proportional to
$2^{-bk_i/r_i}$, independently across blocks. The order
counts are place independent. This is a mixture of uniform
distributions on initial order segments by differencing
the decreasing masses. Each segment through $k$ realizes
the quotient by $U_i(k+1)$ with induced flags. Thus by §3
the three expectations of the score sum total at least
the sum of the block slopes.

At each place let $Z_v$ denote the centered sum of scores
divided by $\sqrt{m_0}$, here using the place as a subscript.
Both tails at distance $u>0$ are bounded by
$\exp(-2u^2/D_v^2)$ for local range bound $D_v$. In fact
the natural log moment generating function of a centered
score starts with value and derivative zero. Its second
derivative is a tilted variance, at most $D_v^2/4$ by
comparison with the midpoint. Integrate twice, multiply
the exponential bounds over independent blocks and optimize
the exponential Markov bound.

Choose lower thresholds for the three score sums with sum
at least $M_0$ and total probability of falling strictly
below threshold less than $249/250$.

* In (b) take standardized thresholds $-D$ at all places.
  The probability sum is at most $3e^{-2}$. The sum of
  means divided by $\sqrt{m_0}$ is at least $12D$, leaving
  $9D\sqrt{m_0}>M_0$.
* In (a) take standardized thresholds $-2.8,x,-x-c$ at
  infinity, three and two, with $c=0.39$. The integral on
  the line of $1-\Pr(Z_3<x)-\Pr(Z_2<-x-c)$ equals $c$.
  For fixed samples the integrand before expectation is a
  signed interval indicator up to endpoints, of integral
  $Z_3+Z_2+c$. On truncating to $[-16,16]$, the lost
  integral is at most $T(16)+T(16-c)$ where
  $T(u)=D_f^2\exp(-2u^2/D_f^2)/(4u)$, by integrating the
  upper tails. Now
  $$
   \frac{c-T(16)-T(16-c)}{32}
      -\exp(-2\cdot2.8^2/1.77^2)>1/250.
  $$
  Some $x$ therefore works. The sum of thresholds is at
  least $(1.4\sqrt{29/5}-2.8-c)\sqrt{m_0}>
  0.18\sqrt{m_0}\ge M_0$.

For a product element write $d=\sum k_i/r_i$ and let
$Z_*=\sum 2^{-bd}$ over the product basis. This is the
same normalizer at each place. The mass of $d>1/(2v)$
is at most $2^{-12}$. Indeed for block dimension $d_i$
the proportion through $l_i=\lfloor r_i/(4vm_0)\rfloor$
is at least
$$
 \frac{\binom{l_i+d_i-1}{d_i-1}}{\binom{r_i+d_i-1}{d_i-1}}
 \ge(4vm_0)^{-(K-1)}.
$$
Move $y_i\ne0$ to the first coordinate vector and use
derivatives there to detect the monomials of degree at
most $l_i$ in the other variables after homogenizing.
Each factor of the ratio has the required lower bound.
This portion of the product basis has $d\le1/(4v)$.
The tail divided by its mass is at most
$2^{-b/(4v)}(4vm_0)^{(K-1)m_0}\le2^{-12}$.

For $1\le j\le 1000b/v$ let $A_j,A'_j$ count product
elements with $d\le j\Delta,(j-1)\Delta$ respectively.
Let $U_j$ sum the three counts through $j\Delta$ falling
below the local threshold. Weight these counts by $w^j$
with $w=2^{-1/1000}$. In units $Z_* /(1-w)$ the sums
for $A_j,U_j$ are at most 1 and strictly below $249/250$,
respectively, by summing the full tail starting at
$\lceil d/\Delta\rceil$. The sum for $A'_j$ starts one
step later. For $d\le1/(2v)$ it retains at least the
fraction $w^2-2^{-b/(2v)}$ of $2^{-bd}/(1-w)$ per element.
Since $w^2>1-7/5000$ and
$$
 (1-7/5000-2^{-12})(1-2^{-12})>249/250+1/750 ,
$$
some $j$ satisfies $A'_j>U_j+A_j/750$. Put $a=j\Delta$.

Define the index at a point to be the smallest weight
$\sum_i|\nu_i|/r_i$ of a nonzero Taylor coefficient there.
On a set use its minimum. On $\prod X_i$ the quotient
modulo index greater than $a$ has dimension $A_j$.
Indeed the order $k_i$ derivatives inject each successive
order quotient into arrays of functions on $X_i$. Tensoring
these injections is injective on the product by separate
evaluation. In a nonzero expansion take a list of block
orders of least total weight. The indicated derivatives
detect its coefficients, since every other list has some
larger block order. The same argument gives dimension
$A'_j$ at $a-\Delta$.

For each place take actual monomials in the local forms
meeting its score threshold. Retain a basis of their image
in the first quotient. Each good adapted element expands
in such monomials, so the total of the three codimensions
is at most $U_j$. Equate the three images using unknown
coefficient lists. The solutions identify with their
intersection of dimension at least $A_j-U_j$. Those dying
in the smaller quotient have dimension at most $A_j-A'_j$.
Thus the ratio of the unknown count to the codimension to
be avoided is at most $3\cdot750=2250$.

## 5. Small coefficients and evaluation

Use the height conventions and the
[[theory/g0_cycles/L15584_rise_groups_in_positive_cycles/boxes|coefficient and intersection estimates]].
Allow extra blocks beyond the $m_0$ selected ones.
Put $S_r=\sum_i r_i$ over all blocks. Suppose on each
selected factor there is a dense set of points of affine
height at most $(1+\xi)S_r/r_i$, for a fixed $\xi\ge0$.
Define
$$
 A=4500(m_0+6+2\ell)+16(1+\ell)+2 .
$$
If
$$
                    A(1+\xi)S_r\le R M_0/2,                       \tag{6}
$$
we obtain a polynomial $F$ of degrees $r_i$ with
$$
 h_1(F)+S_r\le A(1+\xi)S_r,\qquad
 {\rm ind}_{\prod X_i}F\le a-\Delta,\qquad {\rm ind}_y F>a       \tag{7}
$$
on the selected product and point. For now use only the
selected blocks in $F$.

To prove this, equate normalized derivatives through weight
$a$ on products of the dense small points. These suffice
by successive polynomial evaluation. The row height is
at most $(1+\ell+m_0(1+\xi))S_r$, using coefficient sums
at most $K$ per linear form, binomial cost $2^{S_r}$ and
the affine heights. At finite places all differentiation
coefficients and forms are integral. Both row spaces,
including the added condition to avoid, are defined over
a fixed number field containing definitions of the $X_i$.
Indeed the full equations on algebraic points have the
same span, invariant under automorphisms fixing this field.
Use the unique reduced row basis.

There are at most $3K^{S_r}$ unknowns. The coefficient
estimate in the linked proof with ratio 2250 gives a joint
affine height at most
$4500(m_0+6+2\ell)(1+\xi)S_r$, choosing the common multiple
large enough to absorb the fixed field constant in $S_r$.
Denote the local polynomials by $F_v$ and set $F=F_\infty$.
Its image in the smaller quotient is nonzero. Expansion
adds at most $(3+2\ell)S_r$ to the height, proving the
height assertion.

At $y$ each derivative of weight at most $a$ agrees in all
three expressions. For a nonzero common value apply the
product formula. Before removing factors, each local
monomial contributes at most minus $R$ times its score
sum, apart from the error in (5). At infinity removing
any factors costs nothing in the product of absolute
values, since every evaluated linear factor is a nonzero
integer. The differentiation coefficients still count.
At each finite place the cost of removal is at most
$D_f R a$, by (5) with the exact maximum inequality there
and nonnegative weights bounded by $D_f$. More explicitly,
a product with factors removed is bounded using the weights
of all **remaining** factors. At all other places use
integrality apart from the unknown coefficients.

The errors cost at most $16(1+\ell)S_r$ in addition to the
joint affine height. Indeed (5) costs at most $3\ell S_r$,
choosing factors and expanding the removed ones costs at
most $(1+\ell)S_r$ by the binomial bound, and summing
terms costs at most $(2+\ell)S_r$. The global log sum is
therefore strictly below
$$
             -R(M_0-2D_f a)+ A(1+\xi)S_r\le0 ,
$$
using $a\le1/v$ and (6). This is impossible. Hence all
these derivatives vanish, proving (7).

## 6. How many separated scales are possible

With the constants fixed above set
$$
 \begin{aligned}
 s&=\lceil9m_0/5\rceil,\qquad N_0=sK,\qquad
 \tau=\Delta/(2(N_0+1)),\\
 D_0&=((N_0+1)/\tau)^{N_0},\qquad
 C_0=2(3(N_0+1)A/(2\tau))^{N_0},\\
 G&=\left\lceil 2\log D_0/(s-m_0)\right\rceil .
 \end{aligned}
$$
There cannot be $s$ scales with
$$
  J_1\ge 4s A C_0/M_0,\qquad \log(J_{i+1}/J_i)\ge G .              \tag{8}
$$

Suppose otherwise. Use all the points in the affine
space of $N\le N_0$ coordinates and form a descending chain
of irreducible sets $X$ through their concatenation $y$.
Every coordinate in block $i$ has degree bound $r_i=R/J_i$.
Define $\xi(X)$ as the infimum of $u$ for which a dense set
in $X$ satisfies
$$
               \sum_l r(l)h(1:x_l)\le u S_r ,
$$
where $r(l)$ is the bound on coordinate $l$. It is invariant
under common scaling. Every previous cut of the chain will
have weight margin $\tau$ and equations of projective
$h_1\le A(1+\xi(X))S_r$ at its parent $X$.

For any finite chain already constructed use a sufficiently
large common multiple. The
[[theory/g0_cycles/L15584_rise_groups_in_positive_cycles/boxes|box estimates]]
give degree $D_X$, height $H_X$, and products $p_\pm(X)$
of coordinate bounds on independent lists. They imply
$$
 \begin{aligned}
 p_+(X)&\le D_X,\qquad D_X/p_-(X)\le D_0,\\
 (D_X+H_X/S_r)/p_-(X)&\le C_0,\qquad
 1+\xi(X)\le9/8+H_X/(S_rD_X)\le2C_0 .
 \end{aligned}                                                    \tag{9}
$$
Indeed for a drop of $q$ dimensions with multiplicity $b_0$
to $Y$, the height and degree estimates give
$$
 b_0(D_Y+H_Y/S_r)\le (5/4+9qA/8)(D_X+H_X/S_r)
               \le (3A/2)^q(D_X+H_X/S_r).
$$
Use $A\ge10$ and $b_0\ge\tau^q p_-(X)/p_-(Y)$.
For degree alone omit the factor $(3A/2)^q$. Start
with the ambient bounds and sum drops to at most $N$.
This proves (9) with the stated constants.

At a boundary between blocks write $\lambda_i$ for the
sum of the transcendence degrees of the two sides minus
the dimension of $X$. Scan the coordinates greedily for
algebraic independence from left to right and in reverse.
The prefix counts differ by $\lambda_i$, since each scan
is maximal in the part visited first. Summation by parts
shows that these lists maximize and minimize the products,
respectively, and
$$
 \sum_{i<s}\lambda_i\log(r_i/r_{i+1})
     =\log(p_+(X)/p_-(X))\le\log D_0 .
$$
If $\lambda_i=0$, $X$ is the product of its projection
closures by equality of dimensions. These splittings
hold simultaneously by projection of the product identities.
Discard blocks touching a positive boundary. At most
$2\log D_0/G\le s-m_0$ are lost. Thus $m_0$ individual
factors are available. Projecting the dense set in the
definition of $\xi(X)$ gives the height bounds of §5.
Since $S_r/R\le s/J_1$, (8) and (9) give (6).

Use (7) and supply the unused degrees by one coordinate
power per unused block, nonzero at the given point. The
two index bounds persist, since the unused factors can
be fixed at the given point. In $X$ consider the nested
closed sets
$$
 {\rm ind}_z F\ge a-3\Delta/4+j\tau,\qquad 0\le j\le N+1 .
$$
Even the first is proper, and all contain $y$. In dimension
zero this is already impossible. Otherwise choose a component
through $y$ in the last set, extending backwards by
containment. Two successive components coincide by dimension.
Take this common component as $Y$. The earlier equations
are normalized derivatives below the earlier threshold.
Their further derivatives of weight below $\tau$ vanish
on $Y$ by the later threshold. The height of each equation
is at most $h_1(F)+S_r$ by the binomial formula. Thus the
cut has precisely the required margin and height bound.

To justify the common multiple at every stage, record each
polynomial and both index thresholds. On passing to a common
multiple raise each polynomial to the corresponding power
**before** taking derivatives. The lowest weighted parts
multiply, so the index at every point is unchanged with
the scaled degrees. The same closed sets and margins work.
The log height of the power grows by at most that factor
and the new derivative cost is at most the new $S_r$.
We can therefore establish (9) for the preceding chain
before choosing the next polynomial, then increase the
multiple as needed for its field constants. Strict descent
beyond $N$ cuts is impossible. This proves (8).

The [[theory/g0_cycles/L15584_rise_groups_in_positive_cycles/counts|count of windows]]
now gives parts (a) through (c), (e) and (f).
