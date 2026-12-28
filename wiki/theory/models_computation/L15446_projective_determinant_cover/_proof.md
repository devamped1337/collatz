---
name: theory/models_computation/L15446_projective_determinant_cover/_proof
desc: |
  Coupled rounding preserves a maximal basis at each finite
  place. Counting forms and their values gives a hyperplane
  through a controlled fraction of the columns.
tags: []
sources: []
created: 2026-12-26T08:27:02Z
updated: 2026-12-26T08:27:02Z
---

# theory/models_computation/L15446_projective_determinant_cover/_proof

***

Use the [[theory/models_computation/L15446_projective_determinant_cover/_index|determinant hypothesis of L15446]].

We first prove that any finite spanning $Y$ in (1) has a
hyperplane containing at least a fraction
$$
 (2n)^{-O(d)}(1+L)^{-1} e^{-dL/(n-1)}
 \tag{3}
$$
of its points. The main issue is that finite-place radii
for different columns may need different amounts of rounding.

## 1. Round all columns together at a place

Give $Y$ uniform probability. Assume every hyperplane has
mass less than $\eta=1/(16n(1+L))$, since otherwise (3)
already holds. For finite $v$ let $a_v=\ln(Nv)/d$ and take
$U_v$ uniform in $[0,1)$. Replace the weights by
$$
 b'_{xv}=a_v\lfloor b_{xv}/a_v+U_v\rfloor ,
$$
using the **same** shift on every column at $v$. Leave the
infinite weights unchanged. Only finitely many places matter.
Write $H'$ for the left side of (1) with these new weights,
$r_x=\sum_v(b_{xv}-b'_{xv})$ and $\lambda=H'/n$.

We have $\mathbb E r_x=0$ and $\mathbb E H'\le L$.
For the latter, fix a basis $(x_j)$ maximizing the score at
a finite $v$ before rounding. For $x=\sum_j p_j x_j$ with
$p_j\ne0$, replacing column $j$ gives
$$
 \ln |p_j|_v\le b_{xv}-b_{x_j v}.
$$
The left side belongs to $a_v\mathbb Z$. Adding the same
shift before flooring preserves the inequality with both
weights primed. Expand any competing determinant in this
basis. Each nonzero permutation term has log absolute value
at most the difference of the primed weight sums, after
dividing by the original basis determinant. The ultrametric
bound proves that the original maximizer still maximizes.
Thus the expected new maximum equals the old one.

For every outcome and every basis $B$, the product formula
gives
$$
 Z_B=\sum_{x\in B}(\lambda-r_x)\ge0,\qquad \mathbb E Z_B\le L .
$$
In particular the columns with $r_x>\lambda$ lie in one
hyperplane, even if $H'$ is negative.

Draw $n$ columns independently with replacement and independently
of the shifts. Count $Z_B$ if the draws form a basis and all
have $r_x\le\lambda$, and count zero otherwise. Conditioning
first on the draws, the expectation is at most $L$ by
nonnegativity. Conversely, fix the rounding and the value
of one draw with $r_x\le\lambda$. Expose the other draws
one at a time. Each must avoid the high columns and the
preceding span, costing probability at most $2\eta$ given
success so far. The conditional probability of success is
at least $1-2n\eta$. Summing the contributions of all draw
positions gives
$$
 n(1-2n\eta)\mathbb E_U
       \operatorname{avg}_{x\in Y}(\lambda-r_x)_+\le L .
$$
Fix an outcome attaining this bound on the average alone.
Since $L/(1-2n\eta)\le L+1/4$, the fraction with
$r_x<\lambda-(L+1)/n$ is at most $(L+1/4)/(L+1)$.
The fraction above $\lambda$ is at most $\eta$. Thus at least
$1/(2(1+L))$ of the points satisfy
$$
 \lambda-(L+1)/n\le r_x\le\lambda .
$$

Keep these points as $Y'$. At infinity add $s(v)r_x$ to
$b'_{xv}$ to restore each column's zero sum. If $Y'$ fails
to span, (3) holds. Otherwise the new left side of (1) is
at most $H'-n\lambda+L+1=L+1$. Indeed at each infinite place
each retained basis score increases by at most
$s(v)(-n\lambda+L+1)$, independently of which basis attains
the maximum.

## 2. Many forms with few possible values

Use $b_{xv}$ now for the adjusted weights on $Y'$. For $M>0$
put
$$
 S_x(M)=\{z\in K\mid |z|_v\le e^{b_{xv}}M^{s(v)}
                         \text{ at every }v\},\qquad
 T_x(M)=\# S_x(M).
$$
The finite conditions specify a fractional ideal, a full
lattice under the infinite embeddings. Thus counts are
finite and grow without bound with $M$. For $M<1$ only
zero is possible by the product formula. For $t\ge1$,
$$
 T_x(tM)\le(2t+1)^d T_x(M).
 \tag{4}
$$
Use the sup norm with ordinary radii $e^{b_{xv}/s(v)}$
at infinity. A maximal subset separated by distances
greater than $M$ has size at most $(2t+1)^d$ by packing
disjoint balls of radius $M/2$ in real dimension $d$.
Subtracting a center sends its cluster into $S_x(M)$,
since the finite conditions are additive.

Set
$$
 \begin{aligned}
 P_0&=5^d(4n+1)^d,\qquad P_1=(n+2)^{nd}e^{d(L+1)},\\
 T_0&=(2P_0P_1)^{1/(n-1)},\qquad T_1=P_0T_0 .
 \end{aligned}
$$
Choose the first dyadic $M\ge1$ at which the columns with
$T_x(M)>T_0$ span. Fix a basis $B$ of such columns. The
columns with $T_x(M/2)>T_0$ lie in a hyperplane, and all
others have $T_x(2nM)\le T_1$ by two applications of (4).

We claim that there are more than $2T_1$ distinct $K$-linear
forms taking values in $S_x(2nM)$ on **each** $x\in Y'$.
Write the columns in basis $B$ as a matrix $P$ containing
the identity. At $v$ take a maximizing block $P_v$ in the
adjusted determinant test, with column set $B_v$. Put
$$
 h_v=\ln|\det P_v|_v-\sum_{x\in B_v}b_{xv}+\sum_{x\in B}b_{xv}.
$$
The identity gives $h_v\ge0$. By the product formula for the
change of coordinates, $\sum_v h_v\le L+1$. Exchange gives
$$
 |(P_v^{-1}P)_{yx}|_v\le e^{b_{xv}-b_{yv}}
 \quad(y\in B_v,\ x\in Y').
 \tag{5}
$$
Write $D_B,D_{B_v}$ for the local row balls given by
$|z_x|_v\le e^{b_{xv}}$ on the respective basis columns.

Consider all $\prod_{x\in B}T_x(M)>T_0^n$ rows $z$ with
$z_x\in S_x(M)$ on $B$. Partition them using their images
$zP_v$ at each place.

* At a finite place use residue classes modulo $D_{B_v}$.
  By (5) on the identity columns, $D_BP_v$ contains $D_{B_v}$.
  The index is $e^{dh_v}$ since all radii are in the value
  group. Indeed multiplication by a local uniformizer
  divides volume by $Nv$, and a linear change multiplies
  volume by the normalized determinant modulus to power $d$,
  by elimination. For two rows in one class, (5) shows that
  $(z-z')P$ meets every finite bound there.
* At infinity use the norm with unit ball $D_{B_v}$. The
  images lie in $MD_BP_v$. Again by (5) on the identity
  columns, $D_{B_v}\subseteq n D_B P_v$. Take a maximal set
  of images with mutual distances greater than $M$. Disjoint
  balls of radius $M/2$ fit in $(1+n/2)MD_BP_v$. The volume
  ratio of $D_BP_v$ to $D_{B_v}$ is $e^{dh_v}$ since the
  real Jacobian of $P_v$ is $|\det P_v|_v^d$, using the
  squared ordinary modulus for complex places. This gives
  at most $(n+2)^{ne_v}e^{dh_v}$ centers. Assign each image
  to a center at distance at most $M$. Within a class the
  difference has norm at most $2M$. By (5), $(z-z')P$
  meets the bounds for $S_x(2nM)$ there.

The number of joint classes is at most $P_1$. Some class
has more than $T_0^n/P_1=2T_1$ rows. Subtract one member
from all members. These differences are distinct forms
in basis coordinates and prove the claim.

If at least half of $Y'$ lies in the preceding hyperplane,
we are done. Otherwise take a uniformly random ordered pair
of distinct forms among the $N>2T_1$ forms just obtained.
For each point with at most $T_1$ values, Cauchy–Schwarz on
the value-class sizes bounds the probability of coincidence
below by
$$
 \frac{N^2/T_1-N}{N(N-1)}\ge\frac1{2T_1}.
$$
For some pair the kernel of the nonzero difference therefore
contains at least $1/(4T_1)$ of $Y'$. This proves (3) with
fraction $1/(8(1+L)T_1)$, since $T_1\ge2n$ and
$\ln T_1=dL/(n-1)+O(d\ln(2n))$.

## 3. From one hyperplane to a cover

If $X$ spans, choose a basis $B=(x_j)$ from it. Cover every
point with a zero coordinate in this basis by $n$ hyperplanes.
Fix one remaining $y$ if there is one. For a remaining $x$,
write its coordinates as $p_{jx}$. Then
$$
 H^*\left(\frac{p_{jx}p_{1y}}{p_{1x}p_{jy}}\right)
 \le\mathcal D^2 .
$$
Indeed use the original weights on $B\cup\{x,y\}$. The
difference $h_v$ between the local maximum and the basis
score is nonnegative with sum at most $L$. Exchange bounds
$\ln|p_{jx}|_v$ by $h_v+b_{xv}-b_{x_jv}$. Both numerator
and denominator have log absolute value at most
$2h_v+b_{xv}+b_{yv}-b_{x_jv}-b_{x_1v}$. Sum the local
maximum to prove the height bound.

These ratios determine the direction of $x$. An algebraic
number of degree $m\le d$ and height at most $\mathcal D^2$
with one adjoined has a primitive integer minimal polynomial
with coefficients of size at most $2^m\mathcal D^{2m}$.
Indeed take the product of its monic linear factors over
a splitting field. The local coefficient maximum is at most
$2^{ms(v)}$ times the product of the local inhomogeneous
maxima of the roots. Multiply over places and use conjugacy.
Projective coefficient height for a primitive integer vector
is its sup norm. Counting coefficient lists and allowing $m$
roots per list gives $\exp(O(d^2(1+L)))$ possibilities for
each ratio. The remaining directions therefore number at
most $\exp(O(nd^2(1+L)))$.

Take one representative per direction and apply (3) repeatedly
to the remaining finite set. Stop with one hyperplane if
rank drops. Each spanning step reduces the number by a
factor of at most one minus the fraction in (3), so its
reciprocal times one plus the logarithm of the number of
directions suffices up to an additive constant. This proves
the stated weighted count, absorbing $nd^2$ into $(2n)^{O(d)}$.
The simpler form uses $1+L\le n e^{L/n}$ and
$1/(n-1)\le2/n$. Empty and nonspanning sets take at most
one space. This argument needs no common support for the
weights of an infinite family.

## 4. Sharper counts without column weights

Assume all $b_{xv}=0$. Skip Section 1 entirely. For the
bound with one logarithm, run Sections 2 and 3 on each
finite sample with $L$ itself in place of $L+1$ in $P_1$.
The fraction is now $1/(4T_1)$, since there is no loss on
retaining columns. This removes one factor of $1+L$.

For the bound without logarithms, first note that if $X$
spans then $X$ itself is finite. In a basis from $X$ every
coordinate has height at most $\mathcal D$ with one adjoined.
This follows from the exchange bound of Section 3 with
zero weights. The same minimal-polynomial count applies.

All scalar sets of Section 2 now coincide. Denote their
common count by $T(t)$. Let $\mathcal A(t)$ be the forms
taking values in those sets on every column of $X$, and
$A(t)$ their number, finite by evaluation on a basis.
The argument of Section 2 gives $A(2nM)>2T_1\ge T(2nM)$
and $T(2nM)\le T_1$. Pick the smallest
$t=2nM/2^j$, $j\ge0$ integral, with $A(t)>T(t)$. This
exists since both counts equal one below one. Then
$A(t/2)\le T(t/2)$. For each column two distinct forms in
$\mathcal A(t)$ agree there, so the kernels of nonzero
forms in $\mathcal A(2t)$ cover $X$.

In the real coefficient space of dimension $nd$, the
maximum ordinary modulus of a form on the columns over all
infinite embeddings is a norm since $X$ spans. Pack the
forms in $\mathcal A(2t)$ with mutual distances greater
than $t/2$. Balls of radius $t/4$ fit in the ball of radius
$9t/4$, so there are at most $9^{nd}$ centers. Subtracting
a center sends its cluster to $\mathcal A(t/2)$, preserving
all integrality conditions. Consequently
$$
 A(2t)\le9^{nd}A(t/2)\le9^{nd} T_1 ,
$$
as claimed.
