---
name: theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/poles
desc: |
  At cuts separated by order sN², comparison modulo a pole
  reduces the logarithmic heights to order N for fixed s.
  A finite-rank unit equation makes the error in comparing
  slopes independent of s.
tags: []
sources: []
created: 2026-12-26T11:42:40Z
updated: 2026-12-26T11:42:40Z
---

# theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/poles

***

For [[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/_index|L15512]]
keep the [[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/_proof|boundary notation]],
the [[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/translations|rational series (10)]],
and the [[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/directions|factorization by direction]].
Write $P\mu_+=Q$ in lowest terms with $P$ a product of factors
$$
 f(X^U),\qquad U=\sum_{j=1}^l v_j U_j,\qquad
 v\in\mathbb Z^l\ \text{primitive},\qquad w(v)>0,                \tag{11}
$$
where $f$ is primitive irreducible in $\mathbb Z[t]$ with
$f(0)\ne0$. The symbol $X^U$ means the monomial of vector
$v$ in the basis with lifts $U_j$. Thus $U\asymp N$.
At least one factor occurs since $\mu_+$ is infinite.
Write $P(q),Q(q)$ for evaluations at $(q^{U_1},\ldots,q^{U_l})$.
All exponents appearing are $O(N)$ and $P(q)$ tends to its
nonzero constant coefficient.

## The same denominator at both cuts

First we have the exact identity
$$
                           P(q)z_0=Q(q).                         \tag{12}
$$
For each exponent $u$ of $P(q)$ use (3) at zero, cutting at
$\lfloor(KN-u)/g\rfloor$. Fix $K$ larger than the weights
occurring in $P,Q$, avoiding all uncollected weights in
$P\mu_+$. Only boundedly many labels enter for this $K$.
Their contributions collect exactly to $Q(q)$ by (7) and
(10), for all sufficiently large $N$. Indeed positive weight
corresponds to the labels after the origin, and each tile cut
eventually includes just the terms below weight $K$. The total
remainder is $O_K(q^{KN})$ by (6). The denominator of the
difference in (12) is at most $\exp(C' N)$ with $C'$ independent
of $K$, by clearing the fixed lists in $P,Q$ and using
$\log b\le CN$. Take $K\log(1/q)>C'$ to get (12).

At any $H$ satisfying (5) there is also an exact identity
$$
           P(q)z_H=Q_H=\sum_{j=1}^J c'_j q^{L_j}                 \tag{13}
$$
with $J=O(1)$, $|L_j|=O(N)$, and $c'_j$ from a fixed finite
set of nonzero rationals. These bounds are independent of $s$.

Indeed (12) clears the denominator of $P(q)z_H$ outside two
and three up to a fixed factor. To see this, let $p>3$.
If $\operatorname{ord}_p b>\operatorname{ord}_p b(B)$ then
$z_0$ and $z_H$ both have valuation $-\operatorname{ord}_p b$.
Otherwise the denominator at $p$ of either state difference
divides the $p$ part of $b(B)$. Use that $P(q)$ is integral at
$p$ and that $Q(q)$ has bounded denominator there supported
on the fixed coefficient primes. At two and three $z_H$
itself is integral.

Write $q=A_0/B_0$ in lowest terms. Fix an integer $K_0$
so every exponent $u$ of $P(q)$ lies in $[0,(K_0-1)N]$
eventually. Look at all
$$
 u+T_i-T_H,\qquad
 H\le i\le H+\lceil(K_0+2)N/g\rceil,\qquad c_i\ne0.
$$
There are uniformly boundedly many by (5). By (6) they differ
from $u+g(i-H)$ by $O(1)$ and their coefficients range over a
fixed finite set since $E_i-E_H$ is bounded. For a fixed small
$0<\delta'<1$ choose $K\in[K_0,K_0+1]$ so no such exponent is
within $2\delta' N$ of $KN$. The excluded total length in the
$K$ interval is at most $4\delta'$ times the bound on the number
of exponents. Here $K$ may vary.

For each $u$ cut (3) from $H$ at
$H+\lfloor((K+\delta')N-u)/g\rfloor$. By the missing band
the retained powers have exponents between $-O(1)$ and $KN$.
Let $Y$ be $P(q)z_H$ minus this retained sum. The denominator
of $Y$ divides a fixed multiple of $B_0^{\lceil KN\rceil}$
by the preceding denominator bounds. The terminal terms in (3)
give
$$
 |Y|\ll q^{(K+\delta')N},\qquad
 \operatorname{ord}_p Y\ge (K+\delta')N\operatorname{ord}_p A_0-O(1)
                      \quad(p\mid A_0).
$$
The latter uses bounded denominators of the endpoint states at
these primes. If $Y\ne0$ its magnitude is at least a constant
times $A_0^{(K+\delta')N}/B_0^{KN}$, also for $A_0=1$.
Since $B_0>1$, this contradicts the real bound and proves (13).

Write $T=T_H$, $E=E_H$. By (4) and (5),
$$
 T=gH+O(sN),\qquad E=O(sN).
$$
Now (3), (12), and (13) give
$$
 Q(q)-q^T\lambda^E Q_H
       =P(q)\sum_{0\le i<H}q^{T_i}\lambda^{E_i}c_i.              \tag{14}
$$
Away from two and three the sum on the right has denominator
dividing a fixed integer, even after many laps.

## Arithmetic inputs

For a number field use the usual absolute values over
$\mathbb Q$ with $|p|_p=1/p$, raising their extensions to the
local degree divided by the field degree. Thus the product
formula holds. Write $h(y)=\sum_v\log\max(1,|y|_v)$ and
$\mathcal H([x])=\prod_v\max_i|x_i|_v$ for logarithmic scalar
height and multiplicative projective height. Use the following
statement-level imports, all with claims checked and proofs
unverified.

* [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|The rational Subspace Theorem]]
  in fixed dimension $d\ge2$ applies to a primitive integer
  vector $x$ and fixed independent rational forms
  $L_{1v},\ldots,L_{dv}$ at each of finitely many places $S$
  including infinity. For fixed $\epsilon>0$, the inequality
  $\prod_{v\in S}\prod_i|L_{iv}(x)|_v<\mathcal H([x])^{-\epsilon}$
  puts $x$ in finitely many proper rational subspaces. The
  height here is the sup norm of a primitive integer vector.
* [[../library/levin_2019_gcd_vojta_blowups/outside_s|Levin's Theorem 3.2]]
  applies to two fixed coprime polynomials $F_1,F_2$ over a
  number field at tuples $y$ of $S$-units, where $S$ is finite
  and includes the infinite places. Given $\epsilon>0$, off
  finitely many translates of proper algebraic subgroups of
  the torus, the following sum is less than
  $\epsilon\max_j h(y_j)$.
$$
 \mathcal G_S(F_1(y),F_2(y))
 =\sum_{v\notin S}\max\{0,-\log\max(|F_1(y)|_v,|F_2(y)|_v)\}.
                                                                    \tag{15}
$$
Each such translate satisfies a nontrivial monomial equation
with constant right side. Indeed, on a proper subgroup there
is a nonzero Laurent polynomial vanishing identically. Take
one with fewest monomials. Translating by any subgroup point
and subtracting a multiple to kill one term kills all, so the
ratio of two distinct monomials is one on the subgroup.

* [[../library/evertse_schlickewei_schmidt_2002_linear_equations_multiplicative_group/theorem_1_1|The finite-rank unit equation theorem]]
  gives only finitely many term ratios in minimal vanishing
  sums of bounded length from a fixed finite-rank subgroup of
  $\overline{\mathbb Q}^{\,\times}$. Divide by the negative of
  one term, adjoining $-1$ as needed, to get a nondegenerate
  solution with coefficients one in a fixed product group
  for each length. The radical of a finitely generated group
  still has finite rank, since each element has some positive
  power in the group.

## Mass from one root of each factor

Fix (11), let $e=\deg f$, and form the nonzero integer
$F=B_0^{eU} f(q^U)$ for all large $N$. It has
$$
 \log|F|=eU\log B_0+O(1),\qquad \operatorname{ord}_p F=o(N)
                       \quad\text{for each fixed prime }p.
$$
At the primes of $A_0B_0$ use the constant and leading
coefficients, respectively. Else take the vector of powers
$q^{jU}$ indexed by the nonzero coefficients of $f$, including
$j=0,e$. There are at least two. Clear by the $S$-unit
$B_0^{eU}$ to a primitive vector with height $B_0^{eU}$,
taking $S$ to contain infinity, $p$, and the primes of
$A_0 B_0$. Use coordinate forms except at $p$, where the
form for $j=0$ is replaced by the combination $f$.
Independence follows from $f(0)\ne0$. The product of forms
is $|f(q^U)|_p$ by the product formula. Valuation comparable
with $N$ on a subsequence would give a fixed proper subspace
containing infinitely many such points by the Subspace
Theorem. A nonzero polynomial in $q^U$ cannot vanish on
that sequence since $U\to\infty$.

In a splitting field omit any fixed finite set $S$ containing
the infinite places, those above two and three, and all places
needed to make the roots and leading coefficient units outside
$S$. By factoring $F$, one root $\alpha$ on a subsequence has
$$
       \sum_{v\notin S}\log^+ |q^U/\alpha-1|_v^{-1}\gg N.         \tag{16}
$$
Indeed the contributions for all roots sum to $\log|F|-o(N)$.
Each further fixed finite enlargement of $S$ costs $o(N)$
by domination by the contributions of $F$. A fixed field
extension merely redistributes these contributions by local
degrees. Select a root for every distinct irreducible factor
on a common subsequence **before** choosing $s$.

## Dividing the long exponent

For fixed $s$ choose $H$ as in (5). For one factor write
$$
 T=mU+L,\qquad 0\le L<U,\qquad
 y=q^U/\alpha,\qquad R=Q(q)-\lambda^E q^L\alpha^m Q_H.
$$
Thus $m\asymp sN$ for large $N$ and each individual term in
$R$ has logarithmic height $O_s(N)$. Enlarge $S$ to include
the primes of all nonzero tile and polynomial coefficients
and the finite coefficient set in (13). At every remaining
place where $y-1$ has positive valuation, $R$ is divisible
locally by $y-1$. Indeed $P(q)$ contains $f(q^U)$ and (14)
gives the divisibility before replacing $q^{mU}$ by
$\alpha^m$. The replacement costs a multiple of $y^m-1$.
Thus $\mathcal G_S(y-1,R)\gg N$ by (16).

We claim that on a further subsequence there are a fixed
rational $\tau$, integer exponents $J$ with $|J|\ll N$,
and a constant $\xi$ such that, modulo roots of unity,
$$
                    \lambda^E\alpha^{m+\tau}q^{L+J-\tau U}=\xi .
                                                                    \tag{17}
$$
The bound for $|J|/N$ and a finite set of possibilities for
$\xi$ are independent of $s$. No uniform bound on $\tau$
is required. Rational powers in these equalities are
unambiguous modulo roots of unity.

To prove this, fix the number and coefficients of the terms
in $Q_H$ on a subsequence. Form a multiplicative group of
sequences generated by $q^{U_j}$, the powers $q^{L_j}$ in
(13), $\lambda^E q^L\alpha^m$, and $y$. All values belong
to $\Gamma=\langle 2,3,\alpha\rangle$. For each monomial
equality to an algebraic constant, arrange by diagonal
extraction that it is eventually true or eventually false.
There are only countably many tests. Modulo eventually
constant sequences this finitely generated group is now
torsion-free. If a power is constant, its base has only
finitely many possibilities and so is eventually constant.

Choose a basis of the quotient with monomial lifts
$Y_1,\ldots,Y_a$ such that
$y=cY_1^k$, $c\in\Gamma$, $k\ge1$, using that $y$ is
nonconstant. The basis values have logarithmic heights
$O_s(N)$ and avoid any fixed finite list of proper translates,
since each would require a nontrivial monomial equality.
Express $R$ as a Laurent polynomial $\mathcal R$ in this
basis, retaining the eventual constants. Then
$$
        \mathcal R(\zeta,Y_2,\ldots,Y_a)=0
                 \quad\text{identically for some } c\zeta^k=1.
                                                                    \tag{18}
$$
If $\mathcal R$ is zero this is immediate. Otherwise clear
its Laurent monomials, whose values are units outside $S$.
A nonzero constant after clearing would have bounded
contribution to the gcd. If the cleared polynomial and
$cY_1^k-1$ were coprime, (15) with a sufficiently small fixed
$\epsilon$ for this $s$ would contradict the lower bound
$\gg N$. A common factor gives (18), extending the field
to split it if necessary.

The part from $Q$ in (18) stays nonzero. Complete $v$ to
a basis of the original exponent lattice. Its first monomial
$q^U$ specializes to $\alpha$. The other basis elements
remain independent modulo the first new basis direction.
Indeed a combination in that direction could be raised to
the $k$th power to give a relation with $y$, contrary to
independence modulo constants of the original powers.
Thus distinct monomials in these other elements stay
distinct. Their coefficients in $Q$ are rational Laurent
polynomials in the first monomial and cannot all vanish at
$\alpha$, or $f(X^U)$ would divide $Q$.

Take a coefficient in the remaining variables for which the
part from $Q$ is nonzero. Split the vanishing sum of individual
terms of that coefficient into minimal vanishing subsums.
Some part meets both sides. The number of terms is bounded
independently of $s$. Their scalar coefficients lie in the
radical of the group generated by $\Gamma$, signs, and the
two finite original coefficient sets. Indeed a basis change
only introduces eventual constants in $\Gamma$, and
$\zeta^k=c^{-1}$. This single group works for every $s$.
The finite-rank unit equation theorem therefore puts every
ratio in this minimal part in a fixed finite set, including
after removing the two original coefficients.

Choose such a ratio crossing from $Q$ to the second term of
$R$, with that second term in the numerator. Before
specialization and without original coefficients it is
$\lambda^E q^{L+J}\alpha^m$, where $J$ is an exponent in
$Q_H$ minus one in $Q(q)$. The uniform bound follows from
(13). It is a constant times $Y_1^b$ for some integer $b$,
as the other exponents agree. Specialization multiplies its
value by $y^{-b/k}$ modulo roots of unity. This proves (17)
with $\tau=b/k$, fixing the pair of terms on the subsequence.

## Comparing the slopes

For one fixed $s$ in (17) compare two indices with different
$m$, possible since $m\to\infty$. The constants cancel and
the difference of the exponents on $\alpha$ is nonzero, even
if the corresponding powers coincide. This gives, modulo
roots of unity,
$$
                        \alpha=\lambda^{-\ell}q^\kappa            \tag{19}
$$
for fixed rationals $\ell,\kappa$. These exponents are unique
by multiplicative independence of the positive rationals
$q,\lambda$. Clearing the rational powers and torsion shows
that the same pair works for every conjugate of $\alpha$.

Now for each fixed $s$ apply (17) to all factors on common
cuts $H$, passing to further subsequences as needed. The
roots, and thus (19), were fixed independently of these
choices. After substitution the two expressions
$$
            E-\ell(m+\tau),\qquad
            T+J-(U-\kappa)(m+\tau)
$$
range over fixed finite sets, by uniqueness of rational
exponents and the uniform finite set for $\xi$. Eliminating
$m+\tau$ gives
$$
                     E=\frac{\ell T}{U-\kappa}+O(1),               \tag{20}
$$
uniformly in $s$, since $|J|\ll N$ and $U-\kappa\asymp N$.

If one slope $\ell$ vanishes, they all do by (20) at $s=1$
and $T\gg N^2$. Otherwise compare any two factors. Since
$T\gg sN^2$,
$$
       |\ell_i(U_j-\kappa_j)-\ell_j(U_i-\kappa_i)|\ll 1/s,
$$
where $U_i,U_j$ here denote the two directional exponents
from (11). This expression lies in a fixed discrete rational
group. One sufficiently large **fixed** $s$ makes it zero
for every pair on the resulting subsequence. Independence
of the original basis modulo constants then forces
$\ell_i v_j=\ell_j v_i$. Primitivity and positive weight
give $v_i=v_j$, then $\ell_i=\ell_j$ and
$\kappa_i=\kappa_j$. This uses no uniform exceptional set
in (15).

In this second case choose a positive integer $t$ clearing
the rational exponents and killing all the roots of unity
in (19) for all conjugates. The squarefree part of $P$
divides
$$
        1-\lambda^a X^V,\qquad
        a=t\ell,\qquad V=tU-t\kappa,                              \tag{21}
$$
where (7) absorbs the constant exponent. In the zero slope
case each factor separately divides $1-X^V$ for such a $V$,
possibly with different directions or $\kappa$. We next
[[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/returns|remove multiplicities and test the steps on the orbit]].
