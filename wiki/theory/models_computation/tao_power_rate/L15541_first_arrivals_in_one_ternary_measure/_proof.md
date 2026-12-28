---
name: theory/models_computation/tao_power_rate/L15541_first_arrivals_in_one_ternary_measure/_proof
desc: |
  Reverse the integral arrivals and bound their weights by
  a count of distinct sites. A collision estimate for fair
  gaps separates tilted laws at different centers and shifts.
  Sum the errors over starting values.
tags: []
sources: []
created: 2026-12-26T11:46:42Z
updated: 2026-12-26T11:46:42Z
---

# theory/models_computation/tao_power_rate/L15541_first_arrivals_in_one_ternary_measure/_proof

***

For [[theory/models_computation/tao_power_rate/L15541_first_arrivals_in_one_ternary_measure/_index|L15541]].
Sections 1 and 2 use no other claim. Sections 3 and 4
use the precision hypothesis and a short synchronization.

## 1. Rescaling the arrivals

For a gap word $v=(r_1,\ldots,r_k)$ let
$G_v=r_1+\cdots+r_k$, $p_v=3^k4^{-G_v}$,
$F_r(z)=(3z+1)2^{-r}$, and
$F_v=F_{r_1}\circ\cdots\circ F_{r_k}$, with the empty word
giving the identity. Write
$$
 F_v(z)=2^{-G_v}(M_v+3^k z)
$$
with $M_v$ integral. Conditional on the prefix $v$, the
address $Z$ equals $F_v(Z')$ with $Z'$ an independent copy.
Thus $Z\equiv1\bmod 3^k$ exactly for the prefixes with
$$
 u=F_v^{-1}(1)=(2^{G_v}-M_v)/3^k\in\mathbb Z .
$$
All intermediate inverses starting at one are integral.
Indeed a denominator divisible by three persists under
$x\mapsto(2^r x-1)/3$ in reduced form. Each integral
inverse of a positive odd integer is again positive and
odd. This forces its forward gap to equal $r$. Hence the
reversed word gives the actual path from $u$ to one,
and conversely each such path gives one prefix.

For $k>0$, the first inverse step returns to one exactly
when $r_1=2$. This is precisely the case of an earlier
visit from $u$, since $S(1)=1$. Deleting it leaves first
visits only. On a retained prefix,
$$
 Z-1=3^k2^{-G_v}(Z'-u),\qquad
 3^k p_v=(3^k2^{-G_v})^2=w_u^2 .
$$
Multiplication by $2^{q_k}/3^k$ thus gives (1), with
the empty path at $u=1$ contributing $\rho_0$.

## 2. A fixed range of shifts

For a first visit from $u$, let $x$ run over its odd
departures before the visit. Multiplication of the
individual steps gives
$$
 1=u w_u\prod_x(1+1/(3x)).                                \tag{5}
$$
In particular $w_u\le1/u$, so $\rho$ is finite by (1).

We show that the sum of the reciprocals of these $x$ is
bounded absolutely. Use the shortcut $T$ with
$T(x)=x/2$ for $x$ even and $T(x)=(3x+1)/2$ for $x$ odd.
All sites of the shortcut segment through the first hit are
distinct by determinism. For $X\ge4$ let
$j=\lfloor(\log_2 X)/2\rfloor$. Count sites up to $X$,
discarding at most $j$ final sites without $j$ further
steps in the segment.

Among **all** positive integers up to $X$, at most
$O(X e^{-\gamma j})$ have more than $11j/20$ odd departures
in the next $j$ steps for some absolute $\gamma>0$.
Indeed the first $j$ parities are in bijection with classes
modulo $2^j$. Changing a start by $2^i$ keeps the first
$i$ parities and changes the site after $i$ steps by a
power of three, toggling the next parity. Thus the count
uses the fair binomial tail on each full block and at most
one more block. The tail decays exponentially by applying
a small positive exponential moment at a threshold above
the mean $j/2$.

For every other counted site the image after $j$ steps is
at most
$$
 X(3^{11/20}/2)^j+(3/2)^j .
$$
The first term bounds the linear part. For the offset use
$\tfrac12\sum_{i=0}^{j-1}(3/2)^i<(3/2)^j$. These images
are distinct and $3^{11}<2^{20}$. Thus the total count
is $O(X^{1-\delta})$ for some absolute $\delta>0$. Summing
over dyadic intervals proves the reciprocal bound.

It follows from (5) that the product is at most $2^L$ for
some absolute integer $L$. Since
$\ell_u=\lceil-\log_2 w_u\rceil$, this proves (2).

## 3. Separating centers and shifts

For finite measures on $\mathbb Z_3$ define the affinity
at depth $n$ by
$$
 A_n(\mu,\lambda)=
 \sum_{a\bmod3^n}\sqrt{\mu(a)\lambda(a)} .
$$
Write $\nu=\mathcal L(Z)$ and let $P_r$ be its submeasure
with $g_1=r$. Assume (3), the estimate of
[[theory/models_computation/tao_power_rate/L15034_different_first_gaps_in_a_collision/_index|L15034]]
on ordered unequal first gaps for the fair law. We claim
$$
 \sum_{r\ne s}A_n(P_r,P_s)\ll e^{-c_0 n}                     \tag{6}
$$
for some $c_0>0$.

Fix $4/3<t<\log_2 3$. Let $E_n$ consist of residues
$F_v(0)$ at length $n$ and $G_v\le tn$. Listing the
partial sums as a subset of $\{1,\ldots,\lfloor tn\rfloor\}$
gives $|E_n|\le2^{tn}$. For each class $a$ and first gap
$r$ the tilted and fair masses satisfy
$$
 \sqrt{P_r(a)}
 =3^{n/2}\left(\sum_v4^{-G_v}\right)^{1/2}
 \le 3^{n/2}\sum_v 2^{-G_v}
 =3^{-n/2} b_{n,r}(a),
$$
where the sums keep the indicated class and first gap.
On $E_n$ the contribution to (6) is bounded by the uniform
integral there of the sum in (3). By Hölder this is
$O((2^t/3)^{n\epsilon/(1+\epsilon)})$.

Off $E_n$, Cauchy's inequality bounds the contribution by
$$
 \begin{aligned}
 &\left(\sum_r\sqrt{\Pr(g_1=r,G_n>tn)}\right)^2\\
 &\qquad\le e^{-\lambda tn}
  (\mathbb E e^{\lambda g_1})^{n-1}
  \left(\sum_r\sqrt{p_r e^{\lambda r}}\right)^2 .
 \end{aligned}
$$
Both moments on the right are finite for $0<\lambda<\ln4$.
Since $\mathbb E g_1=4/3<t$, a sufficiently small fixed
$\lambda>0$ gives exponential decay. This proves (6).

For signed odd integers $x,y$ and integer shifts $s,t$
with $(x,s)\ne(y,t)$ we now have
$$
 A_n(D_{2^{-s}}\nu_x,D_{2^{-t}}\nu_y)
 \ll\exp\big(-c_0 n+C(|s-t|+\ln(2+|x|+|y|))\big).
 \tag{7}
$$
Exchange the two sides to have $e=s-t\ge0$. Multiplying by
$2^s$ and adding $x$ permutes the trit classes, giving
$\nu$ against $\psi_*\nu$ for
$\psi(z)=2^e z+b$ and $b=x-2^e y$. Here $2^e+b$ is odd
and $\psi$ is nonidentity. By
[[theory/models_computation/tao_power_rate/L15540_affine_images_of_a_ternary_gap_law/_proof|the synchronization in Section 3 of L15540]]
choose words $u,v$ of the same length $h$ with
$$
 F_u\psi=F_v,\qquad G_u+G_v\ll 1+e+\ln(2+|b|).
$$
Applying $F_u$ to both measures takes each depth $n$ class
bijectively to one class of depth $n+h$. The affinity
therefore equals that of $(F_u)_*\nu$ and $(F_v)_*\nu$
at this increased depth.

The words are distinct. Strip their common prefix, lowering
the depth by its length, still leaving at least $n$ trits.
For a remaining word $u'$ with first gap $r$, its law is
at most $P_r/p_{u'}$ as measures, by retaining that one
prefix in $P_r$. Do the same for the other word, whose
first gap is different. By (6) the result is at most
$O(e^{-c_0 n}/\sqrt{p_u p_v})$, since removing a prefix
increases the word probability. Use the duration bound
and $|b|\le |x|+2^e|y|$ to obtain (7).

## 4. Summing over starts

Suppose first that $m$ hits. The term $u=m$ of (1) at
$s=\ell_m$ contributes its whole mass $w_m^2$ to the
minimum since $w_m^2\le1$. It is present in both tests.
On a miss there is no such term.

For the upper bound the minimum with a fixed nonnegative
number is subadditive on nonnegative summands. Separate
all terms of (1) in either test. For $u>e^{\xi n}$, with
$\xi>0$ fixed, the entire cost over the bounded number
of shifts is $O(e^{-\xi n})$ by the mass bound in (2).
For the others, apart from the matching term, use
$M_n\le A_n$. This gives at most
$$
 w_u A_n(D_{2^{-\ell_u}}\nu_u,D_{2^{-s}}\nu_m)
$$
per term. For $m\le e^{\eta n}$ with $\eta\le\xi$, (2)
bounds $|\ell_u-s|+\ln(2+u+m)$ by $O(1+\xi n)$.
By (7) and $\sum_{u\le e^{\xi n}}w_u\ll1+\xi n$ over hits,
the total unmatched cost is
$$
 O\left(e^{-\xi n}+(1+\xi n)e^{-c_0 n+C'\xi n}\right).
$$
Fix $\xi$ sufficiently small, then take
$0<c<\min(\xi,c_0-C'\xi)$ and $0<\eta<c/2$. This gives
(4). The truncation was by **starting value**, independently
of the first visit date.

## 5. Sign and positivity checks

For the odd branch $(3x-1)/2$ use $-Z$ and remove first
gap one, since it returns one to itself. The inverse steps
$(2^r x+1)/3$ preserve positivity when integral. Section 1
therefore gives the same decomposition with the new visits
and durations. The distinct-site count in Section 2 still
applies, and now the factors are $1-1/(3x)$. The absolute
logarithm of each is $O(1/x)$, so the weights are comparable
to $1/u$ and the shifts stay within bounded distance of
$\log_2 u$ on both sides. Reflection gives (7) with signed
centers. At five this odd return alternates between five
and seven. Thus there is no match, and the upper bound in
Section 4 gives exponential decay for any fixed finite set
of shifts at five under (3). The positive sign sends five
to one in a single return. Affine separation, positive
inverse steps, and summable weights alone cannot force
the same conclusion for the two signs.

For the odd branch $(3x+5)/2$ the address is $5Z$, but the
inverse of one at gap one is $-1$. A ternary congruence
alone need not select positive preimages in that model.
