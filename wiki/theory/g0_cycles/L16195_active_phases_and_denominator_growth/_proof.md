---
name: theory/g0_cycles/L16195_active_phases_and_denominator_growth/_proof
desc: |
  Folding the block indicators isolates the active orders.
  Resultants control numerical cancellation even when factors share
  primes. A construction using distinct prime block periods attains
  the lower asymptotic for primitive words of short excess width.
tags: []
sources: []
created: 2026-12-27T11:48:32Z
updated: 2026-12-27T11:48:32Z
---

# theory/g0_cycles/L16195_active_phases_and_denominator_growth/_proof

***

For
[[theory/g0_cycles/L16195_active_phases_and_denominator_growth/_index|L16195]]
we factor the return equation at the active roots and bound the common
divisors by integral resultants. We use the bounds (7) and (8) of
[[theory/g0_cycles/L16194_two_logarithms_and_reduced_period/_index|L16194]]
and the prime asymptotics in Section 7 of
[[theory/g0_cycles/L16194_two_logarithms_and_reduced_period/_proof|its proof]].

Write $\lg=\log_2$, $\theta=\lg 3$. All asymptotics below are uniform in the
gcd of the two periods unless further conditions are stated.

A word is a cyclic list of positive integer gaps $g_0,\ldots,g_{p-1}$, with
$A_j=\sum_{i<j}g_i,\ S=A_p$. It is primitive if it is not a proper repetition.
Set
$$
 d=(p,S),\quad P=p/d,\quad U=S/d,\quad
 E_j=PA_j-Uj,\quad e=\min_{j<p} E_j,\quad W=\max_{j<p} E_j-e,
$$
$$
 B(Z)=\sum_{j<p} Z^{E_j-e}=C(Z)R(Z),\qquad
 C=\prod_{n>1}\Phi_n^{a_n},\qquad r=\deg R .
$$
Here $\Phi_n$ is the monic polynomial of the primitive $n$-th roots of unity,
all such factors are extracted, and content stays in $R$. A rotation
translates the deviations and permutes them. Define
$$
 D=2^S-3^p,\quad N=\sum_{j<p}2^{A_j}3^{p-1-j},\quad Q_w=|D|/(D,N).
$$
Ceiling means $S=\lceil p\theta\rceil$. For $D>0$, the odd states are the
positive rational returns for the native $3x+1$ rule. Write
$H=\lg(\max x_j/\min x_j)$ for their log range. Let $L=W-P+1$, always
nonnegative.

For each value $E$, mark the block numbers $\lfloor j/P\rfloor$ at which
$E_j=E$ in a subset $I_E$ of $\{0,\ldots,d-1\}$. Call a $d$-th root $\zeta$
active if some $\sum_{h\in I_E}\zeta^h\ne0$. Write $\Lambda$ for the number of
active roots, counting the identity. A change of origin translates each
indicator cyclically and relabels the values, preserving activity. In fact a
cut at $i$ replaces each deviation by $E_{i+j}-E_i$ with periodic extension.
Equal deviations have a common index modulo $P$ by coprimality. Subtracting
$i$ thus has the same block carry at every occurrence of a given value.

For ceiling words with $p\to\infty$ and $L\le P/(\lg p)^{33/8}$,
$$
 \boxed{\lg Q_w=\theta P\Lambda+
 O\!\left(\Lambda\sqrt{P(1+L)\lg p}\right).} \tag{1}
$$
In particular the relative error tends to zero. No irreducibility, primality,
or independence assumption on the numerical factors of $D$ enters this
estimate. For primitive words in this window with $d\to\infty$ this gives
$$
 \lg Q_w\ \ge\ (\theta/2-o(1))P\,\frac{(\ln d)^2}{\ln\ln d}. \tag{2}
$$
The constant and order in (2) are attained asymptotically on a family with
$d=P^{1-o(1)}$, $r=P^{o(1)}$ and odd ratio below eight. For primitive words
with $d$ a prime power greater than one, already $L=o(P/\lg p)$ implies
$$
 \lg Q_w\ge(\theta-o(1))P\varphi(d)\ge(\theta/2-o(1))p. \tag{3}
$$

## 2. Returns and basic algebra

Use the shortcut map $T(x)=x/2$ on even inputs and $(3x+1)/2$ on odd inputs.
For supplied odd labels $z_j/q$ on a fixed reduced odd grid define
$$
 e_j'=2^{g_j}z_{j+1}-3z_j-1,\qquad
 2^S z_p-3^p z_0=\sum_{j<p}2^{A_j}3^{p-1-j}(1+e_j'). \tag{10}
$$
The equality telescopes. Native integer labels require $q=1$ and all errors
zero. Native rational labels require $e_j'=q-1$. The native affine return has
the unique fixed point $N/D$. Each rotated numerator is odd and $D$ is prime
to six. At primes dividing $D$, each affine branch and its inverse preserve
integrality and preserve a negative valuation, since their slopes are units
and translations integral there. All rotated denominators therefore equal
$Q_w$, with exact gaps by oddness. Thus $D>0,Q_w=1$ is equivalent to a
positive integer return of the word. To identify supplied labels one still
needs (10) edge by edge.

For a positive rational return, multiplication gives
$$
 \eta=S-p\theta=\sum_{j<p}\lg(1+1/(3x_j)).
$$
On an arc of $l\le p$ odd steps the change of $\lg x$ equals
$(E_i-E_{i+l})/P-l\eta/p$ plus the corresponding partial sum. With periodic
extension and both choices of extrema this implies
$$
 |H-W/P|\le\eta. \tag{11}
$$
A proper repetition cannot produce a least-period cycle, since its shorter
affine return is strictly increasing and iterating a strict increase or
decrease cannot close.

We record algebra details used below. Factoring
$Z^n-1=\prod_{a\mid n}\Phi_a(Z)$ and using monic division proves integrality
inductively. Primitive integral polynomials have primitive product by
reduction modulo each prime. Thus rational factorization can be done
integrally after removing content. To see cyclotomic irreducibility, let a
primitive root and its $l$-th power for a prime $l\nmid n$ have different
monic irreducible polynomials $F,G$. Then $F\mid G(Z^l)$, so their reductions
share a factor modulo $l$, contrary to the separability of $Z^n-1$ there by
its derivative. Iterating reaches all primitive roots. In particular activity
depends only on the order. We use
$$
 \varphi(n)=n\prod_{l\mid n}(1-1/l),\quad
 \varphi(n)^2\ge n/2,\qquad n/\varphi(n)\le1+\lg n .
$$
The product over distinct primes follows by counting residues. The local
contribution to the squared ratio $\varphi(n)^2/n$ is $l^{a-2}(l-1)^2$ for
$l^a\Vert n$. For the last inequality the $i$-th prime divisor is at least
$i+1$, giving a telescoping bound.

To justify splitting polynomials over the complex numbers, a nonconstant
polynomial has modulus tending to infinity and hence a minimum. At a nonzero
minimum value the first nonconstant local term can be made opposite to that
value by choosing a direction, strictly decreasing the modulus for
sufficiently small displacements. Thus there is a root, and division gives the
factorization by induction.

For $F=a\prod(Z-\alpha)$, its measure is
$\mathcal M(F)=|a|\prod\max(1,|\alpha|)$. Its log is the circle mean of
$\ln|F|$, by expanding $\ln(1-z)$ after factoring out the larger radius. The
unit-radius limit follows from $|1-r e^{iu}|^2=(1-r)^2+4r\sin^2(u/2)$ and
integrability of $\ln|u|$. Concavity of the log (or the tangent line
inequality) and integration of the squared modulus give
$\mathcal M(F)^2\le\sum |F_i|^2$ in coefficient notation. In particular roots
of unity contribute a factor one to the measure. Put $b=\tfrac12\lg(pd)$.
Since $-Uj\bmod P$ takes each residue $d$ times, every coefficient of $B$ is
at most $d$, $W\ge P-1$, and
$$
 \lg\mathcal M(R)\le b,\qquad G_P=1+\cdots+Z^{P-1}\mid C .
$$
Indeed $\sum_i B_i^2\le d\sum_i B_i=dp$. The divisibility follows by
evaluation at the nonidentity $P$-th roots.

The resultant $\operatorname{Res}(F,G)$ equals $a^{\deg G}\prod G(\alpha)$, up
to a possible overall sign for the determinant convention. It is the
determinant of $(V,W')\mapsto VF+W'G$ for input degrees below $\deg G,\deg F$.
Indeed for monic $F$ divide off its multiples and diagonalize multiplication
by $G$ on the quotient by evaluation at distinct roots. Scaling and continuity
cover all cases. The adjugate writes the determinant as a polynomial
combination. Thus a common root modulo an integer forces divisibility, with no
assumption on the modulus. Multiplication by a polynomial $F$ modulo $\Phi_n$
likewise has determinant $\prod_{\zeta\ {\rm primitive}} F(\zeta)$, called the
norm here. Its adjugate gives the same divisibility rule.

Put $X=2^U,\ Y=3^P,\ M=|X-Y|$. Choose $uP+vU=1$, and set
$$
 t=2^u3^v,\quad y=X/Y,\quad 2=t^P y^v,\quad 3=t^U y^{-u}.
$$
All rational reductions below have denominators prime to the modulus. With
$H_j'=v A_j+uj$,
$$
 N=3^{p-1}t^e\sum_j t^{E_j-e}y^{H_j'},\qquad
 D=\prod_{n\mid d}D_n,\quad D_n=Y^{\varphi(n)}\Phi_n(y). \tag{12}
$$
For $g(F)=(M,F(t))$, interpreting rational values by unit denominators, we
have $g(B)=(M,N)$ and $M/g(B)\mid Q_w$ by valuations. Also
$t^P=2,\ t^U=3\bmod M$, so $(t-1)G_P(t)=1\bmod M$.

For use below, (7) immediately implies (8) since $d(U-P\theta)<1$ and
$\ln2<1$. In particular $\lg p=O(\lg P)$ and
$$
 \lg M=\theta P+O(\lg P)
$$
on the ceiling, by $X/Y-1\ge U\ln2-P\ln3$ and $X/Y<2$. Here the effective part
of (7) is applied at $(P,U)$.

## 3. Recovering all active components in a width window

### 3.1. Folding the block indicators

At fixed $E_j$ the index modulo $P$ is fixed. Increasing the block by $h$ then
increases $H_j'$ by $h$. For an inactive order $n\mid d$, every coefficient of
the two-variable sum in (12), viewed as a Laurent polynomial in the second
variable, vanishes at the primitive $n$-th roots. Hence $D_n\mid N$. In fact
the **product** of inactive components divides $N$, since after clearing
Laurent powers each coefficient is divisible in $\mathbb Z[Y']$ by the product
of the distinct monic cyclotomic polynomials. Evaluating at $y$ only
introduces units. Denote the product of active components by $D_{\rm act}$ on
the ceiling. Then
$$
 Q_w\mid D_{\rm act},\qquad
 \frac{D_{\rm act}}{\prod_{n\ {\rm active}}(D_n,N)}\le Q_w. \tag{13}
$$
The lower bound follows from $(D,N)\le(D/D_{\rm act})(D_{\rm act},N)$ and
submultiplicativity of gcd in the first entry. This step allows shared primes.

Suppose $0\le L<P$. For $0\le i<P$, take $j_i\in[0,P)$ with
$-Uj_i\equiv e+i\bmod P$, and put
$$
 b_i=(e+i+Uj_i)/P,\qquad c_i=vb_i+uj_i.
$$
The dates at $hP+j_i$ are $hU+b_i$ or $hU+b_i+1$, with the second option
confined to $i<L$. Let $J_i$ be the set of blocks with the second option,
$s_i(V)=\sum_{h\in J_i} V^h$. Then
$$
 B=G_P\left(d+(Z-1)\sum_{i<L}|J_i| Z^i\right)=G_P F_1. \tag{14}
$$
For $n>1$ define $F(Z,V)=\sum_{i<L} Z^i V^{c_i}s_i(V)$, reducing second
exponents modulo $n$ when needed. The baseline sum over the $d$ blocks
vanishes at order $n$, and each shifted term adds its old value because
$t^P y^v=2$. Consequently
$$
 N\equiv 3^{p-1}t^e F(t,y)\pmod {D_n}. \tag{15}
$$
The order is active precisely when $F(Z,\zeta)$ is nonzero, because the two
indicator lists at a varying rank are complements. Removing leading and
trailing zero coefficients at $\zeta$, including any initial power of $Z$, is
legitimate also at $y\bmod D_n$ by monic division and the unit $t$. In all
conjugates the coefficient sum in absolute value is at most $p$. For (14) it
is at most $d+2dL\le 3p$.

### 3.2. A common resultant estimate

For positive coprime $a,h$, let $k=|aP-hU|>0$. Start with
$A=2^a,\ C_0=3^h,\ s=-av-hu$. If $aP-hU<0$ interchange $A,C_0$ and negate $s$.
Thus
$$
 C_0 t^k=A y^s.
$$
For a nonzero resulting polynomial $J(Z,V)$ of degree $l$ in $Z$ at order $n$,
with the trimming just described, form
$$
 \mathcal T_n=\left|\prod_{\zeta\ {\rm primitive}\ n}
 \operatorname{Res}_Z(J(Z,\zeta),C_0Z^k-A\zeta^s)\right|.
$$
Take $J=F_1$ at the identity (where $D_1=M$ and $g(B)=g(F_1)$ since
$(t-1)G_P(t)=1\bmod M$), $J=F$ after trimming at other active orders. The two
determinant rules in Section 2, first in $Z$, then in $V$, give
$$
 (D_n,N)\mid\mathcal T_n,\qquad
 \mathcal T_n\le ((A+C_0)^l(3p)^k)^{\varphi(n)}. \tag{16}
$$
Indeed each first determinant is bounded by $(A+C_0)^l\mathcal M(J)^k$ from
its root product. In detail, work modulo $(D_n,N)$ and reduce the
twists modulo $n$ since $y^n=1$ there. The first determinant vanishes
at $V=y$ by evaluation at $Z=t$. Since $\Phi_n(y)=0$ there too, its
norm is zero modulo the same integer. This gives the divisibility in
(16) even for composite moduli.

At the identity the binomial is irreducible over
$\mathbb Q$, since a rational factor of degree $m>0$ has absolute
constant-to-leading ratio $(A/C_0)^{m/k}$. The valuations at 2 and 3 force
$k\mid m$ by $(a,h)=1$. Its positive root cannot annihilate $F_1$ by (14) and
positivity of $B$.

For $n>1$ each of the following conditions suffices for nonvanishing.
$$
 k>2l,\qquad \max(A,C_0)>p^2,\qquad n=d\text{ a prime power}. \tag{17}
$$
Here and below a prime power in this test is greater than one. To prove the
first two, suppose a common monic gcd over $K=\mathbb Q(\zeta)$ has degree
$m>0$. Its constant term is a root of unity times $(A/C_0)^{m/k}$, by the form
of the roots. This positive radical therefore belongs to a cyclotomic field,
after adjoining enough roots of unity. Every conjugate of a real element of
that field is real. Indeed the embeddings send a generating root of unity to
its primitive powers, commute with conjugation and are automorphisms. Every
conjugate of the element occurs this way, since an embedding extends by
choosing a root of the transported minimal polynomial of the generator. The
radical satisfies a rational binomial equation, so its real conjugates are
among itself and its negative. Its square is rational, whence $k\mid 2m$ as
above. This proves $m\ge k/2$.

Multiply all conjugate monic gcds. This rational monic polynomial divides
$\prod_\zeta J(Z,\zeta)$ over the rationals, since its coefficients are
invariant under the automorphisms (all conjugates agree). Its absolute
constant is $(A/C_0)^{m\varphi(n)/k}$, so the exponent is integral by the same
valuation argument. Its primitive integral associate has absolute leading and
constant coefficients at least $C_0^{m\varphi(n)/k}$ and $A^{m\varphi(n)/k}$
respectively. The integral product of the $J$'s has nonzero extreme
coefficients of absolute value at most $p^{\varphi(n)}$. Primitive
factorization now gives $\max(A,C_0)\le p^2$.

For $n=d=q^j$ a prime power, each nonzero extreme coefficient at $\zeta$, up
to a unit monomial, comes from a subset polynomial of degree below $d$. Its
remainder modulo
$$
 \Phi_d=1+V^{d/q}+\cdots+V^{(q-1)d/q}
$$
has coefficients in $\{0,1,-1\}$, by subtracting its last block from each
earlier one. It stays nonzero modulo every prime. Choose $b'\in\{2,3\}$
different from $q$. If the norm were zero, the resultant polynomial in $V$
would vanish modulo $\Phi_d$. Reducing further modulo $b'$ collapses the
binomial to a monomial or a constant. By the fixed-degree determinant, the
resultant becomes a unit times the $k$-th power of the constant or leading
coefficient of $J$, respectively. This cannot vanish since the reduction of
$\Phi_d$ divides the squarefree $V^d-1$, so no nonzero residue has zero power.
This proves (17).

**Activity need not prevent complete numerical cancellation.** Start with the
dates $46h+\lfloor46j/29\rfloor$, $0\le h<18$, $0\le j<29$. Use rank
$28-(46j\bmod29)$. Move rank zero forward one in every even block and rank
five forward one in blocks $3,5,\ldots,17$. The following gaps before these
changes are at least two, so the new dates remain increasing. The word has
$p=522$, $S=828$, with $2^{827}<3^{522}<2^{828}$ by integer powers. The
unchanged minimum deviation is $-28$, the largest is $6$, and $L=6$. A
repetition must shift by whole blocks since its repetition count divides both
totals. It would preserve the even blocks and the set of odd blocks except
block one, forcing the shift to be zero modulo 18.

Choose $(u,v)=(-19,12)$. For ranks zero and five the pairs $(j_i,b_i)$ are
$(17,26)$ and $(15,23)$ respectively. Both $c_i$ are odd. Hence
$F(Z,-1)=-9+8Z^5$. For $(a,h)=(3,2)$ we have $k=5$, $s=-2$ after swapping, and
the binomial at $-1$ equals this polynomial. The resultant vanishes. Since
$y=-1\bmod D_2$, the binomial identity and (15) give $D_2\mid N$. None of (17)
applies, and the example lies outside the short width window.

### 3.3. Uniform choice of the binomial

Set $J_0=\lceil\sqrt{P\lg p/(1+L)}\rceil$. In both regimes (1) and (3) we have
$2\le J_0<P$ eventually. Among $J_0+1$ fractional parts of $iU/P$, two occupy
the same one of $J_0$ equal intervals. Subtract and reduce to obtain
$1\le h\le J_0,\ h\le a\le2h,\ 0<k\le P/J_0$. Exact equality of the slopes is
impossible for $h<P$. The degree in (16) is at most $L$. If $h\le2\lg p$, then
by (7)
$$
 k\ge P |a-h\theta|-h|U-P\theta|\gg P/(\lg p)^\kappa ,
$$
since $0<U-P\theta<1$. Thus in (1) we have $k>2L$ eventually. For $h>2\lg p$
use the second test of (17). In (3) use the third test for the top order. The
logarithmic cost per conjugate in (16) is at most
$$
 (1+2J_0)L+(P/J_0)\lg(3p)=O(\sqrt{P(1+L)\lg p}).
$$
For $n>1$ use $|y-\zeta|\ge|1-\zeta|$ and $\Phi_n(1)\ge1$ to obtain
$D_n\ge Y^{\varphi(n)}$. For an upper bound use $|y-\zeta|\le3$. At the
identity use Section 2. Summing (13) proves (1).

Primitivity forces the lcm of the active orders to be $d$. Indeed every block
indicator has period dividing this lcm by finite Fourier inversion, obtained
by summing the geometric series over all $d$-th roots. A common smaller period
$b'\mid d$ would give $E_{j+b'P}=E_j$ under periodic extension and hence
repeated gaps. In the prime power case this forces activity at $d$. The
divisor $D_d/(D_d,N)\mid Q_w$ and the last cost bound prove (3).

### 3.4. An explicit finite exclusion

On every ceiling word set $J_*=\lceil4\lg(3p)\rceil$. Then
$$
 P\ge512,\qquad 4(1+2J_*)L\le P
 \quad\Longrightarrow\quad
 \boxed{\lg Q_w>P/2.}
$$
For primitive words with $d>1$ a prime power, the same hypotheses give
$\lg Q_w>P/2+P\varphi(d)$.

Indeed $\lg M>\theta P-160-(89/20)\lg P>P$, since $\theta>3/2$ by squaring
$3$, and $160+(89/20)\lg P<P/2$ by checking 512 and differentiating with
$\ln 2>1/2$. If $L=0$, $F_1=d$ and (8) gives $\lg d<P/2$. Every block has the
same dates relative to its start, so primitivity here requires $d=1$.
Otherwise $J_*<P$ by the width condition and (16) with the pigeonhole choice
at $J_*$ costs at most $L(1+2J_*)+P\lg(3p)/J_*\le P/2$ per conjugate. The
identity component alone proves the first assertion. For the second include
order $d$, which is active with nonzero norm by (17). Its log size is at least
$\theta P\varphi(d)$. For any subset of components the product divided by the
product of their gcds with $N$ is a lower bound for $Q_w$, by the same
valuation inequality as (13). Thus both contributions can be used at once.

### 3.5. The optimal phase count and a matching family

For each exact prime power $q^a\Vert d$ assign it to one active order
divisible by it. Apart from $2^1$, all assigned totients are at least two, so
their product in each nonempty group dominates their sum. This follows by
induction from $uv\ge u+v$ for integers $u,v\ge2$. Multiplicativity gives
$$
 \Lambda\ge \sum_{q^a\Vert d}\varphi(q^a)-1.
$$
Write $x=\ln d$. Section 7 of
[[theory/g0_cycles/L16194_two_logarithms_and_reduced_period/_proof|the logarithm estimate]]
proves $\sum_{q\le x}\ln q\sim x$ and $\sum_{q\le x}(q-1)\sim x^2/(2\ln x)$
over primes. We may assume $\Lambda\le x^2/\ln x$ when proving the lower
asymptotic. Then $q^a=O(x^2)$ for each assigned power. The primes at most
$x^{3/4}$ account for $O(x^{3/4}\ln x)$ logarithmic mass. Above this threshold
those with exponent at least two number $O(x^{1/2})$ by the totient budget.
Thus $\sum_{q\mid d}\ln q=x-o(x)$. Since $(q-1)/\ln q$ increases for $q>1$ by
differentiation, comparing the primes dividing $d$ with all primes through $x$
gives
$$
 \sum_{q\mid d}(q-1)\ \ge\ \sum_{q\le x}(q-1)
 +\frac{x-1}{\ln x}\left(\sum_{q\mid d}\ln q-\sum_{q\le x}\ln q\right).
$$
This proves (2).

We construct a matching family. Take coprime $P,U$ with $0<U-P\theta<2/P$ and
$U<2P$. Such pairs occur infinitely often. Starting with the bracket
$1/1,2/1$, replace the endpoint on the same side of $\theta$ as the mediant by
that mediant. Irrationality follows from unique factorization. The cross
determinant stays one, so fractions are reduced and the width is the
reciprocal product of the denominators. Both sides change infinitely often,
since otherwise the moving side tends to the fixed one. At an upper change
immediately following a lower change, the lower denominator exceeds half the
new upper denominator $P$, proving the claim.

Take increasing pairwise coprime $a_0,\ldots,a_{k-1}\ge2$, $2\le k<P/2$,
$d=\prod_i a_i$, requiring only $d(U-P\theta)<1$ for the word construction. In
block $h$ start with $hU+b_j,\ b_j=\lfloor Uj/P\rfloor,\ 0\le j<P$. Move the
date of rank $i=P-1-(Uj\bmod P)<k$ forward one when $a_i\mid h$. Its
fractional part before rounding exceeds $1/2$, so the following original gap
is at least two since $U/P>3/2$. The first date stays fixed. All shifts
preserve order. Some rank-zero dates stay unmoved, and the initial deviations
are $1-P+i$ at rank $i$ before shifts. Thus (14) has $L=k,\ |J_i|=d/a_i$. Its
factor $F_1$ has strictly positive coefficients and constant coefficient at
least the sum of the others. A zero on the unit circle would require equality
in this comparison and equality in the triangle inequality. Both its first and
second powers would then have to be negative real, which is impossible. Hence
$r=k$. Each nonconstant indicator has nonidentity support all nonidentity
$a_i$-th roots by geometric summation. Thus
$$
 \Lambda=1+\sum_i(a_i-1).
$$
A repetition count must divide both totals. The induced block shift must
preserve every ordered list and so be a multiple of each $a_i$. This proves
primitivity. By (11), $H<5/2$.

Take the longest initial list of primes whose product is at most $P/3$. The
next prime is at most twice the last eventually, by the same prime asymptotic.
Thus $\ln d\sim\ln P$ and the last prime is asymptotic to $\ln d$, using the
sum of log primes and maximality. In particular $k=O(\ln P)$, so the width
condition holds. The prime sum gives $\Lambda\sim(\ln d)^2/(2\ln\ln d)$. This
proves sharpness, with $\lg Q_w=p^{1/2+o(1)}$.

For an exact check set $L_a=(X^a-Y^a)/(X-Y),\ V=\prod_i L_{a_i},\ Z_*=D/(MV)$.
Disjoint nonidentity divisor orders of the $a_i$'s make $Z_*$ an integer
homogeneous product whose dehomogenization at 1 is $d/\prod a_i=1$. Hence
$(Z_*,M)=1$. Different $L_{a_i}$ are coprime, since at a common prime $X/Y$
would have order dividing both indices, so be 1 and the prime would divide
both indices. Let $N_b=\sum_{j<P}2^{b_j}3^{P-1-j}$ and let $n_i$ be its
summand of rank $i$. Summing the extra terms over multiples of $a_i$ gives
$$
 N=Z_*\left(N_bV+\sum_i n_iY^{a_i-1}V/L_{a_i}\right),\qquad
 Q_w=V\,M/(M,N). \tag{18}
$$
Indeed the block sum on those multiples is $Y^{a_i-1}D/(X^{a_i}-Y^{a_i})$. The
parenthesis is a unit modulo each $L_{a_i}$ by keeping just its $i$-th
summand. Cancel $Z_*$ first. Thus $(V,N/Z_*)=1$ and $(M,N/Z_*)=(M,N)$, which
proves (18). This proof permits $(V,M)>1$ and $(V,Z_*)>1$.

## Examples and finite checks

The
[[theory/g0_cycles/L16195_active_phases_and_denominator_growth/evidence/_index|finite checks]]
supplement the symbolic proof.

The seven balanced tests replay (18). The case $(a_i)=(2,5),P=17$ has
$(M,V)=5$, and $(3,4,5),P=94$ has $(Z_*,V)=5$, with $p=5640,\ \Lambda=10$, and
bit lengths 8939 and 1490 for $D,Q_w$. These overlaps are why the lower and
upper divisibility arguments in (13) are separate.

Five additional primitive ceiling tests take $P=17,\ U=27,\ d=4,8,9,12,15$.
Use the ranks in Section 3.5, shifting rank zero in block zero alone. Shift
each rank $1\le i<6$ when the least residue of $h^2+ih+1$ modulo $d$ is at
most $i$. Here $L=6$ and all orders occur because rank zero gives a singleton.
The verifier checks the nonidentity determinants also on these overlapping
masks, including reduction of the extreme coefficient power for top prime
power orders. The finite exclusion is checked at $P=2005,U=3178,d=4$, shifting
rank zero in block zero and rank one in even blocks, so $L=2$. A possible
nontrivial repetition would preserve the half-period shift, which fails at
rank zero.

The word sweep takes every binary mask of length $1\le S\le12$ with low bit
set, marking odd dates at the set bits. Among 4095 masks, 653 are ceiling
words, 166 components counted over masks and orders are inactive, and the six
positive integral returns are repetitions of gap two. The script checks (12)
through (16) where applicable, including the numerical product bounds in (13),
and the forced geometric factor and base gcd estimates. For the short
nonidentity determinants it uses the best error among
$1\le h\le\min(P-1,5),\ h\le a\le2h,\ (a,h)=1$ on samples with $P<U<2P$, tests
(17) when triggered, and evaluates the determinant by multilinearity modulo
$\Phi_n$ followed by the multiplication determinant. The row expansion appends
each unused column, changing sign for each earlier selected column larger than
the new one. The base determinant in the word sweep uses $h=1$ and a nearest
integer to $U/P$.

A possible cyclotomic order satisfies $n\le 2W^2$ and $n\le W(1+\lg n)$, so
testing through $W(2+2\,\mathrm{bitlength}(W))$ suffices. For $W=0$ there is
no such order. To check gcds at a prime $q\mid M$, let $f$ be the order of
$t\bmod q$, dividing $q-1$ by partitioning nonzero residues into
multiplication orbits. In $t^n-1$ the valuation is zero unless $f\mid n$, when
it equals $v_q(t^f-1)+v_q(n/f)$. Raising a unit congruent to 1 to an odd prime
power one step at a time proves this by the binomial theorem, and a power
prime to $q$ preserves the valuation. Subtracting proper divisor contributions
leaves $v_q(t^f-1)$ at order $f$, one at orders $fq^i,\ i\ge1$, and zero
elsewhere. Truncate at the exponent of $q$ in $M$ for each gcd and again after
multiplication.

For the integral determinants the elimination update is the cross product of a
pivot and a trailing entry minus the other diagonal product, divided by the
preceding pivot, initially one. After eliminating a nonsingular leading block
over the rationals, each bordered minor is the determinant of that block times
the remaining entry, and bordering by two rows and columns gives the same
determinant times the remaining two-row minor. This proves the update by
induction, allowing trailing row exchanges. A missing pivot gives zero. Every
division is checked.
