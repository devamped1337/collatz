---
name: theory/models_computation/tao_power_rate/L15568_coefficient_heights_at_separated_sites/_proof
desc: |
  Translate the lattice of polynomial coefficients. Bound
  its exterior powers by counting lower sets of monomials.
  Transfer the period of the kernel to separated dates and
  count lattice points using short independent vectors.
tags: []
sources: []
created: 2026-12-26T19:01:37Z
updated: 2026-12-26T19:01:37Z
---

# theory/models_computation/tao_power_rate/L15568_coefficient_heights_at_separated_sites/_proof

***

For the [claim](_index.md) we prove (1) by using the
lattice of coefficient vectors satisfying the tests.
Then we transfer (1) to the sites on one trajectory
using the profile in the proof of [[theory/models_computation/tao_power_rate/L15567_polynomial_identities_through_first_descent/_index|L15567]]. Short vectors
spanning the real space give the count in (2).

## The kernel and its period

Use the map $U(t)F(Y)=F(Y-t)$ on the real coefficient
space of dimension $B$, with monomials ordered by
increasing degree and then lexicographically. Write
$\Lambda=\ker\Phi_0$, a diagonal lattice of covolume
$R^B$. Since $U(z)$ is invertible over the integers
for integral $z$,
$$
             \ker\Phi_z=U(z)\Lambda .
$$
In particular $\Phi_z$ is onto. Each drop by $k$ degrees
under translation by $P v$, $v\in\mathbb Z^s$, introduces
a factor $P^k$. For $i\le j$ the ratio $m_i/m_j$ divides
$P^{j-i}$. Thus such translation preserves $\Lambda$
and the inverse does too. This proves kernel periodicity.
The individual output labels can still have a finer period.

For uniform real $t\in[0,P)^s$ consider $R^{-1}U(t)\Lambda$,
a lattice of covolume one by triangularity. If a nonzero
kernel polynomial of height below $\delta R$ exists at an
integer point $z$, the normalized lattice has a nonzero
vector of Euclidean length less than $C_{s,D}\delta$
throughout $z+[0,1)^s$. Indeed $U(t)=U(t-z)U(z)$
and the first factor has bounded norm. It suffices to
bound the probability of a short vector for the real
parameter.

## A rank inequality for all derivative orders

Fix a rational subspace $W$ of dimension $r$, with
$1\le r<B$. Use any rational basis of $W$ as columns
and form the rows of Hasse derivatives evaluated at a
formal point $Z$. Over the field of rational functions
of $Z$ greedily keep each row independent of all preceding
rows. The resulting set $I$ has $r$ indices since the
full translation matrix is invertible.

The set $I$ is closed downwards in coordinatewise order.
In fact if row $\alpha$ is discarded, differentiate its
dependence on preceding rows in coordinate $i$. On
the left one gets $(\alpha_i+1)$ times row $\alpha+e_i$.
On the right both the original rows and their successors
precede $\alpha+e_i$ in degree and lexicographic order.
Thus this successor is discarded too whenever in range.

Let $n_j=\binom{s+j-1}j$ and let $u_j$ be the fraction
of degree-$j$ rows in $I$. Then $u_j$ is nonincreasing.
From a uniformly chosen index $\alpha$ of degree $j$
increment coordinate $i$ with probability
$(1+\alpha_i)/(j+s)$. The new index is uniform at degree
$j+1$ since its mass is $(j+1)/((j+s)n_j)=1/n_{j+1}$.
Membership at the new level implies membership at the old.
As $\log m_j$ also decreases weakly, summing
$n_i n_j(u_i-u_j)(\log m_i-\log m_j)\ge0$ gives
$$
                    H_I:=\prod_{\alpha\in I}m_{|\alpha|}
                                      \ge R^r .                  \tag{3}
$$

## Covolumes

Take the exterior product $w$ of a basis of $\Lambda\cap W$
and put
$$
            \psi_t(W)=R^{-r}\|(\bigwedge^r U(t))w\|_2.
$$
This is the covolume of the transformed sublattice in its
span. Use value one on the zero and full subspaces.

For the rows in $I$ the corresponding exterior coordinate
before normalization is a nonzero integral polynomial
$G(t)$, by the generic independence at $Z=-t$.
Every coefficient of $G(Pu)$ is divisible by $H_I$.
Indeed, in one determinant term a basis column contributes
from a monomial $Y^\beta$ to row $\alpha$ only for
$\beta\ge\alpha$ coordinatewise. Its coefficient has
the factor $m_{|\beta|}$, and the translation gives
the additional factor $P^{|\beta|-|\alpha|}$. Together
these are divisible by $m_{|\alpha|}$. Multiply over
the rows and add. Thus some coefficient of $G(Pu)$ has
absolute value at least $H_I$. The degree is at most
$rD$. Interpolation on a fixed product grid in the unit
cube bounds each coefficient in terms of the supremum,
with constant depending only on $s,D$. By (3), for
some $0<c_0\le1$,
$$
                   \sup_{[0,P)^s}\psi(W)\ge c_0                 \tag{4}
$$
uniformly in the subspace and all the moduli.

There is also a constant $C_0$ such that on any dyadic
subcube $C$ and for $h>0$,
$$
 \Pr_C(\psi_t(W)<h)
      \le C_0\left(\frac h{\sup_C\psi(W)}\right)^\xi,
                 \qquad \xi=\frac1{D(B-1)}.                     \tag{5}
$$
At a maximizer in the closure take a coordinate of the
normalized exterior vector of magnitude at least
$\sup_C\psi(W)/\sqrt{\binom Br}$. On each segment
from there to the boundary, parameterized by $u\in[0,1]$,
this is a polynomial of degree at most $k=D(B-1)$.
If its absolute value is below $h$ on a set of length
$b>0$, choose $k+1$ points there separated by at least
$b/(2k+2)$, deleting a neighborhood after each choice.
Interpolation at zero bounds the initial absolute value
by $(k+1)h((2k+2)/b)^k$. This gives the stated bound
on $b$ up to a constant. In polar integration from the
maximizer the normalized radial density on a segment is
$s u^{s-1}\le s$. Integrating gives (5), also when the
maximizer lies on a face.

## Chains of subspaces

Let $\mathcal S$ be a collection of proper nonzero rational
subspaces with chains of length at most $k$, counting the
members. For $0<\varepsilon<c_0$ mark a point if there
exists an inclusion chain in $\mathcal S$, possibly empty,
on which all the $\psi$ values lie in $[\varepsilon,c_0)$
and every other member of $\mathcal S$ comparable with
the whole chain has $\psi\ge c_0$.

On a dyadic cube where all members have supremum at least
$c_0$, the unmarked fraction is at most
$$
              k\,2^{sk} C_0 (\varepsilon/c_0)^\xi.
$$
Induct from $k=0$. Subdivide dyadically and stop at the
first cube on each branch where some member $W$ has
supremum below $c_0$. These half-open cubes are disjoint
and cover all points where any $\psi<c_0$, by continuity.
On a stopped cube's parent, all suprema are at least $c_0$.
Apply (5) there to this $W$ with $h=\varepsilon$ and apply
induction there to the other members comparable with $W$.
Their chains have length at most $k-1$. Restricting to the
child costs a factor at most $2^s$. At every remaining
point of the child insert $W$ into the chain obtained from
induction. A member comparable with this entire chain is
comparable with $W$, so the point is marked. Average over
the disjoint children. Points outside them use the empty
chain. All families are countable.

Apply this to all proper nonzero rational subspaces with
$k=B-1$, using (4). At a marked point adjoin the zero
and full spaces as endpoints. For any rational line $V$,
let $W$ be the member immediately before the first member
containing $V$. Then $W+V$ is comparable with the entire
chain and $W\cap V=0$. Thus
$$
 \varepsilon\le\psi_t(W+V)\le\psi_t(W)\psi_t(V)\le\psi_t(V).
$$
For the middle inequality, joining bases for the two
transformed sublattices gives a sublattice in the sum.
Its volume is at most the product, and its index in
the lattice of the sum is at least one. Every nonzero
lattice vector comes from a rational line, and so has
length at least $\varepsilon$. Use the unit cells with
$\varepsilon=C_{s,D}\delta$, using the trivial bound
when $\varepsilon\ge c_0$. This proves (1).

## Passing from residues to one trajectory

Write $w<w'<\min(\nu d,\lambda)$. We allow $P\le N^{w'}$
for the lower bound, to use one extra test later. Fix
a small $u>0$. Split the positive-start setting by
residue modulo $Q$ into progressions of lengths
$N_0\asymp N/Q$. For the translated setting keep the
single progression of length $N_0=N$. Denote its first
term in either setting by $C$.

By the profile estimate (3) in the proof of [[theory/models_computation/tao_power_rate/L15567_polynomial_identities_through_first_descent/_index|L15567]], off
$O(N_0N^{-c(u)})$ starts of the progression,
for each segment of length $g$ and count $J$ through
the permitted dates, with initial and final sites $y,y'$,
$$
    R_g^*=2^g3^{-J}=2^{\nu g}N^{\pm u},
       \qquad y'=y/R_g^*+O(Q N^u).                             \tag{6}
$$
Here $N^{\pm u}$ denotes a factor between $N^{-u}$
and $N^u$, and the notation $R_g^*$ refers to the
particular segment. Indeed that proof permits arbitrarily
small fixed $\alpha,\delta$ and with fixed arity its
$\ell$ is proportional to $n$. Take $\alpha$ and the
additive tolerance small enough for all segments in that horizon, since $g\le16n$.
In the positive-start setting we may also restrict to
entry by $\lceil(1-\kappa+2u)n/\nu\rceil$ for sufficiently
small $u$. This date is within the horizon used there,
and (6) bounds its site by $N^{\kappa-u}+O(QN^u)<N^\kappa$.
No exceptional set depends on the chain.

Fix the $s$ dates and their prefix counts $J_{i_j}$,
and write $R_j'=2^{i_j}3^{-J_{i_j}}$. The last site lies
in one residue class modulo $Q$ since
$2^{i_s}x_{i_s}\equiv3^{J_{i_s}} C\bmod Q$. It occupies
an interval of $O(N_0/R_s')$ terms of this class by (6).
Indeed its site is the sum of $C/R_s'$, a progression
term $Qj/R_s'$ and an error $O(Q N^u)$. Also
$$
                      N_0/R_s'\gg N^{\lambda-3u}.
$$
In the translated case this follows from the prescribed
horizon. In the positive case use the entry bound and
$Q\le N^{\kappa-\lambda}$. Similarly given the next
site, site $j<s$ is in one class modulo $Q$ on
$O(N^u R_{j+1}'/R_j')$ consecutive terms. The ratio
$R_{j+1}'/R_j'$ is at least $N^{\nu d-u}$.

In these lists the indices giving any prescribed residue
modulo $P$ are either absent or a single class modulo
$P/\gcd(P,Q)$. Each displayed length bound exceeds $P$
for $u$ small. Thus a single tuple of residues costs at
most
$$
 C_s\frac{N_0}{R_s'}
 \left(\prod_{j<s} N^u R_{j+1}'/R_j'\right)
 \left(\frac{\gcd(P,Q)}P\right)^s R_1' N^u
           \ll\frac{N_0 N^{su+o(1)}}{P^s}                      \tag{7}
$$
starts with these dates and counts. The last factor
uses (6) from date zero to the first selected site to
bound the number of original indices, with $R_1'\ge N^{-u}$.
Empty products include $s=1$. The constants in these
bounds may depend on the fixed parameters.

Take $\delta=N^{-v}$ for any fixed $v>0$ in (1). By (7)
the number of retained starts in bad residues is at most
$O(N_0 N^{su-v\xi+o(1)})$. Choose $u$ sufficiently small,
sum over the $O((1+n)^{2s})$ date and count choices and
the prescribed $N^{o(1)}$ chains, then over progressions.
This proves the lower bound $RN^{-v}$ with a power
saving in the number of exceptions.

## Sharpness and a nonzero value

There are more than $R^B$ polynomials with coefficients
in $\{0,\ldots,\lfloor R\rfloor\}$. Two have the same
image. Their difference gives a nonzero kernel polynomial
of height at most $\lfloor R\rfloor$.

Choose $0<e<w'-w$ and multiply just $m_0$ by
$T=2^{\lfloor e n\rfloor}$. The new period divides
$PT$, so it is at most $N^{w'}$. Since $Q$ is odd the
gcd condition is preserved. The new height scale is
$RT^{1/B}$. Apply the lower bound for this auxiliary
chain with $0<v<e/B$. For large $N$ every nonzero
polynomial in its kernel has height greater than $D!R$.
A polynomial from the original kernel with $F(z)=0$
lies in this auxiliary kernel. This proves the nonzero
value assertion.

## Counting each output

Use the lower bound with $v=\eta/(2B)$. Put $u=N^{-v}$
in this paragraph. The kernel has covolume $R^B$ and
shortest nonzero Euclidean length at least $Ru$.
It contains $B$ independent vectors of lengths at most
$2L$ with $L=C_B R u^{-(B-1)}$. Indeed average the
number of lattice points in a translate of a Euclidean
ball of radius $L$ over a fundamental domain. Integrating
the translates gives the ball volume divided by $R^B$,
hence a mean $\gg_B (L/R)^B$. If the points always lay
in a proper affine subspace, packing balls of radius
$Ru/2$ in that subspace would bound their number by
$O_B((1+L/(Ru))^{B-1})$. Taking $C_B$ large gives
a contradiction. Independent differences in one such
ball have the required lengths.

These vectors generate a sublattice whose fundamental
parallelepiped has diameter $O_B(L)$. Split any one
kernel coset into cosets of the sublattice. In each
of the latter compare the count in $[-H,H]^B$ to
the volumes of boxes enlarged and contracted by
$O_B(L)$, divided by the sublattice covolume. This
follows by tiling with the parallelepipeds based at
that coset's points. Summing over the index replaces
the covolume by $R^B$. Using $2\lfloor H\rfloor+1$
for the side length changes the relative error by
$O_B(1/H)$. The full relative error is $O_B(L/H)$,
which is $O(N^{-\eta/2})$ in the range of (2).
The same lattice vectors work for every output and
every permitted height.


## Testing an entire residue class

For $m_j=M^{\max(t-j,0)}$, membership in the kernel of
$\Phi_z$ implies $M^t\mid F(z+M v)$ for every integral
$v$ by expansion. To count the precise index of this
second condition use the integral basis
$$
 B_\alpha(Y)=\prod_i\prod_{j=0}^{\alpha_i-1}(Y_i-z_i-jM),
                   \qquad |\alpha|\le D .
$$
Its transition matrix is triangular with diagonal one.
Writing $F=\sum_\alpha c_\alpha B_\alpha$ gives
$$
        F(z+M v)=\sum_\alpha c_\alpha M^{|\alpha|}
                    \alpha!\prod_i\binom{v_i}{\alpha_i},
            \qquad \alpha!=\prod_i\alpha_i! .
$$
The products of binomial coefficients are integer valued
also for negative entries, by
$\binom{-a}k=(-1)^k\binom{a+k-1}k$ for positive $a$.
Their table at the nonnegative integer vectors $v$
with $|v|\le D$ is triangular with diagonal one in
degree order. Thus testing those $B$ points suffices.
The whole function vanishes precisely when each $c_\alpha$
is divisible by
$$
        \frac{m_{|\alpha|}}{\gcd(m_{|\alpha|},\alpha!)} .
$$
This proves the formula for $I$. Each attainable output
function is a union of exactly $R^B/I$ cosets of
$\ker\Phi_z$. Sum (2) over those cosets.

Finally, if the whole function vanishes, then $D! F$
belongs to $\ker\Phi_z$. Indeed multiplying by $D!$
supplies the full factor $m_{|\alpha|}$ in each term.
In the expansion of $B_\alpha$ in powers of $Y-z$
each degree drop by $k$ supplies a further $M^k$.
Use the height lower bound with $v<\eta$ to absorb the
fixed factorial, and the auxiliary test at $D!R$ to
exclude literal zeros up to height $R$. Pigeonhole with
$I$ outputs gives the sharper upper bound $\lfloor
I^{1/B}\rfloor$.
