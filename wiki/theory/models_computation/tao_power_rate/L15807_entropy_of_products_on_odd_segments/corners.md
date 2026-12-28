---
name: theory/models_computation/tao_power_rate/L15807_entropy_of_products_on_odd_segments/corners
desc: |
  Use three or four products from close pairs to bound
  the entropy of their laws by incidence counts. Treat
  the quotient separately.
tags: []
sources: []
created: 2026-12-27T00:30:17Z
updated: 2026-12-27T00:30:17Z
---

# theory/models_computation/tao_power_rate/L15807_entropy_of_products_on_odd_segments/corners

***

This proves the four-coordinate inequality used in the
[return argument](_proof.md) for (1) of the [claim](_index.md).
The letters in the local counting arguments are independent of
the original segment notation. Logs in entropy are binary.

## Common rank and joint recovery

Taking the $1/a$ power reduces to $\lambda=b/a\ne0$. On two word
pieces, write $x,y$ for the independent uniform positive sources,
with spacings at least one and sizes $n,m'$ respectively. Set
$q=\min(n,m')$. Consider the four corners
$$
             P_{ij}=(x+i)(y+j)^\lambda,\qquad i,j=0,1.
$$
They recover $x,y$ by $P_{10}-P_{00}=y^\lambda$. Any three
determine the fourth by $P_{00}P_{11}=P_{10}P_{01}$. Let $A$ be the
pointwise least corner and $B$ the greatest. Their indices are fixed by
the sign of $\lambda$. Along an increasing two-edge path from $A$ to
$B$, a fixed value of the unchanged coordinate gives disjoint
half-open intervals in the changing coordinate. This uses only spacing
at least one, strict monotonicity and positivity, also when the
$y$-coordinate is traversed backwards. Thus
$$
 \Pr(A<t\le B)\le 1/n+1/m',\qquad \Pr(A=t)\le1/q .
$$
With $F$ the CDF of $A$, set $L=\lfloor q F(A)\rfloor$. Each bin
has mass at most $2/q$. The nonnegative difference
$\lfloor q F(P_{ij})\rfloor-L$ has mean at most three by testing
the interval bound at an independent copy of $A$ and allowing one for
rounding. Its entropy is bounded by comparison with a geometric law.
Consequently
$$
 H(L)=\log q+O(1),\qquad H(L\mid P_{ij})=O(1).                  \tag{2}
$$

## A local incidence argument

Suppose a connected smooth surface patch in three real coordinates
projects one-to-one onto each pair of axes, with open images. Assume
that the intersection with a fixed value of any coordinate is empty
or one arc, along which the other two coordinates are strictly monotone
with nonvanishing derivatives. Thus the horizontal and vertical sections
of any projected image are intervals. Suppose in one of its graph charts
$c=f(a,v)$ both partial derivatives are nonzero and
$$
       K_f=\partial_a\partial_v\ln |f_a/f_v|\ne0.              \tag{3}
$$
These properties pass to all coordinate permutations. Indeed swapping
inputs changes the sign of $K_f$. For the inverse $a=h(c,v)$,
$h_c=1/f_a$ and $h_v=-f_v/f_a$, so
$K_h=K_f/f_a$. Every relevant sign is constant on a patch.

For a fixed pair $a\ne a'$ consider the arc
$$
               v\longmapsto(f(a,v),f(a',v)).
$$
It is a simple graph on its common parameter interval. Two different
points $(b,c),(b',c')$ lie on at most one such arc, and two different
indexed arcs intersect at most once.

To see the first assertion, a possible index pair through $(b,c)$
traces a graph $a'=Q(a)$ on an interval. Parameterize by $v$ on the
intersection of the allowed intervals on the level curves $b,c$.
Each first coordinate is strictly monotone in $v$. The derivative is
$$
       Q'(a)=\frac{f_a(a,v)/f_v(a,v)}{f_a(a',v)/f_v(a',v)}>0 .
$$
Consider a common solution with the analogous graph for $(b',c')$
and parameter $v'$. Necessarily $b\ne c$, $b\ne b'$, $c\ne c'$.
The signs of $a-a'$ and $v-v'$ are fixed by the two points and the
partial derivative signs. The four corners on $a,a'$ and $v,v'$
belong to the projected domain, hence so does the whole rectangle by
its interval sections. The difference of the two log derivatives at
a common solution is the oriented integral of $K_f$ over this rectangle.
It has a fixed strict sign by (3). Two differentiable graphs on an
interval cannot meet twice if their derivative differences have the
same strict sign at every meeting. This proves uniqueness.

For the second assertion use $a=h(c,v)$ instead of $c=f(a,v)$.
An intersection of the arcs indexed by $(a,a')$ and $(d,d')$ at
$(b,c)$ has
$$
 h(b,v)=a,\quad h(c,v)=a',\quad h(b,w)=d,\quad h(c,w)=d'.
$$
Here $b\ne c$. This is the first assertion in the inverse chart
applied to the two distinct points $(a,a'),(d,d')$.

For arbitrary three coordinate sets of sorted sizes $A\ge B\ge C$,
the number $T$ of triples in this patch satisfies
$$
                         T\ll(ABC)^{4/7}.                       \tag{4}
$$
For completeness fix the axis of size $C$ and order the triples in
each slice along its monotone arc. If $T>2C$, there are at least
$T-C>T/2$ adjacent pairs. The sums of the two rank skips are at
most $AC,BC$ respectively, so at least $T/4$ pairs have both skips
at most $8AC/T,8BC/T$. These pairs give incidences
between $O(A^2C/T)$ arcs and $O(B^2C/T)$ points, using the other two
axes as the index and output in the arc construction. Each incidence
recovers the slice value by injectivity. Joining successive points on
the arcs gives a simple graph, with at most one crossing per pair of
arcs after local perturbation. For $P$ points and $R$ arcs, this gives an incidence
bound $O((PR)^{2/3}+P+R)$. In detail the graph has at least
the number of incidences less $R$ edges. A tangency or multiple
intersection can be resolved in a small disk with at most one
crossing per pair. At a marked point, incident edges can meet
just at their common vertex. For $e\ge4P$ edges, sample vertices
independently with probability $r=4P/e$. Crossing edges have
four different endpoints, since adjacent edges on different
arcs already use their allowed intersection and a single arc
is simple. Removing one edge per retained crossing leaves a
planar graph. The planar edge bound and expectation give
$r^2e\le3rP+r^4 R^2$, proving the estimate. Hence
$$
           T\ll (ABC/T)^{4/3}+A^2C/T,\qquad T\le BC.
$$
If $BC>(ABC)^{4/7}$, then
$A^6<(BC)^{9/2}\le B^8C$, so the resulting term $A\sqrt C$
is bounded by $(ABC)^{4/7}$. This proves (4), also when $T\le2C$.

## The three-corner surface when $\lambda\ne-1$

Use any corner and its two neighbors. With positive $\xi,\eta$,
write them as
$$
       p=\xi\eta^\lambda,\quad u=(\xi+\sigma)\eta^\lambda,
       \quad v=\xi(\eta+\tau)^\lambda,\qquad \sigma,\tau=\pm1 ,
$$
all factors being positive. Raise each coordinate to $1/\lambda$ and
put $s=p^{1/\lambda}, t=v^{1/\lambda}, z=u^{1/\lambda}$.
Then $r=\tau(t-s)=\xi^{1/\lambda}>0$ and
$$
      z=f(s,t)=s g(r),\qquad g(r)=(1+\sigma r^{-\lambda})^{1/\lambda}.
$$
Use the domain $s,t>0$, $r>0$, $1+\sigma r^{-\lambda}>0$.
Set $\epsilon=\sigma\tau$ and
$$
   D=t+\epsilon r^{\lambda+1},\qquad
   G=r^{\lambda+1}+\epsilon(\tau r-\lambda t).
$$
Direct differentiation with natural logarithms gives
$$
 \frac{g'}g=-\frac{\sigma}{r(r^\lambda+\sigma)},\qquad
 \frac{f_s}{f_t}=-\frac D s,\qquad
 \partial_s\partial_t\ln|f_s/f_t|
       =\frac{(\lambda+1)r^{\lambda-1}}{D^2}G.                  \tag{5}
$$
In particular $f_t$ never vanishes. The exceptional curves $D=0$
and $G=0$ and the boundaries $s=0,t=0$ are graphs in $r,s$ of the form
$$
                     s=d r+e r^{\lambda+1}.                    \tag{6}
$$
There are an absolute number of patches of the preceding type after
subdividing these curves and the intervening regions. Here are details
to give uniformity for real powers. Intersections of distinct graphs
(6) have at most one positive $r$, since $\lambda\ne0$. Split at such
intersections and at the boundary of the allowed $r$-interval.
Split further wherever one of $s,t,z$ on a graph changes monotonicity.
For $s,t$ the derivative is affine in $r^\lambda$. A zero of the
derivative of $z=s g(r)$ satisfies
$$
                   s' r(r^\lambda+\sigma)-\sigma s=0 .
$$
After division by $r$ this is a polynomial of degree at most two
in $r^\lambda$. Identically zero derivatives mean constant coordinates,
requiring no cuts.

On each resulting open interval of $r$, use the connected regions
between successive allowable boundaries in $s$, including infinity
when needed. For fixed $r$, all three coordinates increase with $s$.
Both boundaries therefore give monotone bounds as functions of $r$
on each coordinate. Holding any single coordinate fixed restricts
$r$ to an interval, since each bounding inequality does so. Within
this interval that coordinate specifies $s$ uniquely at each $r$.
The remaining two coordinates vary with nonzero derivatives there.
For fixed $s$ or $t$ this follows from $f_t f_s\ne0$. For fixed $z$,
$s=z/g(r)$ has nonzero derivative and $f_s ds+f_t dt=0$ then
gives the same for $t$. This proves every patch hypothesis by (5).
Each fixed-$r$ cut contributes at most $C$ triples. On either
exceptional curve $D=0,G=0$ the coefficient $e$ in (6) is nonzero,
so both $s,t$ are nonconstant when $\lambda\ne-1,0$. After the cuts
there are at most $O(B)$ triples on these curves, and
$B\le(ABC)^{4/7}$. This completes (4) for all four triples.

## Four quotient corners

For $\lambda=-1$ the mixed derivative in (5) vanishes. Instead discard
the exceptional event $x=y$ temporarily. If the four quotient coordinates
are restricted to sets of sizes $h_i$, the number $T$ of remaining
quadruples satisfies
$$
                T\ll(\min h_i)^{1/5}\prod_i h_i^{2/5}.          \tag{7}
$$
If no off-diagonal quadruple remains there is nothing to prove.
Trim each set to the values occurring in the retained quadruples.
This can only decrease the right side of (7) and ensures that the
coordinate changes below have no unused poles. Place a smallest
remaining set at the $00$ corner.
Exchanging rows is achieved by $x\mapsto -1-x$ and negating the
quotient sets, and exchanging columns similarly by $y\mapsto-1-y$.
The transformed coordinates may be negative. Write them as
$$
       p=X/Y,\quad u=(X+1)/Y,\quad v=X/(Y+1),
          \quad w=(X+1)/(Y+1).
$$
Here $X,X+1,Y,Y+1$ are nonzero. We have $p\ne1$, $u,v\ne-1$.
Indeed an odd number of exchanges makes $p$ negative and the latter
two exclusions equivalent to the old diagonal condition. An even
number preserves positivity and the diagonal condition.

Make separate injective coordinate changes
$$
      A=p,\quad B=1+u,\quad C=v/(1+v)=A/B,\quad
      D=1-1/w=(A-1)/(B-1).
$$
Denote the four sizes by $\alpha,\beta,\gamma,\delta$, with
$\alpha$ least. All $A,B,C,D$ are nonzero, $A,B$ differ from one,
and $A=B$ would give $Y=-1$, which was excluded.
In each slice of fixed $A$ sort by
$B$, cutting at zero and one. Both $C,D$ are strictly monotone on
each piece. As in (4), unless $T=O(\alpha)$, at least a constant times
$T$ neighbor pairs have all three skips bounded by an absolute
constant times $\alpha/T$ times the corresponding axis size. Denote
the resulting lists of possible ordered pairs on each axis by
$\mathcal B,\mathcal C,\mathcal D$. They have sizes at most
$$
   O(\alpha\beta^2/T),\qquad O(\alpha\gamma^2/T),\qquad
   O(\alpha\delta^2/T)
$$
respectively.

For a chosen pair $(B,B')$ put
$$
       l=B/B'=C'/C,\qquad k=(B-1)/(B'-1)=D'/D.
$$
The map $(B,B')\mapsto(l,k)$ is injective, since $B\ne B'$ forces
$l\ne k$ and the equations are linear in $B,B'$. If the chosen pair
occurs $d$ times among the retained neighbors, there are at least $d$
distinct pairs of $\mathcal C$ with ratio $l$ and at least $d$ of
$\mathcal D$ with ratio $k$, since either pair recovers $A$ for
known $B,B'$. Write $M(l),R(k)$ for these two counts. Cauchy gives
$$
 T^2\ll|\mathcal B|\sum_{(B,B')\in\mathcal B}d^2
       \le|\mathcal B|\sum_{l,k}M(l)R(k)
       =|\mathcal B||\mathcal C||\mathcal D|.
$$
For pairs inconsistent with a retained neighbor set $d=0$ and
ignore them in the sum. The displayed size bounds give
$T^5\ll\alpha^3\beta^2\gamma^2\delta^2$, proving (7).

## Entropy and trajectory transfer

Write $\theta=3/7$ in the nonquotient case and $\theta=9/20$ for
quotients. For any finite law on allowed corners, excluding the
diagonal in the quotient case, the counting estimates imply
$$
                   H((P_i)_i)\le\theta\sum_i H(P_i)+O(1).       \tag{8}
$$
To see this directly let $\mu_i$ be the marginal masses, and put
values in levels $j_i\ge0$ with
$2^{-j_i-1}<\mu_i\le2^{-j_i}$. Write $p_{i,j_i}$ for each level's
total mass, so that its size is at most $2^{j_i+1}p_{i,j_i}$.
Sum the weights $\prod_i\mu_i(P_i)^\theta$ over allowed joint
values. In the first case omit a coordinate $k$ of largest level
and use (4). On these levels the result is at most
$$
       O(1)\,2^{-\sum_i(j_k-j_i)/7}\prod_{i\ne k}p_{i,j_i}^{4/7}.
$$
In the quotient case use (7) and bound the minimum size by the size
at an index $k$ of smallest level. The result is at most
$$
       O(1)\,2^{-\sum_i(j_i-j_k)/20}\prod_i p_{i,j_i}^{2/5},
$$
dropping the additional factor $p_{k,j_k}^{1/5}\le1$.
For fixed offsets in either bound, the sum over $j_k$ of the mass
product is at most one by Hölder, using three exponents of three or
four exponents of four. The remaining sums are geometric. The total
weight is bounded absolutely, proving (8) by Gibbs' inequality.
The estimate remains true after conditioning on any finite label.

To apply (8) to the full law of two word pieces in the quotient case,
let $E$ denote the indicator of $x=y$. Its exceptional mass is at
most $1/\max(n,m')$. The conditional joint entropy on this event,
even without the rank, is at most $\log q$. Thus
$$
   H((P_i)_i\mid L)\le \theta\sum_i H(P_i\mid L)+O(1)
$$
by splitting on $E$, paying at most one bit and using (8) off the
diagonal. The same inequality in the nonquotient case follows
immediately. Since $L$ is determined by the corners, (2) now gives
$$
 \frac14\sum_i H(P_i)
    \ge H(L)+\frac{\log(nm')-H(L)}{4\theta}-O(1)
    \ge \left(1+\frac1{4\theta}\right)\log q-O(1).
$$

Here the last step uses $nm'\ge q^2$ and (2). This gives
the claimed average coefficient $19/12$ when $\lambda\ne-1$,
and $14/9$ when $\lambda=-1$.
