---
name: theory/g0_cycles/L15499_fixed_distance_bounds_for_odd_spread/code
desc: |
  Prune vertices with high weighted degree, fix the two
  distances, and test compatibility on the signed supports.
  The entropy estimate counts pairs sharing an endpoint
  separately.
tags: []
sources: []
created: 2026-12-26T08:59:01Z
updated: 2026-12-26T08:59:01Z
---

# theory/g0_cycles/L15499_fixed_distance_bounds_for_odd_spread/code

***

The [cycle proof](_proof.md) uses the following finite bound.
Logarithms are binary except for $\ln$. Put $H(x)$ equal to
binary entropy in bits and $\theta=\log 3$.

Take a set of $2^b$ words with $n\ge10^7$ single bits
and $0\le P\le0.13n$ further letters in $\{00,01,11\}$.
Suppose coordinatewise integer sums of three words determine
the multiset, including repetitions. Put $J=\log(n+1)$
and assume
$$
                   0.416n+0.91P+10J<b\le2n.
$$
For **each** row of this table, at least one of the two
inequalities (1) holds.

| Row | $\tau$ | $q_0$ | $a_2$ | $a_3$ | $q_*$ |
| --- | --- | --- | --- | --- | --- |
| A | 0.1117 | 0.1118 | 0.92085 | 1.47757 | 0.33045 |
| B | 0.1098 | 0.1099 | 0.91514 | 1.47845 | 0.33006 |

$$
 \begin{aligned}
 2b&\le a_2 n+2.18408P+600+6J,\\
 3b&\le a_3 n+2.43587P+600+6J.
 \end{aligned}                                                     \tag{1}
$$

## Choosing the distances

Use ordered pairs, including the diagonal. Give a pair
weight $2^{-i}t^j$ when it differs on $i$ singles and $j$
further letters. Take
$$
 y_0=0.378,\qquad t=\frac{y_0}{2(1-y_0)},\qquad
 c=\log(4/3),\qquad B(y)=\log(3(1-y_0))+y\log t .
$$
On any subset of $M$ words the sum of weights satisfies
$$
                  W\ge M^2 2^{-cn-B(0)P}.
$$
Indeed on a coordinate of size $l$ with mismatch weight
$s$, the eigenvalues are $1+(l-1)s$ on constants and $1-s$
on their orthogonal complement. Retain the constant term
of the product on the full space. Increasing $s$ to $s e^u$
with $u>0$, $s e^u\le1$, preserves the eigenbasis, and the
largest ratio of new to old eigenvalue occurs on constants.
Hence under the normalized weights, the exponential moment
of $i$ is at most that of a binomial with parameters $n,1/3$.
The same holds for $j$ with parameters $P,y_0$.

Start with all words. In each round remove the vertices
whose weighted degree exceeds $2^{0.001n}W/M$, using the
current $M,W$. Stop after a removal retaining at least
half the weight. At most a fraction $2^{-0.001n}$ of the
vertices go in a round, so even after $2n$ rounds more
than half the vertices would remain. Since $c<0.416$
and $B(0)<0.91$, the lower bound forbids $2n$ successive
halvings, starting at weight at most $2^{2b}$. On the
final set every weighted degree is at most
$4\cdot2^{0.001n-b}W$ using the final weight $W$.

Choose a distance type $i=qn,j=yP$ with
$$
         q\le0.335,\qquad P(y-y_0)\le0.0003n
$$
and weight at least $W/(2(n+1)^2)$. Set $y=y_0$ for $P=0$.
Indeed the two omitted tails have probabilities at most
$$
 \exp(n[-0.006(0.335-1/3)+0.006^2/8]),\qquad
 \exp(n[-0.01\cdot0.0003+0.13\cdot0.01^2/8]).
$$
Use the preceding moments with the indicated tilts. The
second derivative of the natural log moment for a single
Bernoulli is at most $1/4$. Together the tails cost less
than half and there are at most $(n+1)^2$ types.

Write $2^A$ for the number of pairs of this type and
$D_*$ for its largest outdegree. Removing the common
weight of these pairs gives
$$
 \begin{aligned}
 A&\ge A_0=2b-(c-q)n-B(y)P-3-2J,\\
 \log D_*&\le A-b+0.001n+3+2J.
 \end{aligned}                                                     \tag{2}
$$
In particular $A_0>b$, excluding the diagonal type.
Every nonzero difference determines its ordered pair,
since equality of differences gives equal sums of two,
to which we can add a common third word.

The further letters admit six nonzero differences, so
their joint differences have at most $2^{P D(y)}$
possibilities with $D(y)=H(y)+y\log 6$. We have
$$
 \begin{aligned}
 P(B(y)+D(y))&\le (1+y_0)\theta P+0.0003\theta n
              \le 2.18408P+0.00048n,\\
 2B(y)+D(y)&\le\log\frac{9(1+6t^2)}{(1+2t)^2}<2.43587 .
 \end{aligned}                                                     \tag{3}
$$
The first line takes the tangent at $y_0$, the second
maximizes $H(y)+y\log(6t^2)$.

Suppose the first alternative of (1) fails. Since
$c+H(q_0)+0.00048<a_2$, (2) and (3) give
$$
               A>P D(y)+(q+H(q_0))n+590+3J.                       \tag{4}
$$
Thus $q>q_0$, since the singles allow at most
$\binom n{qn}2^{qn}$ differences.

## A kernel on supports

Put $h=qn$, $L=\binom nh$, and
$$
       d=\frac{2(q(1-q)-\tau(1-\tau))}
                    {1+2\sqrt{\tau(1-\tau)}}+0.0002 .
$$
We have $0<d<0.155$ by the upper endpoint and $d<q$
by $0<d'(q)<1$ and $d(\tau)=0.0002$.

On the $h$-subsets $x,y'$ put $z=|x\cap y'|$. Use the
[[theory/g0_cycles/L15438_odd_cycle_visits_above_three/signed_sums|orthonormal polynomials of the subset construction]].
Each $\phi_i(z)$ is a positive semidefinite kernel with
$\phi_i(h)=\sqrt{m_i}$, $m_i=\binom ni-\binom n{i-1}$.
The orthogonality uses two independent uniform sets.
Multiplication by $h-z$ is tridiagonal with diagonal
$A_i+C_i$ and adjacent entries $-\sqrt{A_i C_{i+1}}$,
where
$$
 A_i=\frac{(h-i)(n-h-i)(n-i+1)}{(n-2i+1)(n-2i)},
 \qquad C_i=A_{i-1}m_{i-1}/m_i.
$$

Use $b_i=\sin(\pi j/129)$ at $i=\lfloor\tau n\rfloor+j$
for $1\le j\le128$, and zero elsewhere. These indices and
their neighbors are interior because $n(q-\tau)>1000$.
Write $F=\sum b_i\phi_i$. Each coefficient of
$(dn-2(h-z))F$ is at least $0.0001n b_i$ in this basis.

To see this, at an index in the support set
$s=i/n$, $u=1/n$, $Z=1-2s$,
$$
 R(s)=(q-s)(1-q-s),\qquad Q(s)=R(s)/Z^2,\qquad
 g(s)=Q(s)\sqrt{s(1-s)} .
$$
Directly,
$$
 \begin{aligned}
 A_i/n&=\frac{R(s)(1-s+u)}{Z(Z+u)}\le Q(s)(1-s),\\
 C_i/n&=\frac{R(s-u)s}{(Z+2u)(Z+u)}\le Q(s)s+u,\\
 \sqrt{A_i C_{i+1}}/n
 &=\frac{R(s)\sqrt{(1-s+u)(s+u)}}{Z\sqrt{Z^2-u^2}}
   \ge g(s).
 \end{aligned}
$$
Here $R(s-u)\le R(s)+u$. Including neighbors,
$0.109<s<0.112$, $Z>0.77$, and
$0.31<\sqrt{s(1-s)}<0.32$. From
$Q=1/4-(1/2-q)^2/Z^2$ we get $0<Q\le1/4$ and
$|Q'|\le1/Z$. Hence $g<0.08$, $|g'|<1$, and the other
adjacent coefficient in absolute value divided by $n$
is at least $g(s)-u$.

Use $b_{i-1}+b_{i+1}=2\cos(\pi/129)b_i$ including the
ends. The coefficient of $2(h-z)F$ divided by $n b_i$
is at most
$$
 \begin{aligned}
 2\big(Q(s)+u-(2-10/129^2)(g(s)-u)\big)
 &\le\frac{2R(s)}{1+2\sqrt{s(1-s)}}+6u+\frac{20(0.08)}{129^2}\\
 &< d-0.0001 .
 \end{aligned}
$$
The fraction decreases from its value at $\tau$.
Off the support the desired lower bound follows by signs.

Take the kernel
$$
 J_0(x,y')=\left(1-\frac{2(h-z)}{dn}\right)
             \frac{F(z)^2}{F(h)^2},
 \qquad U=L\sum_i b_i^2/F(h)^2.
$$
It is positive semidefinite by entrywise multiplication
of Gram matrices. Its diagonal is one. Each row satisfies
$$
 \sum_{y'}J_0(x,y')\ge2^{-14}U,\qquad
 \sum_{y'}J_0(x,y')_+\le U,\qquad
 \log U\ge n(H(q)-H(\tau))-512-J.                               \tag{5}
$$
The row sums are constant by permutation invariance.
Use orthogonality with the coefficient bound and
$0.0001/d>2^{-14}$ for the first, and drop the linear
factor on the positive part for the second.
Cauchy–Schwarz gives $U\ge L/(128\max m_i)$ with the
maximum over the support. Use $\log L\ge nH(q)-J$,
$\log m_i\le nH(i/n)$ and $H'(\tau)<3.1$.
The binomial bounds throughout follow by comparing
the mode probability to one and to the reciprocal of
the number of possible counts.

## Comparing the differences

For ordered pairs $(X,Z),(W,Y)$ of the chosen type, put
$x,y'$ equal to the supports of $X-Z,W-Y$ on the singles.
Require equal differences on the further letters, and
equal signs on $x\cap y'$. Give the quadruple weight zero
unless these requirements hold, and otherwise weight
$$
                     J_0(x,y')\,2^{-|x\triangle y'|/2}.
$$
The sign condition times the power of two is a Gram kernel.
Take for each signed support the unit vector proportional
to the indicator of all its extensions to full sign strings.
Multiply entrywise by $J_0$ and the equality kernel on
the further differences.

For a fixed difference on the further letters, the row
sum on the full $L2^h$ signed supports is at least
$2^{-14}U$. Indeed each $y'$ has $2^{|x\triangle y'|/2}$
compatible assignments. Retain the constant eigenvector
and use Cauchy–Schwarz over the at most $2^{PD(y)}$
further differences. The sum of the weights is at least
$2^{2A-PD(y)-14}U/(L2^h)$. By (4), (5), and
$\log L\le nH(q)$ the diagonal of weight $2^A$ costs
less than half. The positive off-diagonal weights
therefore have sum $E$ with
$$
        \log E\ge2A-PD(y)-15+\log U-n(H(q)+q).                    \tag{6}
$$

Normalize those weights to a probability law and write
$\mathcal H$ for entropy. The difference $D=X+Y-Z-W$
vanishes except on $S=x\triangle y'$, where its entries
are $\pm1$. The set $S$ is nonempty by uniqueness of
nonzero differences and $|S|\le dn$.

If $X\ne W$ and $Y\ne Z$, supplying $W,D$ determines
$X+Y-Z$, hence the triple up to interchange of $X,Y$.
Indeed in any other representation, equality gives
a three-term sum on each side. Since $Z$ equals neither
$X$ nor $Y$, it must equal the other negative word.
At every bit of $S$ there is one minority bit. Conditional
on this branch and $S$, each of the four words is equally
likely to carry it, by exchanging the pairs and reversing
both pairs. Given the bit of $W$, the sign of $D$ is
$2W-1$ if $Z$ is the minority there, and $1-2W$ otherwise.
The flags for $Z$ cost at most $H(1/4)|S|$ bits on average,
by subadditivity **before** conditioning on $W$.

If $Y=Z$, then $D=X-W$ determines these words and leaves
at most $D_*$ choices of $Z$. If $X=W$ use $D=Y-Z$ and
the neighbors of $Z$. These cases are disjoint off the
diagonal. After $S$ they cost at most
$|S|+A-b+0.001n+3+2J$ bits by (2).
As $1-H(1/4)<0.189$ and $d<0.155$, including the
three-way choice and possible interchange gives
$$
 \begin{aligned}
 \mathcal H(X,Z,W,Y)&\le\mathcal H(S)+b+H(1/4)\mathbb E|S|+3+T,\\
 T&=\max(0,A-2b+0.031n+3+2J).
 \end{aligned}
$$

The entropy on the left is
$\log E-\mathbb E\log J_0(|S|)+\mathbb E|S|/2$, writing
$J_0(l)$ for the common value at distance $l$. Put
$\gamma=H(1/4)-1/2=1.5-0.75\theta$. Comparing the law
of $S$ with weights proportional to $J_0(|S|)_+2^{\gamma |S|}$
by nonnegative relative entropy gives
$$
       \log E\le b+3+T+
            \log\sum_S J_0(|S|)_+2^{\gamma|S|},                  \tag{7}
$$
where the sum needs only distances realized on the slice.

At distance $l=2i=an$ the number of supports divided
by the number of entries in a slice row is at most
$$
 \frac{\binom n{2i}}{\binom hi\binom{n-h}i}
 \le 2^{2J+n\psi(q,a)},\quad
 \psi(q,a)=H(a)-qH(a/(2q))-(1-q)H(a/(2(1-q))).
$$
This exponent increases in $a$, since
$\partial_a\psi=\log((1-a)/\sqrt{(2q-a)(2-2q-a)})\ge0$.
Thus the sum in (7) is at most
$U2^{2J+n(\psi(q,d)+\gamma d)}$ by (5).
Combine (6) and (7) and cancel $\log U$. Replace
$2A-T$ on the lower side by $2A_0$, since $2A-T$ increases
and $T(A_0)=0$. Indeed $c-q>0.08$ and
$B(y)P\ge -0.001n$ by $B(y_0)>0$ and the distance cap.
Using (2) and (3) gives
$$
 \begin{aligned}
 3b&\le G(q)n+2.43587P+24+6J,\\
 G(q)&=2c-q+H(q)+\psi(q,d)+\gamma d .
 \end{aligned}
$$

## Bounding the remaining function

Put $a=q-d/2$, $e=1-q-d/2$, $w=a+e$. Then
$$
 G(q)=2c-q+2H(q)+(\gamma-1)d-wH(a/w).
$$
On $[q_0,0.335]$ this is concave. In fact
$$
 G''(q)\ln2=-\frac{2}{q(1-q)}
       +\frac{(a'e-ae')^2}{wae}
       +d''\left((\gamma-1)\ln2+\ln\frac w{\sqrt{ae}}\right).
$$
The last term is negative since $w/\sqrt{ae}\ge2$.
We have $a'e-ae'=w-(1-2q)d'/2\in[0,w]$. Thus the positive
term is at most $1/a+1/e<2/(q(1-q))$, using $d<q\le1-q$.
At the point $q_*$ of each row the tangent has slope
$$
 -1+2\log((1-q_*)/q_*)+\log(a/e)
          +d'\big(\gamma-1+\log(w/\sqrt{ae})\big).
$$
The [interval checks](evidence/_index.md) bound the values
of that tangent at both interval endpoints strictly below
$a_3$. This proves the second alternative whenever the
first fails, as required.
