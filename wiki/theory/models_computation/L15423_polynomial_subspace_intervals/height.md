---
name: theory/models_computation/L15423_polynomial_subspace_intervals/height
desc: |
  Rank equations isolate the distinguished space with a
  nonsingular Jacobian. A mixed determinant forces a short
  span outside that space to have large Euclidean height.
tags: []
sources: []
created: 2026-12-26T08:27:02Z
updated: 2026-12-26T08:27:02Z
---

# theory/models_computation/L15423_polynomial_subspace_intervals/height

***

Use the [[theory/models_computation/L15423_polynomial_subspace_intervals/_index|fixed system of L15423]].
The argument below uses neither (H) nor (M).

## 1. Existence and a rank calculation

Choose a finite place $*$ with zero weights. Change coordinates
by $U_*^{-1}$ on the right of every row matrix, so $U_*=1_n$.
This transports solution sets, weights of spaces, and the
exceptional space. It leaves $\Delta$ and $H_0$ unchanged by
the product formula. All ordinary heights of subspaces below
refer to the **new** coordinates.

The coordinate forms now belong to $\mathcal L$. Write $D_v$
for the local maximum defining $H_0$. Then $D_v\ge1$, and
every minor of the row list has absolute value at most $D_v$,
by adjoining coordinate rows.

At each $v$ sort weights in increasing order and let $F_{vj}$
be the common kernel of the first $j$ rows. Taking rows greedily
to form a basis on $V$ maximizes the number taken from every
initial segment. Summing by parts gives
$$
 w_v(V)=c_{1v}\dim V+
 \sum_{j<n}(c_{j+1,v}-c_{jv})\dim(V\cap F_{vj}).
 \tag{1}
$$
For any fixed $F$, the function $\dim(V\cap F)$ is supermodular.
Indeed $(V\cap F)+(W\cap F)\subseteq(V+W)\cap F$, and the
intersection of the two summands is $(V\cap W)\cap F$.
Consequently $w(V)+w(W)\le w(V+W)+w(V\cap W)$.

Only finitely many weight sums occur. Let $\alpha$ be the
maximal ratio on proper spaces, at least zero by the zero
space. For all spaces $V$,
$$
 w(V)+\alpha\dim V\le\alpha n .
 \tag{2}
$$
Equality includes the whole ambient space $P$ since $w(P)=0$.
By supermodularity the equality spaces are closed under
intersection and sum. Thus there is a unique smallest one
$T$. Galois invariance makes it $K$-defined, since its unique
reduced echelon basis is then fixed.

We show
$$
 \ln H_2(T)\le(2n)^{10n^2}\ln(2H_0).
 \tag{3}
$$
It suffices to take $0<t=\dim T<n$. After permuting coordinates,
write a basis matrix as an identity block of $t$ rows above
a matrix $Y$. Its $h=t(n-t)$ entries are the free coordinates
in this chart. For each positive jump in (1) require the rank
of the first $j$ rows on the chart to be at most its rank on
$T$. Use all minors of one larger size as equations in the
$h$ variables. A vacuous bound needs no equation.

These equations have Jacobian of rank $h$ at $Y$. Indeed,
a tangent vector is a map $\phi:T\to P/T$, represented by
the increment of the lower block. If it kills all first
derivatives, for every flag $F=F_{vj}$ used above it satisfies
$$
 \phi(T\cap F)\subseteq(T+F)/T .
$$
To check this, reduce the matrix of $T\to P/F$ by fixed
invertible row and column operations to an identity block
and zeros. The minors with this identity and one extra row
and column have first derivatives equal to the corresponding
entries from kernel to cokernel. They are linear combinations
of the original derivative equations. When the rank bound is
vacuous the kernel or cokernel is zero.

Suppose $r=\operatorname{rank}\phi>0$. Let $J=\ker\phi$ and
let $U$ be the preimage of its image in $P$. Then
$$
 \dim(U\cap F)-\dim(T\cap F)
 \ge\dim(T\cap F)-\dim(J\cap F)
$$
by projecting $U\cap F$ to $P/T$. Also
$\dim U-\dim T=\dim T-\dim J=r$. Thus (1) gives
$w(U)-w(T)\ge w(T)-w(J)$. By (2) the left side is at most
$-\alpha r$, while the right side is strictly greater because
$J$ is smaller than $T$. This rules out such a tangent vector.

## 2. A height bound at a simple zero

Choose $h$ equations $f_i$ whose Jacobian is invertible.
They have degree at most $n$. For a polynomial use the
coefficient maximum at finite places and the ordinary sum
of coefficient moduli raised to $s(v)$ at infinity. These
norms are submultiplicative. At $v$ all $f_i$ have norm at most
$$
 B_v=(2n)^{2n s(v)}D_v .
$$
Indeed expanding the minors of the product of a row matrix
and the chart matrix uses at most $2^n n!$ terms, each with
coefficient a signed minor of the row list.

For an indeterminate $u$ solve
$$
 f_i(x(u))=u x_i(u)^{n+1}\quad(1\le i\le h),\qquad x(0)=Y
$$
in $K[\![u]\!]$, viewing $Y$ as a vector. Each coefficient after
the constant is determined from the preceding ones by a
linear system with the same invertible Jacobian.

Take the column of all $D=(n+1)^h$ monomials having degree at
most $n$ separately in each variable. Multiply the column by
$x_i$. Whenever an exponent exceeds $n$, replace a factor
$x_j^{n+1}$ by $u^{-1} f_j(x)$, choosing one such $j$ at each
step. Total degree drops, so there are at most $s=nh+1$ steps
on each branch. Evaluation at $x(u)$ therefore expresses this
product as a matrix $C_i(u^{-1})$ over $K[u^{-1}]$ times the
original column. The column includes $1$, so the characteristic
polynomial $\det(ZI-C_i)$ vanishes at $Z=x_i(u)$ over $K((u))$.
It is nonzero since it is monic. Its leading coefficient as a
polynomial in $u^{-1}$ is a nonzero $p_i(Z)$ with $p_i(Y_i)=0$,
by comparison of the lowest powers of $u$.

At $v$ each matrix entry has norm at most $B_v^s$ by induction
on the reduction steps. Expansion of the characteristic
polynomial bounds the norm of $p_i$ by
$(2^D D!)^{s(v)} B_v^{sD}$. Thus
$$
 \ln H^*(Y_i)\le\ln 2+\ln H(p_i)
 \le\ln 2+D\ln(2D)+sD(2n\ln(2n)+\ln H_0).
$$
The first inequality follows by dividing by the leading
coefficient and applying the elementary root bound place
by place. At infinity a root of modulus greater than twice
the maximum coefficient modulus of a monic polynomial would
make the leading term larger than the sum of all others.
At finite places a factor of one suffices.

Expanding the basis minors now gives
$$
 H_2(T)\le 2^{n/2}n!\prod_i H^*(Y_i),
$$
since a term uses each entry at most once. With $h\le n^2$,
$D\le(2n)^{n^2}$ and $s\le2n^3$, the previous log bound is
at most $(2n)^{n^2+8}\ln(2H_0)$ per coordinate. This proves (3).

## 3. A mixed determinant for a short span

Let $\Theta(V)$ be the set of nonzero determinants of row
selections from $\mathcal L$ evaluated on one fixed basis of
$V$, taking $\{1\}$ in dimension zero. Work in a common field
and let $w$ run over its places. Then
$$
 \begin{aligned}
 \prod_w\max_{\vartheta\in\Theta(V)}|\vartheta|_w
       &\le 2^{n/2}H_0 H_2(V),\\
 \prod_w\min_{\vartheta\in\Theta(V)}|\vartheta|_w
       &\ge (2^{n/2}H_0 H_2(V))^{-R^n}.
 \end{aligned}
 \tag{4}
$$
For the first, expand in basis minors using the $D_v$ bounds
and Cauchy–Schwarz at infinity. For the second, apply the
product formula to the product of the at most $R^n$ distinct
determinants and bound all but one by the local maximum.

We also need $H_2(T+S)\le H_2(T)H_2(S)$ for any $S$.
Start both bases with the same basis of $T\cap S$. Locally
the volumes of the sum and intersection multiply to at most
the product of the two volumes. At infinity, project off the
common part and use the Euclidean volume inequality for the
two lists of remaining vectors, with Hermitian norms at
complex embeddings. At a finite place change basis in the
common part and apply an integral invertible change of ambient
coordinates to make that basis the first coordinate vectors.
This can be done by pivoting on entries of largest absolute
value, normalizing each column, and clearing its other entries.
The former change contributes the same determinant twice on
both sides, the latter preserves the sup norms of exterior
coordinates by integral expansion in both directions. Expand
the combined minors in the remaining coordinates. The local
inequality follows by the ultrametric inequality. Multiply
over places and use $H_2(T\cap S)\ge1$.

Suppose $q=\ln Q\ge(100R)^{20n^2}\delta^{-1}\ln(2H_0)$ and
$S\not\subseteq T$ has a basis of twisted heights at most
$e^{-\delta q/3}$. Then
$$
 \ln H_2(S)\ge\delta q/(8R^n).
 \tag{5}
$$
Put $V=T+S$ and complete a basis of $T$ to one of $V$ with
$b\ge1$ of these short vectors. By (2),
$w(V)\le w(T)-\alpha b\le w(T)$, including $V=P$.
At each $v$ take rows realizing $w_v(V)$ and expand the
evaluation determinant along the columns of $T$. In a
nonzero term the rows on $T$ have weight at least $w_v(T)$,
so the rest have weight at most $w_v(V)-w_v(T)$. Bound their
entries by the local twisted maxima times the respective powers
of $Q$, scaled above $v$ by $\rho(w/v)$. Multiplication gives
$$
 \prod_w\min_{\vartheta\in\Theta(V)}|\vartheta|_w
 \le n!\left(\prod_w\max_{\vartheta\in\Theta(T)}
             |\vartheta|_w\right)
       e^{-b\delta q/3} Q^{w(V)-w(T)}.
$$
The factorial bounds the number of terms at infinity.
Using (4) and the sum-space inequality yields
$$
 R^n\ln H_2(S)\ge\delta q/3-\ln(n!)
     -(R^n+1)\ln(2^{n/2}H_0 H_2(T)).
$$
By (3) the combined subtractions are at most
$(100R)^{15n^2}\ln(2H_0)<\delta q/8$, proving (5).
