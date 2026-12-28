---
name: theory/models_computation/L15363_two_confined_power_counts/separation
desc: |
  Separation of a fixed number of modular block phases. A congruence
  lattice supplies a hyperplane with a small integer normal. The proof
  uses an auxiliary polynomial and gives no effective cutoff.
tags: []
sources: []
created: 2026-12-26T09:42:14Z
updated: 2026-12-26T09:42:14Z
---

# theory/models_computation/L15363_two_confined_power_counts/separation

***

Both counts in
[[theory/models_computation/L15363_two_confined_power_counts/_index|L15363]]
use the following test on the difference of two lists of block values.
The direct proof allows a different hyperplane for each box and
needs no finite list across all scales.

## Separation lemma (S)

Fix coprime integers $p,q>1$, an integer $b\ge1$, and reals $c>0$,
$A\ge1$. As $h\to\infty$, take an integer $N\le Ah$ and a real
$0<K\le N$. In $[0,N)$ take $b$ disjoint nonempty intervals
$[s_j,e_j)$ with integer endpoints in increasing order. Write
$u_j=e_j-s_j$, $e_0=0$, and $s_{b+1}=N$. Define a phase modulo one by
$$
 \phi_{s,u}(x)=\frac{q^s p^{-s-u}x}{q^N}\pmod 1,
$$
where the inverse is taken modulo $q^N$. Write $\|t\|$ for distance
to the nearest integer. Suppose
$$
 \begin{aligned}
 p^{\sum_j u_j}&\le q^{K-ch},\\
 p^{u_j}q^{ch}&\le\min(p^{e_j-e_{j-1}},q^{s_{j+1}-s_j})
                    \quad(1\le j\le b).
 \end{aligned}                                                   \tag{S}
$$
For all sufficiently large $h$, the only integers $x_j$ satisfying
$$
 |x_j|\le A p^{u_j},\qquad
 \left\|\sum_j\phi_{s_j,u_j}(x_j)\right\|\le A q^{-K}
$$
are $x_1=\cdots=x_b=0$. The cutoff depends only on the fixed data.

For comparison, at $(p,q)=(3,2)$ and $(9,8)$ this is a special case
of
[[theory/spine_potential/L13533_joint_projection_half_floor/_index|L13533(a)]].
In that statement take scale $X=q^h$, terminal date $N\log_2 q$,
starts $s_j\log_2 q$, exponents $e_j\log_3 p$, bounds
$Y_j=A p^{u_j}$, and $M=q^K/A$. The powers are unchanged, and the
inverse reduces to the same inverse at each smaller modulus.
The first margin gives $M\ge1$ eventually. Both margins absorb
$A^{b+1}$ on using exponent $c/2$ there. Also $q^N p^{e_b}$ is
bounded by a fixed power of $X$.

### Reduction to a congruence box

Use natural logs. Height means the largest absolute coefficient of a
polynomial or coordinate of a vector. A rational hyperplane through
zero has the height of its primitive integer normal.

**Box lemma.** Fix the dimension $d$, a finite set of primes $\ell$,
and for each prime an integral matrix $L_\ell$ of determinant $\pm1$.
Consider the points $v\in\mathbb Z^d$ with
$$
 |v_i|\le e^{b_i},\qquad
 \ell^{a_{\ell i}}\mid (L_\ell v)_i
$$
where $a_{\ell i}$ are nonnegative integers and $|b_i|,a_{\ell i}$
are $O(h)$ with fixed constants. Suppose for some fixed $\delta>0$
$$
 \sum_{\ell,i} a_{\ell i}\log\ell-\sum_i b_i\ge\delta h.          \tag{1}
$$
For every fixed $\eta>0$ and all sufficiently large $h$, one
hyperplane of height at most $e^{\eta h}$ contains all these points.

To deduce (S), delete zero entries, renumber, and suppose some remain.
The margins persist since the gaps can only increase. There are only
finitely many remaining dimensions. With $b$ now the number left, let
$z$ be a centered numerator of the phase sum over $q^N$. Take
$$
 v_0=p^{e_b}z,\qquad v_j=p^{e_b-e_j}q^{s_j}x_j\quad(j\ge1).
$$
Then $|z|\le A q^{N-K}$ and $q^N$ divides $v_0-\sum_{j\ge1}v_j$.
At primes dividing $p$ use the coordinate divisibilities by
$p^{e_b}$ and $p^{e_b-e_j}$. At primes dividing $q$ use the
difference in place of coordinate zero, with divisor $q^N$, and
retain the other coordinates with divisors $q^{s_j}$. At each prime
take the exponent of that prime in the indicated divisor.

Bound the coordinates in the displayed formulas by the bounds on
$z,x_j$. The product of these radii divided by the product of all
the divisors is
$$
 A^{b+1}q^{-K}p^{\sum_j u_j}\le A^{b+1}q^{-ch}.
$$
All log radii and exponents are $O(h)$, so (1) holds eventually with
$\delta=(c\log q)/2$. Take $0<\eta<c\log q$ in the box lemma and
write the resulting relation as $\sum_{j=0}^b n_jv_j=0$.

If $j\ge1$ is the last index with $n_j\ne0$, divide by $p^{e_b-e_j}$
and reduce modulo $p^{e_j-e_{j-1}}$. This power divides $n_jx_j$
since $q$ is a unit there. But
$$
 0<|n_jx_j|\le e^{\eta h}A p^{u_j}<p^{e_j-e_{j-1}}
$$
for large $h$. If only $n_0$ is nonzero then $z=0$. Reducing the
difference congruence modulo $q^{s_2}$ and cancelling $q^{s_1}$
gives $q^{s_2-s_1}\mid x_1$, also impossible by (S). This includes
$b=1$, when $s_2=N$.

## From a failed box to a hyperplane of large height

Assume the box lemma fails along a sequence $h\to\infty$ for fixed
$\eta>0$. Call an integer point satisfying the box bounds and all
congruences a box point. Each box has a nonzero box point. Write
$I=\prod_{\ell,i}\ell^{a_{\ell i}}$. The congruence lattice has
index $I$ in $\mathbb Z^d$. Indeed the integral coordinate change
at each prime is invertible modulo every power of that prime, and
the Chinese remainder theorem combines the local indices. Scale row
$i$ by $e^{-b_i}$. The resulting lattice has determinant
$\Delta=I\exp(-\sum_i b_i)$, the volume of a basis parallelepiped.

Choose successive independent vectors, each shortest outside the
span of its predecessors, in the scaled lattice. Their Euclidean
lengths $\lambda_1\le\cdots\le\lambda_d$ satisfy
$$
 \Delta\le\prod_i\lambda_i\ll_d\Delta.                            \tag{2}
$$
The first inequality follows by taking their volume. For the second,
project perpendicular to the first vector. It is primitive in the
lattice, so its coordinates in a basis have gcd one and integer
Euclidean elimination extends it to a basis. Thus projection gives
a lattice of determinant $\Delta/\lambda_1$. Any projected vector
lifts with parallel component of length at most $\lambda_1/2$ by
rounding. A nonzero projection must therefore have length at least
$\sqrt3\,\lambda_1/2$. The first $i$ independent projected vectors
lift, together with the first vector, to $i+1$ independent vectors
of lengths at most twice the $i$th projected length. Induction from
dimension one proves (2).

The congruence lattice lies between $I\mathbb Z^d$ and $\mathbb Z^d$
before scaling, so $|\log\lambda_i|=O(h)$. A nonzero box point gives
$\lambda_1\le\sqrt d$, whereas (1) and (2) give
$\lambda_d\ge e^{\delta h/d}$. This excludes $d=1$. Replace each
length below $\sqrt d$ by $\sqrt d$ temporarily. The product of the
successive ratios is at least $e^{\delta h/d}/\sqrt d$. Hence on a
subsequence there are fixed $j<d$ and $\kappa>0$ with
$$
 \lambda_{j+1}>\sqrt d,\qquad
 \lambda_{j+1}/\lambda_j\ge e^{\kappa h}.
$$
Restoring the original lengths only helps this inequality. Every
scaled box point lies in the span of the first $j$ vectors.

### Minors

Return to the original coordinates and form the matrix with the
chosen lattice vectors as columns. Put $k=d-j$, $D=\binom{d}{k}$.
Take its matrix of $k$-row, $k$-column minors, with rows and columns
indexed by the corresponding subsets. This matrix is invertible.
Indeed expanding minors of a product by multilinearity gives the
product of the two matrices of minors, with repeated indices dropping
out by alternation. Apply this to the matrix and its inverse. The
same rule shows that the matrix $M_\ell$ of minors of $L_\ell$ is
integral unimodular.

For each row subset $R$ write $B_R=\sum_{i\in R}b_i$ and
$A_{\ell R}=\sum_{i\in R}a_{\ell i}$. Every column $w$ of minors
satisfies $\ell^{A_{\ell R}}\mid(M_\ell w)_R$ by factoring the
divisors from the rows. With row $R$ scaled by $e^{-B_R}$ the
entries are minors of the scaled vectors, bounded by the product
of their lengths. Order the columns by these products
$\tau_1\le\cdots\le\tau_D$. Each index occurs $\binom{d-1}{k-1}$
times, so (2) gives
$$
 \sum_R B_R+\sum_i\log\tau_i
    -\sum_{\ell,R}A_{\ell R}\log\ell=O_d(1).                    \tag{3}
$$
The largest product uses exactly the last $k$ vectors. Consequently
$\tau_D/\tau_{D-1}\ge e^{\kappa h}$.

Let $H$ be the primitive normal to the first $D-1$ unscaled columns.
It has height greater than $e^{\eta h}$. Indeed those columns include
every wedge of $k$ chosen vectors using at least one of the first $j$
in the original order.
Expanding in the chosen basis shows that $H$ annihilates
$v\wedge z_2\wedge\cdots\wedge z_k$ for every box point $v$ and
arbitrary remaining vectors. Here the wedge denotes the vector of
minors of the displayed columns. Choose the last $k-1$ vectors as
distinct coordinate vectors from one subset on which $H$ is nonzero.
As a form in $v$ the result is nonzero and integral, with coefficients
zero or signed entries of $H$. Its height cannot be at most
$e^{\eta h}$ by the assumed failure of the box lemma.

### One box for the spanning columns

We need small bounds in each row valid for all $D-1$ columns at
once. In the scaled coordinates eliminate the first $D-1$ columns
over the reals in their order. In each current column pivot on its
largest absolute entry and clear that row in all later columns.
Each subtraction at most doubles the current maximum of the column
being cleared. The pivot columns $w'_i$ thus have maximum norm
$O_D(\tau_i)$, and vanish in all earlier pivot rows.

Each original scaled column $i<D$ equals $w'_i$ plus a real linear
combination of earlier $w'_t$. For $t=i-1,\ldots,1$ in that order,
subtract an integer multiple of the original scaled column $t$ to
make the coefficient of $w'_t$ at most $1/2$ in absolute value.
This leaves the coefficients at larger indices unchanged. Undoing
the scaling gives integral columns spanning the same hyperplane,
with all the same divisibilities.

In pivot row $i$ only $w'_t$ for $t\le i$ contribute, so a common
scaled bound is $C_D\tau_i$. In the unused row take $C_D\tau_{D-1}$.
Unscale and write $B'_R$ for the log bounds in the original row
order. They are $O(h)$ in absolute value. In (3) this replaces
$\log\tau_D$ by $\log\tau_{D-1}$ up to bounded terms. Hence
$$
 \sum_R B'_R-\sum_{\ell,R} A_{\ell R}\log\ell
      \le -\kappa h/2                                           \tag{4}
$$
for large $h$. The matrices $M_\ell$ remain fixed throughout.

## Forcing vanishing at several heights

For an integer $m$ to be fixed, take lists of $m$ examples from
this sequence with $h_1\to\infty$ and $h_{i+1}/h_i\to\infty$ for
each $i<m$. This is possible by choosing each next example
sufficiently far out. Write $H_i$ for the corresponding normals.
Put $T=h_m$ and $r_i=\lceil T/h_i\rceil$. Thus
$$
 T\le r_i h_i\le 2T,\qquad \sum_i r_i=o(T).
$$
In $m$ groups of $D$ variables define the **index** of a nonzero
polynomial on $\prod_i\ker H_i$ as the least $\sum_i j_i/r_i$
such that some partial derivative of total order $j_i$ in each
group $i$ does not vanish identically on that product.

We construct a nonzero integral polynomial of degree $r_i$,
homogeneous in each group $i$, with log height $o(T)$ and index
bounded away from zero. The next section proves this impossible.

Use one coordinate system for each of $s_0$ places, the real place
and the fixed primes. At the real place use ordinary coordinates.
At a prime $\ell$ use the forms $M_\ell$ in each group. Give each
variable a weight from its own example, $B'_R$ at the real place
and $-A_{\ell R}\log\ell$ at $\ell$. The weight of a monomial is
the sum with multiplicities.

In any one system, choose a monomial of these group degrees
uniformly. The choices in different groups are independent.
In group $i$ each variable has expected exponent $r_i/D$ by
symmetry. Thus by (4) the means $\mu_v$ at the places $v$ satisfy
$$
 \sum_v\mu_v\le -\kappa mT/(2D).
$$
At each place a group's contribution is bounded in absolute value
by $C T$ with $C$ independent of $m$. The variance is at most
$m C^2 T^2$. For each place impose zero coefficients in that system
on all monomials of weight exceeding
$$
 \beta_v=\mu_v+\kappa mT/(4D s_0).
$$
The fraction discarded at each place is $O(1/m)$ by bounding the
mean squared deviation below on this upper tail. Fix $m$ large
enough that the sum of these fractions is less than $1/2$.

With $U$ unknown coefficients in ordinary coordinates we have fewer
than $U/2$ homogeneous integer equations. The inverse matrices are
fixed and integral. Expanding their powers gives an entry bound
$B\ge1$ with $\log B=O(\sum_i r_i)$, and $\log U=O(\sum_i r_i)$
by counting monomials. Take integral $B$ and $P=(4UB)^2$. On
$\{0,\ldots,P\}^U$ the number of possible output vectors is at most
$(2UBP+1)^{U/2}<(P+1)^U$. Subtract two inputs with the same output.
The resulting nonzero polynomial $F$ has log height at most
$\log P=o(T)$.

In each group substitute a linear combination of its integral
spanning columns from (4), plus an error vector in ordinary
coordinates. Take all combination parameters and error entries as
independent indeterminates. For any nonzero integer coefficient $a$
in this expansion, let $j_i$ count the error factors in group $i$
of its monomial. Write $|a|_\ell=\ell^{-\nu_\ell(a)}$. Then
$$
 \log|a|_v\le\beta_v+O\Big(\sum_i h_i j_i\Big)+o(T)               \tag{5}
$$
at every place, with the ordinary absolute value at infinity.
Expand $F$ at each place in that place's coordinates. The retained
monomials have weight at most $\beta_v$ and integral coefficients.
In a term without errors every nonzero column factor has log
absolute value at most its variable's weight. At a prime this uses
the divisibilities after applying $M_\ell$. An error factor costs
at most $O(h_i)$ extra since the prime matrices are integral and
all weights in group $i$ are $O(h_i)$ in absolute value. The prime
bounds persist under addition by divisibility. At infinity the
coefficient height and all expansion counts cost $o(T)$ in logs,
since each factor has at most $D$ choices after substitution.

Now $\sum_v\beta_v\le-\kappa mT/(4D)$ and
$\sum_i h_i j_i\le 2T\sum_i j_i/r_i$. For sufficiently small
fixed $\epsilon>0$, if $\sum_i j_i/r_i<\epsilon$ the sum of (5)
over all places is negative for large $T$. Prime factorization
gives $\sum_v\log|a|_v\ge0$ for a nonzero integer. Thus every
coefficient with such error orders vanishes. Coefficients in the
error variables are precisely the corresponding partial derivatives
divided by the multi-index factorials and evaluated on the column
combinations. These span the hyperplanes, so the index is at least
$\epsilon$.

## The polynomial index bound

We show that the index must be $o(1)$ whenever the log height is
$o(T)$ and the group degrees are at most $r_i$. Here $m,D$ are fixed,
the heights run through lists as above, and the positive integers
$r_i$ need only satisfy $T\le r_i h_i\le 2T$ with $T\to\infty$.
The primitive normals have heights greater than $e^{\eta h_i}$.

Substitute $U_i+t_i V_i$ in group $i$, with all entries of $U_i,V_i$
independent indeterminates. The polynomial stays nonzero by setting
the $t_i$ to zero, and its log height stays $o(T)$ by the binomial
formula. Over the field of rational functions in the auxiliary entries
take the Taylor expansion at
$$
 \xi_i=-H_i(U_i)/H_i(V_i).
$$
The least weight $\sum_i j_i/r_i$ of a nonzero Taylor term is at
least the original index. Indeed $U_i+\xi_i V_i$ lies on the
hyperplane, and differentiation in $t_i$ gives a linear combination
of partial derivatives of the same order.

We prove by induction on $m$ that this scalar Taylor index is $o(1)$.
Allow any nonzero integral polynomial $G$ in the $t_i$ and a fixed
number of auxiliary indeterminates including the $U_i,V_i$. Require degree
at most $r_i$ in $t_i$, total auxiliary degree $o(T)$, and log
height $o(T)$. The substitution just made meets these bounds.

For $m=1$, multiplicity $a$ at $\xi_1$ gives divisibility by
$$
 (H_1(U_1)+t_1 H_1(V_1))^a
$$
in the integral polynomial ring. Indeed the linear factor is
primitive over the auxiliary ring since its coefficients have
disjoint variables and the normal is primitive. Here and below
one can clear denominators and remove content over an integer
polynomial ring. Products of primitive polynomials stay primitive
by reduction modulo each irreducible of the coefficient ring,
which gives the usual unique factorization argument inductively
from the integers. Taking the leading coefficient in an entry of
$U_1$ at which the normal has largest absolute coefficient gives
height at least $e^{a\eta h_1}$, since the remaining factor has
nonzero integral leading coefficient. Thus $a/r_1=o(1)$.

### A mixed derivative determinant

For $m>1$, take the coefficient matrix over the auxiliary field
with rows indexed by monomials in $t'=(t_1,\ldots,t_{m-1})$ and
columns by powers of $t_m$. A rank factorization of rank $s$ gives
$$
 G=\sum_{\nu=1}^s P_\nu(t')Q_\nu(t_m),\qquad 1\le s\le r_m+1,
$$
where each list is linearly independent over that field.

For the row vector $(P_1,\ldots,P_s)$ the derivatives of total
orders at most $s-1$ span dimension $s$ over the field enlarged by
$t'$. Indeed start at order zero with dimension one. If an increase
in the allowed order adds no dimension, the span is closed under
each derivation by the product rule. All higher derivatives then
belong to it. But Taylor expansion at $t'$ expresses all coefficient
vectors in the span of all derivatives, and these vectors have rank
$s$ by independence. This proves the assertion, also for the $Q_\nu$
in their single variable.

Write $\partial^{[\alpha]}$ for a derivative divided by the product
of the factorials of its orders. Choose $s$ independent rows as
above with left multi-indices $\alpha_i$, $|\alpha_i|\le s-1$.
The determinant
$$
 W=\det\left(
 \partial_{t'}^{[\alpha_i]}\partial_{t_m}^{[b]}G
 \right)_{1\le i\le s,\ 0\le b<s}
$$
is nonzero. Its matrix is the product of the left and right derivative
matrices, both invertible over the rational function field. Its
entries are integral polynomials since divided differentiation
multiplies monomials by binomial coefficients.

In particular $W$ factors into a polynomial in $t'$ and one in $t_m$
over the auxiliary field. Clear denominators and take primitive parts
over the auxiliary ring as in the one-variable argument. The residual
scalar lies in that ring since the product of the primitive parts
is primitive and $W$ is integral. Absorb it in either factor. Both
integral factors may involve all the auxiliary variables.

### Heights of the factors

The sum of the degrees in the individual variables of $W$ is $o(sT)$,
since the number of variables is fixed and the corresponding sum for
$G$ is $o(T)$. For each nonzero matrix entry defining $W$ the sum
of absolute coefficients has log $o(T)$. The monomial count costs
$o(T)$ in logs, and the binomial factors cost at most
$(\log 2)\sum_i r_i$. The coefficient sum is submultiplicative by
expansion. Hence the determinant has log coefficient sum at most
$s\cdot o(T)+\log(s!)=o(sT)$ since $s\le r_m+1$.

For completeness, if a nonzero integral polynomial $R$ has degree
sum $d_R$ and sum of absolute coefficients $C_R$, each integral
factor has height at most $2^{d_R} C_R$. To see this let $m(R)$ be
the mean of $\log|R|$ on the unit circles of all variables. For a
univariate polynomial with leading coefficient $a$ and roots $z_j$
the mean is
$$
 \log|a|+\sum_j\log\max(1,|z_j|).
$$
Indeed for $|z|<1$ integrate the real part of the series for
$\log(1-ze^{-it})$ term by term. For $|z|>1$ factor out $-z$
from $e^{it}-z$. For $|z|=1$ rotate and approach radially, using
$|e^{it}-r|^2=(1-r)^2+4r\sin^2(t/2)$ for $1/2\le r\le1$ and
integrability of $\log|\sin(t/2)|$. Expanding the root factors
bounds each coefficient by $2^{\deg R}\exp m(R)$.

Apply the univariate inequality successively in each variable,
integrating over the others. The means are finite by induction.
The positive log part is bounded, and taking any nonzero coefficient
polynomial in the other variables bounds the inner mean below by
its log modulus minus the degree times $\log 2$. This bounds the
integral of the negative part and discards only a null set of
identically zero slices. Thus the coefficient bound becomes
$2^{d_R}\exp m(R)$. Taking leading coefficients successively shows
$m(R)\ge0$ for integral $R$. Since means add on products and
$m(R)\le\log C_R$, the claimed factor bound follows by additivity
of degrees.

Apply this to $W$. Both factors have log height and total auxiliary
degree $o(sT)$, and degree at most $s r_i$ in each active $t_i$.
The induction applies to each factor with scale $sT$ and degrees
$s r_i$. The lists of heights restricted to their active groups
still have the required separation. Hence the two indices are
$o(1)$ in the new weights and $o(s)$ in the old. The least-weight
Taylor parts multiply without cancellation, so $W$ has index $o(s)$
in the original weights.

### The lower bound, including bounded ranks

If the index of $G$ stays at least some $0<\epsilon<1$ along a
subsequence, each left derivative has weight cost at most
$$
 \frac{s}{r_{m-1}}\le\frac{4h_{m-1}}{h_m}=o(1)
$$
since the degrees decrease eventually. Take this cost at most
$\epsilon/4$. Differentiating a Taylor term lowers its weight by
at most the cost of the derivative. Each nonzero term of the
determinant uses each column once. Its index is therefore at least
$$
 \begin{aligned}
 \sum_{b=0}^{s-1}(3\epsilon/4-b/r_m)_+
 &\ge \sum_{b=0}^{s-1}(3\epsilon/4-2b/s)_+\\
 &\ge s\int_0^1(3\epsilon/4-2t)_+\,dt\\
 &=9\epsilon^2s/64 .
 \end{aligned}
$$
Here $x_+=\max(x,0)$, $s\le r_m+1\le2r_m$, and the left endpoint
sum bounds the integral from above. This estimate holds even for
$s=1$. Addition cannot lower the least weight. The bound contradicts
the index $o(s)$ for $W$ and proves the induction.

Thus the polynomial forced by (4) cannot exist. This proves the box
lemma and the separation test (S). The selection of widely separated
counterexamples supplies no effective threshold.
