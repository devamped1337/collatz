---
name: theory/models_computation/L15423_polynomial_subspace_intervals/_proof
desc: |
  A strict gap gives a short span of high height. Rank
  estimates charged once per form rule out a long sequence
  of separated parameters.
tags: []
sources:
- Evertse and Ferretti, A further improvement of the Quantitative Subspace Theorem (2013), Proposition 9.2.
- Evertse and Ferretti, A further improvement of the Quantitative Subspace Theorem (2013), Proposition 12.1.
created: 2026-12-26T08:27:02Z
updated: 2026-12-26T08:27:02Z
---

# theory/models_computation/L15423_polynomial_subspace_intervals/_proof

***

Use the [[theory/models_computation/L15423_polynomial_subspace_intervals/_index|statement and hypotheses of L15423]].
The [[theory/models_computation/L15423_polynomial_subspace_intervals/height|height page]]
provides the transported coordinates and mixed determinant.
The [[theory/models_computation/L15422_moving_subspace_scales/minors|minor page]]
provides the basis moments and rank obstruction under (H).
Write $q=\ln Q$. We use (M) in Sections 1 and 2, the second
time with weights of nonzero sum.

## 1. Nearly minimal columns

The product formula gives
$$
 H_0^{-R^n}\le\Delta\le H_0 .
$$
Indeed the local maxima bound the selected determinants
above. For the lower bound use all the nonzero determinants
as in (4) of the height argument, now with upper product $H_0$.

For any $n$ independent algebraic points, expand their
determinant in local row coordinates. At infinity use
Hadamard's bound with the rows scaled by the weights,
at finite places use the ultrametric bound. The local sums
of weights vanish. Multiplying gives $\Delta$ at most
$n^{n/2}$ times the product of the $n$ twisted heights, by
the product formula on the original determinant. We can take
a basis with each height arbitrarily close to its infimum
from above. Use nested thresholds just above each distinct
infimum and extend a basis at each threshold. By (M),
$$
 \left|\ln\prod_i\lambda_i\right|\le n^2+R^n\ln H_0,\qquad
 \ln\lambda_1\ge-q-\ln n-R^n\ln H_0 .
 \tag{1}
$$
For the last bound, Cramer's rule gives
$H(x)\le n Q H_Q(x)$ times the product of local maxima of
$1$ and inverse entries. Entries of $U_v^{-1}$ are ratios
of determinants from $\mathcal L$, with cofactors given by
adjoining coordinate rows. Since the list also includes
$1$ among its determinants, at a place with $u$ nonzero
distinct determinants in the list the ratio of maximum to
minimum is at most $D_v^u$ divided by the absolute value of
their product. The list is fixed over all places, hence the
global factor is at most $H_0^{R^n}$. Now use $H(x)\ge1$.
The same argument shows that
$$
 A=(2+R^n)\ln H_0
 \tag{2}
$$
bounds the log height of one and all matrix and inverse
entries together, taking the local maximum over **all**
systems at every place.

Choose independent $g_i$ of height at most $2\lambda_i$
by the nested construction, making the thresholds strictly
less than the next different infimum. At every strict gap
$\lambda_i<\lambda_{i+1}$ the first $i$ span exactly the
span of vectors of height below $\lambda_{i+1}$, since an
additional independent vector there is impossible. The
span is defined over $K$ by Galois invariance.

## 2. Local control of the columns

We first explain how to rescale. In a number field $F$ of
degree $f$, let positive bounds $b_v$ equal one outside a
finite set and have product greater than one. Some nonzero
algebraic scalar satisfies all bounds in a finite extension,
each raised to the corresponding extension power. To see
this, raise all bounds to a large integer power $a$. The
finite inequalities on $z\in F$ give the fractional ideal with
orders at least $\lceil-af\ln b_v/\ln Nv\rceil$. Its lattice
in the real space of embeddings has covolume
$$
 \exp\big(-af\sum_{v\nmid\infty}\ln b_v+O(1)\big).
$$
Indeed the ring of integers is a full lattice by an integral
basis, and each step up in ideal order multiplies the index
by the residue field size, after clearing denominators.
The constant depends on the fixed field and support only.
The infinite bounds give a product of intervals and discs
of volume a positive constant times
$\exp(af\sum_{v\mid\infty}\ln b_v)$. For large $a$ half
the radii still give more volume than the covolume, so two
distinct points coincide modulo the lattice. Their difference
is a nonzero $z$ meeting the powered bounds. Take an $a$-th
root. This proves the assertion.

Passing to a finite extension whenever needed, rescale $g_j$
so that
$$
 |(U_v g_j)_i|_w\le Q^{\rho(w/v)c_{iv}}\quad(v\ne *),\qquad
 |(g_j)_i|_w\le(3\lambda_j)^{\rho(w/*)}\quad(v=*).
$$
Use as scalar bounds the reciprocals of the local twisted
maxima, with the extra factor $(3\lambda_j)^{\rho(w/*)}$
above $*$. Their product is at least $3/2$.

We need a simultaneous approximation. For $2\le t\le n$
and algebraic $\vartheta_i$, $1\le i<t$, one can choose
algebraic $\gamma_1,\ldots,\gamma_t$ with $\gamma_t\ne0$,
all of absolute value at most $t^{-s(w)}$ away from $*$, and
$$
 |\gamma_i-\vartheta_i\gamma_t|_w\le1\quad(i<t),\qquad
 |\gamma_t|_w\le e^{4n^2\rho(w/*)}\quad(w\mid *) .
 \tag{3}
$$
In a field containing the data use the forms in (3) over $*$
and coordinate forms elsewhere. Give them weights equal to
the logarithms of the allowed bounds, at parameter $e$.
Their sum is $4n^2-t\ln t$, all determinants are one, and
only finitely many forms occur. By (M) the product of
infima is at most $2^{t(t-1)/2}t^t e^{-4n^2}<1$.
Take a nonzero vector of twisted height below one, then
apply the scalar argument. A zero last coordinate would
force the absolute product of each other nonzero coordinate
to be at most $1/t$, impossible.

Choose a $K$-basis adapted to the flag at strict gaps.
Eliminate at $*$ in **column order**. At each step take a
largest unused-row entry of the current reduced column as
pivot, then normalize it to one. This gives a permutation
$\pi$ of the rows. At a strict gap after $a$ columns, the
normalized columns have integral entries at $*$ and the
pivot block is triangular with unit diagonal. Its inverse
is integral. Thus on that span every remaining coordinate
is a combination of the pivot coordinates with coefficients
integral at $*$.

There are columns $W_j$ with the same successive spans as
the $g_j$, satisfying
$$
 \begin{aligned}
 |(U_v W_j)_i|_w&\le Q^{\rho(w/v)c_{iv}} &&(v\ne *),\\
 |(W_j)_{\pi(i)}|_w&\le
   (e^{5n^2}\min(\lambda_i,\lambda_j))^{\rho(w/*)} &&(w\mid *) .
 \end{aligned}
 \tag{4}
$$
In the first group of equal infima take $W_j=g_j$. Later
let $a$ count the strictly smaller infima. Solve for
$\vartheta_i$ so that $g_j+\sum_{i\le a}\vartheta_i W_i$
vanishes on the first $a$ pivot rows. Apply (3) with $t=a+1$
and take
$$
 W_j=\gamma_t g_j+\sum_{i\le a}\gamma_i W_i .
$$
This preserves the flag. Away from $*$ the factor $t^{-s(w)}$
pays for summing the $t$ terms. On the first $a$ pivot rows
over $*$ the entries are those of
$\sum_{i\le a}(\gamma_i-\vartheta_i\gamma_t) W_i$, so (3)
and induction give the row bound in (4). The vector
$W_j-\gamma_t g_j$ belongs to the earlier span. Its first
$a$ pivot entries are bounded by
$(e^{5n^2}\lambda_j)^{\rho(w/*)}$ by the ultrametric
inequality, since $3e^{4n^2}\le e^{5n^2}$. Integrality
controls all other entries as well, proving the column
bound. The extension powers multiply correctly in towers.

## 3. Choosing a short span of high height

Call $q$ occupied if $\mathcal X(e^q)$ contains a point
outside $T$. Use the following parameters of the minor page,
with the bound (2) in every block.
$$
 \begin{aligned}
 \nu&=\delta/(128 n^3),&
 m&=\lceil 10^4 n\nu^{-2}\ln(3R)\rceil,\\
 \kappa&=\delta/(8R^n),&
 B&=8n,\quad\varepsilon=1/\lceil100nB/\nu\rceil,\\
 D'&=100n(1+A+\ln(2n/\varepsilon)),&
 T_0&=n^3(20m/\varepsilon)^{10m}/\nu,\quad
 \Omega=4m^2/\varepsilon,\\
 q_*&=\max\{D'T_0/\kappa,\ (100R)^{20n^2}\nu^{-1}\ln(2H_0)\}.
 \end{aligned}
 \tag{5}
$$
For an occupied $q\ge q_*$ take the largest index $a$
with $\lambda_a\le\Delta^{1/n}e^{-\delta q}$. Such an index
exists by occupancy. Since
$5n^3+n^2+R^n\ln H_0\le\nu q$, we have
$\lambda_a\le e^{-3\delta q/4}$ and, by (1),
$\lambda_n>e^{-\delta q/2}$. Up to the first crossing of
$e^{-\delta q/2}$ after $a$ the log gaps sum to at least
$\delta q/4$. Thus some $a\le k<n$ satisfies
$$
 \lambda_k\le e^{-\delta q/2},\qquad
 \ln(\lambda_{k+1}/\lambda_k)\ge q\Delta',\qquad
 \Delta'=\delta/(4n).
$$
The span $S$ of the first $k$ columns in (4) contains
$\mathcal X(e^q)$ because $\lambda_{k+1}$ exceeds the
height threshold. It therefore meets the complement of $T$.
The $g_i$ through $k$ have twisted height at most
$2e^{-\delta q/2}\le e^{-\delta q/3}$. By (5) on the
height page $\ln H_2(S)\ge\kappa q$.

Use $d=n$ and $l=n-k$ on the minor page. Away from $*$ take
$b_{vi}=c_{iv}$ with $C_v=n\theta_v$. At $*$ set
$$
 \beta_{\pi(i)}=b_{*,\pi(i)}=(5n^2+\ln\lambda_i)/q .
$$
By (1) we have $\beta_i\ge-2$,
$|\sum_i\beta_i|\le\nu$ and hence $\sum_i|\beta_i|\le5n$.
Take $C_*=5n$. The envelope sum is at most $B$. Equation
(4) gives the entry bounds. Since $*$ is finite, it also
gives the minor bounds by expansion. For the special rows
$I_0=\pi(\{k+1,\ldots,n\})$ use the column bounds in (4).
Any $l$ columns other than the last $l$ have product of
infima smaller by at least the gap factor. This gives the
saving $\Delta'$ in (4) of the minor page.

## 4. Charging the rank once per form

Suppose there are $m$ occupied $q_j\ge q_*$ with
$q_{j+1}\ge\Omega q_j$. Use the preceding construction
for each $j$. For large $L$ take $r_j=\lceil L/q_j\rceil$
and the product bases from Section 1 of the minor page.
Write $V_0$ for the full tensor dimension. Under uniform
sampling from that basis the blocks are independent.
With row degrees $D_{ji}$ and designated multiplicities $a_j$,
the score at $*$ in block $j$ is
$$
 Z_j=(\sum_i\beta_{ji}D_{ji}-\Delta' a_j)/r_j .
$$
The limiting mean of $a_j/r_j$ is $1/(1+k_j l_j)$, so
for large $L$ its mean is at least $1/(2n^2)$. Thus
$\mathbb E Z_j\le\nu-\Delta'/(2n^2)=-15\nu$.
The row variance formula and $0\le a_j/r_j\le1$ give
$\operatorname{Var}Z_j\le2(5n)^2/n+2(\Delta')^2\le52n$.
Keep basis elements with $\sum_j Z_j\le-14m\nu$.
Chebyshev's inequality discards at most the fraction
$52n/(m\nu^2)<1/8$.

For every form $L_0$ occurring where weights are nonzero,
choose one such local row basis with $L_0$ first. In those
row coordinates, common to all blocks, kill the coefficients
of monomials for which
$$
 \sum_j(D_{j1}/r_j-l_j/n)<-m\nu/n .
 \tag{6}
$$
The condition is independent of the completion of $L_0$.
An entry in the distinguished row stays fixed, while an entry
of any other row may introduce more of that row. Thus
substitution preserves the allowed degrees in (6) in both
directions. The same equations up to equality of kernels
therefore apply at every ordinary place using that form.
Only matrices already counted in (2) are needed.

The rank per form on the full space is the dimension of the
forbidden row degrees, since a row change acts invertibly
on the full space. Count those degrees using the full basis.
For one centered summand $Y$ in (6), $|Y|\le1$ and
$\mathbb E Y^2\le1/n$ for large $L$. For $0\le s\le1$,
$\mathbb E e^{-sY}\le e^{s^2/n}$ by
$e^x\le1+x+x^2$ on $[-1,1]$. Taking $s=\nu/2$ and using
independence bounds the fraction in (6) by
$\exp(-m\nu^2/(4n))$. Summing over the at most $R$ forms
gives total rank less than $V_0/8$ before restriction to
the selected span.

At each ordinary place every surviving monomial satisfies
$$
 \sum_{j,i}c_{iv}D_{ji}/r_j
 =-\sum_i(\theta_v-c_{iv})\sum_j(D_{ji}/r_j-l_j/n)
 \le m\nu\theta_v .
$$
Indeed the row degrees in block $j$ sum to $l_j r_j$,
the weights sum to zero, and the nonnegative differences
$\theta_v-c_{iv}$ sum to $n\theta_v$. These ceilings and
the special ceiling sum to at most $-13m\nu$. The rank is
less than half the selected dimension. For large $L$ this
contradicts the rank obstruction.

## 5. Counting and the endpoints

Divide $q\ge\ln C_0$ into half-open bins of successive endpoint
ratio $\omega$. By (5), $m=O(M)$ and
$$
 \ln^+(q_*/\ln C_0)
 \ll n^2\ln(3R)+\ln(1/\delta)+m\ln(20m/\varepsilon)
 \ll M\Lambda ,
$$
where $\ln^+x=\max(0,\ln x)$. Indeed
$\ln(2H_0)/\ln C_0\le R+1$ and
$\ln(20m/\varepsilon)\ll\Lambda$. This counts all bins beginning
below $q_*$ including one that straddles it. Sort the remaining
indices modulo $2+\lceil\ln\Omega/\ln\omega\rceil$. In each
class there are fewer than $m$ occupied bins, since values in
different bins of that class are separated by at least $\Omega$.
As $0<\ln\ln6\le\ln\omega\le\Lambda$ and
$\ln\Omega\ll\Lambda$, this gives $O(M\Lambda/\ln\omega)$
bins. Exponentiating proves the interval assertion. All limits
in $L$ were taken after fixing a hypothetical tuple. Their
rates do not enter this count.

Each interval $[A,A^\omega)$ needs at most
$\lceil\ln\omega/\ln(1+\delta/2)\rceil$ intervals
$[B,B^{1+\delta/2})$ starting at $B\ge C_0$. On any of the
latter, a nonzero $x\in\mathcal X(Q)$ satisfies
$$
 H_B(x)\le(Q/B) H_Q(x)<\Delta^{1/n}B^{-\delta/2}.
$$
For the first inequality use $\sum_v\theta_v\le1$.
For the strict bound use $Q/B<B^{\delta/2}$ and $Q\ge B$.
If the union contained $n$ independent points, the determinant
argument of Section 1 at parameter $B$ would give
$1<n^{n/2}B^{-n\delta/2}\le1$, impossible. Its span is
$G_K$-invariant, hence defined over $K$. Add $T$ for the
remaining parameters. This proves the list bound and the
whole-set assertion at every $Q\ge C_0$.
