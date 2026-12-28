---
name: theory/g1_tower/L15339_rank_in_arbitrary_plateau_windows/_proof
desc: |
  Weighted complementary minors bound a shortest relation.
  The head identity forces high rank. A first discrepancy gives
  a common center of nonsingular determinants, yielding a local
  test and a bound on runs of passing depths.
tags: []
sources: []
created: 2026-12-26T02:28:05Z
updated: 2026-12-26T05:02:01Z
---

# theory/g1_tower/L15339_rank_in_arbitrary_plateau_windows/_proof

***

Proof of [[theory/g1_tower/L15339_rank_in_arbitrary_plateau_windows/_index|rank on arbitrary plateau windows]].
Sections 1 to 4 give the lower rank bound. Sections 5 to 9
turn local determinant bounds into a restriction across depths.

## 1. The block law and permutation sums

On an odd step the value plus one is multiplied by $3/2$.
Thus, with $Y_i=U_i X_i$,
$$
 A2^{b_i}X_{i+1}=DX_i+C,\qquad AY_{i+1}=DY_i+CU_i .
$$
Since $4<g<8$ and $C+4A<2D$,
$$
 X_{i+1}>g2^{-b_i}X_i>2X_i,\qquad
 X_{i+1}+2<g2^{-b_i}(X_i+2).
$$
In particular $Y_i<(X_0+2)g^i$.

Adding an affine function to $B$ leaves the range $\Delta$
unchanged, which proves the estimate from a range about a
line. Subtracting slope $1/2$ makes the list $1/2$-Lipschitz.
For two permutations, at most $2\min(j,k-j)$ pairs of
corresponding images straddle the cut after the first $j$
positions. Summing the distance bound over cuts gives
$$
 \Delta(s,k)\le \sum_{j=1}^{k-1}\min(j,k-j)=\lfloor k^2/4\rfloor.
$$
Also $\Delta(s,k)$ increases weakly with $k$, by extending
both permutations with a fixed point.

## 2. The size of a shortest relation

Suppose the columns are dependent. Take a primitive integral
polynomial $P(z)=\sum_{i=0}^r p_i z^i$ of **least degree**
killing those $h$ shifts of $U$, so $1\le r\le m$. We do not
assume $p_0\ne0$. Write $R_r$ for the expression on the card
with the same $h$ and with $r$ in place of $m$. We show
$$
 N_c(P):=\sum_i|p_i|c^i\le(2+c)^r 2^{R_r}\qquad(c>0).
$$

Take $F=(U_{i+j})_{0\le i<r,\,0\le j\le h}$ and let the $t=h+1-r$
rows of $G$ be the coefficient rows of $z^\ell P$ for
$0\le\ell<t$. Even on its first $h$ columns $F$ has independent
rows, by minimality. The rows of $G$ span its orthogonal
complement. The largest paired shift is $(r-1)+(t-1)=h-1$.

The absolute maximal minors of $F$ equal a fixed positive
factor times the complementary absolute maximal minors of $G$.
Indeed pass to row bases $[I\mid J]$ and $[-J^\top\mid I]$
after a common column permutation and expand on the identity
columns. The maximal minors of $G$ have gcd one, since its
shifts stay independent over every prime field by primitivity.
Thus the factor is the gcd of the maximal minors of $F$.
Let $\mu,\nu$ be the least and greatest permutation sums on
the first $r$ columns. The factor is divisible by $2^\mu$,
since in any increasing selection of columns each index can
only increase. In particular it is the **lower** bound on
the factor that is needed.

Write $V$ for Euclidean row volume, the square root of the
sum of squared maximal minors, and put $W=\operatorname{diag}(2^{-j})_{j=0}^h$.
Then
$$
 V(GW^{-1})\le 2^{h(h+1)/2-\mu} V(FW),\qquad
 V(FW)\le (h+1)^{r/2}2^{\nu-r(r-1)/2}.
$$
The first inequality follows by pairing minors. For the
second use the exponents $w_{ij}=B_{i+j}-j$, which decrease
weakly along each row. On the leading square take a maximizing
assignment $i\mapsto u(i)$. Draw directed edges $u(i)\to j$
of weight $w_{ij}-w_{i,u(i)}$. No cycle has positive weight,
by optimality. Let $v_j$ be the greatest path weight ending
at $j$, allowing any start and the empty path. These maxima
exist by deleting cycles. In particular $v_j\ge0$ and
$$
 w_{ij}\le l_i+v_j,\qquad l_i=w_{i,u(i)}-v_{u(i)},\qquad
 \sum_i l_i+\sum_j v_j=\nu-r(r-1)/2.
$$
Here $v_{r-1}=0$ because any path to the last column can be
closed by an edge of nonnegative weight. Extend the $v_j$ by
zero to the right, preserving the inequalities. After division
by $2^{l_i+v_j}$ all entries have absolute value at most one.
Hadamard's inequality bounds the volume by $(h+1)^{r/2}$.
Restoring the scales costs at most the displayed power of two
on each minor. The same argument on a square of order $k$
with arbitrary exponent bounds gives determinant at most
$k^{k/2}2^{\max_\pi\sum_i w_{i,\pi(i)}}$ in absolute value,
without needing the extension to further columns.

For a polynomial $f(z)=a_*\prod(z-\zeta)$ use its Mahler
measure $M(f)=|a_*|\prod\max(1,|\zeta|)$. This is multiplicative
and at most the Euclidean norm of its coefficients. Replacing
$z-\zeta$ by $1-\bar\zeta z$ for roots outside the unit circle
preserves modulus on the circle and hence the norm by
orthogonality. The new leading coefficient has modulus $M(f)$.
In orthogonalizing row $\ell$ of $GW^{-1}$ against the previous
rows one obtains $2^\ell P(2z)$ times a monic polynomial.
Consequently
$$
 V(GW^{-1})\ge2^{t(t-1)/2}M(P(2z))^t.
$$
Combining the three bounds gives $M(P(2z))\le2^{r+R_r}$.
Expansion over the roots gives $N_c(P)\le(1+c/2)^r M(P(2z))$,
as required.

## 3. Divisibility and the terminal head

Write $E$ for the forward shift and $S_j=(P(E)Y)_j$ through
$j=h$. The block law gives
$$
 AS_{j+1}=DS_j\quad(0\le j<h),\qquad A^hU_h\mid S_0 .
$$
Indeed $U_h$ divides $S_h$ and $D$ is odd. Section 2 bounds
$|S_0|$ strictly below $(X_0+2)(g+2)^r 2^{R_r}$. The first
hypothesis on the card and $R_r\le R_m$ force $S_0=0$, hence
every $S_j=0$.

If $P(g)=0$, write $P=(Az-D)V$. Then
$S_j=C(V(E)U)_j$ on at least the first $h$ shifts, contrary
to minimality. Thus $|P(g)|\ge A^{-r}$. Solve the block law
backwards for $0\le i\le m$,
$$
 Y_{h+i}=g^{i-m}Y_N-\frac CD\sum_{\ell=i}^{m-1}g^{i-\ell}U_{h+\ell}.
$$
The second term has modulus below $(4/3)(C/D)U_N$. Apply
$P$ to this row and use $S_h=0$ to obtain
$$
 X_N<(4/3)(C/D)g^m A^r 3^r 2^{R_r}.
$$
Replacing $C/D$ by one pays for adding two to the left, since
$g^m A^r\ge D$ and $(4/3)2^d>2$. Now $g^m A^r\le D^m$.
This contradicts the second hypothesis and proves full column
rank.

## 4. Passing to the square

For a fixed list of length $l$, use all Hankel shapes of width
$k$ and height $l+1-k$. Once the kernel is nonzero, its
dimension increases by at least one on each step to the right.
The old kernel and its shift by $z$ are contained in the new
kernel and one can shift an element of largest degree. Thus
rank cannot increase after the first defect. By transpose
symmetry a decrease before the center would force such a
later increase. Rank at the center is therefore maximal.

Take just $N=2n-1$ blocks and write
$J=\Delta(0,n)+(n/2)\log(2n)$. Use the finite $u$ in the
statement. When $u\ge n-1$ the claim follows from positivity.
Otherwise put $h=n+u$, $m=n-1-u$. The first margin before
subtracting $R_m$ is at least $L(u-1)-7n$, since
$H<L(n+1)$, $a>L-3$, and $3h+4m<7n$. The second margin
is at least as large by $H_N\ge H\ge Ln$. Also
$$
 R_m\le J/(2u+2)\le L(u-1)-7n
$$
by the choice of $u$. Thus the rectangle has rank $m+1=n-u$
and the central square has at least this rank. The limiting
version follows from $J\le n^2/4+(n/2)\log(2n)$. Indeed the
quantity inside the ceiling, divided by $n/\sqrt d$, is at
most $1/\sqrt{8\alpha}+o(1)$ when both parameters tend to
infinity. No size assumption on $n/\sqrt d$ is needed.

### Expanding the blocks

For $0\le i<2n-1$ and $0\le s<d$ the odd departure at
index $di+s$ has time $ai+B_i+s$. Thus the list $G$ repeats
each $R_i$ exactly $d$ times. The $n$ by $n$ square on $R$
has the same rank $r$ as that on $U$ by row and column
scaling. Its matrix of adjacent column differences has rank
between $r-1$ and $r$, since one column suffices to recover
the rest from these differences.

Consider width $d(n-1)+1+c$ and height $dn-c$ with
$0\le c<d$. These include the central shapes. In descending
order subtract each column's predecessor unless its index
is divisible by $d$. A changed column of residue $s>0$
is now supported only at rows of residue $d-s$. Group rows
and columns by residue, with residue zero first. The upper
left block is the $n$ by $n$ square on $R$. In the first
column group every other row group copies its initial rows.
Subtract the matching rows of group zero to clear those
copies, leaving every changed column unchanged.

For $s>c$ the block in row group $d-s$, column group $s$
has $n$ rows and $n-1$ columns and is exactly the adjacent
difference matrix. For $1\le s\le c$ it is its transpose.
All other blocks vanish apart from the upper left square.
This gives the sum of ranks, also when $n=1$, with empty
blocks of rank zero. For all other shapes use the kernel
growth and transposition at the start of this section. Up
to the first defect rank equals width, and then stays at
the central value through the center. This proves the
formula and its consequence from $r\ge n-u$.

For the scaled sites use $\rho=3/2$ and write $A_0$ for
the square on $R$ and $B_0$ for its column differences.
Within the blocks
$$
 Z_{di+s}=\rho^sY_i^*-R_i,\quad
 2Z_{j+1}-3Z_j=G_j,\quad
 Y_{i+1}^*-\rho^dY_i^*=R_{i+1}-R_i .
$$
The last identity follows by the block law. The middle one
holds through the last departure. Extra halvings at an even
terminal cancel against the extra power of two. By the last
identity the square on $Y^*$ has the same column space as
$B_0$ together with the column $y=(Y_i^*)_{0\le i<n}$.

Use width $d(n-1)+2+c$ and height $dn-c$ for $0\le c\le d-2$.
These again include the central shapes. Keep column zero and
replace the others in descending order by twice the column
minus three times its predecessor. This gives the $G$ matrix
above beside a column of $Z$. Apply the same operations to
the $G$ matrix, including the row operations on the extra
column. In row group zero this column is $y-(R_i)_{i<n}$.
For residue $s>0$ it is $(\rho^s-1)y$, shortened to length
$n-1$ if necessary.

If $y$ belongs to the column space of $B_0$, the top block
lies in the column space of $A_0$. A shortened $y$ belongs
to the column space of $B_0^\top$, since the first $n-1$
rows of $B_0$ are the first $n-1$ columns of its transpose.
Thus the extra column adds nothing. Otherwise it adds one
by any full row group of nonzero residue, of which at least
one remains. The increase is exactly $r''-r'$. The same
shape argument as before finishes the proof.

### One more in the lower bound

Take $n=\lfloor H/L\rfloor$. If $r>n-u$ the bound for $G$
already suffices. Suppose $r=n-u>0$ and the rank does not
increase on passing to $Z$. Then $y$ belongs to the column
space of $B_0$, hence of $A_0$. Removing the geometric
scaling gives $(U_i(X_i+1))_{i<n}$ in the column space of
the square on $U$. Subtract its first column. Thus
$(Y_i)_{i<n}=(U_i X_i)_{i<n}$ belongs to that same space.

With $N=2n-1$, $m=r$ and $h=N-m\ge n$, there is a nonzero
relation of degree at most $m$ on the $h$ rows by central
maximality. Take $P$ of least degree there. Padded to length
$n$, it kills every column of the square on $U$. Thus it
gives $S_0=0$ directly in Section 3. That proof now requires
only the terminal inequality, including when $\deg P<m$.
Here
$$
 R_m\le J/(2u)\le\sqrt{LJ/2}\le L(u-1)-7n.
$$
Since $H_N\ge Ln$ and $m=n-u$, the terminal inequality
holds, a contradiction. Hence in this case $Z$ gains one
and in every case the central rank is at least $dn-du-d+2$.

## 5. A determinant at a chosen start

For $s+2k\le N$, $k\ge1$, put
$$
 J(s,k)=\det(Y_{s+i+j})_{0\le i,j\le k}.
$$
We claim that $J(s,k)\ne0$ requires
$$
 H_s>(a-\log g)k+B_{s+k}-B_s-\Delta(s,k)
      -(k/2)\log k-\log(1/(1-2/g)).                         \tag{1}
$$
Reset the origin to $s$, dividing both $Y,U$ by $U_s$.
Use columns $V_j,W_j$ of length $k+1$ of the local $Y,U$
respectively starting at $j$. Put $Z=\det[V_0,W_0,\ldots,W_{k-1}]$.
Then $C^k Z=A^k\det[V_0,\ldots,V_k]$ by the block law.
Replacing $V_0$ by $V_k$ in $Z$ multiplies it by $g^k$.
The new column is divisible by the local $U_k$ and all its
cofactors by $2^\mu$, where $\mu$ is the minimum permutation
sum in the leading $k$-square of the local $U$. Since $D$
is odd, $A^k U_k 2^\mu$ divides $Z$.

Omitting row $i$ in those cofactors moves $k-i$ of the first
$k$ row indices up by one. The maximum permutation sum rises
by at most $k-i$. The square estimate in Section 2 and expansion
on the first column give, in local notation,
$$
 |Z|<(X_0+2)k^{k/2}2^{\mu+\Delta(0,k)}\sum_{i=0}^k g^i2^{k-i}.
$$
Bound the sum by $g^k/(1-2/g)$, use divisibility and restore
the original origin to get (1).

## 6. Many radii with the same center

Let $1\le m\le K$, $2K+1\le N$. Suppose the rectangle of $U$
on the first $N-K$ terms has full column rank at width $m+1$.
Then one of the following holds.

* Some $J(0,k)$ with $m\le k\le K$ is nonzero.
* There is a center $K<c\le N-K$ where **all** $J(c-k,k)$
  with $m\le k\le K$ are nonzero.

Suppose the first alternative fails. Choose the greatest
$r\le m$ for which the leading square of $Y$ of order $r$
is nonsingular. It exists since $Y_0>0$. Solve for the unique
monic degree $r$ polynomial $P$ fitting the first $r$ shifts.
Its forward extension $y$ from the first $r$ terms agrees
through index $2r-1$. If it agreed through $N-K$ then
$(AE-D)y/C$ would agree with the first $N-K$ terms of $U$
and satisfy $P$, contradicting the assumed rank. Let $T_*$ be
the first discrepancy, $2r\le T_*\le N-K$.

Here is the determinant calculation. If a list first differs
from an order $b$ monic extension at index $t\ge2b$ and the
leading $b$-square is nonsingular, its leading square of
order $t-b+1$ is nonsingular whenever available. In descending
order replace each column from the last through column $b$
by the recurrence combination ending there. The upper right
block vanishes. The lower right block is anti-triangular
with the first discrepancy on its antidiagonal. This proves
the calculation.

In particular $T_*-r>K$. Otherwise the order $T_*-r+1$
is available, exceeds $r$ and violates either maximality
of $r$ or failure of the first alternative. Factor
$P=z^\ell P_*$ with $P_*(0)\ne0$ and put $R=r-\ell$.
On the extension from index $\ell$ onwards the rule $P_*$
is reversible and minimal. A shorter rule there could be
multiplied by $z^\ell$, contradicting the leading nonsingular
$r$-square. The case $R=0$ would make $y_r=0$, impossible.
At every start $s\ge\ell$ the extension has nonsingular
leading $R$-square. A shorter relation on its first $R$
shifts would propagate forwards and backwards using $P_*$.

Take $c=T_*-R$. For $m\le k\le K$ the start $c-k$ is at
least $\ell+1$. The first local discrepancy is at $k+R\ge2R$.
The calculation above therefore gives $J(c-k,k)\ne0$ and
$c+k\le N$ supplies every required entry. This proves the
alternative even for a rule with initial zero coefficients.

## 7. Changes of depth

Suppose now that a fixed seed follows the stated schedule.
At a given depth write $\Lambda=M\log g-B_M$, so
$M<\Lambda<3M$. The earlier depths use $M-1$ blocks in all.
Section 1 gives $M-1\le H\le 3M+O(1)$, where the bounded
term can depend on the seed. We first prove that at every
sufficiently large good depth, with absolute $\eta>0$,
$$
 H\ge \big(1+\eta(\log d)/d\big)\Lambda.                     \tag{2}
$$

Use the first $M-K$ terms of $U$ and put
$m=\lfloor(H+\Lambda-4K)/(L+4)\rfloor$. For large $d$ we have
$k_0\le m\le4M/d$, $h=M-K-m\sim M$ and $R_m=o(m)$ even
with the universal bound on $\Delta$. The first rank
inequality follows from $ah\sim LM$. For the second,
growth gives $H_{M-K}\ge H+\Lambda-3K-O(1)$, using
$\log X_0\ge H-\log 3$. Thus the rectangle has full rank.

The second alternative of Section 6 is impossible. At its
center take the radius in the second local test. Inequality
(1) would give
$$
 H_{c-k}>(\alpha-3/2-o(1))dk>6M+O(1),
$$
since $80(\alpha-3/2)>6$. Yet $H_{c-k}\le H+3M$.
Some $m\le k\le K$ therefore gives a nonzero determinant at
the entry. There $\log k\le d-\log d+O(1)$ and the first
local test applies. Inequality (1) now gives
$$
 \begin{aligned}
 H&>\big(L/2+(\log d)/4-O(1)\big)m-O(1)\\
  &\ge (H+\Lambda)/2
    +\frac{(H+\Lambda)\log d}{4\alpha d}-O(M/d).
 \end{aligned}
$$
The floor costs $O(d)=o(M/d)$. This proves (2).

For clarity denote the normalized entry height at depth $d$
by $h_d=H/M$. Write $\lambda_d=\Lambda/M$ and $f_d=\{\alpha d\}$
for the fractional part. The upper growth bound, valid also
between successive depths, gives
$$
 h_{d+1}\le(h_d+\lambda_d)/2,\qquad
 1+f_d\le\lambda_d\le2+f_d .
$$
At good depths (2) gives $h_d\ge\lambda_d$ and a decrease
$h_d-h_{d+1}\ge c_1(\log d)/d$ with absolute $c_1>0$.

## 8. An elementary rotation estimate

We use the following two-sided bound, also useful for
comparing record levels. For integers $d\ge1$ and $h$,
$$
 |\alpha d-h|\gg d^{-\nu},\qquad \nu=91/20.                  \tag{3}
$$
Here the constant is absolute. We give details to specify
the input. The polynomial and denominator idea are adapted
from [[theory/g0_cycles/L13505_cycle_spread_five_halves/_proof|L13505]]. No numerical threshold is needed.
Use natural logarithms in this section only. It suffices to
consider large $d$ and $19/12<h/d<2$ by $3^{12}>2^{19}$.
Set $u=2h-3d$, $w=2d-h$. Then $d/6<u<d$, $0<w<d$, and
$$
 L'=h\ln 2-d\ln 3=u\ln(4/3)-w\ln(9/8).
$$
For odd positive $m$ write
$$
 s=(x-35)^2,\quad v=x(70-x),\quad
 P=s(s-25)(s-49),\quad f=P/v^2,\quad R=f^m/v.
$$
Integrate $R$ on $[35,40]$ and $[40,42]$ to get
$J_1>0>J_2$. Let $r$ be its residue at zero. With
$D_k=\operatorname{lcm}(1,\ldots,k)$ and $C=70\cdot2^mD_{2m}$,
$$
 CrL'-C(uJ_1-wJ_2)\in\mathbb Z .                              \tag{4}
$$

Indeed polynomial division gives an integer polynomial of
degree $2m-2$. By symmetry the remaining terms are
$r_i(x^{-i}+(70-x)^{-i})$ for $1\le i\le2m+1$.
At $x=840t$ the series of $P^m/(70-x)^{2m+1}$ is
$840^{2m}/(70\cdot2^m)$ times an integral series. The
constant factors $1225,1200,1176$ each divide $70\cdot840$
and $840^2$, their product is $(70\cdot840)^2/2$, and
the denominator after normalization is $(1-12t)^{2m+1}$.
Taking coefficient $2m+1-i$ gives
$70\cdot2^m r_i/840^{i-1}\in\mathbb Z$. All endpoints
and their reflections divide 840. Thus $C$ clears the
integrals for $i>1$ and for the polynomial. The first-order
pair gives the stated logarithms, with $r_1=r$.

For the size of $C$, take the combination of
$\ln(\lfloor k/b\rfloor!)$ with $b=1,2,3,5,30$ and signs
$+,-,-,-,+$. The weight on $\ln p$ for each power $p^j$
in the factorials is
$$
 t-\lfloor t/2\rfloor-\lfloor t/3\rfloor-\lfloor t/5\rfloor
    +\lfloor t/30\rfloor,\qquad t=\lfloor k/p^j\rfloor .
$$
It is periodic modulo 30, nonnegative, and one at $1$ through
$5$. Hence the combination dominates
$\ln D_k-\ln D_{\lfloor k/6\rfloor}$, with $D_0=1$.
Integral comparison for the factorials gives
$c k+O(\ln(2k))$ with
$c=(\ln 2)/2+(\ln 3)/3+(\ln 5)/5-(\ln 30)/30$.
Iteration gives $\ln D_k\le(6/5)ck+O(\ln^2(2k))$.
Since
$$
 (2\exp(12c/5))^{25}=2^{55}3^{20}5^{12}/30^2<(913/50)^{25},
$$
we have $C\le70(913/50)^m$ eventually.

On $|x|=25$ each linear factor $x-z$ in $P$, alone or
divided by $70-x$, is largest in modulus at $x=-25$.
For the ratio the derivative of the squared modulus in the
cosine has the sign of $(z-70)(z-625/70)<0$. Thus
$|f|\le f(-25)<8192$. Averaging $xR$ on that circle gives
$|r|\le8192^m$. On $0\le s\le49$ we have $|f|<1/251$,
and on $10.24\le s\le10.89$ we have $f>1/253$. These two
bounds use just the endpoints of each hundredth
$[l,t]$ in the respective intervals. Check
$$
 251t\max(|25-l|,|25-t|)(49-l)<(1225-t)^2,\qquad
 253l(25-t)(49-t)>(1225-l)^2
$$
using the second test only on the smaller interval.
Consequently $|J_1|+|J_2|\le(7/1176)251^{-m}$ and
$J_1>253^{-m}/12250$, by taking $38.2\le x\le38.3$
and using $v\le1225$.

Take the least positive odd $m$ with $\sigma^m\ge d$,
$\sigma=251\cdot50/913$. Then
$0<C(uJ_1-wJ_2)\le5/12$. Even if the integer in (4)
is zero we have $|CrL'|\ge C(uJ_1-wJ_2)$. Therefore
$|L'|\gg d(8192\cdot253)^{-m}$. Use
$(8192\cdot253)^{20}<\sigma^{111}$ and
$m<2+\ln d/\ln\sigma$ to get (3). Irrationality handles
bounded $d$.

## 9. Counting failed depths

Return to binary logs. Write $Z=Q/\log Q$ on the inclusive
integer interval $[Q,2Q]$. In any run of good depths the
height decreases at rate at least $c_2/Z$. Put
$z_d=(h_d-2)_+$. This is nonincreasing on the run and
$z_{d+1}\le(z_d+f_d)/2$.

For large $q$ and every reduced $p/q$ with $|\alpha-p/q|\le1/q^2$,
in **every** block of $q$ consecutive depths the phases
$f_d$ are a translated grid of spacing $1/q$, up to
errors of at most $1/q$ on the circle. At a block starting at $d_0$
use the grid $f_{d_0}+ip/q\bmod1$ for $0\le i<q$. In particular one phase exceeds
$1-3/q$ and at least $j$ phases are at most $(j+2)/q$
for $1\le j\le q-2$. This follows by taking grid points in
$[1-2/q,1-1/q]$ and $[1/q,(j+1)/q]$ respectively, with
strictness at the upper end by irrationality. On a good
block the small phases give
$$
 z_{\rm out}\le2^{-j}z_{\rm in}+(j+2)/q.                     \tag{5}
$$
Also a last full block requires $h_d\ge2-3/q$ somewhere
in it by $h_d\ge\lambda_d$.

Set $x=Z^{1/(1+\nu)}$. Pigeonhole the first
$\lfloor x^\nu\rfloor+1$ phases starting at zero into
$\lfloor x^\nu\rfloor$ intervals. After reducing, get
$1\le q\le x^\nu$ with $|q\alpha-p|\ll x^{-\nu}$ and
$|\alpha-p/q|\le1/q^2$. By (3), $q\gg x$.
In a run of good depths it takes $O(x^\nu)$ steps to reach
$z_d=O(1/x)$ unless the run ends sooner. Indeed if
$q\le x^\nu/\log x$, use $j=1$ on $\lceil2\log x\rceil$
full blocks in (5), starting from $z_d\le2$. Otherwise
use $j=\lceil2\log x\rceil$ in one block, since then
$j/q=O(1/x)$. Reserve a last full block for the high phase.
The minimum decrease of $h_d$ persists even when $z_d=0$,
so monotonicity and this decrease leave at most
$O(Z/x)=O(x^\nu)$ steps in between. Including incomplete
blocks, this bounds the entire run. Cutting at failed
depths proves the first count.

For the larger subsequence bound take arbitrarily large
such denominators $q$ and put $J(t)=1+\log^*t$. Choose
$Q=\lceil q^2 J(q)\log q\rceil$. At block boundaries write
$y=q z_d$ and choose $j=\lceil\log(2+y)\rceil$ in (5).
This gives $y_{\rm out}\le\log(2+y_{\rm in})+4$.
Starting from $y\le2q$, after $O(J(q))$ blocks we have
$y=O(1)$. For example, for a sufficiently large constant
$A$, $\log(2+t+A)+4\le\log t+A$ for $t\ge2$. Iterate
starting from $t=2q$. Now the final high phase leaves at
most $O(Z/q)$ intervening steps. Each run thus has length
$O(qJ(q))$. Splitting at failures gives at least a constant
times $q\log q\gg\sqrt{Q\log Q/J(Q)}$ failures.
