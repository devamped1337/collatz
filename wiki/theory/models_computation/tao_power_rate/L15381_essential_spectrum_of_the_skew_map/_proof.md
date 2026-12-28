---
name: theory/models_computation/tao_power_rate/L15381_essential_spectrum_of_the_skew_map/_proof
desc: |
  Split off the binary mass and construct approximate eigenvectors
  from distant real atoms and binary cylinders. On integers use
  two paths with the same final image. After removing the real
  coordinate, order finite matrices by the two precisions.
tags: []
sources: []
created: 2026-12-26T10:19:08Z
updated: 2026-12-26T10:19:08Z
---

# theory/models_computation/tao_power_rate/L15381_essential_spectrum_of_the_skew_map/_proof

***

We prove [[theory/models_computation/tao_power_rate/L15381_essential_spectrum_of_the_skew_map/_index|L15381]]
using the branch maps on that page. We first bound the powers
on two subquotients. To see the full disk we then need vectors
that have no norm-convergent subsequence.

## The branches and their norms

On $X_2$, the set $h_g X_2$ is the single residue class where
$v_2(Ax+c)=g$. This follows by solving for the odd quotient.
It has mass $2^{-g}$ and $h_g$ multiplies binary distances by
$2^{-g}$. Together the classes omit only $-c/A$. In particular,
for bounded scalar $m$ and a bounded test $u$, both measurable,
$$
 \int_{h_g X_2} m(x)u(h_g^{-1}x)\,dm_2(x)
 =2^{-g}\int_{X_2}m(h_g x)u(x)\,dm_2(x).
$$
This verifies the forward density convention at $p=0$ with
the stable coordinates pushed by the same branch $B_g$.

Finite point sums of mass zero are separated by pinned Lipschitz
tests. Indeed one may use a tent about any atom and subtract its
value at $o$. Also
$$
 \|\delta_P-\delta_Q\|_0=D(P,Q)
$$
by testing the distance from $Q$ after subtracting a constant.
Push by a Lipschitz map $B$ on $Y$ has norm at most
$\operatorname{Lip}_D B$ on $E_0$, by composition and subtraction
of the new value at $o$. This extends to the completion.
On the remaining generator,
$$
 (B_g)_*\delta_o=\delta_o+(\delta_{B_go}-\delta_o),\qquad
 \|\delta_{B_go}-\delta_o\|_0\le 1+|c|^\delta .
$$
Thus the $V_g$ are uniformly bounded. Since
$\sum |w_g|=M_A(\sigma)$ by geometric summation, the operator
series is holomorphic in norm for $\sigma>-1$, by uniform
convergence on compact subsets there.

## Bounding the spectrum from outside

Use the four positive numbers
$$
 \begin{aligned}
 R&=M_A(\sigma+\delta),& C&=A^{-1}M_A(\sigma),\\
 B&=A^{-1/2}M_A(\sigma+1/2),&
 J&=A^{-1/2}M_A(\sigma+\delta+1/2).
 \end{aligned}
$$
For a chronological word $v=(g_1,\ldots,g_k)$ put
$a_v=\prod_i a_{g_i}$. The product $V_{g_k}\cdots V_{g_1}$
precomposes by $h_{g_1}\circ\cdots\circ h_{g_k}$ and pushes
by $B_{g_k}\circ\cdots\circ B_{g_1}$. The two factors in the
stable distance are $A^{-k}$ and $a_v^\delta$. Binary
precomposition cannot increase either the supremum norm
or the seminorm. On the invariant space
$\mathcal B_0=C^{1/2}(X_2,E_0)$ we therefore have, for
$L=\mathcal A_p|_{\mathcal B_0}$,
$$
 \|L^k\|\le C^k+R^k.                                             \tag{5}
$$
Here we bound the maximum of the two stable factors by their
sum before summing over all words against the absolute weights.

Write $f=m\delta_o+\nu$. The scalar mass after one step is
$T_p m=\sum_g w_g\,m\circ h_g$. On constants this is
multiplication by $M_A(p)$. On the quotient by constants,
the Hölder seminorm $[m]$ is an equivalent norm, since
$\|m-m(1)\|_\infty\le[m]$. We have
$$
 [T_p m]\le B[m],\qquad
 B=\sum_g |w_g|2^{-g/2}.                                         \tag{6}
$$

Throughout the region in (1) we have $B,C<R$. Indeed set
$q=\sigma+\delta\in[0,1]$. The slopes have mean log
$\log(A/4)$ under the weights $2^{-g}$ since
$\sum g2^{-g}=2$. Convexity of the exponential gives
$$
 R=\sum_{g\ge1}2^{-g}\exp(q\log a_g)
 \ge (A/4)^q\ge3/4 .
$$
The function $M_A$ is strictly convex on $(-1,\infty)$
by its positive exponential series. Since
$\sigma+1/2\in[0,1]$,
$$
 B\le A^{-1/2}\max(1,A/3)=\sqrt A/3<3/4 .
$$
Likewise $\sigma\in[-1/2,1/2]$ gives
$$
 AC\le\max\left(\frac{\sqrt2+1}{\sqrt A},
                  \frac{\sqrt A}{2\sqrt2-1}\right)<2 .
$$
Hence $C<2/3$. Strict convexity between $M_3(0)=M_3(1)=1$
gives $R<1$ when $A=3$ and $0<q<1$. For $A=5$ the lower
bound $(5/4)^q$ exceeds one for every $q>0$.

In the coordinates $(m-m(1),m(1),\nu)$ the operator is lower
triangular with diagonal blocks the scalar quotient, $M_A(p)$,
and $L$. For $|\lambda|>R$, equations (5) and (6) invert
$\lambda I$ minus the first and third blocks by convergent
geometric series. Replacing the middle row and column by zeros
changes the operator by finite rank. The resulting three equations
are solvable in succession even at $\lambda=M_A(p)$ outside the
disk. This gives the upper essential inclusion. Before that
replacement only division by $\lambda-M_A(p)$ can introduce an
exterior pole. Its residue has rank at most one since this
division acts on one scalar. It has rank one if the pole is
exterior, since input in the middle coordinate alone gives the
scalar resolvent there. This proves the upper ordinary inclusion
and simplicity outside the disk.

## Real atoms give the outer annulus

Suppose a bounded operator $H$ has unit vectors $v_N$ with
$(H-\lambda I)v_N\to0$ and no norm-convergent subsequence.
A left inverse modulo compacts would give
$v_N=Kv_N+o(1)$ for a compact $K$, which is impossible.
We use this sufficient condition for essential spectrum twice.

First fix $t\in\mathbb R$. For $u>0$ put
$$
 e_u=u^{-\delta}(\delta_{(0,u)}-\delta_o),\qquad
 v'_N=\frac1{N^2}\sum_{i,j=0}^{N-1} u_{ij}^{-it} e_{u_{ij}},
 \qquad u_{ij}=2^{N+i}A^j.
$$
Each $e_u$ has norm one. The test $\phi(z,y)=y^{\delta+it}$
for $y>0$, extended by zero for $y\le0$, pairs to one with
$v'_N$. It has Lipschitz constant at most
$|\delta+it|/\delta$ in $D$. Integrate the derivative bound
$|\delta+it|y^{\delta-1}$ and use
$b^\delta-a^\delta\le(b-a)^\delta$ for $0\le a\le b$.
Thus $\|v'_N\|_0$ is bounded below for this $t$.

The difference between $(B_g)_*e_u$ and $a_g^\delta e_{a_gu}$
comes from translating both endpoints. Its norm is at most
$2(1+|c|^\delta)u^{-\delta}$. The weights satisfy
$u^{-it}=a_g^{it}(a_gu)^{-it}$. Multiplication by $a_g$
moves the square of indices by $(-g,1)$, changing a fraction
$O_g(1/N)$ of its terms for each fixed $g$. Consequently
$v_N=v'_N/\|v'_N\|_0$ satisfies
$$
 \|(B_g)_*v_N-a_g^{\delta+it}v_N\|_0\longrightarrow0
 \quad\text{for each }g.                                         \tag{7}
$$

Every bounded pinned Lipschitz test tends to zero on these
vectors since $u_{ij}\ge2^N$. Such tests separate $E_0$ even
after completion. Indeed clip the real and imaginary parts of
any pinned test at levels $\pm H$. The clipped tests have a
common Lipschitz bound and agree with the original on each
fixed finite support for large $H$. Approximation by finite
sums gives convergence of the pairings on $E_0$. Since the full
family of tests norms the completion, any norm limit of a
subsequence would be zero, contradicting unit norm.

Regard $v_N$ as constant in $x$. By (7), uniform boundedness
of the pushes, and $\sum |w_g|<\infty$, the residual tends to
zero at $\lambda=M_A(p+\delta+it)$. The essential spectrum
is closed by the geometric series in the quotient algebra.
These points have closure the annulus
$$
 r_-\le|\lambda|\le R,\qquad
 r_-=\frac{A^{\sigma+\delta}}{2^{1+\sigma+\delta}+1}.
$$
Indeed, fix the phase of $2^{it}$. Varying $t$ by multiples of
$2\pi/\log 2$ makes $A^{it}$ dense on the circle since
$\log_2 A$ is irrational. This follows by taking multiples of
arbitrarily small nonzero rotation steps from pigeonholing.
The denominator modulus ranges from $2^{1+\sigma+\delta}-1$
to $2^{1+\sigma+\delta}+1$ as the fixed phase varies.

## Binary cylinders fill the center

Set $u_g=w_g a_g^\delta$ and $d_g=2^{-g/2}$, so
$J=\sum |u_g|d_g$. On scalar Hölder functions define $Q$ by
$$
 (Qf)(h_g x)=\frac{\overline{u_g}}{|u_g|}\frac{d_g}{J}f(x),
 \qquad (Qf)(-c/A)=0 .
$$
Then $T_{p+\delta}Q=I$. In the norm $\|f\|_\infty+[f]$,
$$
 \|Q^j\|\le3J^{-j}\qquad(j\ge1).                                 \tag{8}
$$
In fact the supremum costs at most $J^{-j}$. In the seminorm,
extract $J^{-j}$ and remove the common prefix of two inputs
through at most $j$ letters. Its product of the $d_g$ cancels
the square root of the distance scaling. If all $j$ letters
agree the cost is at most $[f]$. Otherwise the first different
letters $g,h$ put the remaining inputs at distance
$2^{1-\min(g,h)}$, by their different valuations relative
to $-c/A$. The two coefficients now have moduli at most
$d_g,d_h$. Their sum divided by the square root of that
distance is at most two. If a path ends at the omitted point
the same argument works with its term zero and its valuation
infinite. This proves (8).

Take $f_0$ equal to $u_2$ on $h_1 X_2$, to $-u_1$ on $h_2 X_2$,
and to zero elsewhere. This locally constant function belongs
to the kernel of $T_{p+\delta}$. For $|\lambda|<J$ the function
$$
 f=\sum_{j\ge0}\lambda^j Q^j f_0
$$
is a $\lambda$-eigenfunction of $T_{p+\delta}$ by the right
inverse identity. It is nonzero since $(I-\lambda Q)f=f_0$.

Use (7) with $t=0$ and take $x\mapsto f(x)v_N$. Its residual is
$$
 \sum_g w_g\, f(h_g x)\big((B_g)_*v_N-a_g^\delta v_N\big).
$$
Each summand tends to zero in the full norm, since
$[f\circ h_g]\le d_g[f]$. The sum does too by the uniform
branch bound and absolute summability. The norms of the input
functions equal $\|f\|_\infty+[f]>0$, and evaluation where
$f$ is nonzero rules out a convergent subsequence. This proves
the essential inclusion throughout $|\lambda|<J$. Finally
$$
 J>r_-\quad\Longleftrightarrow\quad
 (\sqrt2-1)2^{1+\sigma+\delta}<2 .
$$
The power of two here is at most four since $\sigma+\delta\le1$.
The two regions overlap, proving (1).

## Sharp rate for the projection

Here $A=3$, $p=0$, and $\delta=1/2$. By the cylinder integral, $T_0$
preserves the mean of the mass. Apply $\mathcal A_0$ to the
constant function $\delta_o$. Its difference from $\delta_o$
is a constant function in $\mathcal B_0$. By (5) the successive
differences are summable since $R<1$. Their telescoping limit
is an invariant constant vector $v$ of mass one.

Write $F=f-\Pi f=m_0\delta_o+\nu_0$. The scalar mass $m_0$
has mean zero. Thus $T_0^i m_0$ has supremum at most its
seminorm, bounded by $B^i[m_0]$. The bounded map from scalar
mass to $\mathcal B_0$ in one step is
$$
 (Hm)(x)=\sum_g 2^{-g} m(h_g x)(\delta_{B_go}-\delta_o).
$$
The zero-mass part of $\mathcal A_0^k F$ is
$$
 L^k\nu_0+\sum_{i=0}^{k-1}L^{k-1-i}H T_0^i m_0 .
$$
Since $C<R$ and $B<R$, the sum of the norm bounds is
$O_c(R^k)\|F\|$ by summing $(B/R)^i$. The scalar part has the
same bound and $I-\Pi$ is bounded. For the lower bound, the
constant vectors in (7) with $t=0$ are killed by $\Pi$ and
have residual tending to zero for $\mathcal A_0-RI$.
For each fixed $k$ the residual also tends to zero for
$\mathcal A_0^k-R^k I$ by factoring the difference. This
proves (2).

## Integer atoms

Assume $c>-A$ so that $An+c>0$ at every positive odd $n$.
Set $\tau=\Re t\ge0$, $a=A/2$, and $D_0=\max(c,0)/(A-2)$.
Since $S(n)\le(An+c)/2$,
$$
 S(n)+D_0\le a(n+D_0),\qquad
 \|U_t^k e_n\|_1=(S^k(n)/n)^\tau
                 \le (1+D_0)^\tau a^{k\tau}.
$$
The column estimate bounds the operator norm on $\ell^1$,
so the geometric inverse works for $|\lambda|>a^\tau$.

Fix $0<|\lambda|<a^\tau$. Prescribe $k$ gaps equal to one
and then one gap $G$. The composition of the corresponding
$h_g$ maps $X_2$ onto a residue class containing arbitrarily
large positive odd $x_0$. Put $x_i=S^i(x_0)$ and $y=S(x_k)$.
Through $i=k$ we have
$$
 x_i=a^i\left(x_0+\frac{c}{A-2}\right)-\frac{c}{A-2}.
$$
Take $x_0$ so large that these sites are strictly increasing,
$x_k/x_0\ge a^k/2$, and the whole list lies above the supports
already used for smaller $k$. Set
$$
 b_i=(x_i/x_0)^t\lambda^{-i},\qquad v=\sum_{i=0}^k b_i e_{x_i}.
$$
Cancellation at internal sites gives
$$
 (U_t-\lambda I)v=-\lambda e_{x_0}+b_k(y/x_k)^t e_y .
$$
The norm of $v$ is at least
$2^{-\tau}(a^\tau/|\lambda|)^k$. For $\tau>0$ the final term
divided by $\|v\|_1$ has norm at most
$((A+|c|)2^{-G})^\tau$. Take $G\to\infty$ with $k$.

For $\tau=0$ a large gap alone does not reduce the last
term. Keep $y$ fixed and choose arbitrarily large $G'>G$
with $2^{G'-G}\equiv1\bmod A^{k+1}$, using the finite unit
group. Then
$$
 x'_k=(2^{G'}y-c)/A\equiv x_k\bmod A^k .
$$
It is an odd integer. Pull back by $h_1$ successively $k$
times. Each step divides the modulus of agreement by $A$
and gives an odd integer, because the old list has integral
predecessors. The resulting list has the first $k$ gaps one
and final gap $G'$ since $y$ is odd. Take $G'$ large enough
that the list is increasing and wholly above the first.
In the two residuals the coefficients at $e_y$ both have
modulus $|\lambda|^{-k}$. Subtract a unit multiple of the
second vector to cancel these terms. The two lists are
disjoint, so the combined norm is at least $2|\lambda|^{-k}$
and the residual norm at most $2|\lambda|$.

In either case the normalized vectors have disjoint supports
as $k$ increases and residuals tending to zero. This gives
the punctured open disk in the essential spectrum. Closure
includes zero and the boundary, proving (3).

## The two precision spaces

Here $A=3$, $c=1$, $s=1+p$, and $\Re s>0$. The ternary
transpose convention follows from $a_g^s=3w_g$. In fact on
binary constants the ternary marginal after one step pairs
against a test $\phi$ by pairing the original marginal against
$K_s\phi/3$. For $u\in L^1(\mathbb Z_3)$ the transformed
Haar density is given in $L^1$ by
$$
 \sum_{\substack{g\ge1\\2^g z\equiv1\bmod 3}}
 a_g^s u((2^g z-1)/3).
$$
Indeed $\psi_g$ scales Haar volume by $1/3$ and the inverse
argument is available exactly on the indicated class.
Thus the $g$th term has $L^1$ norm $|w_g|\|u\|_1$ and
the series converges absolutely in that norm.

Write $P_{b,k}$ for orthogonal projection onto precision at
most $k$ on the space at base $b=2,3$, with the same notation
on the dual. A unit vector supported on the difference at
precision $j$ in a test space has supremum at most
$b^{j/2}e^{-j^3}$, by the equal cell masses. Binary pullback
$h_g^*$ takes precision $j$ to at most $\max(0,j-g)$,
and $\psi_g^*$ takes positive precision $j$ to at most $j-1$.
Indeed the input to each test acquires respectively $g$ binary
digits or one ternary digit of agreement. Thus for $j\ge1$
the test norm after pullback is at most
$$
 b^{j/2}\exp\big((j-1)^3-j^3\big).
$$
Both pullbacks preserve constants. Summing the estimate on
$j>k$ gives $O(e^{-\eta k^2})$ for some $\eta>0$ in operator
norm on this tail, uniformly in $g$. This also proves boundedness
on the whole spaces. On the ternary dual the tail estimate
cuts the **output**, by transposition. Both operator families
are now norm holomorphic by absolute summation locally uniformly
on $\Re p>-1$.

Compress $K_s$ on both sides by $P_{3,k}$ and $\mathcal C_p$
by $P_{2,k}\otimes P_{3,k}$. Call either compression $U_k$.
For $K_s$ the input cut already forces the output cut.
For $\mathcal C_p$ cut first the binary input and the ternary
output. The error is $O_p(e^{-\eta k^2})$ by the uniform
bounds and the summable absolute weights. The binary output
now has precision at most $k$. Ternary input above $k$
pairs to zero against all output tests through $k$ since
their pullbacks still have precision at most $k$.
These are therefore the full compressions, of ranks at most
$3^k$ and $6^k$, respectively.

For either operator, singular values with index above $6^k$
are at most $\|U-U_k\|$ by restricting to $\ker U_k$. Grouping
the indices between successive powers of six proves summability
to every positive power. Also $U_{k+1}-U_k$ has trace norm at
most its operator norm times $6^{k+1}+6^k$. These bounds are
summable, proving trace norm convergence.

Order the differences for $\mathcal C_p$ by decreasing binary
degree, then increasing ternary degree. A positive binary degree
strictly decreases, while a positive ternary degree on the dual
strictly increases. Ternary degree zero can feed higher degrees
but has constant coefficient one on each branch. For $K_s$
order by decreasing ternary degree alone. Both compressed
matrices are triangular, with just one nonzero diagonal entry,
the coefficient $m$ at the constants. For $\ell\ge1$,
$$
 \operatorname{tr}(U_k^\ell)=m^\ell,\qquad
 \det(I-zU_k)=1-zm .
$$
Trace norm convergence gives the same traces for $U$ by
telescoping the powers. Thus the trace-class determinant,
given near zero by
$$
 \exp\left(-\sum_{\ell\ge1}
           z^\ell\operatorname{tr}(U^\ell)/\ell\right),
$$
is $1-zm$ there and hence everywhere. Equivalently, the finite
determinants above already give its entire extension.

One can read the spectrum directly. For $\mathcal C_p$ the
three diagonal blocks, in order, correspond to positive binary
degree, the constant pair, and binary degree zero with positive
ternary degree. The first block raised to power $\ell$ uses
only binary inputs of degree at least $\ell$, so the first step
has the tail bound at $k=\ell-1$. For the last block the output
after $\ell$ steps has ternary degree at least $\ell+1$.
Apply the dual tail bound to the last step. In either case
the other $\ell-1$ steps cost at most $\|U\|^{\ell-1}$,
so the spectral radius of that block is zero. For $K_s$
use the positive ternary test degrees first and the constants
last. The same first-step argument handles its positive block.
Successive solution as for (1) gives a simple eigenvalue at
$m\ne0$ and no other nonzero spectrum. Zero belongs since
these operators are compact on infinite-dimensional spaces.

## The boundary for the operator families

For $k\ge1$ let $\phi_k$ be the indicator of
$2^{-1}\bmod 3^k$. Evaluation at zero is bounded on $H_3^+$
by summing the test supremum estimates. We have
$$
 (K_s\phi_k)(0)=\frac{3^s 2^{-s}}{1-2^{-sP_k}},
 \qquad P_k=2\cdot3^{k-1}.
$$
Indeed $2^{-g}\equiv 2^{-1}\bmod 3^k$ precisely when
$g\equiv1\bmod P_k$. The order starts at two modulo three,
and cubing a number $1+3^j u$ with $j\ge1$, $3\nmid u$,
raises the valuation of its difference from one by exactly
one. Raising to a positive power coprime to three leaves
that valuation unchanged. This proves the order formula.
For $\mathcal C_p$ take input $1\otimes\delta_0$ and pair
the output with binary integration and the ternary test
$\phi_k$. This gives the same scalar divided by three.

For each $k$ the scalar has genuine poles at
$s=2\pi i n/(P_k\log 2)$, $n\in\mathbb Z$. Their union is
dense on $\Re s=0$. Any meromorphic operator continuation
through a point on this line would have only a discrete
set of poles nearby, while every one of these scalar poles
in that neighborhood would have to be a pole of the operator.
This proves the boundary claim in (4). The scalar determinant
itself continues by its explicit formula.
