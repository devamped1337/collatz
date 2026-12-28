---
name: theory/models_computation/tao_power_rate/L15787_translations_at_bounded_relative_cost/_proof
desc: |
  Count possible numerators by the lengths of disjoint
  intervals at one count value. Separate a remainder
  before using the volume bound on it.
tags: []
sources: []
created: 2026-12-27T03:28:03Z
updated: 2026-12-27T03:28:03Z
---

# theory/models_computation/tao_power_rate/L15787_translations_at_bounded_relative_cost/_proof

***

Use the [[theory/models_computation/tao_power_rate/L15787_translations_at_bounded_relative_cost/_index|notation and assumptions of L15787]].
The count is unchanged in logarithmic rate if we require
$r>0$, by Haar translation symmetry. Use $H=H(r)$,
$W=\sqrt{H/2}$ and $x_H=(b-H/2)/W$. Work first with
$|x_H|\le B$ for a fixed $B$. Then $H=\log z$ for large
$H$, since $\theta<2$.

## 1. A family realizing the lower bounds

The functions $h_t(x)$ are jointly continuous by dominated
convergence and increase strictly in $t$. As $|x|\to\infty$,
$h_0(x)\to\infty$, so the minimum for bounded $t$ is attained
in a common compact interval. Comparing at a minimizer for
the larger $t$ proves strict increase of $m$. Continuity
follows by compactness and $m(t)\ge\sqrt{t/\pi}$. These facts
justify the two inverses without needing uniqueness of the
minimizing $x$.

Write $r=2^d k/3^b$ with $k$ odd. If $H-d=O(W)$ then
$$
 \frac{F(r)}{\sqrt W}\le h_{(H-d)/W}(x_H)+o(1).              \tag{3}
$$
This is the profile upper bound of
[[theory/models_computation/tao_power_rate/L15786_least_distance_at_a_translation_height/_proof|L15786, proof §1]].
Uniformity follows by taking convergent subsequences of the
two parameters. We also use its conditional estimate. Given
the low $d$ bits, the two inputs have identical first $d$
parities. From a fresh Haar input the residual shift is
$k3^{P-b}$ with $P=J_d(U)$. Its distance is
$O(\sqrt{1+W+|P-d/2|})$. Indeed in L15406's box bound with
degree zero it suffices to take the horizon
$$
 j=\left\lceil\max\{0,2(b-P),(\log k+\theta(P-b))/\gamma\}
       \right\rceil .
$$
Then $F(k3^{P-b})\le(1+o(1))\sqrt{j/\pi}$ as $j\to\infty$,
and bounded horizons allow only finitely many shifts.
In particular the conditional mean has second moment $O(W)$.
All finite-date distances are bounded by the limiting one,
since each next parity is marginally fair given the low
bits, making the signed difference a martingale. The count
$P$ is binomial with parameters $d,1/2$.

Choose $t>0$ with $m(t)<c$ and take a minimizing $x$, or
use the prescribed $x$ and $h_t(x)<c$. Let $b$ be nearest
to $n/2+xW_n$ or equal to the prescribed $b_n$, respectively.
Set $d=n-\lfloor tW_n\rfloor$. Use every $k$ prime to six
in $[2^{n-d},2^{n+1-d})$. For large $n$ these give distinct
positive shifts in the shell, $x_H\to x$ and $(H-d)/W\to t$
uniformly. By (3) all are counted and their logarithmic
number is $tW_n+O(1)$. Increase $t$ to the respective inverse.

## 2. Counting with three absolute values

Use the places $\infty,2,3$ with $|p|_p=1/p$. Let $E$ be a
fixed rational vector space in fixed coordinates, and take
at each place a fixed finite spanning family of rational
linear forms on it. Give them real weights $w_{p,i}$.
Consider integral vectors $X$ with
$$
 |f_{p,i}(X)|_p\le 2^{w_{p,i}W+o(W)}.
$$
All errors here are uniform. For a rational subspace $V$
put $D(V)$ equal to the sum over places of the minimum total
weight of a basis on $V$ selected from that place's forms.
In particular $D(0)=0$. We claim
$$
 \limsup W^{-1}\log\#\{X\}\le\max_{V\le E}D(V).              \tag{4}
$$
The right side ranges over finitely many possible sums.
Fixed bounded denominators cost only constant factors.
One common denominator $3^l$ with $l=O(W)$ is also allowed.
Pass to a subsequence with $l/W$ convergent, then multiply
all coordinates by $3^l$. The opposite weight shifts at
three and infinity cancel for every dimension.

Induct on dimension, the zero case being immediate. If
some proper subspace has positive $D$, choose a proper $A$
maximizing it. Differences in each fiber over $E/A$ satisfy
the same bounds up to constants on $A$. Induction costs
at most $D(A)$ there, uniformly since the bounds on differences
do not depend on the fiber.

To count projections, at each place scan the forms by
increasing weight and greedily keep independent restrictions
to $A$. From every skipped form subtract a combination of
earlier kept forms making it zero on $A$. Give the resulting
quotient form its old weight. Its estimate persists since
the coefficients are fixed and the earlier weights no larger.
For any $V\supseteq A$, at every cutoff the old rank on $V$
equals the rank on $A$ plus the new rank on $V/A$. Indeed
the triangular substitutions preserve the span and the kept
forms are independent on $A$. Thus the quotient forms span
and the greedy basis weights on $V/A$ sum over places to
$D(V)-D(A)$. Projected integral points have bounded denominators
in fixed rational coordinates. Induction on the quotient
and the fiber estimate give (4).

Otherwise every proper subspace has $D\le0$. For $\rho>0$
put $a=\max(0,D(E))+\rho$. Divide the ranges of a minimum
weight real basis into intervals shorter by a factor
$2^{aW/\dim E}$, giving $2^{aW+O(1)}$ boxes. For differences
in a box, use this basis and minimum weight bases at two
and three. The product of the absolute values is at most
$2^{-\rho W+o(W)}$. Real norms are at most $2^{O(W)}$.
For nonzero differences the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
therefore gives finitely many fixed proper rational subspaces,
independent of the box. In dimension one the product formula
excludes such differences for large $W$. Subtract one point
of each occupied box and apply induction on those subspaces
with the original bounds. Each contributes at most $2^{o(W)}$
points. Send $\rho$ to zero to prove (4).

## 3. Records at one count

Continue with $|x_H|\le B$, $0\le H-d\le CW$ for fixed
$B,C$. Put $N=\lfloor H\rfloor$, $S=N-d$, so
$2^S\le k<2^{S+1}$. We derive a partition into polynomially
many classes. A class allowing fewer bits of $k$ will
require a correspondingly weaker lower bound on $F$.

Here is the precise input on the last interval from
[[theory/models_computation/tao_power_rate/L15786_least_distance_at_a_translation_height/_proof|L15786, proof §§2 and 4]].
Fix $A>B+3$ and $M\ge40(1+A+B+C)$. Take an even integer
$p$ within two of $H-MW$, and put $V=J_p(U)-p/2$. Choose
a positive integer $K$ lifting $r$ modulo $2^{\lceil4H\rceil}$.
At integer $|v|\le AW$ associate to $\xi_i\in\mathbb Z[1/3]$
the interval $[L_i(v),R_i]$ with
$$
 \begin{aligned}
 R_i&=\min(v_2(\xi_i),\lfloor3H\rfloor),\\
 B_i&=-\theta v_3(\xi_i),\qquad C_i=\log(64|K+1/2-\xi_i|),\\
 L_i(v)&=\max\{2(B_i/\theta-v),(C_i+\theta v)/\gamma\}.
 \end{aligned}
$$
For zero use $B_i=0$ and the cap for $R_i$. Keep nonempty
intervals. At a common date the difference of two distinct
records would have product of the three absolute values at
most $2/64$, impossible for a nonzero element of
$\mathbb Z[1/3]$. The interval for $K$ covers $p$ and ends
at $d$. The interval for $K-r$ starts at
$$
 T(v)=H+W\psi(v/W-x_H)+O(1),
$$
using $B_f=\theta b$ and $C_f=\log(64(r+1/2))$ there.
Here $T(v)$ denotes a date, distinct from the shortcut map.

Keep the intermediate intervals of length
$\lambda_i=R_i-L_i(v)\ge\delta W$ between $d$ and $T(v)$.
Put $G_\delta(v)=T(v)-d-\sum_i\lambda_i$, and set it to
zero outside $|v|\le AW$. For every $\epsilon>0$ there is a
choice of $\delta$ from a fixed finite subset of $(0,1/4)$
such that
$$
 F(r)\ge \mathbb E\sqrt{G_\delta(V)/\pi}
           -\sqrt{\epsilon W}-o(\sqrt W).                     \tag{5}
$$
Indeed (3) gives the required bounded normalized cost.
The first clipped record has length $d-p>\delta W$.
The estimate (8) of L15786 bounds
$\mathbb E(G_\delta(V)-2Q)_+$ by $\epsilon W+o(W)$ for
the number $Q$ of moves of the gap from $p$ up to an integer
within two of $H+MW$. Its
stopped walk estimate (9) with $\lfloor G_\delta(V)/2\rfloor$
steps gives (5). No assumption of independence between
the gap at $p$ and $V$ is used.

At one such $v$ order the retained records by increasing
$R_i$. Include records ending beyond $N$. Define
$$
 \begin{aligned}
 a_i&=3^b2^{-d}(K-\xi_i),\qquad e_i=R_i-d,\\
 u_i&=\theta b-B_i,\qquad v_i=N-\theta b-\lceil C_i\rceil,\\
 \Delta_i&=e_i+u_i+v_i-S=R_i-B_i-\lceil C_i\rceil .
 \end{aligned}
$$
The coordinate $v_i$ is distinct from the parameter $v$.
Then
$$
 \begin{aligned}
 &v_2(k-a_i)=e_i,\qquad \theta v_3(a_i)=u_i,\qquad
       \log|a_i|=S-v_i+O(1),\\
 &e_i,|u_i|,|v_i|=O_{A,M}(W),\qquad
       \Delta_i\ge\lambda_i-1.                               \tag{6}
 \end{aligned}
$$
Indeed $d<R_i<T(v)$, so $R_i$ is uncapped. The binary
valuation of $K-\xi_i$ is $d$, giving $a_i\in\mathbb Z[1/3]$.
The lift gives the first identity since $v_2(K-r)>R_i$.
At $L_i$ we have $B_i\le\theta(L_i/2+v)$ and
$C_i\le\gamma L_i-\theta v$, hence $B_i+C_i\le L_i$.
The two separate bounds are $\theta H/2+O_{A,M}(W)$ and
$\gamma H+O_{A,M}(W)$. By the product formula for $K-\xi_i$,
$$
 d\le\max(0,B_i)+\max(5,C_i)+O(1).
$$
Both thresholds therefore lie within $O_{A,M}(W)$ of their
respective upper scales. Thus $v_3(K-\xi_i)=v_3(\xi_i)$
and the half in $C_i$ has negligible relative effect.
This proves (6). The intervals $(e_i-\lambda_i,e_i)$ are
disjoint in $(0,\infty)$. The list length is bounded for
fixed $A,M,\delta$ and the $e_i$ are separated from zero
and each other by at least $\delta W$.

## 4. Two bounds for every sublist

For any sublist $I$ put $U_I=\max(\{0\}\cup\{u_i:i\in I\})$
and define $V_I$ similarly with $v_i$. We claim
$$
 \sum_{i\in I}\Delta_i\le\min(S,U_I+V_I)+o(W).                \tag{7}
$$
For the $S$ bound take the vector $(k,(a_i)_{i\in I})$.
Use forms $k,k-a_i$ at two and the coordinates elsewhere.
The log of the product is at most $S-\sum_I\Delta_i+O(1)$
by (6) and coprimality of $k$ to six.

For the second bound assume $I$ nonempty and take only
$b_i'=k-a_i$. Use the coordinates at two. At three choose
$j$ maximizing $u_j$ in $I$ and use $b_j'$ and the differences
$b_i'-b_j'$ for $i\ne j$. These differences have ternary
valuation times $\theta$ at least $u_i$, while $b_j'$ has
at least $\min(0,u_j)$. At infinity independently maximize
$v_j$ and use the same form pattern. The log sizes are at
most $S-v_i+O(1)$ for the differences and
$S-\min(0,v_j)+O(1)$ for the selected coordinate. The log
product is at most $U_I+V_I-\sum_I\Delta_i+O(1)$.

In both arguments clear denominators by one power of three
of exponent $O_{A,M}(W)$, leaving the product unchanged
and the norm at most $2^{O_{A,M}(W)}$. A violation by a
fixed multiple of $W$ on a subsequence with fixed list size
and fixed form choices would give a fixed nonzero rational
relation along a further subsequence by the Subspace Theorem.
In dimension one use the product formula. In the first
argument change coordinates to $k,(k-a_i)_{i\in I}$.
In both arguments a fixed relation is impossible because
the lowest binary valuation among its nonzero terms is
unique for large $W$. This proves (7).

## 5. Cost of a list

Specify $N,b,d,v$ and all triples $(e_i,u_i,v_i)$, including
their order. The lengths are determined to $O(1)$ each,
by the rounding of $C_i$. For realizable specifications,
$$
 \log\#\{k\}\le S-\sum_i\lambda_i+o(W).                       \tag{8}
$$
To see uniformity, pass along any sequence to fixed list size
and convergent normalized parameters after division by $W$.
In applying (4) take the limits of the weights below divided
by $W$. Within a specification $W$ may be replaced by
$\sqrt{N/2}$ at negligible cost.

Count vectors $(y,(z_i)_i)$ with $y$ integral,
$z_i\in\mathbb Z[1/3]$. Use the bounds
$$
 \begin{array}{lll}
 |y|\le2^{S+1},& v_2(y)\ge0,&\theta v_3(y)\ge0,\\
 |z_i|\le2^{S-v_i+O(1)},&v_2(y-z_i)\ge e_i,&\theta v_3(z_i)\ge u_i.
 \end{array}
$$
This includes $(k,(a_i)_i)$ and permits common denominator
clearing as in (4). Fix a rational subspace $E_0$ and
$E_1=E_0\cap\{y=0\}$. Let $I$ consist of $i$ for which
$z_i$ has nonzero restriction to $E_1$. Choose greedy bases
$J_-,J_+$ on $E_1$ from these restrictions in increasing
and decreasing order of $e_i$, respectively. Then
$$
 \sum_{J_+}e_i-\sum_{J_-}e_i
       \ge\sum_{i\in I\setminus J_-}\lambda_i.                \tag{9}
$$
Indeed integrate over real $s$ the sum of the ranks for
$e_i\le s$ and $e_i>s$ minus $\dim E_1$. The two ranks
count the chosen elements on those sides in $J_-,J_+$,
so the integral is the left side. The integrand is the
dimension of the intersection of the two spans. On
$(e_i-\lambda_i,e_i)$ a skipped nonzero restriction belongs
to both spans, since every earlier index is on the lower
side. Disjointness proves (9).

Use $J_-$ at infinity and three, and $y-z_i$ for $J_+$
at two. These bases on $E_1$ contribute at most
$$
 -\sum_{J_-}\Delta_i+\sum_{J_-}e_i-\sum_{J_+}e_i+O(1)
       \le-\sum_{i\in I}\lambda_i+O(1)
$$
in unnormalized weights. If $E_0=E_1$, this suffices by
$S-\sum_i\lambda_i\ge-o(W)$ from (6),(7). Otherwise the
remaining indices have $z_i=c_i y$ on $E_0$. Split them
into $I_0$ with $c_i\ne1$ and $I_1$ with $c_i=1$.
Complete each basis with a form vanishing on $E_1$ but
nonzero on $E_0$.

At two choose $y-z_i$ with largest $e_i$ in $I_0$, or $y$
if none. This saves at least $\sum_{I_0}\lambda_i$ against
using $y$, by disjointness on the positive half-line.
At three and infinity use $y$ or an index from $I_1$
maximizing the respective positive $u_i$ or $v_i$. The two
savings total $U_{I_1}+V_{I_1}\ge\sum_{I_1}\lambda_i-o(W)$
by the second bound of (7). The three copies of $y$ alone
would cost $S$ in total. Thus every subspace meets the
required bound in (4), proving (8).

## 6. The number and cost in each class

Fix an error $\zeta>0$. Choose $A$ large, then $M$ as above
and $\epsilon$ small in (5). For the chosen mesh maximize
the total retained length $L$ over integer $|v|\le AW$.
Record the mesh, the maximizing $v$ and the data of (8).
There are polynomially many classes in $N$ for fixed
$A,M,\epsilon,B,C$. Indeed the number of triples is bounded,
their coordinates are specified by integers of size $O(H)$
and the mesh choices are finite. Put $a=(S-L)_+/W$. Its
variation in a class is $o(1)$. We have
$$
 \log\#\{k\text{ in the class}\}\le aW+o(W),\qquad
 F(r)/\sqrt W\ge h_a(x_H)-\zeta-o(1).                        \tag{10}
$$
The first estimate is (8). By (6),(7) we have $L\le S+o(W)$.
At every random value $|V|\le AW$, its own retained length
is at most $L$, so
$$
 G_\delta(V)\ge T(V)-d-L
        \ge W\big(a+\psi(V/W-x_H)\big)-o(W).
$$
Since $V/W$ tends in law to $Z$, (5) gives the second
estimate. The omitted Gaussian tail tends to zero uniformly
for bounded $a,x_H$. The errors here are uniform by taking
convergent subsequences of these parameters. The argument
also applies when $S=o(W)$ or the list is empty.

## 7. A last interval free of activity

Return to all positive shifts counted in (1) or (2). By
[[theory/models_computation/tao_power_rate/L15785_finite_time_separation_of_affine_paths/_index|L15785(b)]],
$F(r)\gg H^{1/4}\log(2+|\log z-2b|/\sqrt H)$. Hence
$|\log z-2b|=O(W)$, forcing $H=\log z$ for large $H$
and $|x_H|=O(1)$. We need to bring $d$ close to $H$ before
using (10).

Take a subsequence realizing the upper limit of the normalized
log counts. It is finite by the ball bound in
[[theory/models_computation/tao_power_rate/L15406_growth_of_the_affine_coalescence_metric/_index|L15406]].
Each time we partition into $2^{o(W_n)}$ classes it suffices
to retain one of maximum cardinality, since the loss in the
normalized logarithm tends to zero.

Lift $r$ to a positive integer $K$ modulo $2^{\lceil5H\rceil}$.
Call $s$ active if the distance from $(K+1/2)(3/4)^s$
to an integer is at least $1/16$. Set $D=\lceil4000W_n\rceil$
and take the ranges
$$
 2^j D\le n/2-s<2^{j+1}D,\qquad
 j\ge0,\quad 2^{j+1}D\le n^{3/4}
$$
for integer $j,s$. Only boundedly many ranges contain activity.
Indeed in one class of $j$ modulo five choose one active $s$
per occupied range. The scales $2^j D$ are separated by
factors at least 32, exceed $1000\lfloor\sqrt H\rfloor$ and
have common center $n/2$. All $s\sim H/2$ and the windows
of radius $100\lfloor\sqrt H\rfloor$ fit before the horizon
in [[theory/models_computation/tao_power_rate/L15785_finite_time_separation_of_affine_paths/_proof|L15785, proof §4 (7)]].
Thus the number chosen times $\sqrt W$ is
$O(F_{\lceil5H\rceil}(K))=O(\sqrt W)$, since the lift
preserves the finite words.

Partition by occupied indices and pass to a subsequence
on which each is fixed or tends to infinity. Between the
last fixed and first diverging index there are arbitrarily
many consecutive empty ranges, using the respective ends
if either type is absent. Thus every integer $s$ in an
interval $[u,w]$ is inactive with
$$
 n-2w=O(W_n),\qquad (n-2u)/W_n\to\infty,\qquad n-2u=o(n).
$$
For the nearest integers $m_s$ we have $4m_{s+1}=3m_s$,
since the difference has magnitude below $7/16$. Hence
$\xi=m_s4^s/3^s$ is constant there. Set $\eta=K-\xi$
and $r_0=r-\eta$. Then
$$
 3^u\eta\in\mathbb Z,\qquad
 |\eta|\le 1/2+(4/3)^u/16,\qquad v_2(r_0)\ge2w .
$$
We have $b-u\to\infty$ and
$\log r=\gamma H+O(W)$, whereas
$\log(2+|\eta|)\le2\gamma u+O(1)$. Thus $r_0>0$ has the
same reduced denominator and $H_0=H(r_0)=H+o(1)$.
Write $d_0=v_2(r_0)$. As $2w\le d_0\le H_0$, the shift
$r_0$ satisfies the hypotheses of (10) for fixed bounds
along this subsequence. By (3) and the triangle inequality
both $F(r_0)$ and $F(\eta)$ are $O(\sqrt W)$.

## 8. Adding the two costs

We claim uniformly in the retained class that
$$
 F(r)=F(\eta)+F(r_0)+o(\sqrt W).                              \tag{11}
$$
Take $p$ nearest the midpoint of $2u$ and $d_0$, and put
$l=d_0-p$. Both $l/W$ and $(p-2u)/W$ tend to infinity.
At date $p$ let $P,P'$ be the counts of $U,U+\eta$ and
$D'=P'-P$. Outside probability $o(1)$ both counts differ
from $p/2$ by at most $\gamma(p-2u)/(4\theta)$, by their
binomial laws. Also $\mathbb E|D'|\le F(\eta)=O(\sqrt W)$.

Conditional on the low $p$ bits, $T^p U$ is fresh Haar,
since the coefficient of the unread quotient is $3^P$.
The other site is $3^{D'}T^p U+I$, with
$$
 I=3^{P'}2^{-p}\eta+A_p'-3^{D'}A_p .
$$
Here $A_p,A_p'$ are the real additive offsets of the parity
words. Each starts at zero and updates to $(3^e A+e)/2$
on bit $e$, so both have mean $p/4$. The displayed $I$
lies in $\mathbb Z[1/3]$ by cancellation of binary
denominators, since both sites are 2-adic integers. On
the high probability event above, $P'\ge u$ and the first
term is bounded in real size. The denominator exponent of
$I$ is at most $|D'|$, and
$$
 \log(2+|I|)\ll 1+|D'|+\log(1+A_p+A_p').
$$
Thus $|D'|/\sqrt l$ tends to zero in probability, and the
real log size and denominator exponent divided by $l$ do
also, by Jensen and Markov.

Apply L15406's deadline estimate to this conditional affine
pair with signed degree $D'$. For any fixed $0<t<1$ the
intercept belongs with probability tending to one to its
box $E_l(t)$, namely $|I|\le2^{\gamma tl}$ and
$3^{\lfloor tl/2\rfloor}I$ integral. Restrict also to
$|D'|\le o(\sqrt l)$ with probability tending to one,
choosing a deterministic bound tending to zero after scaling.
The limsup failure probability is at most $F_0(t)$ in
L15406's deadline notation, by uniformity along every such
degree sequence. That Gaussian expectation tends to zero
as $t\downarrow0$. Hence the first pair has equal counts
and sites at $d_0$ except on an event of probability $o(1)$
determined by the low $d_0$ bits. Indeed those bits fix both
counts. On a count tie the two sites have equal slopes in
the unread quotient, so the prefix also decides equality
of the sites.

Compare the three inputs $U,U+\eta,U+r$. After agreement
of the first two there is no triangle loss at any later
date. On the exceptional prefixes the loss is at most twice
the absolute gap of the last two inputs. Its conditional
mean has second moment $O(W)$ by §1 applied to $r_0$ with
Haar base $U+\eta$, whose low bits specify the same
conditioning. Cauchy-Schwarz now gives $o(\sqrt W)$ loss
uniformly at later dates. Pass to the limit to get (11).

## 9. The rate

Partition further by $\lfloor H_0\rfloor,b,d_0$ and
$\lfloor F(\eta)\rfloor$, at a cost of $O(\log n)$ bits.
Pass to a subsequence on which $x_{H_0}\to x$ and
$F(\eta)/\sqrt{W_n}\to w_0\ge0$. In (2) this $x$ is
the prescribed value. L15406 with degree zero and both
box bounds omitted gives at most
$2^{(\pi w_0^2+o(1))W_n}$ choices of $\eta$. At $w_0=0$
first use any fixed positive upper bound for the ratio,
then decrease it to zero.

For each $\zeta>0$ partition by (10) for $r_0$, retaining
a largest class of original shifts. Pass to a limit of
$a$ there. Each original shift is determined by the two
summands, and $\sqrt{H_0/2}/W_n\to1$. Thus the original
upper limit $q$ satisfies
$$
 q\le a+\pi w_0^2,\qquad h_a(x)+w_0\le c+\zeta
$$
by (10),(11). Let $\zeta\downarrow0$, taking a convergent
subsequence of the bounded $a$ values. Subadditivity of
the square root gives
$$
 h_q(x)\le h_{a+\pi w_0^2}(x)\le h_a(x)+w_0\le c .
$$
This proves the upper bound of (2), and $m(q)\le c$ proves
the upper bound of (1). The mesh and subspace dimensions
were fixed before taking each height limit.
