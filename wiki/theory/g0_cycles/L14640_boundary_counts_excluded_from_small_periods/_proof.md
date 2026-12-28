---
name: theory/g0_cycles/L14640_boundary_counts_excluded_from_small_periods/_proof
desc: |
  A q-block of the rotation by K/A meets each arc of J within three of
  its share, so k_i stays near i K/A. With the least element below
  (2^53/3) K^(31/6) every element has a short binary length, and two
  phases with one window would coincide. A finite criterion per row,
  doubled across dyadic brackets, gives the table.
tags: []
sources: []
created: 2026-12-24T10:01:13Z
updated: 2026-12-26T04:14:58Z
---

# theory/g0_cycles/L14640_boundary_counts_excluded_from_small_periods/_proof

***

For [[theory/g0_cycles/L14640_boundary_counts_excluded_from_small_periods/_index|L14640]]
the proof reruns the window argument of
[[theory/g0_cycles/L2986_fixed_boundary_cycle_exclusion/_proof|L2986]]
with two sharper inputs, and writes out the discrepancy step that L2986
takes from
[[theory/g0_cycles/L2977_rotation_discrepancy_cycle_exclusion/_index|L2977]].
The [exact checks](evidence/main.py) decide the finite criterion of
section 5 for each row.

## 1. Setting and inputs

Let $x_0,\dots,x_{A-1}$ be a cycle of $T$ other than $\{1,2\}$ in orbit
order, with least period $A$, $K$ odd elements and $\gcd(A,K)=1$.
Indices are taken modulo $A$. Let $b_i\in\{0,1\}$ be the parity of
$x_i$, put $\theta=\log_2 3$, $\alpha=1/\theta$ and
$\eta=A-K\theta=\Lambda/\ln2$ with $\Lambda=A\ln2-K\ln3$. Rotate the
labels so that $x_0=z$ is the least element. Then $z$ is odd, since
$T(z)=z/2<z$ otherwise, and $x_{A-1}=2z$ is even, since an odd
predecessor $y$ of $z$ would give $z=(3y+1)/2>y$.

The proof uses three inputs.

- (I1) $z<(2^{53}/3)K^{31/6}$, by
  [[theory/g0_cycles/L13505_cycle_spread_five_halves/_index|L13505 (b)]].
- (I2) $0<\eta<0.99254$ and $K\ge12276$, by
  [[theory/g0_cycles/L13628_unconditional_cycle_margin_and_union_upgrade/_index|L13628 (1a)]],
  since $\eta_C$ is one term of the sum bounded there.
- (I3) Under (H68): $0<\eta<0.15091$ by L13628 (1b), and
  $K\ge72057431991$ by
  [[theory/g0_cycles/L46_records_are_rungs/_index|L46 (T7)]]. L46 assumes
  that every positive integer up to $2^{68}$ reaches 1; (H68) covers the
  integers below $2^{68}$, and $2^{68}$ reaches 1 by halving.

Write $\eta_0$ for the margin bound in use: $0.99254$ in rows (a) to
(d) and $0.15091$ in row (e).

## 2. The boundary count and the discrepancy

The map $i\mapsto -Ki \bmod A$ is a bijection of $\mathbb Z/A$, so
$|J|=K$ and $b_i=1_J(-Ki)$. Since $0<K<A$, the set $J$ is neither empty
nor everything. Going once around $\mathbb Z/A$ the boundaries alternate
between leaving and entering $J$, so $d$ is even and $d\ge2$, and $J$ is
a union of $d/2$ disjoint cyclic intervals. A boundary at $r$ means
$1_J(r)\ne1_J(r+1)$. With $r=-Ki$, $r+1=-K(i-\ell)$, so $d$ is
the number of $i$ with $b_i\ne b_{i-\ell}$, which equals the number
with $b_i\ne b_{i+\ell}$.

Let $k_i=b_s+\dots+b_{s+i-1}$ count the odd elements among $i$
consecutive phases from a start $s$.

**Lemma 1.** If $u/q$ is in lowest terms and $q^2|K/A-u/q|<1$, then
$|k_i-iK/A|<3dA/(2q)+q$ for every start $s$ and every $0\le i<A$.

*Proof.* Put the point $t_j=(-Kj \bmod A)/A$ on the circle
$\mathbb R/\mathbb Z$. Each cyclic interval $\{a,\dots,a+h-1\}$ of $J$
becomes the half-open arc $[a/A,(a+h)/A)$ of length $h/A$, which
contains $t_j$ exactly when $-Kj\bmod A$ lies in the interval. The
$d/2$ arcs have total length $K/A$.

Take a block of $q$ consecutive indices $j=j_0,\dots,j_0+q-1$ and put
$\delta=K/A-u/q$. Modulo 1,
$t_j=-uj/q-j_0\delta-(j-j_0)\delta$. As $j$ runs over the block,
$-uj/q$ runs over the grid $\{0,1/q,\dots,(q-1)/q\}$ once each, since
$\gcd(u,q)=1$, and $|(j-j_0)\delta|\le(q-1)/q^2<1/q$. So the $q$
points are the points of a translated grid, each moved by less than
$1/q$. For an arc $I$ of length $\lambda$, every grid point in the arc
shrunk by $1/q$ at each end gives a point in $I$, and every point in
$I$ comes from a grid point in the arc grown by $1/q$ at each end. An
arc of length $\mu$ holds between $q\mu-1$ and $q\mu+1$ points of a grid of
step $1/q$. Hence the block has between $q\lambda-3$ and $q\lambda+3$
points in $I$, and between $qK/A-3d/2$ and $qK/A+3d/2$ points in $J$.

Split the $i$ phases from $s$ into $\lfloor i/q\rfloor<A/q$ full
blocks and a remainder of $r<q$ phases. The full blocks contribute an
error of at most $(3d/2)\lfloor i/q\rfloor<3dA/(2q)$. On the remainder
both the count and $rK/A$ lie in $[0,r]$, so they differ by at most
$r<q$. $\square$

## 3. Heights

For $0\le i<A$ the steps from $z$ give
$$
 \frac{x_i}{z}=\frac{3^{k_i}}{2^i}\prod_{j<i,\ b_j=1}\Bigl(1+\frac{1}{3x_j}\Bigr),
$$
with $k_i$ counted from $s=0$. Over the whole cycle the same product
equals $2^A/3^K=2^\eta$, and every factor exceeds 1, so each partial
product is at most $2^\eta$ and
$$
 x_i\le2^\eta\frac{3^{k_i}}{2^i}z .
$$
Equality holds at $i=A-1$, where no odd step remains. Next,
$\log_2(3^{k_i}/2^i)=(k_i-iK/A)\theta-i\eta/A\le\theta|k_i-iK/A|$.
Let $c=158497/100000>\theta$. Under Lemma 1, (I1) and $\eta<1$,
$$
 \log_2 x_i<1+c\Bigl(\frac{3dA}{2q}+q\Bigr)+53-\log_2 3+\frac{31}{6}\log_2K .
$$
Since $1-\log_2 3<0$, every element is below $2^{L}$ for the integer
$$
 L=\Bigl\lceil c\Bigl(\frac{3dA}{2q}+q\Bigr)\Bigr\rceil+53+\Bigl\lceil\frac{31}{6}\log_2K\Bigr\rceil
 <c\Bigl(\frac{3dA}{2q}+q\Bigr)+55+\frac{31}{6}\log_2K .
$$

## 4. Windows

For each phase $i$ let $W_i=(b_i,\dots,b_{i+L-1})$ be its window of
length $L$. The first $L$ parities of a positive integer fix its residue
modulo $2^L$: if $x$ and $y$ have the same first $L$ parities, then
$2^L(T^Lx-T^Ly)=3^a(x-y)$ with $a$ the number of odd steps, so
$2^L\mid x-y$. Two phases with one window therefore have elements that
agree modulo $2^L$ and lie in $(0,2^L)$, so the elements are equal and
the phases are equal, since $A$ is the least period. So the $A$ windows
are distinct.

Order the phases by $r=-Ki\bmod A$ and write $W(r)$ for the window of
the phase with that residue. Its $t$-th entry is $1_J(r-Kt)$. The
entries of $W(r)$ and $W(r+1)$ at place $t$ differ only when $r-Kt$ is
a boundary of $J$. For each $t$ that happens for exactly $d$ values of
$r$, so $W(r)\ne W(r+1)$ for at most $dL$ values of $r$ around
$\mathbb Z/A$. A cyclic sequence that changes at most $dL$ times takes
at most $dL$ distinct values, so $A\le dL$. Hence
$$
 A>dL\quad\text{is impossible.}
$$

## 5. The criterion and the rows

By section 3, $A>dL$ holds whenever
$$
 A\kappa>d\Bigl(cq+55+\frac{31}{6}\log_2K\Bigr),\qquad
 \kappa=1-\frac{3cd^2}{2q}>0. \tag{C}
$$
So (C), for a fraction $u/q$ in lowest terms with $q^2|K/A-u/q|<1$,
excludes the cycle. Both sides are monotone in $d$, so (C) at $d$
implies (C) at every smaller boundary count.

Fix a row with floor $K_0$, bound $d$, fraction $u/q$ and margin bound
$\eta_0$. Let $A_0$ be the least integer with $2^{A_0}>3^{K_0}$. Every
cycle in the row has $K\ge K_0$, so $A>K\theta\ge K_0\theta$ and
$A\ge A_0$.

*Approximation.* From $K\theta=A-\eta$,
$K/A=\alpha(1-\eta/A)$, so $K/A$ lies in the open interval
$(\alpha(1-\eta_0/A_0),\alpha)$. The largest distance from $u/q$ to a
point of the interval is attained at an endpoint. The program checks
$q^2|e-u/q|<1$ at both endpoints $e$, with $\alpha$ replaced by
rational bounds from an enclosure of $\theta$ of width $2^{-200}$ that
widen the interval.

*The first dyadic bracket.* For $A_0\le A<2A_0$, $\log_2K<\log_2
A<b+1$ with $b$ the bit length of $A_0$. The program checks
$$
 A_0\kappa>R_0=d\Bigl(cq+55+\frac{31}{6}(b+1)\Bigr)\ge\frac{31}{6}d .
$$

*Propagation.* For $2^jA_0\le A<2^{j+1}A_0$ the left side of (C) is at
least $2^jA_0\kappa$ and the right side is below $R_0+(31/6)dj$. Since
$2^j-1\ge j$,
$$
 2^jA_0\kappa>2^jR_0\ge R_0+jR_0\ge R_0+\frac{31}{6}dj .
$$
So (C) holds for every $A\ge A_0$.

The rows use the following data, all checked by the program in exact
rational arithmetic.

| Row | $K_0$ | $A_0$ | $d$ | $u/q$ | $\eta_0$ |
| --- | --- | --- | --- | --- | --- |
| (a) | $12276$ | $19457$ | $5$ | $41/65$ | $0.99254$ |
| (b) | $2^{16}$ | $103873$ | $13$ | $306/485$ | $0.99254$ |
| (c) | $2^{18}$ | $415489$ | $14$ | $306/485$ | $0.99254$ |
| (d) | $2^{19}$ | $830977$ | $20$ | $665/1054$ | $0.99254$ |
| (e) | $72057431991$ | $114208327604$ | $356$ | $190537/301994$ | $0.15091$ |

Rows (a) to (d) use (I1) and (I2); row (a) holds at every length by the
floor $K\ge12276$. Row (e) uses (I1) and (I3), and holds at every length
under (H68) by the floor of L46. $\square$

## 6. Remarks

The criterion fails for $d=6$ with $41/65$ at $K_0=12276$ and for
$d=14$ with $306/485$ at $K_0=2^{17}$. These tests do not locate
the smallest possible thresholds. The coprimality $\gcd(A,K)=1$ is used
in section 2, where the rotation by $K$ must be a bijection, and in
section 4, where it orders all $A$ phases. The sign $\Lambda>0$ is used
in section 3 and through (I1).
