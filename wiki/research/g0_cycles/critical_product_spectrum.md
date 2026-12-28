---
name: research/g0_cycles/critical_product_spectrum
desc: |
  The Fourier support of the gap counts determines small reduced
  denominators to first order. A sharp lower bound for primitive
  products in L14456(1).
tags: []
sources: []
created: 2026-12-26T07:55:33Z
updated: 2026-12-28T02:49:54Z
---

# research/g0_cycles/critical_product_spectrum

[[research/g0_cycles/_index|..]]

***

## The denominator and the order of the blocks

The [[research/g0_cycles/critical_product_denominators|signed cuts of rbajaj5]]
allow a comparison between two features of a rational Collatz orbit.
One is the denominator of a site in lowest terms. The other depends
only on the order of two blocks in its parity word. Here we shift
each cut by several powers of a second variable and use the entire
period of the word. The resulting lower bound matches the examples in
[[theory/g0_cycles/L14456_critical_products_and_cancellation/_proof|L14456]].

Use the branches $x/2$ and $(3x+1)/2$ in that order. Let $w$ be a
primitive binary word, meaning that it is not a proper power. Index its
$n$ bits from zero. With $k>0$ ones put
$$
 D=2^n-3^k>0,\quad N=\sum_{i:w_i=1}2^i3^{\sum_{j>i}w_j},
 \quad G=\gcd(N,D),\quad q=D/G,\quad Q=\log_2 q .
$$
The rational return starts at $N/D$.

Suppose $w$ consists of $J$ copies of $a$ and $K$ copies of $b$, both
counts positive. Their lengths and weights are $\ell_i,k_i$ for
$i=a,b$. Suppose the slopes $k_i/\ell_i$ differ. Label the blocks so
that $J\ell_a\ge n/2$. For some fixed $R\ge1$ assume
$$
 \lambda=\log_3 2,\qquad x=\lambda\ell_a-k_a,\quad
 y=\lambda\ell_b-k_b,\qquad J|x|+K|y|\le R .                    \tag{1}
$$
Start at a copy $a_0$ and put $C_0=0$. Let $C_{t+1}-C_t$ count
the copies of $b$ between $a_t$ and $a_{t+1}$, extended periodically.
Define
$$
 \rho=K/J,\qquad f_t=C_t-\rho t,\qquad
 S=\bigcup_u\operatorname{supp}\widehat{\mathbf1_{\{f=u\}}},
 \qquad s=|S|,\qquad M=ns/J .                                   \tag{2}
$$
The Fourier transforms are on $\mathbb Z/J$ with all attained levels
$u$ included. Moving the initial cut translates the dates and adds a
constant to all levels, leaving $S$ unchanged.

**Working claim.** Put $X=\ln n$. For a sufficiently small
$c_R>0$ the following hold uniformly as $n\to\infty$.

1. If $M\le n/X^6$, then $Q\sim M$.
2. Suppose two different block boundaries share the next
   $L=\max(\ell_a,\ell_b)$ bits, or $\gcd(G,N(ab)-N(ba))=1$.
   Here $N(u)$ uses the bits of $u$. Then
   $
       \min(Q,M)\le c_R n(\ln X)^3/X^{8.12}
                  \quad\Longrightarrow\quad Q\sim M .
   $
   This includes every fixed power saving. Under the same
   boundary or gcd condition,
   $$
            Q\gg_R\sqrt n\,\frac{(\ln n)^3}{(\ln\ln n)^2}.      \tag{3}
   $$

In L14456(1) both blocks use prefix floors of their own slopes,
or both words are reversed. Their length and weight determinant
has absolute value one, both slopes are below $\lambda$, and
$k=\lfloor n\lambda\rfloor$. Thus (1) holds with $R=1$. The
[[theory/g0_cycles/L14154_denominator_of_mixed_farey_blocks/_proof|adjacent exchange]]
between $ab$ and $ba$ gives $|N(ab)-N(ba)|$ supported on two and
three, also after reversal. Hence (3) applies. The primitive
examples of L14456(1) attain this order along unbounded lengths.
The assertion concerns rational returns with a specified partition.
It supplies neither the partition nor the hypotheses for an arbitrary
integer cycle.

## The upper bound

Let $g=\gcd(J,K)$, $A=J/g$ and $B=K/g$. Write
$H_r(j)=C_{r+Aj}-Bj$ for $0\le r<A$. A level of $f$ determines
$r$ by its fractional part. Its indicator at frequency $i$ has
the Fourier coefficient of the corresponding level of $H_r$
at $i\bmod g$, up to a nonzero scalar. Thus $S$ consists of all
lifts of the union $\mathcal R$ of these supports on $\mathbb Z/g$.
In particular $s=A|\mathcal R|$.

Use horizontal steps for $a$ and vertical steps for $b$. Let $U,V$
sum $u^iv^j$ over the respective starting positions $(i,j)$ in a lap.
With $Z=u^Av^B$,
$$
 U=\sum_{r=0}^{A-1} u^r\sum_{j=0}^{g-1} v^{H_r(j)} Z^j,\qquad
 (u-1)U+(v-1)V=Z^g-1 .
$$
Rational indicators have complete frequency orders by cyclotomic
conjugacy. Let $P$ be the product of the cyclotomic polynomials
for orders dividing $g$ absent from $\mathcal R$. Their distinct
roots and monicity give $P(Z)\mid U$ over the integral Laurent
ring, by grouping the inner sum by level. Also $P(Z)\mid V$,
since $v-1$ is prime and $P(u^A)\ne0$.

For $Z_w=(D(w),N(w))$ concatenation gives
$Z_{cd}=3^{k_d}Z_c+2^{\ell_c}Z_d$. Substituting
$u=2^{\ell_a}3^{-k_a}$ and $v=2^{\ell_b}3^{-k_b}$ gives the two
coefficients of $Z_a,Z_b$ in $Z_w$ as $3^{k-k_a}U,3^{k-k_b}V$.
The homogenization of $P$ at $2^{n/g},3^{k/g}$ divides both
$D$ and $N$ in $\mathbb Z[1/6]$, hence over the integers since
$D$ is prime to six. The complementary product therefore bounds
$q$. Each linear factor has modulus at most $2^{n/g+1}$, so
$$
            Q\le (n/g+1)|\mathcal R|=(1+g/n)M .                 \tag{4}
$$
Also $JK\le nR$ by (1) and $|\ell_a y-\ell_b x|\ge1$.
Consequently $g\le\sqrt{nR}$ and $M\ge n/g$.

## How far the gap counts can drift

The least period of $f$ is $J$, since a shorter period would
repeat the gaps and hence the binary word. Thus the supported
orders have least common multiple $J$. Write $S_u$ for the
support of the indicator at level $u$. On the range
$s/J\le X^{-6}$ we claim
$$
                 W=\max f-\min f=o(\rho s).                     \tag{5}
$$
For $u>v$ every $z\in S_u+S_v$ has at least $(u-v)/\rho$
representations there. Indeed $f_{t+1}\ge f_t-\rho$, so
$\mathbf1_{\{f_t=u\}}\mathbf1_{\{f_{t+j}=v\}}$ vanishes
for integers $0\le j<(u-v)/\rho$. Its Fourier coefficient at $z$,
as a function of $j$, has one distinct exponential per representation,
each with nonzero coefficient. Apply the Vandermonde determinant.

Suppose $W\ge2c\rho s$ along a sequence, with $c>0$ fixed. Let
$P_-,P_+$ be the supports at the minimum and maximum, $U_-,U_+$
the unions of supports below and above the midpoint, including
equality. These sets are symmetric and contain zero. We have
$|P_\pm|\ge cs$. Every sum between $U_-$ and $P_+$, or between
$U_+$ and $P_-$, has at least $cs$ representations from $S+S$.
Thus $|U_-+P_+|,|U_++P_-|\le s/c$. Now
$|E-F|\,|D_0|\le|E-D_0|\,|D_0-F|$ by choosing a representation
of each difference and inserting each member of $D_0$. Insert
$P_+$ between two copies of $U_-$, and $P_-$ between two copies
of $U_+$. Insert $P_+,P_-$ successively between $U_-,U_+$.
It follows that $|S+S|\le C_c s$.

In fact the $j$-fold sum satisfies $|jS|\le C_c^j s$.
Choose a nonempty $T_0\subset S$ minimizing
$K_0=|T_0+S|/|T_0|$. For any finite $E$,
$|T_0+S+E|\le K_0|T_0+E|$. Add translates one at a time.
If $T_0+e$ overlaps the earlier union on $T'+e$, its enlargement
overlaps the enlarged union on at least $T'+S+e$, of size
at least $K_0|T'|$. Iterate the inequality and use one translate
inside $T_0+jS$.

Separate primes $p\mid J$ with $p\le1+4/c$ into singleton classes.
Group the rest greedily with $\sum 1/(p-1)\le c/2$ per class.
The number of classes is $O_c(1+\ln\ln X)$. Indeed every completed
group except possibly the last costs at least $c/4$, the sum
up to $X$ is $O(1+\ln\ln X)$ by dyadic summation with
$\pi(t)\ll t/\ln t$, and at most $X/\ln X$ larger primes divide $J$.

Each class admits a single supported order containing all its full
prime powers in $J$. For a singleton this follows from the least
common multiple. For any other class take two levels at distance
at least $W/2$ and one supported order at each. Choose a sum $z$
preserving all full powers in the class present in either order.
At equal full powers choose the same local character by independent
conjugacy, using that these primes are odd. A full power on just
one side survives automatically. For $\xi$ uniform on $S$ the
probability of losing any of these powers in $z-\xi$ is at most
$c/2$. Indeed losing $p$ requires matching one nonzero residue
modulo $p$, uniform conditional on full local order, by conjugacy.
Since at least $cs$ choices represent the sum between those levels,
either desired level admits an order retaining all the powers.
Transfer each full power to the minimum using order one on the
opposite side, via the maximum first if needed. Merge the transferred
orders into the maximum one by one, keeping all powers gained.

For each supported order $d$, the subgroup of order $d$ lies in
$3S$. Modulo odd prime powers every residue is a sum of two units
and also of three units. At two use two units for even residues
and three for odd. Combine by the Chinese remainder theorem and
pad with zero if needed. Thus $3jS$ is the whole group for $j$
the number of classes. This gives
$\ln(J/s)\le 3j\ln C_c=O_c(1+\ln\ln X)$, contradicting
$\ln(J/s)\ge6\ln X$. This proves (5).

## Signed relations over a complete period

The [[research/g0_cycles/critical_product_denominators|signed cut argument]]
uses the fact that
$$
 \Delta=\det(Z_a,Z_b)=N(ab)-N(ba)\ne0 .
$$
Equal numerators at fixed length and weight recover identical words
by stripping the first one successively using the binary valuation.
Commuting words have equal slopes by successive prefix cancellation.
Also $\log_2|\Delta|=O(L)$. Moving a first bit $e$ to the end
gives $2N'=3^eN+eD$ and preserves $G$. Taking determinants shows
that $G'=G/\gcd(G,|\Delta|)$ divides both block coefficients at
every block boundary. In particular $G'$ divides
$$
 A_i=\sum_{t=0}^{J-1} 2^{t\ell_a+b_{i,t}\ell_b}
                  3^{k-(t+1)k_a-b_{i,t}k_b},
 \qquad b_{i,t}=C_{i+t}-C_i .
$$
Each summand is at most $3^R2^{n-\ell_a}$ by (1) on the remaining
complete blocks. We use the [fixed logarithm lemma](../../../paper/parts/p05_non_reaching_orbits/rising_blocks.tex#L333),
$|\lambda h-j|\gg |h|^{-\mu}$ for integers $h\ne0,j$ with
$\mu=4.12$. In particular $D\gg2^n n^{-\mu}$.

Take $m\le s$ successive cuts and $0\le j\le B_1$. Use integer
coefficients $v_{ij}$, of absolute value at most $P_1$, on
$2^{j\ell_b}3^{(B_1-j)k_b}A_i$. A group $(t,r)$ with $r=b_{i,t}+j$
has exponents of two and three respectively
$$
 E=t\ell_a+r\ell_b,\qquad k+B_1 k_b-(t+1)k_a-rk_b .
$$
These are nonnegative. Each group contains at most $m$ terms.
For any nonzero coefficient vector some group has nonzero sum of
coefficients. Otherwise, numbering the selected cuts from zero,
$$
          \sum_{i=0}^{m-1}v_i(z)z^{-C_i}z^{C_{i+t}}=0,
          \qquad v_i(z)=\sum_j v_{ij}z^j
$$
would hold over a complete period, hence everywhere. With a fixed
$J$th root of the indeterminate $z$, the sequence
$z^{C_t}=z^{\rho t}z^{f_t}$ is a sum of precisely $s$ exponentials.
Distinct level monomials are independent over the algebraic numbers.
All $s$ bases would be roots of the nonzero shift polynomial of
degree at most $m-1$ by Vandermonde, which is impossible.

If distinct groups are separated by more than
$U_0=2+\lceil\log_2(mP_1)\rceil$ in $E$, the signed sum is
nonzero also at the numerical values. Divide by the smallest
surviving power of two and reduce modulo $2^{U_0}$. The surviving
coefficient has absolute value at most $mP_1$, with an odd multiplier.

## Recovering the denominator from a small support

Let $M\le n/X^6$. Then $J,K\ge g\ge X^6$ and $s/J\le X^{-6}$.
The least period gives $s\to\infty$.
Also $W\ge1/2$ by the fractional parts, or by integrality if
$\rho$ is integral. Choose
$$
 \epsilon^2=\max\{W/(\rho s),1/s,1/\ln X\},\qquad
 m=s,\quad B_1=\lceil\epsilon\rho s\rceil,\quad
 h=\lfloor(1-4\epsilon)s\rfloor .
$$
By (5), $\epsilon\to0$. Kill all groups with $t<h$.
This uses at most
$h(B_1+1+2W)\le(1-\epsilon)s(B_1+1)$ equations since
$|b_{i,t}-\rho t|\le W$. There is a nonzero signed solution
with $P_1=\lceil(2s)^{2/\epsilon}\rceil$. Count vectors with
entries from $0$ through $P_1$. Each equation has at most
$sP_1+1$ possible values and
$(sP_1+1)^{1-\epsilon}<P_1+1$. Subtract two equal images.

Now $U_0=O(X\sqrt{\ln X})$. For two groups with
$|\Delta E|\le U_0$, the identity
$E=tn/J+(r-\rho t)\ell_b$ gives
$$
 \frac{|\Delta t|}J\le\frac{U_0}n+\frac{2(B_1+W)}K,\qquad
 \frac{|\Delta r|}K\le\frac{U_0}n+\frac{4(B_1+W)}K .
$$
Hence $|\lambda\Delta E-k_a\Delta t-k_b\Delta r|
\ll_R U_0/n+X^{-6}=o(U_0^{-\mu})$.
The logarithm lemma forces $\Delta E=0$. Integrality gives
zero weight difference, and the distinct slopes give identical
groups. This proves the required separation.

The nonzero signed sum is divisible by $G'$ and by a power of two
of exponent at least $hn/J-W\ell_b$. Its binary logarithmic size
is at most $n+B_1\ell_b+O_R(U_0+\ln n)$ since $B_1|y|\le RB_1/K$.
Using the lower bound for $D$ gives
$$
 Q\ge hn/J-(B_1+W)\ell_b-O_R(L+U_0+\ln n)
       \ge (1-O_R(\epsilon))M .
$$
Here $L/M\le\max(1/s,1/(\rho s))\le 2\epsilon^2$. Together
with (4) this proves the first implication.

## A recurrence seen at two distant dates

We give the auxiliary result needed when $K\ell_b$ is small.
Suppose a solution to a reversible recurrence of order $d\le n$
over $\mathbb Q(z)$ begins with monomials $F_i=z^{e_i}$ at
$0\le i<A_1$. Reversible means that both end coefficients are
nonzero. If
$
                 A_1/d\ge C X^4/(\ln X)^3                      \tag{6}
$
for a sufficiently large absolute $C$ and $n$ large, all roots
of its **minimal** recurrence have the form $\eta z^\beta$,
where $\eta$ is a root of unity and $\beta$ rational.

Write the minimal polynomial $P(V,z)$ in the shift $V$, primitive
over $\mathbb Z[z^{\pm1}]$, of degree $r$ in $V$ and with leading
coefficient $c$. It divides the reversible rule over the field.
Let $H_j=(F_{j+i+h})_{0\le i,h<r}$ and $t=A_1-2r+1$. Then
$H_t=B_0^t H_0$ for the companion matrix $B_0$. The first matrix
$H_0$ is invertible, since a shorter combination of shifts vanishing
at $r$ consecutive dates would vanish everywhere. Put
$P^*(V,z)=V^rP(1/V,z)$. The companion determinant gives
$
 \det(H_0-V^t H_t)
  =\frac{\det H_0}{c^t}\prod_{\omega^t=1}P^*(\omega V,z).
$
The product is primitive. It is the resultant in $Y$ against
$Y^t-1$ of $P^*(YV,z)$, up to sign. Modulo any irreducible of
the Laurent ring it stays nonzero, since in the algebraic closure
of the residue fraction field each factor is nonzero even if
roots repeat. Thus $c^t\mid\det H_0$.

Use logarithmic Mahler measure $\mathfrak m$, the mean log modulus
on the unit circles. The circle mean of $\ln|V-a|$ equals
$\ln^+|a|$ by the logarithmic series and integrability at equality.
Factoring in one variable gives the measure of its leading
coefficient plus the mean sum of these root terms. Hence measure
is additive on products, nonnegative on nonzero integer Laurent
polynomials, and invariant under positive powers of a variable.
The determinant on the left has coefficient norm at most $r!2^r$
in the sum of absolute values. We conclude
$
             t\mathfrak m(P)\le r\ln(2r).                       \tag{7}
$

### Small measure and conjugate powers

Here is a two-variable version of the
[conjugate powers argument](../../../paper/parts/p05_non_reaching_orbits/rising_blocks.tex#L905).
Take an irreducible factor $f(V,z)$ of positive $V$-degree $a$.
Put $l=\lceil10X/\ln X\rceil$, $b=l^2$. Choose $b$ primes in
$[X,C_0 X^2/\ln X]$ for which taking $p$th powers keeps the roots
of $f$ distinct. At most $\log_2 a$ primes are excluded. Indeed
powering successively by distinct excluded primes cuts the number
of distinct roots by at least half each time. A colliding pair
for a new prime stays distinct under previous coprime powers,
and transitivity of conjugation over $\mathbb Q(z)$ gives equal
fiber sizes. There are enough primes for $C_0$ sufficiently large
by $\pi(y)\gg y/\ln y$.

Let $B_2$ be the product of the selected primes. Put
$f_1=f(V,z^{B_2})$. For each selected $p$ let $f_p$ have the
$p$th powers of the roots of $f(V,z^{B_2/p})$ as roots and the
$p$th power of its leading coefficient as leading coefficient.
The resultant against $Y^p-V$ gives integral Laurent coefficients.
Frobenius gives $f_p\equiv f_1\bmod p$, and the circle formula
gives $\mathfrak m(f_p)=p\mathfrak m(f)$.

If $f_u$ and $f_v$ with $u<v$ share a root, then each pair
$(a_0,z_0)$ on $f=0$ with $z_0$ transcendental admits a successor
there with $a_1^u=a_0^v$ and $z_1^u=z_0^v$. Indeed take
$z_0=z^{B_2/v}$ and $z_1=z^{B_2/u}$ and the two roots giving the
common power. Irreducibility and extension of the field embedding
give the assertion for every such pair. Iterate. Both logarithms
of the moduli scale by $v/u>1$. The largest of
$i\ln|a_0|+j\ln|z_0|$ on the support of $f$ must tie, or one
monomial eventually dominates. On a disk with $|z|>1$ avoiding
zeros of the leading coefficient, constant coefficient, and
discriminant, take a local analytic root. The ratio of its log
modulus to $\ln|z|$ takes finitely many rational values on a dense
set and is continuous, hence constant $h/k$. Dividing by $z^{h/k}$
gives a function of constant modulus, hence a constant. Substitution
makes this constant algebraic. Thus $a_0^k/z_0^h$ has only finitely
many possible conjugates along the successors. Repetition and the
power relation force roots of unity, as claimed.

Otherwise put $u_1=l$, $u_p=1$, $D_0=a(l+b)$, and form
$
 W_0=\prod_j\operatorname{disc}(f_j)^{u_j^2}
       \prod_{j<k}\operatorname{Res}(f_j,f_k)^{2u_ju_k}.
$
This is nonzero. Subtracting $a$ pairs of rows in the Sylvester
matrix for $f_1,f_p$ shows $p^a\mid\operatorname{Res}(f_1,f_p)$.
We have
$
 2la\sum_p\ln p\le\mathfrak m(W_0)
 \le a(l^2+b)\ln D_0+2D_0(l+\sum_p p)\mathfrak m(f).
$
For the upper bound use columns of degrees $0,\ldots,D_0-1$
and rows at each root of $f_j$ for derivatives of orders
$0\le i<u_j$ divided by $i!$. Replace each column of degree $m$
by the monic product of the first $m$ node factors with repetition,
keeping repeated nodes together. The matrix becomes triangular.
The squared determinant times the leading coefficients to powers
$2u_j(D_0-u_j)$ is $W_0$ up to sign. An original row at $\alpha$
has norm at most $D_0^{i+1/2}\max(1,|\alpha|)^{D_0-1}$.
Integrate the row norm bound, using nonnegativity of the measures
of the leading coefficients.

After division by $ab$ the lower bound is at least $20X$ and the
upper at most $2X+O(\ln X)+O(C_0X/C)$ by (6), (7), and
$\mathfrak m(f)\le\mathfrak m(P)$. Choosing $C$ last excludes
this case and proves the assertion.

### Predicting one more term

Suppose $0=e_0\le\cdots\le e_{A_1-1}\ll A_1\rho$. For the roots
$\alpha_i=\eta_i z^{\beta_i}$ with multiplicity put
$B_*=\max|\beta_i|$. Remove one occurrence of a maximizing root and
apply the product of the other shift factors to $F$. This gives a
nonzero geometric sequence of ratio $\alpha_i$ by invertibility of
$H_0$. At dates $0,A_1-r$ the exponents in that sequence are
between $-(r-1)B_*$ and $e_{A_1-1}+(r-1)B_*$. Comparing them
gives $(A_1-3r+2)B_*\le e_{A_1-1}$, so $B_*\ll\rho$.

If the nondecreasing monomials agree with the solution through
$u+d-1\ge A_1-1$, predict $F_{u+d}$ from $F_{u-r+1},\ldots,F_u$.
The multiplier of $F_j$ is homogeneous of degree $u+d-j$ in the
roots, by induction using the elementary symmetric functions in
the monic rule. Thus in a common fractional root of $z$,
$
                 F_{u+d}(1)=1,\qquad
                 \deg_z F_{u+d}\le e_u+O(d\rho).               \tag{8}
$
Indeed the monic rule specializes at one and carries ones to ones
at its first prediction.

## Recovering the support from a small denominator

At two boundaries sharing $L$ bits, the distinct numerators differ
by a multiple of $G2^L$. Indeed identical bits give the same affine
map for $L$ steps, whose multiplier is an odd integer divided by
$2^L$. Equality of starts would repeat the parity word. Each
numerator is $O_R(n2^{n+(1-\lambda)L})$ by the block bounds above
and $N(i)\le 2^{\ell_i}(3/2)^{k_i}$, obtained by moving all ones
to the end. Hence $\lambda L\le Q+O_R(\ln n)$.
Under either extra hypothesis,
$$
                 G'>2^{n-T},\qquad T=C_R(Q+\ln n)
$$
for a sufficiently large fixed $C_R$. For either block of length
$\ell$, let $l$ be the bit distance between consecutive starts.
Cut just after the first copy. Every term of that block coefficient
is divisible by $2^{l-\ell}$, so
$G'2^{l-\ell}\le 3^R n2^{n-\ell}$. This applies even to a single
copy. Thus $l\le 2T$, giving $J,K\ge n/(2T)$, and $JK\le Rn$
gives $J,K\le2RT$. Consequently $T\gg_R\sqrt n$ and $T\asymp_R Q$.

Assume $Q\le c_R n(\ln X)^3/X^{\mu+4}$ with $c_R$ sufficiently
small. Set
$$
 h=\lceil4T/\ell_a\rceil,\quad m=1024h\ll TJ/n,\quad
 B_1=\lfloor h\rho/32\rfloor,\quad A_1=\lfloor cJ/X^\mu\rfloor .
$$
Choose $c>0$ small in terms of $R$, then $c_R$ small enough that
$A_1/m$ meets (6). The floors are harmless since $J\ge n/(2T)$.
At least $5J/8$ cuts satisfy $b_{i,t}\le8t\rho$ at each of the
three dates $t=h,m,A_1$ by averaging. Take an interval of $m$
consecutive cuts with at least $5m/8$ such cuts. Use just those
cuts in the signed relation, killing all groups at $0\le t<h$.
There are at most $h(B_1+1+8h\rho)\le257h(B_1+1)$ equations,
fewer than half the variables. Height $P_1=m$ suffices by
$(m+1)^2>m^2+1$. Trim the empty ends. Reindex from zero through
$d<m$, where $d\ge1$ by the equation at $t=0$. Write
$e_t=b_{0,t}$, so $e_m\le8m\rho$ and $e_{A_1}\le8A_1\rho$.

The numerical signed sum vanishes. It is divisible by
$G'2^{h\ell_a}$ but bounded in magnitude by
$O_R(n^{O(1)}2^{n+B_1\ell_b})$ since $B_1|y|\le RB_1/K$
and each complete suffix costs at most $3^R$. Use
$B_1\ell_b\le h\ell_a/32$ and $h\ell_a\ge4T$.

Suppose $s\ge m$. There is a first $u$ with
$$
              H_u(z)=\sum_{i=0}^d v_i(z)z^{e_{u+i}-e_i}\ne0
$$
by the whole-period argument. All powers at $t\ge u$ are at least
$j_0=e_u-e_d$ by monotonicity. At $u$ some nonzero coefficient
has index $j_*$ satisfying
$$
 j_*-j_0\ll
 \begin{cases}
   A_1\rho & u+d<A_1,\\
   m\rho & u+d\ge A_1 .
 \end{cases}                                                   \tag{9}
$$
In the first case use $e_{A_1}$ directly. In the second case the
rule with coefficients $v_i(z)z^{-e_i}$ is reversible and holds
on the monomial prefix of length $u+d$. By (8) the sum at $u$
over $i<d$ equals $-z^{-e_d}v_d F_{u+d}$, nonzero of degree at most
$j_0+B_1+O(d\rho)$. If the last actual term starts above this degree
the subsum survives. Otherwise the final degree is at most $B_1$
higher, proving (9).

Take a surviving group of least $E$ and any surviving competitor
within $U_0=2+\lceil\log_2 m^2\rceil$. Both satisfy
$$
 0\le t-u\le ((j_*-j_0)\ell_b+U_0)/\ell_a,\qquad
 j_0\le r\le j_*+U_0/\ell_b .
$$
Hence
$$
 |\lambda\Delta E-k_a\Delta t-k_b\Delta r|
 \ll_R (j_*-j_0)/K+U_0/n+U_0/K .
$$
The first term is $O(c X^{-\mu})$ or $O(T/n)$ by (9).
Also $K\ge n/(2T)\gg_R X^{\mu+4}/(\ln X)^3$ and $U_0\ll X$.
Choosing $c$ small enough, the logarithm lemma excludes a
nonzero $\Delta E$. Integrality then gives zero weight difference
and the two slopes force identical groups. Reducing at the least
power of two contradicts vanishing of the numerical sum. This
uses separation only at the minimum, even if the last jump in
the counts is arbitrarily large.

It follows that $s<m\ll TJ/n$. Thus $M\ll_R Q$, and the first
implication gives the stated relative asymptotic.

## The cost of rare increments

It remains to prove (3). Write $F=(\ln n)^3/(\ln\ln n)^2$.
It suffices to consider $Q\le\sqrt n F$. We have just proved
$Q\sim ns/J$ and $J\ll_R Q$, whence $s\ll_R F^2$. We claim
$$
                        s\gg_R F\max(1,1/\rho).                \tag{10}
$$
This is stronger for rare increments than the general bound on
a coloring. The next counting argument uses the isolated primes of
the [[research/g0_cycles/critical_product_denominators|signed cuts report]]
and the order of the dates within each residue block.

Each prime power exactly dividing $J$ occurs in some supported
order and is at most $2s$. Since $J\ge n/(2T)$, the number $r$
of distinct prime divisors is $\gg_R\ln n/\ln\ln n$. From the
largest half of them omit the divisors of $A=J/g$. This leaves
at least $r/3$ primes since $A\le s$. They satisfy
$p-1\ge V=c r\ln r$ for some absolute $c>0$ by the prime
counting upper bound.

If at least $r/6$ occur in supported orders together with another
selected prime, group the frequencies by the exact set of selected
prime factors of their orders. A group with $j\ge2$ such factors
has at least $A V^j$ members. Independent conjugation in the
selected coordinates gives $V^j$ possibilities. Multiplication
by the $A$th roots gives $A$ further choices in the complementary
coordinates by the lift description. Since $V^j\ge jV^2/2$,
this gives $s\gg ArV^2$, enough for (10) since $A\ge 1/\rho$.

Otherwise at least $r/6$ primes are isolated, in the sense that
no supported order pairs one with another selected prime.
Separate the prime-power coordinates of those isolated primes
and call all remaining coordinates $y$. At fixed $y$ the vector
of level indicators is a constant plus separate functions of the
isolated coordinates by Fourier inversion. At most one can vary.
Indeed four standard basis vectors satisfying a parallelogram
identity have the same unordered pair on each side. Call the
varying prime active at $y$. Every isolated prime occurs somewhere
by minimality of the period.

For each such $p$ choose one residue modulo $A$ with activity of
$p$. This condition involves only $y$. Let $\delta_p$ be the
fraction of $y$ with that residue and activity of $p$. Then
$$
                     \sum_p\delta_p\le\min(1,\rho+2/A).
$$
To see this, traverse the dates of a period in consecutive blocks
of $A$, marking those counted by the sum. Within a block the active
primes at marked dates are distinct. At a marked date $t$ consider
the interval from the least to the greatest value of $f_t+\rho t$
obtainable by varying the isolated coordinates in $f_t$ at fixed $y$.
Its endpoints are integers and its length is at least one. For
two marks $t<t'$ in one block the upper endpoint at $t$ cannot exceed the
lower endpoint at $t'$. Shift both dates by the same multiple of
the product of the prime powers in $y$. The Chinese remainder
theorem realizes both extremes together since the active primes
differ. Apply monotonicity of $C$ and cancel the common linear
shift. All marked intervals except possibly the first and last
are consequently inside the actual rise of $C$ on the block.
Summing over the period gives at most $K+2J/A$ marks.

For a level varying with $p$ on its chosen residue take a nonzero
partial Fourier frequency in that coordinate with coefficient
function of $y$ not identically zero. The level fixes the residue.
The function is therefore supported on the fraction $\delta_p$.
Cauchy–Schwarz bounds each squared Fourier coefficient by
$\delta_p$ times its mean square, so Parseval requires at least
$1/\delta_p$ frequencies. Conjugating in the $p$ coordinate gives
at least $p-1$ disjoint copies. The counted frequencies for
different isolated primes are disjoint. Hence
$$
    s\ge V\sum_p\frac1{\delta_p}
      \gg V r^2\max(1,1/\rho),
$$
which proves (10). Finally $Q\gg_R n F/\min(J,K)$, and $JK\le Rn$
gives (3).

## Scope

The upper bound (4) uses the absent orders before evaluating the
block variables. The reverse argument needs a small support or
a quantitative upper bound on the denominator. The logarithmic
cutoff comes from the length of the two windows and the separation
of the smallest exponent. Optimizing that cutoff remains open.
The [[theory/g0_cycles/L16231_sharp_denominators_for_primitive_critical_products/_index|bound for two blocks]]
uses a direct separation at the scale of the examples and
allows the two slopes to straddle the critical value under
a restriction on the absolute deviations. The relative
asymptotics here remain a research argument without a
verification record.
