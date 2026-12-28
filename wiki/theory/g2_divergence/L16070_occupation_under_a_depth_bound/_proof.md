---
name: theory/g2_divergence/L16070_occupation_under_a_depth_bound/_proof
desc: |
  Count the parity words that can stay above a given fraction
  of the cutoff. Use a short recurrence for their weights, and
  choose the word length separately on each dyadic interval
  to bound reciprocal sums.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g2_divergence/L16070_occupation_under_a_depth_bound/_proof

***

We prove [[theory/g2_divergence/L16070_occupation_under_a_depth_bound/_index|L16070]]
directly. The numerical bounds use the
[[theory/g2_divergence/L16070_occupation_under_a_depth_bound/evidence/_index|finite calculation]]
described below. Neither finite convergence nor the existence
of an escaping orbit is needed.

## 1. Counting the starts that remain high

Let $S$ be as in the statement. Put $A(V)=\#\{x\in S:x\le V\}$
and write $\log$ for $\log_2$. An odd step multiplies $x+1$
by $3/2$. It follows that the initial run of odd steps has
length $v_2(x+1)$. Thus each word read from $S$ avoids
$B+1$ consecutive ones, with 1 denoting an odd departure.

Fix $V\ge 2$, $j=\lfloor\log V\rfloor$, an integer $d\ge0$,
and $m=j+d$. Each word of length $m$ occurs in just one class
modulo $2^m$. Indeed, the parities at the first $i$ steps
agree for starts differing by $2^i a$, and after those steps
the difference is $3^k a$ if $k$ steps were odd. This follows
by following the difference until the $i$ factors of two have
been removed. If $a$ is odd, the next bits differ. Thus
distinct residue classes give different words, and both sets
have size $2^m$.

If the $k$ ones are at positions $s_1<\cdots<s_k$ numbered
from zero, expansion gives
$$
 2^m T^m x=3^k x+\sum_{i=1}^k 3^{k-i}2^{s_i}.
$$
Since $s_i\le m-k+i-1$, the sum is at most
$2^{m-k}(3^k-2^k)$. For $x\le V$ and $\lambda>1$, the condition
$T^m x\ge V/\lambda$ therefore requires
$$
 2^m\le \lambda\bigl(3^k+2^d((3/2)^k-1)\bigr).
 \tag{1}
$$
Here $2^m/V\le2^d$. All other points counted by $A(V)$
inject under $T^m$ into $S$ below $V/\lambda$.

Write $G_B(m,k)$ for the number of length $m$ binary words
avoiding $1^{B+1}$ and having $k$ ones. As $V<2^{j+1}$,
one class modulo $2^m$ contributes at most $q_0=2$
representatives if $d=0$, and at most $q_d=1$ if $d\ge1$.
We have proved
$$
 A(V)-A(V/\lambda)
 \le q_d\sum_{k\text{ satisfying (1)}}G_B(j+d,k).
 \tag{2}
$$
The sum may use just the distinct words read from $S$ at
these counts. No bound on the number of components is used.

## 2. Exponents

Set $d=0$ and $\lambda=3/2$. For $k\ge2$ the ratio
$2^{-k}-3^{-k}$ is at most $5/36$, since this sequence
decreases there. Then (1) gives $2^j\le(41/24)3^k$
and $41/24<\sqrt3$. For $k=1$ it gives $j\le2$.
The case $k=0$ is impossible. In every case retained,
$$
 k>\theta j-1/2,\qquad \theta=\log_3 2 .
 \tag{3}
$$

For $y\ge1$ set $F_j(y)=\sum_k G_B(j,k)y^k$. Up to $j=B$
this is $(1+y)^j$. For $j>B$, split at the first zero to get
$$
 F_j(y)=\sum_{i=0}^B y^i F_{j-1-i}(y).
$$
If $\sum_{i=0}^B y^i/r^{i+1}\le1$ then induction gives
$F_j(y)\le c r^j$, with $c=\max\{1,((1+y)/r)^B\}$. This
condition implies $r>y^{B/(B+1)}$, and $B/(B+1)>\theta$
since $B\ge2$ and $3^2>2^3$. Hence $g=\log r-\theta\log y>0$.
By (2) and (3), for any $b\ge g$,
$$
 A(V)-A(2V/3)
 \le 2y^{1/2-\theta j}F_j(y)
 \le 2c\sqrt y\,2^{gj}\le 2c\sqrt y\, V^b .
 \tag{4}
$$
Iteration stops below two, where $A$ vanishes. Summing the
geometric series gives the claimed constant.

These are rational witnesses for the table on the card.
The decimals are exact.
$$
\begin{array}{c|r|r|c|c|r}
 B& y&r & b & \delta & C\\ \hline
 2&80.471&20.438676177&0.359194&2/15&2160\\
 3&6.212&5.246264294&0.728755&1/4&53\\
 4&3.291&3.810391605&0.845671&1/4&24\\
 5&2.489&3.307329389&0.895637&1/4&17
\end{array}
$$
For each row the finite check gives
$\sum_{i=0}^B y^i/r^{i+1}<1$, $g<b$, and
$4c^2 y< C^2\delta^2$. Also $1-(2/3)^b>\delta$ by
$b>5/14$ for $B=2$ and $b>18/25$ for $B\ge3$ in the table.
Indeed $(2/3)^5<(13/15)^{14}$ and $(2/3)^{18}<(3/4)^{25}$.

The logarithmic comparisons here and in Section 5 use
$w=(u-1)/(u+1)$ for $u\ge1$. The series for $\ln u$ has
terms $2w^{2i+1}/(2i+1)$, $i\ge0$, by integration of the
geometric series. After $p$ terms the remainder is between
zero and $2w^{2p+1}/((2p+1)(1-w^2))$. Use $p=48$ after
removing powers of two to put the argument in $[1,2]$.

## 3. The entropy formula

For each $y\ge1$ take the unique $r=r_B(y)>1$ with
$\sum_{i=0}^B y^i/r^{i+1}=1$. Existence and uniqueness follow
from strict decrease in $r$. This equation also says
$$
 \sum_{i=1}^B\sum_{a\ge1} y^i r^{-i-a}=1 .
$$
Thus $p_{ia}=y^i r^{-i-a}$ is a probability law on blocks
$1^i0^a$. With $I=i$ and $D=i+a$ write $\mathbb E_p$
for expectation under this law. For any other law $q$ with
finite mean length,
$$
 H(q)\le -\sum_{i,a} q_{ia}\log p_{ia}
 =(\mathbb E_q D)\log r-(\mathbb E_q I)\log y .
$$
Indeed for each positive $q_{ia}$ use
$q_{ia}\ln(p_{ia}/q_{ia})\le p_{ia}-q_{ia}$, then sum over
finite subsets and pass to the limit. The right side of
the entropy bound is finite. When
$\mathbb E_q I\ge\theta\mathbb E_q D$ we obtain
$H(q)/\mathbb E_q D\le g$.

To get equality at the minimum, differentiate the normalization
with respect to $\ln y$. This is valid since $r$ depends
smoothly on $y$ by the finite equation with nonzero derivative
in $r$, and the sum over $a$ is geometric. It gives
$$
 \frac{d\ln r}{d\ln y}=\frac{\mathbb E_p I}{\mathbb E_p D}.
$$
At $y=1$, $i$ has the law of $a$ conditioned to be at most $B$.
Thus its mean is strictly smaller and the derivative is below
$1/2<\theta$. Also $g\to\infty$ with $y$ by the lower bound on
$r$ in Section 2. There is an interior minimizer, where the
derivative above equals $\theta$. At that point $q=p$ attains
the asserted supremum. In particular the minimum $h_B$ is
positive. At $y=\theta/(1-\theta)$ one has $r<1+y$, since
extending the defining sum over all $i\ge0$ gives exactly
one at $r=1+y$. Substitution proves $h_B<H_2(\theta)$.

Choosing this minimizing pair in (4) proves $A(V)\ll_B V^{h_B}$.
For $s>h_B$ the identity
$$
 \sum_{x\in S}x^{-s}=s\int_1^\infty A(V)V^{-s-1}\,dV
$$
then gives convergence, by integrating each term with
nonnegative integrand. The maximum of any $L+1$ distinct
points is at least $((L+1)/C)^{1/b}$ whenever $A(V)\le CV^b$.

## 4. Reciprocals at depth two

Suppose every $x\in S$ exceeds $2^F$ and $B=2$. Use
$(F,\lambda)=(68,19/16)$ or $(71,17/12)$. The reciprocal
sum $R$ converges by Section 3. Hence
$$
 (1-1/\lambda)R
 =\int_{2^F}^{\infty}(A(V)-A(V/\lambda))\,\frac{dV}{V^2}.
 \tag{5}
$$
For each $F\le j<160$ let $M_j$ be the minimum of the four
bounds in (2) for $0\le d\le3$. Each holds on the entire
interval from $2^j$ up to but excluding $2^{j+1}$. Thus its
contribution to (5) is at most $2^{-j-1}M_j$. The counts
$G_2(m,k)$ are the coefficients of the polynomials $F_m$
in Section 2. The minimum is taken after summing over $k$.

For $j\ge160$ use (4) before its last inequality. Because
$\lambda\le3/2$, it bounds the difference in (5) by
$288\cdot 2^{3j/8}$ using the first row of the table.
The tail is at most
$$
 144\sum_{j\ge160} 2^{-5j/8}
 \le\frac{144\cdot 8\cdot 2^{-100}}{1-2^{-5}}<2^{-89}.
$$
Grouping eight consecutive terms gives the second bound.
The finite calculation in integer arithmetic gives
$$
 \frac{2^{-89}+\sum_{j=F}^{159}2^{-j-1}M_j}{1-1/\lambda}
 <
 \begin{cases}
  1.05\cdot10^{-13}&F=68,\\
  2.8\cdot10^{-14}&F=71 .
 \end{cases}
 \tag{6}
$$
For instance $M_{68}=2776654$ for the first choice and
$M_{71}=13834990$ for the second.

## 5. A dip from the minimum

Take $x_0$ least on a diverging orbit or on a cycle of
least period $t$. For a diverging orbit use any $t\ge1$.
The sites before date $t$ are distinct, so if there are
$k$ odd departures and $3^k<2^t$, the product identity
$$
 \frac{x_t}{x_0}=\frac{3^k}{2^t}
 \prod_{\substack{0\le i<t\\x_i\ {\rm odd}}}
 \left(1+\frac1{3x_i}\right)
$$
and $x_t\ge x_0$ imply
$$
 0<t-k\alpha\le\frac R{3\ln 2}<\Delta_F,\qquad
 \alpha=\log_2 3,\quad
 (\Delta_{68},\Delta_{71})=(5.1\cdot10^{-14},1.35\cdot10^{-14}).
$$
Here $\ln2>0.693$ by the first three terms of the series in
Section 2. A full lap has at least one odd departure and
always satisfies $3^k<2^t$ by the same product. On a
diverging orbit the normalized values $2^t x_t/3^k$
increase weakly to a limit between $x_0$ and $x_0\exp(R/3)$.
This last assertion works from any site of such an orbit.

The following integer pairs $(a,b)$ and $(c,d)$ satisfy
$cb-ad=1$, $a-b\alpha<0$, and $c-d\alpha>\Delta_F$.
The finite check uses the logarithm bounds from Section 2.
$$
\begin{array}{c|r|r|r|r}
 F&a&b&c&d\\ \hline
 68&9767196315401&6162414764360&8573543875303&5409303924479\\
 71&83130157078217&52449289519716&184601054347138&116470297728271
\end{array}
$$
Write $(t,k)=i(a,b)+j(c,d)$ with integers $i,j$ by the
determinant condition. If $i\le0$, positivity of $k$ forces
$j\ge1$, giving $t-k\alpha>\Delta_F$. If $i>0$ and $j\le0$,
the error is negative. Thus $i,j\ge1$ and
$(t,k)\ge(a+c,b+d)$ coordinatewise. These are the two
thresholds on the card.
