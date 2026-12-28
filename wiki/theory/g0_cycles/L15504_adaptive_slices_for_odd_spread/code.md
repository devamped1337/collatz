---
name: theory/g0_cycles/L15504_adaptive_slices_for_odd_spread/code
desc: |
  Choose two complementary subset sizes after fixing the
  distances between words. Both entropy estimates then
  have small gradients at the same pair of distances.
tags: []
sources: []
created: 2026-12-26T09:44:27Z
updated: 2026-12-26T09:49:19Z
---

# theory/g0_cycles/L15504_adaptive_slices_for_odd_spread/code

***

Here is the finite word estimate used in the
[cycle proof](_proof.md). Use $\log=\log_2$, put
$\theta=\log3$, and let $H$ be binary entropy in bits.
Suppose $2^b$ binary words have $n\ge10^7$ single bits
and $P\le0.14n$ further letters in $\{00,01,11\}$.
Assume that sums of three **distinct** words, taken
coordinatewise over the integers, determine the unordered
triple. Put $J=\log(n+1)$ and assume
$$
                    0.416n+0.96P+10J<b\le2n.
$$
Then at least one of the following holds.
$$
 \begin{aligned}
 2b&\le a_2n+b_2P+935+4J,& (a_2,b_2)&=(0.915505,2.142874),\\
 3b&\le a_3n+b_3P+28+6J,& (a_3,b_3)&=(1.475322,2.439991).
 \end{aligned}                                                    \tag{2}
$$
The [finite checks](evidence/_index.md) bound the
numerical constants below.

## Choosing the distances

Use the [[theory/g0_cycles/L15499_fixed_distance_bounds_for_odd_spread/code|weighted deletion and distance selection of L15499]]
with the following parameters. Write
$$
 \begin{aligned}
 c&=2-\theta,\qquad y_0=0.352002,\qquad t=y_0/(2(1-y_0)),\\
 B(y)&=\log(3(1-y_0))+y\log t,\qquad D(y)=H(y)+y\log6 .
 \end{aligned}
$$
Give an ordered pair differing on $i$ singles and $j$ letters
weight $2^{-i}t^j$, including the diagonal. On any subset
of $M$ words their total weight $W$ is at least
$M^2 2^{-cn-B(0)P}$. Indeed, on an alphabet of size $l$
the mismatch weight $s$ gives eigenvalues $1+(l-1)s$
on constants and $1-s$ on the orthogonal complement.
Keep the constant component in the product. When $s$
increases to $se^u\le1$, the largest ratio of new to
old eigenvalue occurs on constants. Thus the exponential moments of $i,j$
under the normalized weights are bounded by those for
binomials of parameters $(n,1/3)$ and $(P,y_0)$ at the
respective positive tilts used below.

Remove all words whose weighted degree exceeds
$2^{0.001n}W/M$. Recompute $M,W$ and repeat until a
removal retains at least half the weight. At most a fraction
$2^{-0.001n}$ goes each time. Even after $2n$ such steps
over half the words remain. Since $c<0.416$, $B(0)<0.96$,
and $P\le0.14n$, the weight lower bound prevents $2n$
successive halvings starting at weight at most $2^{2b}$.
Using the weight $W$ after the last deletion, the maximum
weighted degree is at most $4\cdot2^{0.001n-b}W$.

Choose a distance type $i=qn,j=yP$ with weight at least
$W/(2(n+1)^2)$ and
$$
                q\le0.335,\qquad P(y-y_0)\le0.0003n.
$$
Set $y=y_0$ for $P=0$. Indeed, the omitted tails have
combined probability less than half. The tilts $0.006$
and $0.01$ are allowed, and a tilted Bernoulli variable
has variance at most $1/4$. The log moment generating
function therefore lies below its tangent at zero plus
$u^2/8$ for one trial at tilt $u$. By the exponential
Markov inequality the two tails are bounded by the
exponentials of the respective quantities
$$
 \begin{aligned}
 n[-0.006(0.335-1/3)+0.006^2/8]&=-0.0000055n,\\
 n[-0.01\cdot0.0003+0.14\cdot0.01^2/8]&=-0.00000125n .
 \end{aligned}
$$
This uses the full range $P\le0.14n$. There are at most
$(n+1)^2$ types. Write $2^A$ for the number of ordered
pairs of the selected type and $D_*$ for the maximum
outdegree. Dividing out their common weight gives
$$
 \begin{aligned}
 A&\ge A_0=2b-(c-q)n-B(y)P-3-2J>b,\\
 \log D_*&\le A-b+0.001n+3+2J .
 \end{aligned}                                                     \tag{3}
$$
In particular this type excludes the diagonal.

Every nonzero difference determines its ordered pair.
Equality gives an equality of two sums of two. A repeated
word on one side forces all four equal by binarity.
Otherwise add a common word outside the four and apply
the triple property. There are at most $2^{P D(y)}$
differences on the further letters, since they have six
nonzero ordered differences. On the singles there are
at most $2^{n(H(q)+q)}$. Here and below we use
$$
         m H(i/m)-\log(m+1)\le\log\binom mi\le m H(i/m),
$$
by bounding the mode probability in the binomial with
success probability $i/m$.

The tangent at $y_0$ gives $B(y)+D(y)\le\theta(1+y)$.
For $q\le0.1$ the difference count and (3) prove the first
line of (2), since $c+H(0.1)+0.0003\theta<0.885$ and
$\theta(1+y_0)<b_2$.

## Two complementary restrictions

Take $q>0.1$, $h=qn$, $L=\binom nh$, and $\lambda=P/n$.
Choose the density $\rho$ after selecting the type.
$$
 \begin{gathered}
 q_*=0.332837,\quad \rho_*=0.107203,\quad
 \alpha=0.328066,\quad \beta=0.518303,\\
 \rho=
 \begin{cases}
  0.084&0.1<q<0.26,\\
  \rho_*+\alpha(q-q_*)+\beta\lambda(y-y_0)&0.26\le q\le0.335 ,
 \end{cases}\\
 \tau=0.009,\qquad c_*=\frac2{1+2\sqrt{\tau(1-\tau)}},\qquad
 d=c_*(\rho(1-\rho)-\tau(1-\tau))+0.00012 .
 \end{gathered}
$$
The type bounds imply $0.055<\rho<0.109$ and
$0<d<0.154<2q$. Split the $n$ single positions into
blocks with
$$
 n_1=\left\lfloor n\frac{q-\rho}{1-2\rho}\right\rfloor,\quad
 n_2=n-n_1,\qquad h_1=\lfloor\rho n_1\rfloor,\quad
 h_2=h-n_1+h_1 .
$$
Restrict the $h$-subsets to those **omitting** $h_1$ positions
in the first block and **including** $h_2$ in the second.
Taking complements in the first block gives a product of
two spaces of $h_i$-subsets and preserves symmetric differences.
Each $n_i\ge160000$, since the fraction defining $n_1$
lies between $0.019$ and $1/2$. Indeed it exceeds
$0.016/(1-2\cdot0.084)$ on the first range and $0.15$
on the second. Also $|h_i-\rho n_i|\le1$ since
$$
 h_2-\rho n_2=(1-2\rho)
          \left\{n\frac{q-\rho}{1-2\rho}\right\}-\{\rho n_1\}.
$$

## The matrix on one block

Write $m=n_i$, $k=h_i$, and $z$ for the intersection size
of two $k$-subsets. Use the
[[theory/g0_cycles/L15438_odd_cycle_visits_above_three/signed_sums|finite orthogonal polynomials of L15438]].
Here $0<k<m/2$. The polynomials $\phi_j(z)$ are orthonormal
for two independent uniform sets. Their matrices are positive
semidefinite, with $\phi_j(k)=\sqrt{m_j}$ and
$m_j=\binom mj-\binom m{j-1}$. Multiplication by $k-z$
has diagonal $A_j+C_j$ and adjacent entries
$-\sqrt{A_j C_{j+1}}$, where
$$
 A_j=\frac{(k-j)(m-k-j)(m-j+1)}{(m-2j+1)(m-2j)},\qquad
 C_j=A_{j-1}m_{j-1}/m_j .
$$
Take $b_j=\sin(\pi a/65)$ for $j=\lfloor\tau m\rfloor+a$,
$1\le a\le64$, and zero elsewhere. Put $F=\sum_j b_j\phi_j$.
We show that each coefficient of $(dm-2(k-z))F$ is at least
$0.00002m b_j$ in this basis.

For an index in the support put $s=j/m$, $u=1/m$,
$r=k/m$, $Z=1-2s$, and
$$
 R(s)=(r-s)(1-r-s),\qquad Q(s)=R(s)/Z^2,\qquad
 G(s)=Q(s)\sqrt{s(1-s)} .
$$
Including neighbors, $0.00899<s<0.00942$, $Z>0.981$,
and $|r-\rho|\le u\le1/160000$. All needed indices are
interior. We have $0<Q<0.102$, $u<G<0.010$, and $|G'|<1$.
For the lower bound use $R(s)>0.04$ and
$\sqrt{s(1-s)}>0.09$. Also $Q\le(0.109+u)(1-0.109-u)/Z^2$ and
$Q=1/4-(1/2-r)^2/Z^2$ gives $|Q'|\le1/Z$.
Use $\sqrt{s(1-s)}<0.097$ in the product rule together
with the lower bound on $s$.

At a common index the coefficients satisfy
$$
 \begin{aligned}
 A_j/m&=\frac{R(s)(1-s+u)}{Z(Z+u)}\le Q(s)(1-s),\\
 C_j/m&=\frac{R(s-u)s}{(Z+2u)(Z+u)}\le Q(s)s+u,\\
 \sqrt{A_j C_{j+1}}/m&=
 \frac{R(s)\sqrt{(1-s+u)(s+u)}}{Z\sqrt{Z^2-u^2}}\ge G(s).
 \end{aligned}
$$
The second bound uses $R(s-u)\le R(s)+u$. The preceding
adjacent entry in absolute value divided by $m$ is at least
$G(s)-u$. Now $b_{j-1}+b_{j+1}=2\cos(\pi/65)b_j$.
Thus the coefficient of $2(k-z)F$ divided by $m b_j$
is at most
$$
 \begin{aligned}
 2\big(Q(s)+u-(2-10/65^2)(G(s)-u)\big)
 &\le \frac{2R(s)}{1+2\sqrt{s(1-s)}}+6u+0.2/65^2\\
 &\le d-0.00012+8u+0.2/65^2<d-0.00002 .
 \end{aligned}
$$
The fraction decreases from its value at $\tau$.
Replacing $r$ by $\rho$ there costs at most $2u$.
Off the support the signs of the adjacent entries suffice.

For block $i$ write $d_i=2(k-z)$ and
$M_i=F(z)^2/F(k)^2$. Both $M_i$ and
$(1-d_i/(dn_i))M_i$ are positive semidefinite by
entrywise multiplication of Gram matrices. By orthogonality
and the coefficient bound, their row sums are respectively
$$
 U_i=\binom mk\frac{\sum_j b_j^2}{F(k)^2},
 \qquad \text{at least }(0.00002/d)U_i>2^{-13}U_i .
$$
Cauchy–Schwarz gives $U_i\ge\binom mk/(64\max m_j)$,
where the maximum is on the support. Thus
$$
              \log U_i\ge n_i(H(\rho)-H(\tau))-459-J.
$$
The fixed cost is $5+64\cdot7+6$, using
$H'(0.055-u)<5$, $H'(\tau)<7$, and the binomial bounds.

## Returning to the full set of supports

On the product take the matrix
$$
                (1-(d_1+d_2)/(dn))M_1 M_2 .
$$
This is a convex combination with weights $n_i/n$ of tensor
products with just factor $i$ signed. It is positive
semidefinite. Its row sum is at least $2^{-13}U$ for
$U=U_1U_2$. Its positive part has row sum at most $U$
by dropping the linear factor.

Extend by zero to all $h$-subsets, average over permutations
of the $n$ positions, and divide by
$\binom{n_1}{h_1}\binom{n_2}{h_2}/L$. This is the probability
that a given row survives the restriction. The resulting
matrix $J_0$ is positive semidefinite with diagonal one
and depends only on the symmetric difference size. Since
$d_1+d_2$ is that size, entries beyond $dn$ are nonpositive.
The two row bounds persist, using convexity of the positive
part for the upper bound. Therefore
$$
 \begin{gathered}
 \sum_{y'}J_0(x,y')\ge2^{-13}U,\qquad
 \sum_{y'}J_0(x,y')_+\le U,\\
 \log U\ge n(H(\rho)-H(\tau))-918-2J .
 \end{gathered}                                                    \tag{4}
$$

## Signed differences and shared endpoints

Apply the [[theory/g0_cycles/L15499_fixed_distance_bounds_for_odd_spread/code|signed comparison of L15499]]
with (3) and (4). We give the details since we assume
uniqueness only for distinct triples. For ordered pairs
$(X,Z),(W,Y)$ of the selected type let $x,y'$ be the
supports of $X-Z,W-Y$ on the singles, and $S=x\triangle y'$.
Require equal differences on the further letters and equal
signs on $x\cap y'$. Give the quadruple weight zero if
either test fails and otherwise weight
$J_0(x,y')2^{-|S|/2}$. The sign requirement times this
power of two is a Gram kernel of the normalized indicators
of extensions to full sign strings. Multiplying entrywise
by $J_0$ and the equality kernel preserves positive
semidefiniteness.

At a fixed difference on the further letters each row over
all $L2^h$ signed supports has the row sum in (4). Indeed
each $y'$ permits $2^{|S|/2}$ compatible signs. Keep the
constant eigenvector and apply Cauchy–Schwarz over the at most
$2^{PD(y)}$ further differences. Total weight is at least
$$
                         2^{2A-PD(y)-13}U/(L2^h).
$$
If the diagonal $2^A$ is at least half this bound then
$$
           A\le n(H(q)+q-H(\rho)+H(\tau))+PD(y)+932+2J.
$$
Otherwise retain the positive off-diagonal weights. Their
sum $E$ satisfies
$$
              \log E\ge2A-PD(y)-14+\log U-n(H(q)+q).               \tag{5}
$$

On this latter branch normalize the retained weights to
a probability distribution. Then $D'=X+Y-Z-W$ vanishes
except on $S$, where it takes values $\pm1$. We have
$0<|S|\le dn$ by difference uniqueness and the sign of
the kernel. If $X=Y$ or $Z=W$, the signs oppose on any
common support. Disjoint supports would give $|S|=2qn>dn$.
These cases have no positive weight.

If $X\ne W$ and $Y\ne Z$, all four words are distinct.
Given $W,D'$ we know $X+Y-Z$. This allows at most $27$
ordered triples of distinct words. Color all words
independently with three equiprobable colors. At most one
representation has designated colors in order, since
$$
                X+Y+\widetilde Z=\widetilde X+\widetilde Y+Z
$$
would then have three distinct colors on each side.
Triple uniqueness identifies the words by color. Take
expectations to get the bound.

At each bit in $S$ a single word has the minority bit.
Conditional on this branch and $S$, each role has probability
$1/4$ of carrying it. Swapping the pairs and reversing both
pairs preserve the law and act transitively. The flags
recording where $Z$ carries it cost at most $H(1/4)|S|$
bits in entropy by subadditivity, before revealing $W$.
With $W$ they determine $D'$, whose sign is $2W_i-1$
on a flag and $1-2W_i$ otherwise.

If $Y=Z$, then $D'=X-W$ determines these two words and
leaves at most $D_*$ choices of their common neighbor.
If $X=W$, use $D'=Y-Z$ in the same way. The two branches
are disjoint off the diagonal. After $S$, either costs
at most $|S|+A-b+0.001n+3+2J$ bits by (3).
Since $1-H(1/4)<0.189$ and $0.001+0.189d<0.031$, put
$$
                    T=\max(0,A-2b+0.031n+3+2J).
$$
Charging also for the three branches and the $27$ choices
gives the entropy bound
$$
 \mathcal H(X,Z,W,Y)\le\mathcal H(S)+b+H(1/4)\mathbb E|S|+7+T .
$$
The left side equals
$\log E-\mathbb E\log J_0(|S|)+\mathbb E|S|/2$,
using the common value of the matrix at that distance.
Nonnegative relative entropy against the normalized weights
in the following sum therefore gives
$$
 \log E\le b+7+T+\log\sum_S J_0(|S|)_+2^{\gamma|S|},
 \qquad \gamma=H(1/4)-1/2=1.5-0.75\theta .
$$

At distance $an=2i\le dn$, the ratio of possible sets $S$
to entries in a slice row at that distance is at most
$$
 \begin{aligned}
 \frac{\binom n{2i}}{\binom hi\binom{n-h}i}
 &\le 2^{2J+n\psi(q,a)},\\
 \psi(q,a)&=H(a)-qH(a/(2q))-(1-q)H(a/(2-2q)).
 \end{aligned}
$$
This exponent increases in $a$ since
$\partial_a\psi=\log((1-a)/\sqrt{(2q-a)(2-2q-a)})\ge0$.
Here only $d<2q$ is needed. Hence the sum is at most
$U2^{2J+n(\psi(q,d)+\gamma d)}$ by (4). Combine with (5)
and cancel $\log U$. The term $2A-T$ increases with $A$,
and $T$ vanishes at $A_0$ since $c-q>0.08$ and
$P B(y)\ge-0.001n$ by $B(y_0)>0$ and $0.0003\log t>-0.001$.

Using (3) in the two branches now yields either
$2b\le nf+935+4J$ or $3b\le ng+28+6J$. Write
$w=1-d$ and $z=(q-d/2)/w$. Expanding the entropies gives
$$
 \begin{aligned}
 f&=c+H(q)-H(\rho)+H(\tau)+\lambda(B(y)+D(y)),\\
 g&=2c-q+2H(q)+(\gamma-1)d-wH(z)+\lambda(2B(y)+D(y)).
 \end{aligned}                                                     \tag{6}
$$

## Bounding both costs on the type domain

We prove $f\le a_2+\lambda b_2$ and $g\le a_3+\lambda b_3$.
Call the terms outside the multiples of $\lambda$ in (6)
the binary parts. For $0.1<q<0.26$ the density is constant
and $0.1145<d<0.1146$. Both binary parts increase in $q$.
For $g$ the derivative has the sign of
$$
             (1-q)^2(q-d/2)-2q^2(1-q-d/2).
$$
This cubic has second derivative $18q+d-8<0$ and is
positive at both ends. At $q=0.26$ with $\rho=0.084$,
the first binary part plus $0.0003\theta$ is below $0.901$,
and the second binary part is below $1.458$. Use the
tangent bound on $B+D$ and
$$
 2B(y)+D(y)\le\log(9((1-y_0)^2+1.5y_0^2))<2.46
$$
by maximizing $H(y)+y\log(6t^2)$. Since
$1.458+0.14(2.46-b_3)<a_3$, both estimates follow.

For $0.26\le q\le0.335$ use coordinates $(q,\sqrt\lambda\,y)$
at fixed $\lambda$, omitting the second if $\lambda=0$.
The domain given by $0\le y\le1$ and
$\lambda(y-y_0)\le0.0003$ is convex. Denote differentiation
in direction $(x,u)$ by a dot, with $u=0$ if $\lambda=0$.
Then
$$
 R=\dot\rho=\alpha x+\beta\sqrt\lambda\,u,\qquad
 \dot d=c_*(1-2\rho)R,\qquad \ddot d=-2c_*R^2.
$$
For the first cost,
$$
 \ddot f\ln2\le-4(x^2+u^2)+R^2/(\rho(1-\rho))
                              \le-(x^2+u^2)
$$
since $(\alpha^2+0.14\beta^2)/(0.055\cdot0.945)<3$.
For the second set
$G_d=\gamma-1-\tfrac12\log(z(1-z))\ge\gamma>0$.
Differentiating gives
$$
 \ddot g\ln2=-\frac{2x^2}{q(1-q)}-\frac{u^2}{y(1-y)}
 +\frac{(x+(z-1/2)\dot d)^2}{wz(1-z)}
 +(\ln2)G_d\ddot d.
$$
Here $w>0.846$, $0.216<z\le0.335$, and
$0<c_*(1-2\rho)<1.5$. Indeed $z$ decreases with $d$,
so $z\ge(0.26-0.077)/0.846$. Thus $1/(wz(1-z))<7$.
In the squared expression the coefficient of $x$ lies
between zero and one, and that of $u$ has absolute value
at most $0.284\cdot1.5\beta\sqrt{0.14}<0.084$. Hence
$$
 \ddot g\ln2\le-8.9x^2-4u^2+7(|x|+0.084|u|)^2\le-(x^2+u^2).
$$
These derivative arguments apply in the interior. The bounds
on the functions extend to the endpoints by continuity.

At $(q_*,y_0)$, with $d,z,G_d$ evaluated there, the gradient
components, dividing the second by $\sqrt\lambda$ if present,
are
$$
 \begin{aligned}
 f:\quad &H'(q_*)-\alpha H'(\rho_*),\qquad
           \theta-\beta H'(\rho_*),\\
 g:\quad &-1+2H'(q_*)-H'(z)+G_d\alpha c_*(1-2\rho_*),\\
         &\theta-1-H'(y_0)+G_d\beta c_*(1-2\rho_*).
 \end{aligned}
$$
All four have magnitude below $10^{-5}$. The binary parts
are below $a_2-10^{-8}$ and $a_3-10^{-8}$, respectively.
The coefficients of $\lambda$ in (6) there are
$\theta(1+y_0)<b_2$ and
$2\theta-H(y_0)+(\theta-1)y_0<b_3$. The curvature bounds
show that each increase from the central value is at most
half the squared gradient norm, by maximizing the linear
term minus half the squared displacement. This costs at
most $10^{-10}$, which proves both estimates and (2).
