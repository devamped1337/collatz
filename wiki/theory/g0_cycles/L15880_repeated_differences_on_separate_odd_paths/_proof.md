---
name: theory/g0_cycles/L15880_repeated_differences_on_separate_odd_paths/_proof
desc: |
  Prescribe the terminal residue to realize odd paths.
  Two sets of binary choices control the common difference
  and the individual starts. A two-sided logarithm estimate
  bounds the loss from coincidences at different dates.
tags: []
sources: []
created: 2026-12-27T02:31:30Z
updated: 2026-12-27T02:31:30Z
---

# theory/g0_cycles/L15880_repeated_differences_on_separate_odd_paths/_proof

***

Use the notation and table of
[[theory/g0_cycles/L15880_repeated_differences_on_separate_odd_paths/_index|the statement]].
Only Section 5 uses the logarithm estimate.

## 1. Clocks and integrality

Put $p=\theta-1$, $c=1-p$, and $w_i=\{ip\}$. Then
$f_i=1$ for $w_i<c$ and $f_i=2$ otherwise. We have
$p>1/2$ since $3^2>2^3$, and $\theta$ is irrational since
no positive power of three is a power of two. For $i<h$,
$$
 \sum_{j=i}^{h-1}f_j=(h-i)\theta+w_i-w_h,\qquad
 \frac{3^{h-i}}{2^{\sum_{j=i}^{h-1}f_j}}=2^{w_h-w_i}.
 \tag{1}
$$
The homogeneous factor is between $1/2$ and $2$. Iteration
of $2^{f_i}Y_{i+1}=3Y_i+a_i$ therefore carries a starting
error to at most twice its size and adds $O(h-i)$.

On a column from $l$ to $r$ prescribe the marks with
$$
 v_i=f_i+\log_2(a_{i+1}/a_i)\ge1\qquad(l\le i<r).
 \tag{2}
$$
Suppose $a_r\in\{2,4\}$. To have $Y_r\equiv a_r\bmod 8$
one must choose $Y_l$ in just one class modulo
$8\cdot2^{\sum_{i=l}^{r-1}f_i}$. Indeed clearing the powers
of two in $Y_r$ gives an integral affine numerator with odd
slope $3^{r-l}$. For any positive integer start in this class
all intermediate values are integers. From the left their
denominators are powers of two, and from the right they are
powers of three. At the terminal date $v_2(Y_r)=\log_2 a_r$.
Descending from $i+1$ to $i$, (2) gives
$v_2(2^{f_i}Y_{i+1})>\log_2 a_i$, so
$3Y_i=2^{f_i}Y_{i+1}-a_i$ forces $v_2(Y_i)=\log_2 a_i$.
Thus $x_i=Y_i/a_i$ is odd and
$3x_i+1=2^{v_i}x_{i+1}$, giving the exact odd step.

The clocks at $-4,-3,-2,-1,0$ are $2,1,2,2,1$.
Substitution of the table gives (2) in all four columns.
Where both marks are ordinary, meaning two or four, the
only forbidden step is four to two at clock one. For the
signed sums, $2^{f_i}D_{i+1}=3D_i+b_i$. Starting at
$D_{-4}=0$, the table gives successively $0,2,2,1,0$.

## 2. Four columns on a fixed window

Fix $K$ and put
$$
 (s_1,s_2,s_3,s_4)=(1-3u,1+u,1+2u,1+6u),\qquad
 Z_{i,j}=4M2^{w_i}s_j .
 \tag{3}
$$
Take $u>0$ sufficiently small for the given $\epsilon,K$.
For $0<|i|\le K$ we have $1<2^{w_i}s_j<2$, since $\theta$
is irrational. At zero $s_1<1<s_2<s_3<s_4$ and we take
$|\log_2 s_j|<\epsilon$ for all four columns. Hence
$M<Z_{i,j}/a_{i,j}<4M$, including at zero by its mark row.
The margins are positive multiples of $M$.

At distinct dates $i,h$ equality of two ideal odd values
at $u=0$ would make $2^{w_i-w_h}$ a power of two with
integral exponent, impossible by irrationality. There are
finitely many comparisons, so the values at distinct dates
remain separated for sufficiently small $u$. At a common date,
choose $s_4/s_1<2$. Lift order then excludes equality of odd
values even with different marks.

For columns 1 through 3, start at $-K$ at the closest integer
to $Z_{-K,j}$ in the class giving $Y_{K,j}\equiv4\bmod 8$.
Set $Y_{-K,4}=Y_{-K,2}+Y_{-K,3}-Y_{-K,1}$. The signed sum
is zero there. Since all marks outside the table are four,
Section 1 gives the required $D_i$ everywhere, including
$D_K=0$. The fourth terminal lift is therefore also four
modulo eight, so Section 1 applies to every column.

The same signed identity holds among the four targets in
(3). The modulus depends only on $K$, so all four starting
errors are $O_K(1)$. By (1) this remains true throughout
the window. All strict inequalities and distinctness survive
for large $M$, proving (a). The finite clock string also
persists if $\theta$ in its floor formula is replaced by any
sufficiently close rational. The only integral floor argument
in the original string is at index zero, where it stays zero.

## 3. Distribution of the starting residues

For (b) put $F_i=\sum_{j=-4}^{i-1}f_j$ and $Q=8\cdot2^{F_T}$.
Since $100M\le3^n<300M$, (1) gives $Q\asymp M$. In the
start class from Section 1, iteration gives
$$
 Y_{-4}\equiv
 2^{F_T}3^{-(T+4)}a_T
 -\sum_{i=-4}^{T-1}2^{F_i}3^{-(i+5)}a_i\pmod Q .
 \tag{4}
$$
The negative powers of three are modular inverses. In the
circle $\mathbb R/\mathbb Z$, changing $a_i$ from two to four
adds to $Y_{-4}/Q$ the digit
$$
 v_i^*=-2^{F_i+1}3^{-(i+5)}/Q\pmod 1 .
$$
Here division by $Q$ follows the inversion.

Take any selections of dates in $[2,T)$ with a fixed upper
bound on gaps, including at both ends. On selected dates let
$\xi_i$ be independent fair bits. We show that
$\sum_i\xi_i v_i^*$ gives the uniform limiting mass to each
fixed interval, uniformly in translation as $T\to\infty$.

Write $\|x\|$ for distance to the nearest integer. At any fixed
nonzero integer frequency $h$ the absolute Fourier coefficient is
$$
 \prod_i|\cos(\pi h v_i^*)|
 \le \exp\left(-2\sum_i\|h v_i^*\|^2\right)
$$
over the selected dates, since $\sin(\pi t/2)\ge t$ for
$0\le t\le1/2$. Suppose the sum in the exponent stays bounded
on a subsequence. Read dates backwards, $i=T-k$. The exact
denominator of $v_i^*$ is $2^{F_T-F_i+2}$, between $2^{k+2}$
and $2^{2k+2}$. For each fixed $k$ there are only finitely
many choices of the selection flag, clock, and centered
representative of $h v_i^*$ in $[-1/2,1/2)$. Pass to a
diagonal subsequence on which all stabilize at each fixed $k$.

The limiting selected set is infinite with bounded gaps.
Its centered representatives are square summable, by the
bound on every finite partial sum. They tend to zero but
are nonzero for all sufficiently large selected $k$, by
the denominator lower bound. At consecutive selections in
forward order $i,i+g$ one has
$$
 3^g h v_{i+g}^*\equiv2^{F_{i+g}-F_i}h v_i^*\pmod 1 .
$$
This relation passes to the limit for each such gap. Far
enough into the limiting tail the factors are bounded and
both scaled representatives have absolute value below $1/2$.
They must agree as real numbers. Over any finite chain in
that tail the ratio of the two endpoint magnitudes lies
between $1/2$ and $2$, since the factors telescope by (1)
before stabilization. Fixing one nonzero endpoint now
contradicts convergence to zero.

Thus all nonconstant Fourier coefficients tend to zero in
magnitude. This gives convergence to the integral for each
trigonometric polynomial, uniformly under translation.
For clarity, a continuous function is uniformly approximated
by convolution with
$m^{-1}|\sum_{j=0}^{m-1}\exp(2\pi ijt)|^2$. This nonnegative
polynomial has integral one and is $O(1/m)$ off any fixed
neighborhood of zero by geometric summation. Continuous
upper and lower bounds on an interval indicator with
arbitrarily close integrals give the assertion. The same
approximation shows that $w_i$ visits a fixed interval
with frequency its length, since the average of each
nonconstant exponential tends to zero by geometric summation.
For any interval with interior the visits have bounded gaps.
Inverse translates of its interior by nonnegative multiples
of $p$ cover the circle by the same frequency result from
every start. A finite subcover suffices.

## 4. Choosing a common difference and many starts

Fix $0<\sigma<s$. Since $c\theta+p-c=s\theta$, choose
$0<\lambda<1/100$ with
$$
             (c-2\lambda)\theta+p-c-\lambda>\sigma\theta.
 \tag{5}
$$
Use (3) with $0<u<\lambda/100$ sufficiently small for the
arc at zero, say $|\log_2 s_j|<\epsilon/2$. Use the table
on $[-4,1]$. For the first type take columns 1 and 2 and
for the second take 3 and 4. Give all paths the terminal
mark two if $w_T<\lambda$, four otherwise.

On $2\le i<T$ pair each clock-one date with its successor.
Indeed $[0,c)$ rotates onto $[p,1)$, so the pairs are
disjoint. None crosses the first cut since $w_1=p$.
If $T-1$ would pair with $T$, give $T-1$ mark two for
$w_{T-1}<\lambda$ and four otherwise. Its successor then
has phase at least $p$ and mark four. The remaining single
dates have phases in $[c,p)$. Use the following rules.

* At a complete pair starting in $[\lambda,c-\lambda)$
  choose one word $22,24,44$ privately for each path pair.
  Use the same word in its two columns. At a start in
  $[0,\lambda)$ fix $24$, and in $[c-\lambda,c)$ fix $44$.
* For $w_i\in[c,c+\lambda)$ use marks $(2,2+2z_i)$ in
  each path pair, with a common bit $z_i$ for both types
  and every choice of the private letters.
* For $w_i\in[c+\lambda,p)$ use marks $(2+2t_i,2+2t_i)$
  with a private bit $t_i$ for the pair of paths.

All these choices satisfy (2). In particular $42$ never
occurs at a clock-one step. On $[2,T]$ mark four requires
$w_i\ge\lambda$, and mark two requires $w_i\le1-\lambda$.
For example a second mark two in a complete pair requires
$w_{i-1}<c-\lambda$. Thus for mark four the ideal odd site
divided by $M$ is at least $2^\lambda(1-3u)>1$, and for
mark two it is at most $4\cdot2^{-\lambda}(1+6u)<4$.
The opposite bounds have room since $s_j$ is near one.
The earlier fixed dates have the margins of Section 2.

By Section 3 both sets of single dates have bounded gaps.
The number of private words per type is
$$
 B=3^{(c-2\lambda)n+o(n)}2^{(p-c-\lambda)n+o(n)} .
 \tag{6}
$$
Fixing the control bits $z_i$ fixes the starting difference
modulo $Q$. The private letters cancel in (4). The two
types give the same class because the difference of their
oriented differences is the signed sum in the table.
Indeed starting this sum at zero returns it to zero at
date one, and $b_i=0$ thereafter. The terminal marks agree,
so (4) and the invertible slope give signed sum zero
modulo $Q$ at the start. Explicitly, the fixed rows contribute
$8/9+16/27-128/243=232/243$ to the first type's starting
difference in (4), and $-8/9+64/81+256/243=232/243$ to the
second, with division taken modulo $Q$.

Varying the control bits adds exactly their digits of
Section 3 to the normalized difference. Both target
differences from (3) at $-4$ equal $4M2^{w_{-4}}(4u)$.
Choose the control word so the common difference class
has a representative $d$ within $uM/100$ of this target.
The interval divided by $Q$ contains an interval of fixed
positive length because $Q\asymp M$. A positive fraction
of the words work, so we may exclude the all-zero word
as their length tends to infinity.

Now fix the private letters on the paired dates arbitrarily.
For the left column $j=1$ or $3$, the private single bits
contribute their digits to (4) independently. Uniformity in
translation gives a fixed positive fraction with a starting
lift within $uM/100$ of $Z_{-4,j}$. This interval is shorter
than $Q$, so the lift is unique. Add $d$ to obtain the right
start in its required class and within $2uM/100$ of its
target. We have retained $\gg B$ private words per type.

Section 1 gives integral odd paths. At every date each lift
is within $4uM/100+O(n)$ of its target. For large $M$ this
is less than $uM/10$, so the margins above survive, as do
the order, the split and arc at zero, and a ratio strictly
between one and two for the right and left lifts. Within
each type the starting difference and the mark differences
are fixed. Therefore so is every $d_i$ within that type.
The table gives agreement between types from date one on.
The common mark difference vector has an entry two at each
control bit equal to one.

## 5. Removing coincidences

Fix a type, a column, and a date. A specified odd site
permits at most two marks there. From the lift recover
earlier ordinary marks by reducing
$2^{f_i}Y_{i+1}=3Y_i+a_i$ modulo three, since two and four
are distinct modulo three. The exceptional row is fixed.
Recover each later mark as the exact power of two dividing
the next lift. Either column determines all private choices,
so the site allows at most two private words at that position.
Each word gives at most one pair.

First exclude coincidences within a pair. At the same date
its two lifts have ratio strictly between one and two, so
cannot represent the same odd site. For $i<h$ write $Y_i$
for the left lift and $d_i$ for the right minus left lift,
fixed within the type. A coincidence requires
$$
 Y_i+e d_i=2^k(Y_h+e'd_h),\qquad
 Y_h=2^{w_h-w_i}Y_i+O(n)
$$
for $e,e'\in\{0,1\}$ and $-2\le k\le2$ integral. With
$q=h-i\le n+5$ we have
$$
 |1-2^{k+w_h-w_i}|\gg\|q\theta\|
 >\frac{2^{-53}}{\ln2}(n+5)^{-25/6}.
$$
For the first bound the exponent lies in $[-3,3]$ and
differs from $q\theta$ by an integer. For the second use
[[theory/g0_cycles/L14700_two_sided_log_bound/_index|L14700(b) at the nearest integer to $q\theta$]].
Thus each choice of the dates, columns, and $k$ confines
the integer $Y_i$ to an interval of length $O(n^{1+25/6})$.
Recovery bounds the number of words per lift. Summing over
the $O(n^2)$ choices costs only polynomially many words.

Finally each odd site occurs in $O(n)$ candidate pairs across
both types by the same recovery argument. Keeping one pair
rules out $O(n^2)$ others. Equations (5) and (6) give
$$
 B=M^{((c-2\lambda)\theta+p-c-\lambda)/\theta+o(1)} .
$$
This dominates $M^\sigma$ times any fixed polynomial in $n$.
Greedily keep $\lfloor M^\sigma\rfloor+1$ pairs of the first
type and then that many of the second, excluding all previously
used sites. This proves (b).

## 6. Upper count

The left marks at dates 1 through $n$ fix $Y_1$ modulo
$2^{\sum_{i=1}^n f_i}$ by integrality of $Y_T$ and the
odd slope of its cleared numerator. This modulus exceeds
$3^n/2\ge50M$ by (1), while $0<Y_1<16M$. A repeated left
word would repeat its first odd site. The common mark
differences also determine the right word from the left.

There are $(2-\theta)n+O(1)$ clock-one dates by (1).
Pair each with the next date except for a possible final
one. There are three possibilities $22,24,44$ on each
such pair by (2), and two at each of the
$(2\theta-3)n+O(1)$ remaining dates. Hence the count is
at most
$$
 3^{(2-\theta)n+O(1)}2^{(2\theta-3)n+O(1)}
   =O(M^{4-\theta-3/\theta}).
$$
This proves (c). The [rational log bounds](evidence/_index.md)
give the numerical enclosure of $s$.
