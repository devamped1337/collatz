---
name: theory/models_computation/L15576_weighted_counts_for_two_parity_blocks/_proof
desc: |
  Alternate chunks between two groups and count collisions
  within each. Use common cuts for all digit weights in
  each application of the projection inequality.
created: 2026-12-26T20:17:45Z
updated: 2026-12-26T20:17:45Z
---

# theory/models_computation/L15576_weighted_counts_for_two_parity_blocks/_proof

***

We prove the [[theory/models_computation/L15576_weighted_counts_for_two_parity_blocks/_index|four bounds]].

## 1. Two groups of phases

For a list $d$ of $u$ integers put
$$
 C_u(d)=\sum_{i=0}^{u-1}9^{u-1-i}8^i d_i.
$$
For the first $L<N$ blocks let $d_i=0$ on $101$ and $d_i=1$ on $110$.
The odd boundary states give integer $M_i=(T_c^{3i}x+7c)/2$
and $8M_{i+1}=9M_i-cd_i$. At this retained length,
$$
 M_0\equiv c\,9^{-L}C_L(d)\pmod{8^L}.                            \tag{1}
$$
Oddness at the last boundary follows from the next block.
The inverse in (1) and below is taken modulo $8^L$.

Take $n=2000$ and a rank $r$ from the table in Section 4.
Choose a large fixed positive integer $m$. For an integer $u$
put
$$
 L=(2mn+2)u,\qquad
 K=\left\lceil (m(n-r)\log_8 9+1)u\right\rceil,\qquad H=L-K.
$$
Take $u$ least positive with $8^H\ge X+2$. Thus
$H=h+O_m(1)$ and $u\to\infty$ with $X$. We check $L<N$
for large $X$ in Section 4. The possible $M_0$ lie in an
interval of at most $8^H$ consecutive integers, so (1)
gives at most one start per word. As a fraction of the
period the interval lies in an arc of length $8^{-K}$.

Fix the first and last chunks of $u$ digits. Alternate the
$2mn$ remaining chunks between two groups. In each group,
a chunk starting at $s$ contributes the phase
$$
 c\,\phi_s(C_u(d)),\qquad
 \phi_s(w)=8^s9^{-s-u}w/8^L\pmod1,
$$
where $d$ here denotes the chunk. Partition the circle into
$8^K$ equal half-open intervals. Index the two group sums
by these intervals. Up to a bounded number of choices the
two indices add to a specified residue modulo $8^K$ because
their phases must sum into one translated arc. Thus by
Cauchy-Schwarz the number of pairs is at most a constant
times the geometric mean of the two collision counts. Each
collision count is the number of ordered pairs of group
words with the same index.

In a collision the digit differences $j$ have multiplicities
$1,2,1$ at $-1,0,1$. After division by $4^{mnu}$ the count
is bounded above by the product probability, with weights
$v=(1/4,1/2,1/4)$ on those letters, of
$$
 (C_u(j^{(l)}))_{l=1}^{mn}\in\mathcal D,\qquad
 \mathcal D=\left\{z\in\mathbb Z^{mn}:
 |z_l|\le 9^u,\quad
 \left\|c\sum_l\phi_{s_l}(z_l)\right\|\le8^{-K}\right\}.          \tag{2}
$$
Here the double bars denote distance to the nearest integer.

Write $P(d,t,B)$ for the following property of a subset of
$\mathbb Z^d$. Every integer combination of its elements with
coefficient sum zero and sum of absolute coefficients at most
$B$ which vanishes in $t$ or more coordinates vanishes everywhere.
For each fixed $B$ the set in (2) has $P(mn,mr,B)$ for large
$u$. Indeed at most $m(n-r)$ chunks remain after erasing the
zero coordinates. Apply the
[[theory/models_computation/L15363_two_confined_power_counts/separation|separation lemma (S)]]
with scale $u$, length $L$, bases $9,8$, and chunk values
equal to the remaining coordinates multiplied by $c$.
The fixed size and arc constants absorb $B$ and $|c|$.
The first margin is at least $u$ in base eight. All retained
starts differ by at least $2u$, the first is at least $u$
and the last is at most $L-2u$. Thus the second margin
holds since $9<8^2$ and $9>8$. The number of possible
subsets is bounded in terms of $m,n$.

## 2. The weighted projection inequality

For a finitely supported nonnegative array $w$ on the integers
let $F_p(w)$ be the $\ell^p$ norm of its nine sums over
residue classes modulo nine. For separate weights $w_i$ on
the $u$ digits, the array on integers obtained by summing
$\prod_i w_i(j_i)$ over each value of $C_u(j)$ has $\ell^p$
norm at most $\prod_i F_p(w_i)$ for $p\ge1$. Indeed,
$C_u=9 C_{u-1}+8^{u-1}j_{u-1}$. In each output residue class
one sums translates of the previous array on a lattice of
step nine. Apply the triangle inequality there and then sum
the $p$th powers over the nine classes. The last digit classes
are permuted since eight is a unit.

A tree at $(d,t)$, $1\le t\le d$, is either a leaf or a
split of size $a$, $0<a<t\le d-a$, with trees at
$(d-a,t)$ and $(d-a,t-a)$ on the left and right.
Let $R$ be the maximum number of right turns on a path.
Define $U(w)=F_{d/t}(w)$ at a leaf. At a split define
$$
 \begin{aligned}
 U(w)&=\inf_{V,b} F_2(V)^{a/d}\,
         U_{\rm R}(g)^{(d-a)/(2d)},\\
 g(s)&=U_{\rm L}\big(j\mapsto b(j)b(j+s)\big),\\
 V(j)^a b(j)^{d-a}&\ge w(j)^d\quad\text{for every }j .
 \end{aligned}                                                   \tag{3}
$$
The infimum uses nonnegative finitely supported arrays.
$V=b=w$ is feasible. Inductively $U$ is increasing in the
nonstrict sense, translation invariant and homogeneous of
degree one. For the last property scale both witnesses
together, so $g$ scales quadratically. The other properties
follow by inclusion of feasible sets and translation of
witnesses. Also $U(0)=0$, so $g$ has finite support.
We have $U(w)\ge\max_j w(j)$ by using $F_2(V)\ge V(j)$
and $U_{\rm R}(g)\ge g(0)\ge b(j)^2$. A singleton attains
this bound by taking both witnesses equal to it.

For a set with $P(d,t,2^{R+1})$ and arbitrary nonnegative
finitely supported digit weights $w_{li}$ we claim
$$
 \sum_{j:(C_u(j^{(l)}))_l\in\mathcal D}
       \prod_{l,i}w_{li}(j^{(l)}_i)
 \ \le\ \prod_{l,i} U(w_{li}).                                    \tag{4}
$$
For a leaf, first group by chunk values and call the
resulting one-coordinate weights $A_l$. Projection to any
$t$ coordinates is injective by the difference of two
points. For each $t$-subset $I$ the sum over the set of
$\prod_{l\in I}A_l^{d/t}$ is at most
$\prod_{l\in I}\|A_l\|_{d/t}^{d/t}$. Take the geometric mean
over all $I$ and apply Hölder and the digit bound above.

## 3. The split

For each $(l,i)$ choose witnesses $V_{li},b_{li}$ in (3).
For each $a$-subset $A$ take the product with weights $V$
on $A$ and $b$ on its complement $J$. Their geometric mean
dominates the original product. By Hölder it suffices
to take the geometric mean of bounds for the corresponding
sums. The same $a$ is used for every digit and coordinate.

For one such sum, group by the chunk values on $A$. Apply
Cauchy-Schwarz to the inner sum on $J$ and the product of
the weights aggregated on $A$. The latter factor costs at
most $\prod_{l\in A,i} F_2(V_{li})$. The square of the other
factor counts pairs on $J$ compatible with the same values
on $A$, with their $b$ weights. The first member determines
these values since $d-a\ge t$.

Record its digits and the digit differences, second minus
first. This is injective. The first member lies over the
projection of $\mathcal D$ onto $J$. Its projection has
$P(d-a,t,2^{R+1})$ by lifting each point. The differences
lie over the projected differences of members agreeing
on $A$. That set has $P(d-a,t-a,2^R)$ since lifting each
difference doubles the budget and gives $a$ additional
zero coordinates. These properties suffice for the left and
right trees respectively.

Enlarge the sum by using just these two conditions. For
fixed digit differences $s_{li}$, use (4) inductively
on the left with weights $b_{li}(j)b_{li}(j+s_{li})$.
This leaves weights $g_{li}(s_{li})$ as in (3). Apply (4)
on the right to their sum over differences. After taking
the square root and averaging geometrically over $A$, the
bound is the product of the expressions in (3) before
taking infima. Independent infima prove (4).

Scaling $d,t$ and all cut sizes by $m$ leaves (3) unchanged.
The trees below use at most five right turns, so $B=64$
in (2) suffices.

## 4. Parameters and final bounds

The [[theory/models_computation/L15576_weighted_counts_for_two_parity_blocks/evidence/_index|integer checks]]
give the following upper bounds for $U(v)$ multiplied by
$2^{50}$. The rows include the required length and count
exponents $(a,b)$. All trees have $n=2000$.

| $r$ | Upper numerator | $a$ | $b$ |
| ---: | ---: | ---: | ---: |
| 1102 | 661690351251953 | 1.311 | 0.269441 |
| 992 | 631332330746049 | 1.363 | 0.264721 |
| 919 | 614911151261495 | 1.400 | 0.262996 |
| 862 | 604465637581572 | 1.430 | 0.262768 |

Let $Z$ be the upper numerator divided by $2^{50}$. Each
collision count is bounded by $4^{mnu} Z^{mnu}$ by (4).
Restoring the fixed ends, the total is at most a constant
times $2^{2u}4^{mnu}Z^{mnu}$. Set
$$
 g=2-(1-r/n)\log_8 9 .
$$
Then $H=(mng+1)u+O(1)$ and $\log_2 X=3H+O_m(1)$.
For fixed $m$, as $X\to\infty$ the limits of $L/h$ and
the binary log of this upper bound divided by $\log_2 X$
are respectively
$$
 \frac{2mn+2}{mng+1},\qquad
 \frac{2+mn(2+\log_2 Z)}{3(mng+1)} .
$$
The exact scalar checks give
$$
 2/g<a,\qquad (2+\log_2 Z)/(3g)<b .
$$
Thus one can fix $m$ large enough for strict inequalities
in both limits. For all sufficiently large $X$ we have
$L<\lfloor ah\rfloor$ and the count is $O_c(X^b)$.
Bounded $X$ is covered by the trivial count.
For comparison, $D/(D-1)>1.363$ for the $D$ of
[[theory/models_computation/L15363_two_confined_power_counts/_index|L15363(b)]].
Its deadline is therefore at least $\lfloor1.363h\rfloor$.

The varying-offset example of
[[theory/models_computation/L15363_two_confined_power_counts/_proof|Section 6 of the earlier proof]]
works for every row. Indeed take $X=8^h$ and $j$ maximal
with $9^j\le X/8$. Set $c=9^j$ and append zeros to each
$j$-bit word until length $N$. With the additional requirement
of an odd terminal state, (1) applies through $N$ and reduces to
$M_0\equiv C_j(d)\pmod{8^N}$. The $2^j$ residues are
distinct in $[0,9^j)$. Translating by the same large
multiple of $8^N$ gives positive starts in a common
interval of length $X$, passing the test by the converse
coding. Since $1/\log_2 9>b$, these violate uniformity.

Finally take $b=0.262768$ and $Y=\epsilon^{-1/(1+b)}$.
Starts through $Y$ give $O_c(Y^b)$ points. All other
reciprocals and zero lie in $[0,1/Y]$, covered by
$O(1+1/(\epsilon Y))$ intervals of length $\epsilon$.
This gives the stated upper box dimension.
