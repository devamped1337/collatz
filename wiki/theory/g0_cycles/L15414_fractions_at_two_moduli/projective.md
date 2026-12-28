---
name: theory/g0_cycles/L15414_fractions_at_two_moduli/projective
desc: |
  Derive the vector operator bound from a scalar Hecke norm.
  Average over exact ternary levels, then over reduced bases of
  each binary lattice. The interval can have arbitrary location.
created: 2026-12-26T08:11:36Z
updated: 2026-12-26T08:11:36Z
---

# theory/g0_cycles/L15414_fractions_at_two_moduli/projective

***

This proves [[theory/g0_cycles/L15414_fractions_at_two_moduli/_index|L15414(c) under H]].
Use $U,K\ge1$, $Q>C K$, and $\delta=25/64$.
We need a bound uniform in the ternary level. The first step
explains why switching to vectors costs no factor of that level.

## From scalar to vector functions

Write $G=\mathrm{SL}_2(\mathbb R)$, $\Gamma=\mathrm{SL}_2(\mathbb Z)$,
and $\mathcal M_P$ for all integral matrices of determinant $P$.
Let $\pi$ be a finite-dimensional unitary representation of
$\mathrm{GL}_2(\mathbb Z/Q\mathbb Z)$ trivial on scalars.
Use reduction modulo $Q$ to apply $\pi$ to integral matrices
of determinant prime to three.

Take functions $F$ on $G$ invariant under rotations on the left
and satisfying $F(g\gamma)=\pi(\gamma)^{-1}F(g)$ for
$\gamma\in\Gamma$. Use the $L^2$ norm on $G/\Gamma$ for Haar
measure. Define
$$
 \mathcal S_P F(g)=
 \sum_{M\in\mathcal M_P/\Gamma}\pi(M)F(gM/\sqrt P).
$$
Equivariance gives independence of representatives and left
multiplication on the matrices gives equivariance of the output.
There are $\sum_{d\mid P}d\le2P$ right classes by triangular
column reduction. This includes imprimitive matrices.

Reduction maps $\Gamma$ onto $\mathrm{SL}_2(\mathbb Z/Q\mathbb Z)$.
Indeed elementary elimination works over this local ring, since
one entry of a primitive column is a unit. A row interchange
with one sign change and a diagonal of determinant one are
products of elementary operations, as follows by using
$$
 \begin{pmatrix}1&a\\0&1\end{pmatrix}
 \begin{pmatrix}1&0\\-1/a&1\end{pmatrix}
 \begin{pmatrix}1&a\\0&1\end{pmatrix}
 =\begin{pmatrix}0&a\\-1/a&0\end{pmatrix}
$$
at a unit $a$ and at $1$. The special linear group is normal,
so the projection onto $\pi(\Gamma)$-invariants commutes with
each coefficient. On functions with values perpendicular to
these invariants we claim
$$
 \|\mathcal S_P\|\le(t+1)P^{1-\delta}.
 \tag{1}
$$

Choose each $M$ congruent to $\operatorname{diag}(1,P)$ modulo
$Q$ by right multiplication. The required multiplier modulo
$Q$ has determinant one. This selects exactly one right
$\Gamma(Q)$-class in each right $\Gamma$-class, where
$\Gamma(Q)$ is the kernel of reduction. Now all coefficients
are the same unitary. Each coordinate of $F$ is a function
on the cover $G/\Gamma(Q)$ with integral zero, by averaging
over $\Gamma/\Gamma(Q)$. Both input and output squared norms
summed over coordinates on the cover scale by the same index.

In the upper half-plane coordinate $z=g^{-1}i$, the matrices
act by $\operatorname{adj}(M)$ and the classes become left
classes. Conjugate by $\operatorname{diag}(1,Q)$. This divides
the upper right entry by $Q$ and multiplies the lower left by
$Q$, so the group becomes
$$
 H_0=\{\gamma\in\Gamma_0(Q^2):\gamma_{22}\equiv1\bmod Q\}.
$$
The determinant-$P$ matrices become exactly those with lower
left entry divisible by $Q^2$ and lower right entry one modulo
$Q$. The upper left congruence follows from the determinant,
so the inverse conjugation proves the converse. The change of
coordinate preserves hyperbolic measure. The Haar and hyperbolic
norms differ by a common factor on this cover, which cancels.

Split into characters for $\Gamma_0(Q^2)/H_0$ via the lower
right entry modulo $Q$. It is a homomorphism onto the units,
since for any unit lift $d$ one can solve $ad-bQ^2=1$.
Finite character orthogonality gives an orthogonal splitting.
Only even characters occur since $-I$ fixes $z$. Write $f$ for
one component with $f(\gamma z)=\chi(\gamma_{22})f(z)$.
The trivial component still has mean zero.

Without the lower right normalization, a full set of left
$\Gamma_0(Q^2)$ representatives is triangular with positive
diagonal $a,d$, $ad=P$, and upper right entry $r\bmod d$.
In fact the gcd $a$ of column one divides $P$, so the
determinant-one row operation reducing it to $(a,0)^t$
has lower left entry divisible by $Q^2$. The remaining row
translation reduces the upper right entry modulo $d$.
Each such class gives one normalized left $H_0$-class. The
normalizing multiplier has lower right entry $d^{-1}\bmod Q$.
It contributes $\chi(d)^{-1}=\chi(P)^{-1}\chi(a)$.
The sum on this component is therefore
$\chi(P)^{-1}\sqrt P\,T_P f$. By H the component is preserved,
with norm at most $(t+1)P^{1/2+7/64}$. Summing orthogonal
squares and canceling the cover index proves (1).

## Scope of the spectral input

The implication above uses exactly H. For comparison,
[Knightly and Li](https://arxiv.org/abs/1202.0189v1) give the
normalization in Section 4.2 and the factor $\sqrt P$ in
(4.19). The intended level is $Q^2$, the character is induced
from $\chi$, and two is a good prime. In their spectral
description the factor at two on cusp forms is the sum of
the $t+1$ degree-$t$ monomials in the two unramified parameters,
by (4.15) and Proposition 4.8. For a cuspidal representation
with this unitary central character the required parameter
bound is $2^{7/64}$, corresponding to
[Blomer and Brumley, Definition 1 and Theorem 1](https://arxiv.org/abs/1003.0559v4)
over the rationals at two. On the unitary continuous spectrum
the corresponding parameters have modulus one, by the
description in Proposition 5.2 and Theorem 6.2 of Knightly
and Li.

An estimate on cusp forms alone would leave a gap. For the
residual determinant characters the relevant test is (6.13).
Invariance under $K_1(Q^2)$ includes diagonal matrices with
any finite unit in the first entry and one in the second.
A character surviving this test is trivial on all finite
units. Its square is of finite order, so it is also trivial
on positive reals. Over the rationals these groups together
with rational scalars exhaust the ideles, so only the
constant can survive. Different characters are orthogonal
by translation. A cuspidal projection of a determinant
character would transform by that character and hence be a
multiple of it, by dividing out the character. Its nonzero
constant term excludes a nonzero cuspidal multiple. This
argument needs no general splitting assertion for two
invariant subspaces. These facts explain the intended
specialization. H is a hypothesis on the whole indicated
space.

## Averaging at exact ternary levels

For powers $q$ of three let $\mathcal X_q$ be the projective
line of primitive columns modulo $q$ up to unit scaling.
For $3\le q\mid Q$ reduction has fibers of size $Q/q$, by
the charts $(x,1)$ and $(1,3x)$. Use the permutation action
$\rho$ on $\ell^2(\mathcal X_Q)$ with counting measure.
Take a power $3\le Q_0<Q$ of three, an indicator $w$ whose
support injects modulo $Q_0$, and a vector $v$ summing to
zero on each fiber over that level. For uniform matrices $R$
of determinant $P$ modulo $Q$,
$$
 \mathbb E_R|\langle\rho(R)w,v\rangle|^2
 \le 3\|w\|^2\|v\|^2/Q.
 \tag{2}
$$
One fixed translate of $w$ reduces this to the uniform
special linear group, preserving fiber injectivity.

Let $E_q$ average on fibers over $\mathcal X_q$. The exact
level $q>Q_0$ is the range of $E_q-E_{q/3}$. Every nonzero
invariant subspace in this difference has dimension at least
$q/3$. To see this, the last reduction kernel modulo $q$ is
$$
 I+(q/3)X,\qquad X\in M_2(\mathbb F_3),\quad
 \operatorname{tr}X=0.
$$
Multiplication adds $X$ since $q\ge9$. It acts transitively
in each fiber by upper or lower translations in the two
charts. The normal closure of upper translations with parameter
divisible by $q/3$ contains the lower ones and a conjugate
with nonzero diagonal in $X$, obtained by conjugating the
upper generator by a lower translation of parameter one.
These three directions span the kernel. If those upper
translations acted trivially on a nonzero invariant subspace,
its functions would be constant on fibers, impossible at exact
level $q$. Thus the cyclic upper translation group has a
character of conductor $q$ there. Diagonal conjugation supplies
all its unit-square multiples. These are $\varphi(q)/2=q/3$
distinct characters since the only unit square roots of one
are $\pm1$.

Average $\rho(R)^*vv^*\rho(R)$ over the special linear group.
This positive operator commutes with the group and preserves
each exact level, since the projections $E_q$ average over
the corresponding reduction kernels. The averaging description
follows by the same translations along each fiber. Its trace
there is $\|v_q\|^2$, where the subscript denotes projection
to exact level $q$. Every nonzero eigenspace has dimension at
least $q/3$, so the norm there is at most $3\|v_q\|^2/q$.
Also $\|w_q\|^2\le\|E_qw\|^2=(q/Q)\|w\|^2$ by injectivity.
Summing the quadratic forms over $q>Q_0$ gives (2).

## A sum over integral bases

For the left endpoint $z$ put
$$
 g_0=\begin{pmatrix}U^{-1/2}&-zU^{-1/2}\\0&U^{1/2}\end{pmatrix},
 \qquad h_T=\operatorname{diag}(T,T^{-1}),\quad T\ge1.
$$
For any fixed compact $\mathcal C\subset G$ we have
$$
 \sum_{\substack{M\in\mathcal M_P\\g_0Mh_T/\sqrt P\in\mathcal C}}
 |\langle\rho(M)w,v\rangle|^2
 \ll_{\mathcal C}
 \left(\frac{PT^2}Q+(t+1)P^{1-\delta}T\sqrt U\right)
 \|w\|^2\|v\|^2 .
 \tag{3}
$$

Use $\pi=\rho\otimes\bar\rho$. Choose nonnegative compactly
supported smooth left rotation-invariant functions $\phi,\psi$
on $G$ with $\int_G\phi(x)\psi(xy)\,dx\ge1$ for $y\in\mathcal C$.
Take $\phi$ of integral one and $\psi$ at least one on
$(\operatorname{supp}\phi)\mathcal C$, enlarging to a
rotation-invariant compact set. Periodize by
$$
 \mathcal P f(g)=\sum_{\gamma\in\Gamma}\pi(\gamma) f(g\gamma).
$$
Put $f(g)=\psi(gh_T)w\otimes\bar w$ and
$h(g)=\phi(gg_0^{-1})v\otimes\bar v$. Both periodizations
have the required symmetries. Unfolding gives
$$
 \langle\mathcal S_P\mathcal P f,\mathcal P h\rangle
 =
 \sum_{M\in\mathcal M_P}|\langle\rho(M)w,v\rangle|^2
 \int_G\phi(x)\psi(xg_0Mh_T/\sqrt P)\,dx.
$$
Indeed equivariance unfolds the second periodization onto $G$,
the first fills each right class, and the substitution is
$g=xg_0$. The weights are nonnegative, bounded, and supported
in an enlarged compact condition on $g_0Mh_T/\sqrt P$. The
sum therefore majorizes the left side of (3).

Split the tensors into invariant and perpendicular parts.
The invariant coefficient for each $M$ is exactly the average
in (2), by projecting with the finite group on the right of
$M$. At most $O(PT^2)$ matrices occur. In any one right class
contributing matrices $M,M\gamma$ have $h_T^{-1}\gamma h_T$
bounded. Its entries are $a,b/T^2,cT^2,d$ for
$\gamma=\left(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\right)$,
giving $O(T^2)$ choices per class. This proves the first term.

On the complement apply (1). The two norms are bounded by
$O(T)\|w\|^2$ and $O(\sqrt U)\|v\|^2$. In fact at a point
the first periodization has at most $O(T^2)$ summands by
the same conjugation. For the second, count $\gamma$ with
$g_0\gamma g_0^{-1}$ bounded. Its entries are
$$
 a-zc,\qquad (b+(a-d)z-cz^2)/U,\qquad Uc,\qquad d+zc .
$$
There are boundedly many choices of $c$ since $U\ge1$, then
boundedly many of $a,d$, and then $O(U)$ choices of $b$,
uniformly in $z$. Pointwise Cauchy–Schwarz and unfolding
the sum of squared norms give the claimed norm bounds.
Projection cannot increase them. This proves (3).

## Fractions in each binary lattice

For each $a\in A$ take the lattice of columns $(n,d)^t$ with
$n\equiv ad\bmod P$. Its covolume is $P$, and different $a$
give different lattices by testing $(a,1)^t$. After applying
$g_0/\sqrt P$ the covolume is one and each candidate has
length at most $2\sqrt{2K}$ by $|n-zd|\le Ud$.

A shortest vector has length $\ell\ll1$ by disjointness of
open disks of radius $\ell/2$ about lattice points. It is
primitive in the lattice, so complete it to an oriented basis
and reduce the parallel component of the second vector to
at most $\ell/2$ in magnitude. Its perpendicular component
has length $1/\ell$. If $1/\ell>3\sqrt K$, only the shortest
line contributes. Primitivity in the original integer lattice
and $d>0$ leave at most one fraction, costing at most $|A|$
in all.

Otherwise group by dyadic $T\ge1$ comparable to $1/\ell$,
using $T=1$ also when $\ell>1$. Then $T\ll\sqrt K$. Add
$0,\ldots,\lfloor T^2\rfloor$ copies of the first basis vector
to the second. The resulting bases have lengths $O(1/T),O(T)$.
They come from distinct integral matrices $M$ of determinant
$P$ with $g_0Mh_T/\sqrt P$ in one fixed compact set. Their
columns before transformation span the original lattice.

The coordinates $(r,s)$ of each candidate in each such basis
are primitive, since a common divisor would divide $n,d$.
Taking determinants in the transformed basis bounds them by
$$
 |r|\le C_1\sqrt K T,\qquad |s|\le C_1\sqrt K/T
$$
for an absolute $C_1\ge1$. There are $O(K)$ pairs in this box.
Let $Q_0$ be the least power of three above $2C_1^2K$, so
$Q_0<Q$ for a sufficiently large choice of $C$ in the statement.
The primitive pairs up to sign inject into $\mathcal X_{Q_0}$.
A collision would make their determinant divisible by $Q_0$
and smaller in magnitude, forcing proportionality and hence
equality up to sign.

Let $w$ indicate these points at level $Q$ for the entire box.
It depends on $T$, independently of the lattice and chosen basis.
Regard $B$ as a subset of the chart $(x,1)$ and put
$v=1_B-E_{Q_0}1_B$. In every selected basis the lattice count
is at most $\langle\rho(M)w,1_B\rangle$. The image of the
coordinate column represents the fraction since $d$ is a unit,
and distinct candidates give distinct points. As $M$ is
invertible modulo $Q$, each coarse fiber is hit at most once.
The averaged part costs at most $|B|Q_0/Q$ per lattice.

Average over the selected bases in each lattice. For a group
of $a_T$ lattices the sum of squared averaging weights is
$O(a_T/T^2)$. Distinct lattices have disjoint sets of basis
matrices. Thus Cauchy–Schwarz and (3), with $\|w\|^2\ll K$
and $\|v\|^2\le|B|$, bound the squared centered contribution by
$$
 \ll a_T|B|V\left(\frac1Q+
            \frac{(t+1)P^{-\delta}\sqrt U}{T}\right).
$$
There are $O(1+\ln(2K))$ groups, $\sum_Ta_T\le|A|$,
and $P,K\le V$. Sum the square roots and include the mean
and single-line costs to obtain (c).
