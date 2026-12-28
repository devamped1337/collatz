---
name: theory/g0_cycles/L16121_short_windows_on_odd_paths/_proof
desc: |
  Encode all band positions at once, compute a third moment of
  integer differences on two short words, and separate partial
  phase sums by a fixed-dimensional Subspace Theorem.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g0_cycles/L16121_short_windows_on_odd_paths/_proof

***

Proof of [[theory/g0_cycles/L16121_short_windows_on_odd_paths/_index|L16121]].
Use the rational Subspace Theorem stated in Section 3 and the
[finite certificate](evidence/_index.md) in Section 2. The
irrationality exponent hypothesis enters only in Section 5.

## 1. Coding the first visit in a window

Use binary logarithms unless a base is indicated. Put
$\theta=\log_2 3$, $c=2-\theta$, $L=\lceil1.51\log_3 V\rceil$,
and $D=\lfloor L/4000\rfloor$. For every qualifying window
and every witnessing $X$, retain the portion from the first to
the last site in the band, writing it as $y_0,\ldots,y_n$.
Thus $L-1-2D\le n\le L-1$. We count the possible $y_0$.
Those with $X<V^{1/3}$ need only $O(V^{1/3})$ integers.
Otherwise $y_i\ge X2^{-D-1}\ge V^{0.32}$ for large $V$.
Indeed each date has an inside date at most $D+1$ places
ahead, and the map increases a site by a factor at most two.

Write $g_i=v_2(3y_i+1)$, $G_i=\sum_{j<i}g_j$,
$\delta=V^{-1/4}$, and $\alpha=\log_2(y_0/X)$. Define
$$
 p_i+f_i=\alpha+i\theta+\delta,\quad p_i\in\mathbb Z,\quad
 0\le f_i<1,\qquad m_i=p_{i+1}-p_i.
$$
In particular $m_i=1$ at $f_i<c$ and is two otherwise.
Set $b_i=2+G_i-p_i$, $Y_i=2^{b_i}y_i$. Then
$$
 Y_i=4X\,2^{f_i-\delta+\eta_i},\qquad
 \eta_i=\sum_{j<i}\log_2(1+1/(3y_j))=o(\delta),
$$
$$
 2^{m_i}Y_{i+1}=3Y_i+2^{b_i},\qquad
 b_{i+1}-b_i=g_i-m_i\ge1-m_i.
 \tag{1}
$$
Inside the band $1/2<Y_i/y_i<8$, so $b_i\in\{0,1,2\}$.
An inside zero requires $f_i\le\log_2(4/3)+\delta=c+\delta$.

Record $n$, the floors $p_i$ through $n+1$, and membership of
$f_i$ in the closed arc $[c,c+\delta]$. There are $O(L^2)$
possibilities, counting endpoints separately, by cutting
$0\le\alpha\le\log_2(16/3)$ at the $O(L)$ boundaries for each
$n$. Only $o(L)$ indices meet the short arc, uniformly. Indeed
every nonconstant Fourier mode has bounded partial sums under
the irrational rotation by $\theta$, uniformly in the initial
phase, by the geometric sum. Approximation by trigonometric
polynomials and continuous bounds on interval indicators give
uniform frequencies on each fixed arc. Majorize the shrinking
arc by arbitrarily short fixed arcs.

Record the mask of outside dates, all outside levels, and the
inside levels on the short arc. A run of $r$ outside dates
has first level at least $-1$ and last at most three by (1).
Starting with a fictitious previous level zero, the $r$ successive
increments plus one are nonnegative with sum at most $r+3$.
This gives at most $\binom{2r+3}r\le8^r$ strings, directly for
$r=1,2$ and by the binomial sum thereafter. The mask costs at
most $2^{L H_2(1/4000)}$ by the binomial theorem, weighting
each subset by the Bernoulli probability at $1/4000$.
Binary entropy satisfies $H_2(t)\le t\log_2(e/t)$. Hence there
are at most $2^{17L/4000+o(L)}$ records.

Clamp $b_i$ to $[0,2]$, then change zeros to ones where
$m_i=2$. The resulting letters $h_i$ satisfy
$$
 m_i-1\le h_i\le2,\qquad h_{i+1}\ge h_i+1-m_i.
 \tag{2}
$$
Clamping preserves the increment bound. A raised source
requires only a nonnegative successor. Each difference
$2^{b_i}-2^{h_i}$ is fixed by the record, including at outside
dates with negative levels.

Let $A_i=p_i-p_0$. Subtract (1) for two paths in the same
record after iterating it. The endpoints $Y_0,Y_n$ are integers,
so modulo $2^{A_n}$ one gets
$$
 3^n\Delta Y_0+\sum_{i<n}3^{n-1-i}2^{A_i}\Delta(2^{h_i})
 \equiv0.
 \tag{3}
$$
In particular the record and $h_0,\ldots,h_{n-1}$ determine
$Y_0$ since $0<Y_0<8V$ and $2^{A_n}\asymp3^n>16V$ for large
$V$. Its odd part is $y_0$.

## 2. A third moment of difference counts

For an interval of indices $I=[a,b)$ take all words satisfying
(2) internally. Count with multiplicity the integers
$$
 C_I=\sum_{a\le i<b}3^{b-1-i}2^{p_i-p_a+h_i}.
$$
Let $H_I(d)$ count ordered pairs of words whose values differ
by $d$, and write $B_I=\sum_d H_I(d)^3$. We show uniformly
as $|I|\to\infty$ that
$$
 \log_2 B_I\le(4\theta\cdot0.4893+o(1))|I|.
 \tag{4}
$$

Put $p=\theta-1$, $a_*=2p-1$. In the rotation coding, start a
tile at the second of two successive twos, when $c\le f_i<p$.
The next phase $x=f_i-c$ belongs to $[0,a_*)$. A pair $1,2$
increases this phase by $a_*$ while the phase before the pair
is below $c$. It reaches $[c,p)$ after three pairs for
$x<c-2a_*$ and after two otherwise. Here $2a_*<c<3a_*$.
Thus the tiles are $2(12)^r$, $r=2,3$. The first tile start
occurs within bounded time, since a one must be followed by
a two and each pair $1,2$ adds $a_*$ until the next double
two. The frequencies per site of the two tile starts are
$3a_*-c=7\theta-11$ and $c-2a_*=8-5\theta$, respectively.
Use the uniform frequencies of Section 1. At every join the
last and first steps are both twos, so (2) imposes no extra
restriction there.

For the middle string of complete tiles count triples of pairs
having equal differences. For each pair write its difference
on a concatenation $P Q$ as
$3^{|Q|}d(P)+2^{E(P)}d(Q)$, with $E(P)$ the sum of its steps.
Read the tiles from right to left. A state $(u,v)$ demands
that the second and third differences on the remaining prefix
minus the first be $-2^{E(\text{prefix})}(u,v)$. Start at
$(0,0)$. On a tile of length $l=2r+1$ with $E=3r+2$ and
differences $d_1,d_2,d_3$, pass to
$$
 (u',v')=\frac{2^E(u,v)+(d_2-d_1,d_3-d_1)}{3^l}
 \tag{5}
$$
when integral. This is necessary by coprimality and sufficient
with the new demand. The empty prefix requires state zero.

For each prefix the number of completions at any state is at
most its number at zero. This follows from Hölder's inequality
on three translates of $H_{\text{prefix}}$. It also shows
that the bounded partial tiles at the ends cost a bounded
factor. Fix all six words on the ends. Each required difference
of two middle differences is then fixed, or impossible, and
the same Hölder bound applies.

Sort $0,u,v$ and take the two successive gaps in increasing
order. Permuting the three pairs and reversing all pairs show
that these gaps determine completion counts. Keep the 25 gap
pairs $(i,j)$ with $0\le i\le j$, $i+j\le8$, and replace
destinations of larger span by zero. This substitution only
increases the upper bound by the preceding Hölder inequality.
Use the representative $(u,v)=(i,i+j)$ in (5). Give each
transition weight $\prod_{s=1}^3 H_{\text{tile}}(d_s)$ and
sum the weights to form matrices $M_l$ with source rows.
The [integer computation](evidence/_index.md) checks the same
positive integer column $w$ against both matrices,
$$
 M_5 w\le49631w,\qquad M_7 w\le3130723w.
$$
The empty-prefix column is bounded by $w$, and the matrices
are nonnegative. Appending one tile multiplies a bound on the
column by its matrix. The two binary log prices are less than
$15.60$ and $21.58$. With $1.58496<\theta<1.58497$,
$$
 (7\theta-11)15.60+(8-5\theta)21.58
 < 4\theta\cdot0.4893.
$$
This proves (4).

## 3. Separation for a fixed number of pieces

Fix a large integer $J$. Use $6J+2$ consecutive pieces of
length $l=\lfloor n/(6J+2)\rfloor$. Freeze the letters on the
first and last pieces and on the remainder at cost
$2^{O(n/J+J)}$. Put alternate interior pieces in two lists,
each of size $3J$. Assign to piece $I=[a,b)$ the phase
$$
 \phi_I(w)=2^{A_a}(3^{-b}\bmod 2^{A_n})w/2^{A_n}\pmod1.
$$
By (3) all sums of the phases at $w=C_I$ lie in a single arc
of length $1/M$, where $M=2^{A_n}/(8V)$. In fact the sum plus
$Y_0/2^{A_n}$ is constant modulo one. The floor formula gives
$0<C_I\le8l\,3^l$, and
$$
 \log_3 M=n-\log_3 V+O(1)>(1/3+0.003)n
$$
for large $V$, by the lower bound on $n$.

Choose $1\le d\le2J$ pieces $[a_i,b_i)$ from one list in
order. We claim that for nonzero integers $|w_i|\le32l\,3^l$
the distance of $\sum_i\phi_{I_i}(w_i)$ to an integer is
greater than $2/M$ for all large $V$. Suppose otherwise. Set
$$
 T=2^{A_n-A_{a_1}},\quad P_i=2^{A_{a_i}-A_{a_1}},\quad
 D'=3^{b_d},\quad Q_i=3^{b_d-b_i}.
$$
Clearing the congruence gives integers $u,v$ with
$$
 D'u=Tv+\sum_i P_iQ_iw_i,\qquad |u|\le2T/M.
$$
Take $x_0=D'u$, $x_1=Tv$, $x_{i+1}=P_iQ_iw_i$ for $i<d$,
and $y=x_0-\sum_{j=1}^d x_j=P_dw_d$. The vector $x$ is
nonzero and its max norm is at most $3^{O(n)}$.

Use the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]].
For fixed independent systems of rational forms at each of
finitely many places including infinity, in dimension at least
two, nonzero integer vectors with product of local absolute
values of the forms at most the max norm to a fixed negative
power lie in finitely many proper rational subspaces.
Normalize $|p|_p=1/p$. In dimension $d+1$ take
$(x_0,x_2,\ldots,x_d,y)$ at infinity,
$(x_1,x_2,\ldots,x_d,y)$ at two, and all coordinates at three.
Each is a basis. The powers of three cancel against the factors
at three, and the powers $P_i$ against those at two. The product
is at most
$$
 \frac{|u|}{T}\prod_i|w_i|
 \le\frac{2(32l\,3^l)^{2J}}M\le3^{-0.002n}.
$$
Since $J$ is fixed this meets the theorem with a fixed exponent.
One fixed nonzero integral linear relation among the $x_j$
must recur on a subsequence, taking $d$ fixed.

Put $b_0=0$. If $x_1$ has nonzero coefficient, substitute
$x_1=x_0-x_2-\cdots-x_d-y$ and reduce modulo
$3^{b_d-b_{d-1}}$. A fixed nonzero multiple of $w_d$ must be
divisible by this power, since $P_d$ is a unit there. Each
$b_i-b_{i-1}\ge2l$, contradicting the size bound. If $x_1$
is absent and $x_{j+1}$ occurs for a last $1\le j<d$, divide
by $Q_j$ and use the modulus $3^{b_j-b_{j-1}}$ in the same
way. The only remaining possibility is $x_0=0$. The original
equation then forces $P_2\mid w_1$, or $T\mid w_1$ for $d=1$.
The divisor is at least $3^{2l}/2$ because the final piece
was frozen. This too is impossible and proves separation.

## 4. Counting the two lists

Enlarge each list to all choices of its internal piece words.
Group its sums by $\lceil M\rceil$ equal bins on the circle.
For a bin in either list there are boundedly many partner
bins compatible with the target arc. By Cauchy–Schwarz the
number of compatible pairs is bounded by a constant times
the geometric mean of the two sums of squared bin counts.

For one list the latter sum is at most
$\sum_{d\in\mathcal D}\prod_i H_{I_i}(d_i)$, where $\mathcal D$
consists of vectors of attainable differences with phase sum
within $1/M$ of zero. Split the $3J$ indices into three groups
of $J$. Projection of $\mathcal D$ to any one group is injective.
Otherwise subtraction and deletion of zero terms contradict
Section 3 on the other two groups. Applying Hölder with exponent
three to the three group products bounds the sum by
$\prod_i B_{I_i}^{1/3}$. Indeed each sum of cubed group products
can be enlarged to all difference choices on that group.

By (4), restoring the frozen letters, the log count per record
is at most
$$
 (2/3)\theta\cdot0.4893\,n+O(n/J+J)+o(n).
$$
The constant on the freezing cost is absolute. Take the limsup
with $J$ fixed and then let $J$ increase. Including the records,
the exponent in $V$ is at most
$$
 1.51\left(\frac{2\cdot0.4893}{3}
             +\frac{17}{4000\cdot1.58496}\right)<0.497.
$$
Together with the small $X$ case this gives the claimed set
of first inside sites. At a fixed delay $0,\ldots,D$ qualifying
windows in a distinct path hit different sites. The same holds
for starts in a single lap of a least cycle, by circular
translation. Summing the bound over delays gives the window count.

## 5. Consequences for cycles

Write $K$ for the least period, $z$ for the minimum, and
$a/q$ for the mean of the valuations in lowest terms.
For spread at most $16/3$ use $V=X=z$. If $K\ge L$, every
date in a lap is itself a first inside site, so $K\ll z^{0.497}$.
If $K<L$, the same estimate follows from $L=O(\log z)$.
Finitely many cycles have bounded minimum by determinism.

Taking $V=q^{2.01}$, we have $L\le q\le K$ for large $q$.
The window count over a lap bounds the number in any $q$
consecutive starting dates by $O(q^{0.999})$, since
$2.01\cdot0.497=0.99897$. This assertion needs no spread
hypothesis.

Finally, multiply the cycle equations to get
$$
 0<a/q-\theta
 =\frac1K\sum_y\log_2(1+1/(3y))
 <\frac1{3z\ln2}.
$$
Along distinct cycles $z$ tends to infinity, so $q$ does too
by irrationality. On cycles of the indicated spread,
$q\le K\ll z^{0.497}$, whence
$0<a/q-\theta\ll q^{-1000/497}$. Infinitely many such cycles
would force irrationality exponent at least $1000/497$ by
taking any smaller power. This proves the conditional assertion.
