---
name: theory/g0_cycles/L15376_witt_relation_bound/_proof
desc: |
  A gap in the successive minima selects a rational subspace.
  Two conditional results on Witt vectors bound its graph.
  A small solution with the same exterior zero constraints
  then supplies an integer relation.
tags: []
sources: []
created: 2026-12-27T09:20:15Z
updated: 2026-12-27T09:20:15Z
---

# theory/g0_cycles/L15376_witt_relation_bound/_proof

***

We prove the
[[theory/g0_cycles/L15376_witt_relation_bound/_index|three-place relation bound of L15376]]
under the two hypotheses in Section 1. The small product gives a
gap between successive lattice minima. The columns up to the gap
span a subspace containing $x$. First we bound the height of its
graph by a small fraction of the gap. Then the product formula
identifies its exterior coordinates up to scale with an integer
solution of a system of bounded coefficients.

Write $\ln$ for natural logarithms, reserving $\log_2$ for binary
ones. At zero use $\ln|0|=-\infty$. The scalar height of a
reduced fraction $a/b$, $b>0$, is $\ln\max(|a|,b)$.

## 1. The two conditional inputs

The references in this section are to
[Luke Sernau's abc-lean source](https://github.com/lsernau/abc-lean/tree/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src).
We state the specific consequences assumed here. The proof uses
neither the general subspace theorem nor a choice of parameters
from its auxiliary polynomial construction.

### Witt coordinates

At an auxiliary prime $\ell$ write $K=\overline{\mathbb F}_\ell$.
Use fields $E$ extending $K$, with a nonarchimedean absolute
value trivial on $K$. Write $W(E)$ for the ring of $\ell$-typical
Witt vectors. We use full vectors, reading the first $N=m+1$
coordinates, indexed from zero. Set $q=\ell^m$. Taking the head
$u_0$ (coordinate zero) is a ring homomorphism in $u$.
A vector is a unit exactly when its head is nonzero.

A size bound $a$ for $u$ means
$$
 \ln|u_j|\le a\ell^j \qquad (0\le j\le m).
$$
Give coordinate $j$ degree $\ell^j$. The vector degrees of
a monomial in several vectors are the sums of these degrees
with multiplicities within each vector. The total degree is
their sum. All degrees of polynomials **in Witt coordinates**
below use these weights. Given real numbers $t_i$, call
$\sum_i t_i b_i$ the weight of a monomial of vector degrees
$b_i$. The $t_i$ can have either sign. Translation of a
polynomial means substitution by Witt addition.

These conventions are the ones in
[Lib/WittJet/Basic.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Lib/WittJet/Basic.lean#L50-L66)
and lines 129 to 138 there, Ball.lean lines 51 to 55,
Hasse.lean lines 35 to 40, and Disc.lean lines 86 to 91
in the same directory.

### (V) Rational vanishing with one output

Let $N,Y,A$ be positive integers and $D,H$ nonnegative reals.
Suppose
$$
 \begin{aligned}
 &256N\le Y,\qquad 2<A\le Y,\\
 &Y^{2^{35}\cdot25AN}\le H,\\
 &Y^{2^{13}\cdot25AN}(D+8)\le H .
 \end{aligned}                                                   \tag{1}
$$
Write $\Delta=Y^2$. Use $a$ original variables and $\delta$
additional ones, the latter required to be inverses of prescribed
integer polynomials in the original variables. There is one
family of three charts. A chart consists of $b$ polynomials
$Z_i$ and one multiplier polynomial $\lambda$ in all the
variables. The chart weights $\theta_i$ and multiplier bound
$\gamma_0$ are real and common to the charts. There is one
output polynomial $\mu$ in all variables. Require
$$
 a+\delta+3+3(b+2)+5\le A .
$$
Each polynomial just specified, including each one to be
inverted, must be a sum of at most $2^Y$ signed products of
at most $Y$ factors apiece. Factors may be variables or integer
constants of magnitude at most $e^D$. Empty products are allowed.

Take a rational point satisfying the inverse equations.
All original coordinates have scalar height at most $H$ and
$|\theta_i|,|\gamma_0|\le H$. For each rational place choose
a chart. At a finite place its $Z_i$ must have norms at most
one. At infinity their norms must be at most $e^{\theta_i}$.
The chosen multipliers must be nonzero, with
$$
 \sum_v\ln|\lambda_v|_v\ge\gamma_0+H/\Delta .
$$

Here is the remaining test. For each sufficiently large prime
$\ell$, choose a finite collection of polynomials $G$ over $K$
of total degree at most $\Delta q$ in the Witt coordinates
of all the variables. The collection may depend on $\ell$.
Use the canonical integer coefficients in the Witt ring when
evaluating the original integer polynomials. In every field
$E$ as above, at every Witt point satisfying the inverse
equations, require both of the following.

* For every chart, $\alpha,s\ge0$, and every chosen $G$, if
  each $Z_i$ has size bound $\alpha\theta_i+s$, then
  $\ln|\lambda_0^qG|\le q(\alpha\gamma_0+\Delta s)$.
* If $h\ge0$ bounds the sizes of **all** variables including
  inverses, and all chosen $G$ have
  $\ln|G|\le-\Delta hq$, then $|\mu_0|\le1$.

Hypothesis (V) says that under these conditions the scalar
height of the output at the rational point is $<H/\Delta$.

**Source specialization.** Use
[WittVanishing.Atlas.affineAbsLogHeight_lt](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/WittVanishing/Main.lean#L223-L235)
at round index $s=1$, with one output. Set the source depth $n$
equal to our $N$. In that declaration $N$ is a separate cutoff
for the auxiliary prime. The range condition uses $s+1=2$.
The output adds five to the required width. The ring is the
full ring of integers of $\mathbb Q$. In
[Range.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/WittVanishing/Range.lean#L295-L309)
use the rational instance at lines 86 to 90 and a chain of
length two. The degree and absolute discriminant are one,
giving $25=(2+3)^2$ and field term $8$ in (1).
Lib/Height/Absolute.lean lines 270 to 272 and 363 to 367
identify the one-output height. Lib/Elimination/Ball.lean
lines 36 to 47 gives the signed product convention.

In [Atlas/Basic.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/WittVanishing/Atlas/Basic.lean#L265-L308)
the height restriction at the rational point covers the original
variables. The choice of charts above suffices by
Atlas/OrderWithModulus.lean lines 188 to 197. The two tests
give the needed conclusion at every valuation in round one
of any chain, as follows.

Take the values of the same polynomials $G$ in the algebra of
the chain. They lie in its degree space by
Atlas/BoundedValuation.lean lines 43 to 53. At each round-zero
valuation, quotient by its kernel and pass to the fraction field.
The constants embed with trivial absolute value, since every
nonzero element of $K$ has finite order. Polynomial evaluation,
the inverse equations, and all coordinate norms are preserved.
The last ghost equals the head to power $q$ in characteristic
$\ell$. Thus the first test gives clearing for that valuation.
Apply the chain implication in the original algebra
(Basic.lean lines 142 to 147 and 209 to 230). At every round-one
valuation the chosen functions now have the decay in the second
test, with $h$ the bound on all variables
(BoundedValuation.lean lines 131 to 154). Pass to a field again
at this valuation to conclude $|\mu_0|\le1$. This procedure
does not require the chain algebra to be a domain.

### (E) Elimination of one coordinate

Let $Q$ over $K$ be a polynomial in the Witt coordinates of
$r$ vectors. Suppose each vector degree is at most $bq$ for
an integer $b\ge1$. Put
$$
 \kappa=(N(rb+1)+2)^{m+3},\qquad \ell>\kappa .
$$
Take $y\in W(K)^r$ with $Q(y)\ne0$. Suppose $x'\in W(E)^r$
has size bounds $c\ge0$ on all entries and agrees with $y$
outside one chosen index $i$ and $u$ other indices. Suppose
every coefficient of $Q(x'+Z)$ of total degree **below**
$(ub+1)q$ has log norm at most $-(\kappa+1)cq$.

Hypothesis (E) gives a nonzero polynomial over $K$ of degree
at most $\kappa$ in one variable, with log norm at most $-c$
at $x'_{i,0}$. Consequently $|x'_{i,0}|\le1$. This follows
from the size bound if $c=0$. For $c>0$ a nonzero constant
cannot satisfy the conclusion, and at norm greater than one
the highest term of a nonconstant polynomial strictly dominates.

This is the singleton choice in
[LogTangent.exists_aeval_mem_ball_of_eval_ne_zero](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Vojta/TangentVectors/Jet/Elimination.lean#L36-L55).
The set of other exceptional indices has cardinality $u$.
The [elimination degree](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/WittVanishing/JetElimination/Defs.lean#L145-L151)
takes arguments $N$ and $rb+1$, giving exponent $N+2=m+3$.

## 2. Size estimates in the Witt ring

The ghost polynomials for Witt vectors are
$$
 g_i(u)=\sum_{j=0}^i\ell^j u_j^{\ell^{i-j}}.
$$
The coordinate polynomials of the two ring operations make
all $g_i$ additive and multiplicative. For completeness these
equations give integral polynomials. Over the universal integer
polynomial ring let $\phi$ raise each variable to its $\ell$th
power. For $b_i=g_i(u)+g_i(v)$ or $g_i(u)g_i(v)$ one has
$b_i\equiv\phi(b_{i-1})\pmod{\ell^i}$ for $i>0$ by the ghost
formula. Suppose the output coordinates $a_j$ for $j<i$ have
been obtained integrally. Since $\phi(a_j)\equiv a_j^\ell$
modulo $\ell$, raising to the power $\ell^{i-1-j}$ gives
congruence modulo $\ell^{i-j}$ by the binomial theorem. Thus
$$
 \sum_{j<i}\ell^j a_j^{\ell^{i-j}}
 \equiv \phi(b_{i-1})\equiv b_i\pmod{\ell^i}.
$$
The equation for $\ell^i a_i$ now gives an integral $a_i$.
At index zero the operations are ordinary addition and
multiplication. The same recursion with $b_i=-g_i(u)$ gives
additive inverses. The ghost identities verify the ring laws
over the universal integer ring by triangularity and hence
after specialization to any ring.

By induction on $i$ the addition polynomial at index $i$ is
homogeneous of degree $\ell^i$ in the two inputs together.
For multiplication the same degree holds separately in each
input. Indeed after subtracting the earlier coordinate terms
in the ghost equality, division by $\ell^i$ does not change
the degrees. In characteristic $\ell$ the coefficient of a new unknown
coordinate of index $i$ when multiplying by $u$ is
$u_0^{\ell^i}$. Thus a nonzero head allows recursive inversion.

Size bounds consequently take maxima under addition and add
under multiplication. Integer constants have size bound zero.
A linear substitution with matrix entries of size at most
$h\ge0$ increases the maximum coefficient log norm for a
polynomial of total degree at most $d$ by at most $dh$.
The same estimate allows a translation of size at most $h$.
Indeed every term in an expanded coordinate has degree at
most its coordinate degree in the matrix entries and translation
together. The ultrametric bound passes the estimate to sums.

We need one division estimate. Suppose $u$ has size bound $a$,
$u_0\ne0$, and $u^e v$ has size bound $a'$ for an integer $e\ge0$.
Then $v$ has size bound
$$
 a'+ma-(e+m)\ln|u_0| .                                         \tag{2}
$$
Write $[b]=(b,0,\ldots)$, so $[b][b']=[bb']$ by the ghost
identities. Put $z=[u_0^{-1}]u-1$. Its head is zero and its
size bound is $a-\ln|u_0|\ge0$.

The first $N$ coordinates of $z^N$ are zero. In fact, work
first with a universal zero-head vector over the integers.
Every ghost of its $N$th power is divisible by $\ell^N$.
Induct on $i<N$. If all coordinates of the power at indices
$j<i$ are divisible by $\ell$, their contributions to ghost
$i$ are divisible by $\ell^{i+1}$ since $j+\ell^{i-j}\ge i+1$.
Hence the coordinate at $i$ is divisible by $\ell$ too.
Reduce to characteristic $\ell$. The expansion of $(1+z)^{-e}$
through $z^m$ thus suffices in depth $N$. Its coefficients
are integers. Multiplication by $[u_0^{-e}]$ gives the bound
$m(a-\ln|u_0|)-e\ln|u_0|$ for $u^{-e}$, proving (2).

## 3. Choosing the subspace and its coordinates

Use the statement's $k,r,L,D,A_v,x,d_{vi}$ and put
$$
 D_0=\sum_{v,i}d_{vi},\qquad J=2^{16}L,\qquad
 \gamma=\frac{L}{16k^2}=\frac{J}{2^{20}k^2}.
$$
The threshold gives
$$
 2^{12k}D<\gamma/1000.                                         \tag{3}
$$
Indeed $12k+14+2\log_2 k<2^{180}k^{12}\log_2 k$.

Take the lattice of $y\in\mathbb Z[1/6]^r$ with
$\ln|(A_vy)_i|_v\le d_{vi}$ at $v=2,3$. Use the real norm
$\max_i e^{-d_{\infty i}}|y_i|$. In ordinary coordinates the
covolume is
$$
 C_0=\exp\left(-\sum_{v=2,3}\sum_i d_{vi}\right)
             \prod_{v=2,3}|\det A_v|_v .
$$
Indeed the finite radii are exact powers of their primes.
At each prime the allowed module is the inverse image of
the product of balls under $A_v$. Its volume relative to
the integral module is the product of the radii divided by
$|\det A_v|_v$, by diagonalizing the change of basis over
the local integers. Multiply by a sufficiently large common
power of six to put both modules inside their integral
modules. The scaled conditions on integer vectors then depend
only on residue classes modulo two coprime prime powers.
Their indices multiply by the Chinese remainder theorem.
Undoing the scaling gives the formula and shows that this
is a full lattice.

Choose columns $m_j$ successively of least norm outside the
span of those already chosen. Let $M$ be their matrix and
$\tau_j$ their nondecreasing log norms. As $x$ is admissible,
$\tau_1\le0$. We claim
$$
 -6rD\le D_0+\sum_j\tau_j\le r\ln2 .                            \tag{4}
$$
For the lower bound, the three local log norms of the nonzero
$\mathbb Z[1/6]$-integer $\det M$ sum to at least zero. At the
real place expand this determinant. At the two primes expand
$\det(A_vM)$ and divide by $\det A_v$. This gives
$$
 0\le D_0+\sum_j\tau_j+\ln(r!)
                    -\sum_{v=2,3}\ln|\det A_v|_v .
$$
Each nonzero integer $\det A_v$ has ordinary log magnitude at
most $rD+\ln(r!)\le2rD$. This proves the first inequality.

For the upper bound use a lattice basis adapted to the spans
of the first $j$ columns. Such a basis exists as the lattice
intersections with these spans have successive quotients free
of rank one. Each inclusion is saturated since the underlying
spaces are real linear. For large $R$, some translate of
the norm ball of radius $R$ contains at least
$(2R)^r\exp(\sum_i d_{\infty i})/C_0$ lattice points by
averaging over a fundamental domain. Reduce the $j$th basis
coordinate modulo the least power of two $a_j>2R e^{-\tau_j}$.
If distinct points agree in every residue, let $j$ be the
last coordinate where they differ. Divide their difference
by $a_j$. As $a_j$ divides every earlier modulus, this gives a
lattice point outside the preceding span with norm $<e^{\tau_j}$.
This is impossible. Hence the count is at most
$\prod_j a_j\le(4R)^r\exp(-\sum_j\tau_j)$. Comparison gives the
upper bound in (4), using $|\det A_v|_v\le1$.

Every $|\tau_j|\le160L$. For the upper bound, the axes scaled
by $6^{64L}$ fit the finite conditions and
$64\ln6+32<160$. For the lower bound the adjugate formula gives
log norms at most $32L+2rD$ at either prime for each entry of
$m_j$. Apply the product formula to a nonzero entry, using the
real upper bound $32L+\tau_j$ and (3).

By $D_0\le-L/4$, (3) and (4), $\sum_j\tau_j\ge L/8$. Thus
$\tau_r\ge L/(8k)$. Since $\tau_1\le0$, for some $1\le d<r$
$$
 \tau_{d+1}>0,\qquad \tau_{d+1}-\tau_d\ge\gamma .
$$
Otherwise all increments of the positive parts together would
be at most $r\gamma$. Fix such a $d$. The first $d$ columns
span a space containing $x$ since its norm is less than
$e^{\tau_{d+1}}$.

Put $M'=6^{-64L}M$ and define
$$
 \begin{aligned}
 d'_{vi}&=d_{vi}+64L\ln v &&(v=2,3),\\
 d'_{\infty i}&=d_{\infty i}+32L,\\
 t_j&=\tau_j-64L\ln6-32L .
 \end{aligned}
$$
Then $0\le d'_{vi}\le192L$, $|t_j|\le J$, and
$$
 \begin{aligned}
 \sum_{v,i}d'_{vi}+\sum_j t_j&\le r\ln2,\\
 \ln|(A_vM')_{ij}|_v&\le d'_{vi}+[v=\infty]t_j .
 \end{aligned}                                                   \tag{5}
$$
Here brackets denote indicators. Entries of $M'$ have scalar
height at most $8J$. They are integral away from two and three,
with real log norm at most $160L$ and log norms at the two
primes at most $32L+2rD+64L\ln3\le162L$. Summing the positive
parts gives the claimed height bound.

Fix a permutation $\pi$ so that on rows
$\pi(1),\ldots,\pi(j)$ the first $j$ columns have nonzero
determinant, for **every** $j$. Choose the rows backwards by
expanding each determinant in its last column. Put
$I=(\pi(1),\ldots,\pi(d))$. For a matrix $V$ with these minors
invertible write
$$
 C(V)=V_{*,1:d}(V_{I,1:d})^{-1}.
$$
The rows in $I$ give the identity in the indicated order.
We next bound the scalar heights of $C(M')$.

## 4. Parameters and charts for (V)

Set
$$
 \begin{aligned}
 N&=m+1=2^{64}k^5,& B&=2^{32}k^3N,\\
 B_1&=B+B/(16k),& \eta&=1/(2^{28}k^2)=\gamma/(256J),\\
 Y&=B^{N+3},& \Delta&=Y^2=B^{2m+8},\\
 A&=20r^2,& H&=8J.
 \end{aligned}
$$
Both $B_1$ and $\eta B$ are integral. We have
$B\ge256(r+1)N$ and
$$
 \begin{aligned}
 \log_2Y&=(N+3)(96+8\log_2 k)\le64N\log_2 k,\\
 2^{40}AN\log_2Y&\le2^{179} k^{12}\log_2 k .
 \end{aligned}
$$
The threshold therefore gives $Y^{2^{40}AN}D\le J$.
This implies (1) since $25\cdot2^{35}<2^{40}$, $D+8\le2D$,
$256N\le Y$, and $2<A\le Y$.

For $v=2,3$ put
$$
 \begin{aligned}
 u_v&=v^{\lceil J/(B\ln v)\rceil},& T_v&=\ln u_v,\\
 c_{vi}&=\lceil d'_{vi}/T_v\rceil,&
 e_v&=B\left(\sum_i c_{vi}+\eta B+2mr\right).
 \end{aligned}
$$
Then $J/B\le T_v\le2J/B$, $0\le c_{vi}\le B$, and $e_v$ is
a positive integer. The upper bound for $T_v$ uses $J/B\ge\ln3$.

Use original variables $V,U_2,U_3$ with values $M',u_2,u_3$.
Include the inverses of all $r$ minors selected by $\pi$.
Each chart, indexed by $w\in\mathcal S$, contains the two
scalar variables with weights $T_2,T_3$ and the matrix entries
$$
 U_2^{c_{2i}}U_3^{c_{3i}}(A_wV)_{ij}
 \quad\text{of weights}\quad
 d'_{\infty i}+t_j+\sum_{v=2,3}c_{vi}T_v .
$$
Use the same multiplier $\lambda=U_2^{e_2}U_3^{e_3}$ everywhere,
with $\gamma_0=-J$. The output is any one entry of $C(V)$,
written by Cramer's rule as a signed minor times an inverse.

The required width is
$$
 r^2+2+r+3+3(r^2+4)+5=4r^2+r+22\le A .
$$
Each defining polynomial uses at most $r!$ signed products
by determinant or row expansion. This is at most $2^Y$.
The product lengths are at most $Y$ since $2B+2,r+1\le Y$
and $2rB+e_2+e_3\le B^5\le Y$ by $m,r\le B/64$. All integer
factors satisfy the stated bound.

The original variables have the required heights. All weights
have magnitude at most $8J$ by (5) and $c_{vi}T_v\le d'_{vi}+T_v$.
At each place in $\mathcal S$ use its own chart. At either
prime the power of the corresponding scalar makes each row
integral by rounding up. At infinity (5) gives the required
real bounds. Elsewhere use the identity frame, which is integral.
The chosen multiplier is one fixed nonzero rational number, so
its log norms sum to zero, at least $-J+8J/\Delta$.

## 5. A polynomial with ten degree constraints

Let $\ell$ exceed $\Delta$ and both ordinary determinant
magnitudes at the two primes. All $A_v$ are then invertible
over $W(K)$. Put
$$
 w_i=t_i-\gamma[i>d] .
$$
The $w_i$ are nondecreasing by the gap. They lie in $[-J,J]$
because $w_{d+1}\ge t_d$. Given $f\in[-1,1]^r$ we impose
a condition on a monomial of vector degrees $a_i$ by requiring
$$
 \left|\sum_i f_i(a_i-Bq)\right|\le\eta Bq .                    \tag{6}
$$
We need a nonzero homogeneous polynomial $Q$ over $K$ with
two properties.

* Every monomial of $Q$ has $a_i\le B_1q$ for each $i$ and
  satisfies (6) for $f_{\pi(i)}=w_i/J$.
* For each $v\in\mathcal S$, every monomial of $Q(A_v^{-1}Z)$
  satisfies (6) for the three vectors with entries
  $d'_{\infty i}/J$, $c_{2i}/B$ and $c_{3i}/B$, respectively.

To count the forbidden coefficients, sample a monomial by
taking independent exponents $b_{ij}\ge0$ with probabilities
proportional to $\exp(-\beta\ell^j b_{ij})$, where
$\beta=N/(Bq)$. With $h=\ell^j$ the mean and variance of
$hb_{ij}$ are
$$
 \frac{h}{e^{\beta h}-1}\in[1/\beta-h,1/\beta],
 \qquad \frac{h^2}{4\sinh^2(\beta h/2)}\le1/\beta^2 .
$$
Here the lower mean bound uses $1-e^{-t}\le t$. Since
$\sum_{j=0}^m\ell^j\le2q$, each $a_i$ has mean in
$[Bq-2q,Bq]$ and variance at most $(Bq)^2/N$. The signed
sum in (6) has mean of magnitude at most $2rq<\eta Bq/2$
and variance at most $r(Bq)^2/N$. By Chebyshev's inequality
its failure probability is at most $4r/(N\eta^2)$. The sum
of the failure probabilities for the individual upper bounds
$B_1q$ is at most $256rk^2/N$. Thus for ten instances of (6)
and the individual bounds the sum is at most
$$
 \frac{40r}{N\eta^2}+\frac{256rk^2}{N}<1 ,
$$
using $N\eta^2=256k$.

Given the total degree, the law is uniform on all monomials
of that degree. Hence for some degree the sum of the numbers
of forbidden monomials across these tests is smaller than the
dimension of that homogeneous polynomial space. Each change
of variables acts linearly on this space by Section 2.
Setting the forbidden coefficients to zero gives fewer
homogeneous equations than unknowns. This proves existence
without any independence assumption on the changes of variables.
The total degree of $Q$ is at most $rB_1q\le2rBq$.

## 6. The first valuation test

In $Q(VZ)$ take the coefficients in $Z$ of all monomials of
weight at most $P_0q$ with respect to $t$, where
$$
 P_0=B\left(\sum_j t_j-3\gamma/4\right).
$$
These are the polynomials $G$ for (V). We may restrict to the
finitely many monomials of degree at most $2rBq$. Each
coefficient is a polynomial in the Witt coordinates of $V$ of
degree at most $2rBq\le\Delta q$ by the multiplication degrees.

Fix a chart indexed by $w\in\mathcal S$ and a Witt point with
the prescribed size bounds for $\alpha,s\ge0$. If either
$U_v$ has zero head, $\lambda_0=0$ and the test follows.
Otherwise write
$$
 a_v=\alpha T_v+s,\qquad b_v=\ln|(U_v)_0|\le a_v
 \qquad(v=2,3).
$$
Use (2) twice to remove the powers of the two scalars.
The entry $(A_w V)_{ij}$ has size bound
$$
 \alpha(d'_{\infty i}+t_j)+s+
      \sum_{v=2,3}(c_{vi}+m)(a_v-b_v).                           \tag{7}
$$
We dropped the nonpositive term $-s\sum_v c_{vi}$.

Expand $Q(A_w^{-1}Z)$ first, then substitute $(A_wV)Z$.
For each monomial of the first expansion write $a_i^*$ for
its vector degrees. In every resulting term the degrees used
in the matrix entries of row $i$ sum to $a_i^*$. The degrees
in column $j$ sum to the final vector degree of $Z_j$.
Indeed in a weighted coordinate of a row sum, addition
distributes its degree among the products. Each product
uses its allocated degree on **both** factors. This justifies
the exact column weights even if some $t_j$ are negative.

By (6) the cost against $d'_{\infty i}$ is at most
$Bq(\sum_i d'_{\infty i}+\eta J)$. For each prime
$$
 \sum_i a_i^*(c_{vi}+m)
 \le Bq\left(\sum_i c_{vi}+\eta B+2rm\right)=qe_v .
$$
Each $a_v-b_v$ is nonnegative, and the column cost is at most
$P_0q$. Adding $q\ln|\lambda_0|=q\sum_v e_v b_v$ to the
estimate from (7) thus gives
$$
 \begin{aligned}
 \ln|\lambda_0^q G|&\le q\big(\alpha R+s(2rB+e_2+e_3)\big),\\
 R&=P_0+B\sum_i d'_{\infty i}+B\eta J+\sum_{v=2,3}e_v T_v .
 \end{aligned}
$$
Using $c_{vi}T_v\le d'_{vi}+T_v$, $T_v\le2J/B$ and (5)
yields
$$
 \frac R B\le-\frac{3\gamma}{4}+r\ln2+5\eta J
             +\frac{4J}{B}(r+2mr)\le-\frac\gamma2 .
$$
Indeed $r\ln2\le\gamma/16$ by (3), $5\eta J=5\gamma/256$,
and the last positive term is at most $3\gamma/1024$ since
$r+2mr\le3kN$, $J=2^{20}k^2\gamma$, and $B=2^{32}k^3 N$.
As $B\gamma\ge2J$ and $2rB+e_2+e_3\le\Delta$, the first
test holds with $\gamma_0=-J$.

## 7. The second valuation test and the graph bound

Let $h\ge0$ bound all variable sizes at a Witt point with
$\ln|G|\le-\Delta hq$ for every selected coefficient.
Write $\Pi$ for the row permutation with $(\Pi y)_i=y_{\pi(i)}$.
The chosen minors are units since the inverse equations hold.
Choose a unit upper triangular matrix $U$ such that $\Pi VU$
is lower triangular. For column $j$ subtract a combination
of the preceding original columns to cancel the entries in
its first $j-1$ selected rows. Cramer's rule uses the inverse
of the corresponding leading minor, so entries of $U$ have
size bound $(r+1)h\le Bh$. The inverse $U^{-1}$ has bound
$rBh$ by cofactors. Likewise $V^{-1}$ has bound $rh$ using
the inverse full determinant. Put $F=VU$. Then $F^{-1}$
has bound $B^2h$.

Consider $Q(FZ)$ first as $Q(V(UZ))$. In the upper triangular
substitution each vector uses only variables of the same or
higher weight parameter $t_i$. Homogeneity therefore prevents
any decrease in weight. For the coefficients of weight
$\le P_0q$, Section 2 gives the log norm bound
$$
 (-\Delta+2rB^2)hq .                                           \tag{8}
$$

Now use $(Q\circ\Pi^{-1})(\Pi FZ)$. For every surviving term of
vector degrees $b_i$, some contributing monomial of $Q$ has
degrees $a_i$ with
$$
 \sum_i w_i b_i\le\sum_i w_i a_{\pi(i)}
                  \le Bq\left(\sum_i w_i+\eta J\right).
$$
The first inequality uses the lower triangular matrix and
the ordered $w_i$. The second uses the **fixed** permutation
in (6). In particular if
$$
 \sum_{i>d} b_i<((r-d-1)B_1+1)q ,                              \tag{9}
$$
then
$$
 \begin{aligned}
 \sum_i t_i b_i
 &\le Bq\left(\sum_i t_i+\eta J\right)\\
 &\quad+\gamma q\big(-B+(r-d-1)(B_1-B)+1\big)\\
 &\le P_0q .
 \end{aligned}
$$
Indeed $(r-d-1)(B_1-B)+1\le B/8$ and $\eta J=\gamma/256$.
Thus (8) bounds every coefficient satisfying (9).

Take any $y\in W(K)^r$ with $Q(y)\ne0$ and set $x'=C(V)y_I$.
All entries of $x'$ have size bound $c=(r+1)h$ by the
minor formula. We have $x'_I=y_I$ as full Witt vectors.
Also $F^{-1}x'$ has zero entries beyond $d$, since the upper
triangular change preserves the span of the first $d$ columns.
In the identity
$$
 Q(x'+Z)=(Q\circ F)(F^{-1}x'+F^{-1}Z)
$$
every term of degree below $((r-d-1)B_1+1)q$ comes from a
monomial satisfying (9). The last $r-d$ variables are only
linearly substituted, so their full degree persists. The new
substitution has size bound $2B^2h$ on all coefficients and
the translation. Thus the coefficients in this degree range
have log norms at most
$$
 (-\Delta+2rB^2+4rB^3)hq\le-(\kappa+1)cq ,
$$
where $\kappa=(N(rB_1+1)+2)^{m+3}$. Indeed
$$
 \begin{aligned}
 N(rB_1+1)+2&\le B^2,\qquad \kappa\le B^{2m+6}<\ell,\\
 2rB^2+4rB^3+(r+1)(B^6+1)&\le B^8
 \end{aligned}
$$
by $B\ge256(r+1)N$. To see why this suffices, divide the
required inequality
$$
 2rB^2+4rB^3+(r+1)(\kappa+1)\le\Delta
$$
by $B^{2m}$. The left side is then at most the expression
bounded by $B^8$ above, and $\Delta/B^{2m}=B^8$.

For each $i\notin I$ apply (E) with $u=r-d-1$, $b=B_1$.
It gives $|x'_{i,0}|\le1$. Choose $d$ such points $y$ with
independent projected head vectors on $I$. The product of the
$d$ copies of $Q$ in distinct variables and the determinant
of those projected heads is a nonzero polynomial. The infinite
field $K$ admits an evaluation where it is nonzero, and any
finite coordinate values extend to full Witt vectors.
Inverting the resulting head matrix over $K$ costs nothing
in norm. It follows that every entry of $C(V)$ has head of
norm at most one, including its identity rows. This is the
second valuation test.

Apply (V) separately to the individual graph entries. We have
proved the scalar height bound
$$
 h(C(M')_{ij})< g_*=\frac{8J}{\Delta}.                          \tag{10}
$$

## 8. Obtaining an integer relation independent of $L$

Use the primitive integer exterior vector $w$ of the span
of $m_1,\ldots,m_d$, indexed by increasing $d$-sets. Write
$h_w=\ln\|w\|_\infty$ for its log maximum magnitude. Take
the minors of $C(M')$ and clear the product of all its entry
denominators. Since each monomial uses each entry at most once,
(10) gives
$$
 h_w\le 2r^2 g_*+\ln(r!)\le\gamma/100 .
$$
Indeed $\Delta\ge B^8>3200 k^2 J/\gamma$ and (3) bounds the
factorial term. The primitive vector can only be smaller than
the cleared vector.

Let $A_v^{(d)}$ be the matrix of $d$-minors of $A_v$. Seek an
integer exterior vector $z'$ satisfying
$$
 (A_v^{(d)}z')_I=0
 \quad\text{whenever}\quad (A_v^{(d)}w)_I=0                 \tag{11}
$$
for all three places and all $d$-sets $I$. There are
$n=\binom rd\le2^k$ unknowns. The integer coefficients have
magnitude at most $e^{2rD}$, and $w$ is a nonzero solution.
Choose a maximal nonsingular minor, let one free coordinate
equal its determinant, and put the others equal to zero.
Solving on those rows by Cramer's rule gives a nonzero
integer solution of the entire system. At rank zero take a
coordinate vector. In either case
$$
 h_{z'}=\ln\|z'\|_\infty\le\ln(n!)+2nrD\le2^{4k}D .
$$

We show that $z'$ is proportional to $w$. Write
$m_1\wedge\cdots\wedge m_d=\rho w$ with $\rho\ne0$.
Primitivity implies $\rho\in\mathbb Z[1/6]$ by taking an
integer linear combination of coordinates. Thus
$\sum_{v\in\mathcal S}\ln|\rho|_v\ge0$.

If $(A_v^{(d)}z')_I$ is nonzero then $(A_v^{(d)}w)_I$ is a
nonzero integer by (11). Its ordinary log magnitude is at most
$h_w+4rD$ by expansion over at most $2^r$ minors. Thus its
local log norm is at least $-h_w-4rD$ at every place. Also
the local log norm for $z'$ in that coordinate is at most
$h_{z'}+4rD$. Take their ratio and use the original bounds
on the columns of $A_vM$ to estimate the coordinate for
$\rho w$. With $\epsilon_v=[v=\infty]$ we obtain
$$
 \begin{aligned}
 \ln|(A_v^{(d)}z')_I|_v
 &\le\sum_{i\in I}d_{vi}+\epsilon_v\sum_{j\le d}\tau_j\\
 &\quad-\ln|\rho|_v+h_w+h_{z'}+10rD .
 \end{aligned}                                                \tag{12}
$$
This includes $\ln(d!)$ from the real determinant expansion.
The inequality also holds at zero.

Let $C$ be an increasing set of $r-d$ column indices different
from $\{d+1,\ldots,r\}$. Consider the scalar
$$
 z'\wedge\bigwedge_{j\in C}m_j .
$$
If it is nonzero the three log norms sum to at least zero
by the product formula. To bound them above apply $A_v$,
expand in complementary row sets and divide by $\det A_v$.
At infinity summing and expanding the remaining minors costs
at most $\ln(2^r r!)$. The two finite determinant divisions
cost at most $4rD$ together. By (12) the sum is at most
$$
 \begin{aligned}
 &D_0+\sum_{j\le d}\tau_j+\sum_{j\in C}\tau_j
                  +3(h_w+h_{z'})+50rD\\
 &\qquad\le r\ln2-\gamma+3(h_w+h_{z'})+50rD<0 .
 \end{aligned}
$$
The comparison uses (4) and the loss of at least one gap on
replacing the last $r-d$ indices by $C$. The strict sign follows
from (3), $r\ln2\le\gamma/16$, and the two height bounds.

All these scalars therefore vanish. In the exterior basis
formed from the columns of $M$ only the coordinate on the
first $d$ columns can remain. Hence $z'$ is proportional to
$w$, so $x\wedge z'=0$. Take a nonzero coordinate of $z'$
and adjoin one index outside its $d$-set. In that coordinate
of $x\wedge z'$ the coefficients on $x$ are signed entries
of $z'$ and zeros, with at least one nonzero. This gives the
required integer vector $z$ with $\ln\|z\|_\infty\le2^{4k}D$.
