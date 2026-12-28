---
name: theory/g0_cycles/L16008_cycle_polynomial_escape/_proof
desc: |
  Bound cancellation by pairing powers of two and three and
  integrating near roots of unity. On an open path use the
  same weights to locate the only possible escaping integer.
tags: []
sources: []
created: 2026-12-27T06:33:04Z
updated: 2026-12-27T06:33:04Z
---

# theory/g0_cycles/L16008_cycle_polynomial_escape/_proof

***

We prove the [claim](_index.md) directly. The cycle argument uses
a polynomial with exponents given by discrepancies in the odd
positions. Its cyclotomic part is controlled by the degree and
the coefficient sum, its remaining part by a short resultant.
The open-path argument keeps the actual endpoints in the same
affine equation. Write $\lg=\log_2$ and normalize $|l|_l=1/l$
at each prime $l$.

## 1. Marked words and endpoint errors

The shortcut halves even inputs and sends odd $x$ to $(3x+1)/2$. A gap $g\ge1$
represents one odd departure and $g-1$ halvings. For a list of $p\ge1$ gaps
put
$$
 A_j=\sum_{i<j}g_i,\quad S=A_p,\quad
 P_w(X,Y)=\sum_{j=0}^{p-1}X^{A_j}Y^{p-1-j},\quad
 N=P_w(2,3),\qquad D=2^S-3^p .
$$
An odd marking is always possible on a positive cycle. Leading zeros at
another marking supply an initial monomial in the binary variable. We use
$N(b)=\sum_j2^{A_j}3^{p-1-j}b_j$ for a list of sources.

On a fixed reduced grid $x_i=z_i/q$ with odd positive numerators and
denominator, the two relevant errors are
$$
 e_i=2^{g_i}z_{i+1}-3z_i-1,\qquad
 e_i^{(q)}=e_i+1-q .
$$
The second tests the native equation in rational coordinates. The first asks
for the unit source on the primitive numerator lattice. Require positive odd
labels, $q=1$ and every $e_i=0$ for the native integer graph. A zero primitive error
gives the exact valuation since the output is odd. On integral labels from
$ax+c$, $e_i=(a-3)z_i+c-1$. Substitution gives
$$
 2^S z_p-3^p z_0=N+N(e).                                      \tag{1}
$$
On a closed path the left side is $Dz_0$. In the rational native equation the
unique marked return is $x_0=N/D$, with reduced denominator
$$
 Q_w=|D|/\gcd(D,N).
$$
Indeed solve the composed affine equation and generate the other values by the
branches. Rotation gives the corresponding numerator at each cut. All
denominators divide $|D|$, prime to six, and odd-marked numerators are odd. At
each prime of $D$ the linear multipliers are units and the translations
integral, so the reduced denominator is constant. For a positive return $D>0$.
On positive integers $2^S=\prod_i(3+1/z_i)\le4^p$, with equality only at 1
throughout. Set this known orbit aside after testing it.

The trap $T_M$ fixes $M$ and equals $T$ elsewhere. The closing denominator $Q_w$ tests a formal return only. Here
are examples, using the indicated numerators before division by
two and stripping all factors of two at each odd step. On a path
of fixed error sign, positive coefficients in (1) detect every
nonzero error even in the full sum. Mixed signs can cancel, as on
$1,3,1$ with gaps $2,2$.

| Path | Word or slope check | Primitive error and conclusion |
|---|---|---|
| Native 1 | $g=2,\ D=Q_w=1$ | Zero, positive control |
| $3x-1$ at $1,5,17$ | $D=-1,-1,-139,\ Q_w=1$ | $-2$ throughout. Reflection gives negative native solutions |
| $3x+5$ at 19 | $Q_w=5$ | $4$ throughout |
| $3x+7$ at 5 and the additional fixed 7 | $Q_w=7,1$ | $6$ throughout, invisible modulo six. The fixed word also occurs at native 1 |
| $1/17,19/5$ | $Q_w=17,5$ | $e^{(q)}=0,\ e=16,4$. The denominator matters |
| $5x+1$ at $1,13,17$ | Native $Q_w=23,101,101$. Actual $2^S-5^p=7,3,3$ | $2z_i>0$. The 512 odd steps from 7 are finite data only |
| Relaxation at 445 | All three laps have $p=17,\ S=27,\ Q_w=5077565$ | One edit of $-2,-8,-24$, respectively |
| $T_M,\ M=10^{12}+3$ | Fixed trap, gap 1, $D=-1$ | $-M-1$. Native first hit on 1 takes 77 odd and 162 shortcut steps |
| Edited tails | All gaps one, formally $N=-D$ | Recurring errors $-2$ or $2Q$, depending on the rule. Genuine edited escapes |

At 445 use three separate maps with first shortcut images $668,664,656$
followed by halving down to $167,83,41$, respectively. On the first branch
replace the departure at 167 by $167\to250\to125$. Use native steps otherwise.
The branch leaving 445 for 167 itself is native. A single-site trap can change
the cycles. If every unedited orbit were bounded, a one-site change could not
cause escape, since an escaping path could encounter the site at most once.
The cycle controls alone do not refute an escape-only assertion.

For the edited escaping paths use the following rule. Use $Q=-1,m=2$, or
$Q=2^s q'>0,\ q'$ odd divisible by three, $m=2^{s+1}$. Start at an odd unit
modulo three, $x\ge5,\ x+1=mu$. Set
$$
 F(x)=T(x)+Q\,1_{u\ {\rm odd}} .
$$
Since $T(x)+1=3mu/2$, the output plus one remains a multiple of $m$, the output is a unit modulo three, and it is at
least $4x/3$. For the signed choice the two possible residues modulo three are
both units. Without edits $v_2(x+1)$ decreases by one at each step, proving
infinitely many edits. Each positive rule preserves outputs modulo $Q$. For
the positive choice only, to reach $-1$ modulo $m$ from an odd $x\ge5$
prime to three, try $T(x)+kQ,\ 0\le k<m$, then take $s$ native steps. The
parity list is independent of $k$ because the initial differences are
multiples of $2^s$. After those steps the differences from $k=0$ are $3^j q'k$
with $j$ odd departures, so exactly one output is ready modulo $m$. The
output is prime to three because the first image is and every
shortcut preserves units modulo three. For $s\ge2$ it is at
least $m-1\ge7$. For $s=1$ it is at least four and congruent
to three modulo four. For $s=0$ the start is already ready.

The examples separate the exact equation from tests on the gaps.
Even a weaker filter, $e_i\le0$ and $5\mid e_i$ on every edge,
rejects all the listed nonzero edits but accepts $5\to3$ at gap
one with error $-10$.

## 2. What the ordinary Mahler measure forgets

For $f=a\prod(z-\alpha)$ let $M(f)=|a|\prod\max(1,|\alpha|)$. We use
multiplicativity and $M(f)\le\sup_{|z|=1}|f(z)|$. For completeness the circle
mean of $\ln|z-\alpha|$ is $\ln^+|\alpha|$. Factor out the larger modulus and
integrate the convergent logarithm series for modulus less than one. At
equality pass to the limit from inside, using
$|1-re^{it}|^2=(1-r)^2+4r\sin^2(t/2)$ and the integrability of $\ln|t|$ near
zero. Addition proves the inequality.

**Proposition 1.** At an odd marking, for any integer multiplier $a\ge2$,
$f=P_w(z,a)$ is monic with all roots strictly outside the unit disk and
$M(f)=a^{p-1}$. If $p>1,\ L_0=A_{p-1}$, every root satisfies
$$
 |\alpha|\ \ge\ \left(\frac{(a-1)a^{p-1}}{a^{p-1}-1}\right)^{1/L_0}.
$$
For $a=3$, every positive-degree monic integer factor has measure a positive
power of three, at least three. No nonconstant reciprocal or cyclotomic factor
occurs. Likewise $M(P_w(2,z))=2^{A_{p-1}}$ and all its roots have modulus
greater than one.

**Proof.** The binary constant term $a^{p-1}$ exceeds the sum of the remaining
coefficients $(a^{p-1}-1)/(a-1)$. The triangle inequality first excludes the
closed disk, then gives the displayed bound. The product of the root moduli is
the constant term. For three the absolute constant of any monic factor divides
that power of three and exceeds one if nonconstant. Reciprocal roots cannot
both lie outside the unit disk. In the other variable the constant term
$2^{A_{p-1}}$ exceeds the sum of the earlier distinct powers of two. For $p=1$
both polynomials are $1$, with measure one, and the root-radius formula is
unused. An initial binary monomial at a different marking can add roots at
zero. It has measure one.

For the convention $\operatorname{Res}(f,h)=a_f^{\deg
h}\prod_{f(\alpha)=0}h(\alpha)$, we have
$$
 N=\operatorname{Res}(z-2,f),\quad
 \gcd(D,N)\mid\operatorname{Res}(f,z^S-3^p)\quad(a=3).
$$
Indeed the Sylvester determinant is an integer polynomial combination of its
two inputs, by multiplying the coefficient matrix by its adjugate and
selecting the constant monomial. Evaluation at a common root modulo an integer
proves divisibility, even for composite moduli. The determinant formula
follows, for monic first polynomial, by eliminating multiples of that
polynomial to obtain multiplication by the second on the quotient. Evaluation
at distinct roots diagonalizes this operation. Scaling and continuity give the
general formula.

In particular $3+z^h$ has log measure per degree tending to
zero as $h$ grows. To bound cancellation we need information
beyond the ordinary measure.

## 3. Keeping both powers in a single evaluation

Write $d=\gcd(p,S),\ p=dP,\ S=dU$. Choose integers $u,v$ with $uP+vU=1$. In
the ring with 2 and 3 inverted define
$$
 t=2^u3^v,\qquad y=2^U3^{-P},\qquad
 2=t^P y^v,\quad 3=t^U y^{-u}.
$$
Both identities hold over the rationals. Put
$$
 E_j=P A_j-Uj,\quad E_*=\min E_j,\quad W=\max E_j-E_*,
 \quad H_j=v A_j+u j,\quad
 F(Z,Y)=\sum_{j<p}Z^{E_j-E_*}Y^{H_j}.
$$
On phases of order dividing $d$ one may reduce the exponents
of $Y$ modulo $d$. Before reduction the exact identities are
$$
 N=3^{p-1}t^{E_*} F(t,y),\qquad
 D=\prod_{\ell\mid d}D_\ell,\quad
 D_\ell=3^{P\varphi(\ell)}\Phi_\ell(2^U/3^P).                 \tag{2}
$$
Here $\Phi_\ell$ is the product of the linear factors for primitive $\ell$-th
roots of unity and $\varphi$ counts those roots. The identity for $D$ follows
from $Y^d-1=\prod_{\ell\mid d}\Phi_\ell(Y)$. Inductive monic division gives
integral coefficients. We use the elementary fact that an integer polynomial
vanishing at one primitive root vanishes at all. Indeed take its monic
irreducible factor containing that root in $X^\ell-1$. If raising the root to
a prime $r\nmid\ell$ moved it into another irreducible factor $g$, the first
factor would divide $g(X^r)$, hence modulo $r$ would share a factor with
$g(X)^r$. This contradicts squarefreeness of $X^\ell-1$ there. Products of
such primes reach all primitive roots. Monic rational factors here are
integral by the primitive polynomial lemma, which follows by reducing
primitive products modulo each prime.

For each $\ell\mid d$ form
$$
 C_\ell(Z)=\prod_{\zeta\ {\rm primitive\ of\ order}\ \ell}F(Z,\zeta)
$$
and remove its largest initial monomial $Z^j$ if nonzero. The result is
denoted $B_\ell$, with $B_\ell=0$ for a zero product. Reduction of $Y$ powers
modulo $\ell$ makes the raw product a resultant with first argument
$\Phi_\ell(Y)$, hence integral. Put $G_\ell=\gcd(|D_\ell|,N)$.

**Theorem 2.** The following statements hold without a sign restriction on $D$.

1. $G_\ell\mid B_\ell(t)$ in the ring with 2 and 3 inverted. If $B_\ell=0$, then $G_\ell=|D_\ell|$. For $\ell=1$ there is equality $G_1=\gcd(|D_1|, B_1(t))$, interpreting a rational argument by clearing units. In particular $d=1$ gives the exact full gcd. In general $\gcd(D,N)\mid\prod_{\ell\mid d}G_\ell$. The factors need not be pairwise coprime.
2. For $B_\ell\ne0$ its degree $L\le\varphi(\ell)W$, its coefficient norm $\|B_\ell\|_1\le p^{\varphi(\ell)}$, and both extreme coefficients have absolute value at most $d^{\varphi(\ell)}$. Also $B_1$ has degree $W$ and is divisible by $1+Z+\cdots+Z^{P-1}$. That divisor contributes no cancellation modulo $D_1$.
3. For each distinct $E$, collect the $j$ with $E_j=E$, write $j=j_0+hP,\ 0\le j_0<P$, and form the indicator of these $h$ on $\mathbb Z/d$. The component vanishes exactly when all these indicators have zero Fourier coefficient at a primitive character of order $\ell$. If $d$ is a prime power greater than one, $B_d=0$ exactly for a repeated gap word.

**Proof.** Modulo $|D_\ell|$, $\Phi_\ell(y)=0$, so $y^\ell=1$. The resultant
identity applied in $Y$ and (2) give part 1, including removal of powers of
the unit $t$. A zero norm means every coefficient in $Z$ vanishes at a
primitive phase, hence is a multiple of $\Phi_\ell$ after reduction. For
$\ell=1$, $y=1$ modulo $|D_1|$. The product assertion follows prime by prime
from $\min(b,\sum a_i)\le\sum\min(b,a_i)$.

Equality of two $E_j$'s forces differences of the index and position to be
$hP,hU$. Thus equal exponents occur at most $d$ times and the corresponding
$H_j$'s differ by $h$. This proves the Fourier assertion and the extreme
coefficient bounds, since any nonvanishing extreme in one conjugate is
nonvanishing in all. Multiplication gives the degree and norm bounds. Modulo
$P$, each exponent class occurs $d$ times since $U$ is a unit there. Thus
$B_1$ vanishes at every nonidentity $P$-th root. Modulo $|D_1|$, $t^P=2$, so
multiplication of the geometric sum by $t-1$ gives 1.

For $d=r^a$, $r$ prime, a length-$d$ indicator polynomial vanishes at the
primitive phase exactly when divisible by $\sum_{i=0}^{r-1}Y^{id/r}$. Its
quotient has degree less than $d/r$, so this is precisely invariance under
translation by $d/r$. For all indicators together this is $E_{j+p/r}=E_j$ with
cyclic indices, equivalent to $A_{j+p/r}=A_j+S/r$ using the periodic
extension. Taking differences proves repetition. Conversely any repetition
count divides $d$, hence entails an $r$-fold repetition.

**A composite failure.** At $d=6,\ P=3,\ U=5$, put odd positions in block
$h=0,\ldots,5$ at offsets $0,1+(h\bmod 2),3+1_{3\mid h}$ from $5h$. The three
phase lists have periods $1,2,3$. Each disappears at a primitive sixth root.
Any repetition count divides six, and neither translation by two blocks nor
translation by three preserves both varying offsets. The word is primitive.
Its $(N,D)=(3909662869,686321335)$ cancel all of $D_6=889$, leaving
$Q_w=772015$. Thus a genuine zero norm has to be handled separately.

## 4. A bound for every cyclotomic factor together

Suppose $B=B_\ell\ne0$, $L=\deg B$, $b\ge\max(1,\lg\|B\|_1)$. Write
$$
 B=R\prod_m\Phi_m^{a_m},\qquad r=\deg R
$$
with no roots of unity left in $R$, retaining the content. Then
$M(R)=M(B)\le2^b$. For a polynomial $J$ abbreviate $g(J)=\gcd(|D_\ell|,J(t))$.
Set
$$
 \mathcal C=\sum_m a_m\lg g(\Phi_m).
$$

**Theorem 3.** For $L\ge1$,
$$
 \mathcal C\le(\lg6)\sqrt{\ell}\sum_m a_m\sqrt m
 \le 48(\lg6)\sqrt{\ell}\,L^{3/4}b^{1/4}(1+\lg(2L^2)).             \tag{3}
$$
For $L=0$ take zero. Moreover $\lg G_\ell\le\mathcal C+\lg g(R)$.

**Proof of the arithmetic inequality.** Modulo $g(\Phi_m)$ we have
$t^m=y^\ell=1$. For $h=\lfloor\sqrt{m\ell}\rfloor$, consider $(h+1)^2$
products $2^i3^j,\ 0\le i,j\le h$. By (2) their exponent pairs on $t,y$ are
$(Pi+Uj,vi-uj)$ modulo $m,\ell$. Two coincide. Distinct ordinary products have
positive absolute difference less than $6^h$. The gcd divides this difference.
Apply the product inequality of Theorem 2 to the factors of $B$.

**Proof of the multiplicity inequality.** We include the analytic estimate to
deal with high powers of small cyclotomic factors. Measure the circle in turns
with total length one. Set
$$
 V(x)=\lg\|B\|_1-\lg|B(e^{2\pi i x})|.
$$
It is nonnegative, with integral at most $b$ by the circle formula and
$M(B)\ge1$. At a zero $x_0$ of multiplicity $a$, Taylor's integral remainder
along the real parameter, using the derivative bound $(2\pi L)^a\|B\|_1$,
gives
$$
 |B(e^{2\pi i x})|\le\|B\|_1(2\pi e L|x-x_0|/a)^a .
$$
Here $a!\ge(a/e)^a$ follows by integrating $\ln t$. Thus $V\ge a$ within
$a/(64L)$ turns.

Use dyadic bands $K\le m<2K,\ K=1,2,4,\ldots$. The primitive fractions in a
band have circular spacing at least $1/(4K^2)$ by cross multiplication. Use
disjoint arcs of radii $\min(a_m/(64L),1/(16K^2))$. For the orders using the
first radius we obtain
$\sum\varphi(m)a_m^2\le32Lb$. For those using the second the bound is
$\sum\varphi(m)a_m\le8K^2 b$. Both sums here are within one band.

Write $J=1+\lg(2L^2)$. Every occurring $m$ satisfies $m\le2L^2$, since
$\varphi(m)^2/m\ge1/2$ by multiplying $r^{k-2}(r-1)^2$ over prime powers
$r^k\Vert m$. Also $m/\varphi(m)\le1+\lg m$, since the $i$-th smallest
distinct prime is at least $i+1$, and the factors $r/(r-1)$ then telescope in
the upper bound. These totient formulas follow by deleting multiples of the
distinct primes. By Cauchy-Schwarz for the first set, and the direct estimate
$\sqrt m/\varphi(m)\le J/\sqrt K$ for the second, the band costs at most
$$
 \sqrt{32LbKJ}+8K^{3/2}bJ.
$$
Independently it costs at most $LJ/\sqrt K$ by degree. Sum the first display
for $K\le\sqrt{L/b}$, the degree bound above that threshold. The geometric
sums with exponents $1/2,3/2,-1/2$ have factors at most $4,2,4$ against their
boundary terms. Since $4\sqrt{32}+16+4<48$, this proves (3), also when the
first range is empty.

It is the simultaneous relation with 2 and 3 that makes a factor of order $m$
cost $O(\sqrt{m\ell})$ bits here. A bound by a single integer $2^m-1$ would
have linear cost in $m$.

### 4.1. What lower height gaps buy

We give elementary bounds on the number of irreducible factors. Let $J$ be a positive-degree
irreducible integer factor of $R$, chosen primitive, $n=\deg J$. Write
$J^*(Z)=Z^n J(1/Z)$. Then
$$
 M(J)\ge 2^{1/(2050n)},\qquad
 M(J)\ge (1+\sqrt{17})/4 \quad\text{if } J^*\ne\pm J.          \tag{3a}
$$
Consequently, counting multiplicities, at most $b/\lg((1+\sqrt{17})/4)$
factors are nonreciprocal. The number of all positive-degree irreducible
factors of $R$ is at most $\sqrt{2050rb}$. Indeed their log measures sum to at
most $b$, and Cauchy-Schwarz bounds the square of their count by the product
of the sum of degrees and the sum of reciprocal degrees.

**Proof.** Either extreme coefficient of absolute value two or larger suffices
for both estimates by the root formula. Otherwise normalize $J$ to be monic
with unit constant term.

For the second estimate, a nonreciprocal irreducible polynomial with real
coefficients has no root on the unit circle, since a conjugate there is a
reciprocal. Normalize the sign of $J/J^*$ to get a rational function $f$ with
$f(0)=1$. Its Taylor series at zero is integral by recursive division. Let its
first nonconstant term be $cZ^k$. Multiply by the product $V$ of the disk
factors $(Z-a)/(1-\bar a Z)$ over its interior poles with multiplicity,
choosing a unit phase so $V(0)>0$. Coprimality of $J,J^*$ gives
$V(0)=1/M(J)=t$, since these poles are reciprocals of exterior roots. Both $V$
and $fV$ are analytic on the closed disk and bounded by one there by their
unit boundary modulus. Average each over the $k$-th root rotations. Each
average is an analytic function of $Z^k$ bounded by one with constant $t$. The two linear coefficients differ by $tc$, so
$t=1$ is impossible by the maximum principle. Each
linear coefficient in that variable is at most $1-t^2$ in absolute value, by
composing with $(z-t)/(1-tz)$ and applying the disk Schwarz lemma. The latter
follows by dividing a disk map vanishing at zero by the variable and applying
the maximum principle on circles approaching radius one. Since $|c|\ge1$, $t\le2(1-t^2)$. This proves the second bound.

For the first estimate choose a prime $l$ with $4n<l\le1024n$. To see
existence, put $K=1024n$. The central binomial coefficient divides
$\Lambda(K)$ since its valuation has contributions at most one per prime
power. Hence $\Lambda(K)\ge2^K/(K+1)$. With no such prime the first powers
cost at most $\Lambda(4n)<3^{4n}$ by Appendix A and the extra powers cost at
most $K^{\sqrt K}$, since only primes through $\sqrt K$ contribute extras.
This is impossible as $\lg K\le\sqrt K/3,\ \lg(K+1)<K/4$ for $K\ge1024$, by
checking at 1024 and differentiating.

The roots $\alpha_i^l$ for conjugates $\alpha_i$ of $J$ are distinct.
Otherwise for one root $\alpha$ the degree $m$ of $\alpha$ over $K_0=\mathbb
Q(\alpha^l)$ would exceed one, since two embeddings agree on $K_0$. The
product $c$ of its $m$ conjugates over $K_0$ belongs to $K_0$ and satisfies
$c^l=(\alpha^l)^m$. As $m\le n<l$, integers $a,b'$ with $am+b'l=1$ give
$u=c^a(\alpha^l)^{b'}\in K_0$ with $u^l=\alpha^l$. Then $\alpha/u$ is a
nontrivial $l$-th root of unity in $\mathbb Q(\alpha)$, impossible since its
degree is $l-1>n$. Nor can the two root lists intersect. The monic polynomial
$J_l=\prod_i(Z-\alpha_i^l)$ is integral by symmetric polynomials, so
intersection would imply $J_l=J$ by irreducibility. Permuting the finite list
by powering would make its nonzero elements roots of unity.

Modulo $l$, $J_l\equiv J$ by the power map on the elementary symmetric
functions. Thus $|\operatorname{Res}(J,J_l)|\ge l^n$, since $J_l=J+lH$ gives
resultant $l^n\operatorname{Res}(J,H)\ne0$. In the Vandermonde determinant on
the combined $2n$ distinct roots the within-list products have absolute value
at least one, as their squares up to sign are nonzero integral discriminants.
The cross product is the absolute resultant. Bounding the determinant by the
product of Euclidean row lengths, or successively projecting off earlier rows,
yields
$$
 l^n\le (2n)^n M(J)^{(l+1)(2n-1)} .
$$
Indeed a row at $x$ has norm at most $\sqrt{2n}\max(1,|x|)^{2n-1}$. Using the
prime interval proves (3a).

**A small nonreciprocal factor actually occurs.** For gaps $1,1,2,3$, $N=73,\ D=47$ and
$$
 B_1=1+Z+Z^3+Z^6=\Phi_2\Phi_4 J,\qquad J=1-Z^2+Z^3 .
$$
This cubic is irreducible by the rational root test. Its two critical values
at 0 and $2/3$ are positive, so its only real root lies in $(-1,0)$. The
conjugate pair has product equal to minus the reciprocal of that root, which
is the real root $\theta>1$ of $\theta^3-\theta-1=0$. Thus $M(J)=\theta$, the
plastic number, between $1324/1000$ and $1325/1000$ by substitution. For
$l=13$ the powered polynomial in the proof is $J_{13}=1+39Z+12Z^2+Z^3$ and the
resultant is $-76895$, divisible by $13^3$. To reproduce it take power sums
$s_0=3,s_1=s_2=1,\ s_i=s_{i-1}-s_{i-3}$. The pair sum after powering is
$(s_{13}^2-s_{26})/2$. This word has no cancellation at 47.

The direction matters. These lower bounds control the number of factors,
whereas the cancellation estimate in Section 5 charges the **degree** of the
residual part. A single high-degree factor is compatible with both estimates.

## 5. The residual resultant and an explicit alternative

For integers $a,c$ put $k=\ell(aP+cU)\ne0$ and, after negating both indices if
necessary to make $k>0$, write $A/B'=2^{\ell a}3^{\ell c}$ in lowest terms.
From $y^\ell=1$ we have $t^k=A/B'$ modulo $|D_\ell|$. Whenever the resulting
determinant is nonzero,
$$
 \begin{aligned}
 g(R)&\mid \operatorname{Res}(R,B'Z^k-A),\\
 \lg g(R)&\le r\lg(A+B')+k\lg M(R).
 \end{aligned} \tag{4}
$$
For each root $\alpha$ use $|B'\alpha^k-A|\le(A+B')\max(1,|\alpha|)^k$ and
retain the leading coefficient to power $k$. This also handles constant $R$.
Different choices of indices can be intersected by gcd. For leading and
constant coefficients of absolute value one a shared root is impossible, since
any integer power of an algebraic unit that lies in the rationals must be $1$
or $-1$. Equivalently apply the constant-to-leading ratio argument below.

**The untwisted bound has no common-root proviso.** Assume $1\le U/P\le2$. For
any integer $H\ge2$, choose relatively prime positive $a,h$ with $1\le h\le
H,\ a\le2h$ and $|aP-hU|\le P/H$. Two of the $H+1$ fractional parts of $jU/P,\ 0\le j\le H$, fall in one of $H$ equal half-open intervals. Subtract and
reduce, giving the assertion. If the difference is zero, $P\le H$ and we use
the trivial bound $\lg G_1\le\lg |D_1|$ instead. Otherwise take $\ell=1,\ c=-h$ in (4).

For this choice the binomial is irreducible over the rationals. Indeed any
rational factor of positive degree $s$ has absolute constant-to-leading ratio
$(A/B')^{s/k}$, since all its roots have that modulus before taking the
product. Rationality implies $k\mid as,\ k\mid hs$, hence $k\mid s$. The
binomial has a positive real root while $B_1$ has positive values there. Thus
it cannot divide $R$. In particular, whenever $P>H$, with $b=\max(1,\lg p)$
and $\mathcal C_*$ the right side of (3) at $\ell=1,\ L=W$, we have
$$
 \boxed{\quad
 \lg\frac{|D_1|}{\gcd(D_1,N)}
 \ \ge\ \lg|D_1|-\mathcal C_*-r(1+2H)-Pb/H .
 \quad}                                                       \tag{5}
$$
Indeed $A+B'\le2^{1+2H}$. The quotient on the left inside the log divides
$Q_w$, prime by prime. Formula (5) is valid without a bound on $d=\gcd(p,S)$. For
other phases (4) is a finite nonvanishing test. For example when $\ell>1$ and
$3^h>d^{\varphi(\ell)}$ the analogous choice with $k=\ell|aP-hU|>0$ cannot
share a root. A common primitive integer factor of degree $s>0$ would require
$k\mid\ell s$ by the same argument. One extreme coefficient would be divisible
by $3^h$, contrary to Theorem 2.

**Corollary 4.** Suppose $3^p<2^S\le4^p$. Set
$$
 H=\lceil16 b\rceil,\qquad
 J_0=1+\lg(2(pS)^2).
$$
If $P\ge2048,\ P>H,\ Q_w=1$, the degree $r$ of the residual part of $B_1$ and
the width $W$ satisfy the alternative
$$
 r\ge\frac{P}{4(1+2H)}
 \quad\text{or}\quad
 W\ge\left(\frac{P}{192(\lg6)b^{1/4}J_0}\right)^{4/3}.         \tag{6}
$$
In the second case a simple integer cycle satisfies
$$
 \lg\frac{\max_i z_i}{\min_i z_i}\ge W/P-192.                  \tag{7}
$$

**Proof.** The elementary estimate in Appendix A gives $\lg
D_1>P\lg3-800-(45/4)\lg P\ge P$ for $P\ge2048$. For the last inequality use
$\lg3>3/2$, check at 2048 and differentiate. We have $W\le PUd=PS\le pS$ by
following the cyclic arc from a minimum of $E$ to a maximum. For an arc of
length $m$ and total gap sum $s\le S$, $W=Ps-Um\le PS$. If both inequalities
in (6) failed, the three costs in (5) would sum to less than $P/4+P/4+P/16<P$.
The left side must be zero.

For (7) put $\eta=S-p\lg3=\sum\lg(1+1/(3z_i))$. The simple-orbit estimate
below gives $\eta<192$. Extend $E_j$ periodically and follow the cycle from a
maximum of $E$ to a minimum, in at most $p$ gaps. With $m$ gaps the log ratio
of final to initial state equals $W/P-\eta m/p$ plus the intervening
nonnegative log corrections. This proves (7).

For fixed $d$, (6) and (7) give $r\gg_d p/\lg p$ or $\lg(\max z_i/\min
z_i)\gg_d p^{1/3}/(\lg p)^{5/3}$ on simple positive integer cycles as
$p\to\infty$. For $d=1$ with $p\le S\le 2p$, if $r=o(p/\lg p)$ and
$W=o(p^{4/3}/(\lg p)^{5/3})$, then (3) is $o(p)$. Choose
$H=\lceil\sqrt{pb/\max(1,r)}\rceil$, which is eventually less than $p$ and
makes the other two costs $o(p)$. Thus $\lg Q_w=\lg|D|-o(p)$. Conversely (6)
alone does not preclude large residual degree or large excursions.

**Two exact witnesses.** For gaps $2,5$ we have $t=45\bmod119,\ B_1=1+Z^3=\Phi_2\Phi_6$. The sixth factor cancels seven and $Q_w=17$. For gaps
$1,1,1,2,1,1,4$ we have $D=-139,\ N=2363,\ t=88\bmod139$, and
$$
 B_1=\Phi_7 R,\qquad
 R=1-Z+Z^4-Z^6+Z^7-Z^{10}+Z^{11}.
$$
The only cyclotomic factor of $B_1$ is $\Phi_7$. Indeed
$R-R^*=Z^5(1-Z)$ and $R(1)=1$. Every unit-circle root of
$R$ would also annul its reciprocal. The absolute resultants of $R$ against $Z^7-2,\ Z^{11}-3,\ 3Z^3-4$ are $54905,104389,3768151$. The residue 88 has order 138
and $R(88)=0\bmod139$. Reversing the gaps negates the set of $E$'s up to
translation, so it reciprocates $B_1$ and preserves both Mahler measures. Now
$N=13801,\ Q_w=139$. Thus even the norm measure together with the complete
list of cyclotomic factors misses the direction of evaluation.

### Comparison with bounded support

For odd $p\ge5$ set $S=2p-1$, so $D>0$ and $d=1$.
Consider the support of the degree less than $p$ representative
of $(Z-1)B_1$ modulo $Z^p-2$.

First let $E_j$ be the even representative of $j$ modulo $p$
in $[0,2p)$ and $A_j=(Sj+E_j)/p$, including $E_p=0$.
Consecutive differences of $E$ are $1-p$ or $1+p$, giving
gaps one or three. Then $B_1=\sum_{i<p}Z^{2i}$ is purely
cyclotomic with $W=2p-2$. Its reduced coefficients alternate
between one and two, starting and ending at one. Multiplication
by $Z-1$ gives full support after reduction. In fact
$(t^2-1)B_1(t)=3\bmod D$, so $Q_w=D$.

Conversely take $A_j=2j$ for $j<p$ except for a delay of one
at $k=p-2$, and put $A_p=S$. The last three gaps are $3,1,1$.
Only the exponent $k$ changes, to $k+p$, so
$$
 B_1=(1+\cdots+Z^{p-1})(1-Z^k+Z^{k+1}).
$$
The reduced support after multiplication by $Z-1$ now has
size three. Any unit-circle root of the trinomial satisfies
$|Z-1|=1$, hence is a primitive sixth root and simple by the
derivative. Thus $r\ge p-3$. These families separate the two
sufficient hypotheses in both directions.

## Endpoint errors on a fixed schedule

For the shortcut $T$, a rational function agreeing with $T$ on every
positive even input would equal $X/2$ identically, which fails on the
odd inputs. The usual exponential height normalization also loses all
information here. Indeed $1\le T^n x\le 2^n x$ on positive integers,
so $\lambda^{-n}\ln T^n x\to0$ for every $\lambda>1$. A height within
bounded distance of $\ln x$ and multiplied by $\lambda$ at each step
would vanish identically, a contradiction. At scale one the segments
from $2^j$ to 1 already contradict bounded distance. On an invariant
grid of bounded denominators with uniformly bounded real affine
coefficients the same vanishing limit holds, since $1+|x|$ grows at
most exponentially. Here the height of reduced $a/b$, $b>0$, is
$\ln\max(|a|,b)$. It sums $\ln^+|a/b|_v$ over all places, since the
finite places give $\ln b$. Dropping the place at five for $19/5$
would miss $\ln5$.

Instead, fix positive gaps and write
$$
 A_i=\sum_{j<i}g_j,\qquad P_i=2^{A_i}/3^i,\qquad
 w_i=P_i/3,\qquad U_n=\sum_{i<n}w_i.
$$
Thus $P_{i+1}/2^{g_i}=w_i$. For an auxiliary path with real
$z_{i+1}=(3z_i+u_i)/2^{g_i}$ and $0\le u_i\le1$,
$$
 P_{i+1}z_{i+1}=P_i z_i+w_i u_i.
$$
The two coefficients on the right are the derivatives of the
left side with respect to state and control. Subtracting the
accumulated sum of $w_j u_j$ leaves the constant $z_0$. For fixed
$z_0$ every coefficient $w_i$ is positive, so the unique maximizer
of $P_n z_n$ uses every $u_i=1$.

On positive odd numerator labels write $e_i=2^{g_i}z_{i+1}-3z_i-1$.
Then
$$
 \mathcal E_n=P_n z_n-z_0-U_n=\sum_{i<n}w_i e_i.
$$
Use $|r|_l=l^{-v_l(r)}$ for $l=2,3$ and the ordinary absolute value
at infinity. For nonzero $r$ in $\mathbb Z[1/6]$, the product over
these three places is the positive integer left after removing all
powers of two and three from $|r|$. It equals one for $P_i,w_i$.
This applies also to nonzero $w_i e_i$ and $\mathcal E_n$, with
product at least one. For $n>0$ put
$$
 (R_2,R_3,R_\infty)=(2^{-A_n},1,2^{A_n-1}),\qquad
 \Delta_n=\sum_{v=2,3,\infty}\lg^+(|\mathcal E_n|_v/R_v).
$$
With $\lg^+(0)=0$, a zero endpoint defect gives zero and any nonzero endpoint defect
costs at least one bit, since the radii multiply to $1/2$.

Restarting at each edge gives defect $e_i/3$. For labels
$z_i/q$ with the least common positive odd denominator $q$, adding $\lg q$
to the sum of these one-edge penalties detects exactly the positive
integer graph by vanishing. Indeed $q=1$ is forced and odd outputs
give exact valuations. Testing the rational states directly would
replace $e_i$ by $(e_i+1-q)/q$, which can vanish even for $q>1$.
A single endpoint penalty detects edits of one sign. Mixed signs
can cancel, as for $1,3,1$ with gaps $2,2$ and errors $8,-6$.

## Two finite disk energies

For bits $\epsilon_i$ set $s_n=\sum_{i<n}w_i\epsilon_i$.
In $P_n z_n=z_0+s_n$, allowing a 2-integral terminal state puts
$z_0$ in the disk centered at $-s_n$ of radius $2^{-A_n}$.
Allowing a 3-integral initial state puts $z_n$ in the disk centered
at $s_n/P_n$ of radius $3^{-n}$. If two strings first differ at
$i$ and last differ at $j$, unique terms of least valuation give
$$
 v_2(s_n-s'_n)=A_i,\qquad
 v_3((s_n-s'_n)/P_n)=n-1-j.
$$
For equal-radius disks with centers $a,b$ and radius $\rho$ at
$l$, use the kernel $-\log_l\max(\rho,|a-b|_l)$, including on the
diagonal. Define capacity as $l^{-\inf I}$ where $I$ is the mean
kernel for two independent samples from the same distribution on
the disks. The binary kernel adds $g_{k-1}$ for each matching prefix
of length $1\le k\le n$. The ternary one adds one for each matching
suffix. Each matching probability is the sum of squares of the
$2^k$ cylinder masses, hence at least $2^{-k}$. Uniform sampling
attains equality throughout and equality at $n$ forces it. Thus
$$
 c_2=2^{-\sum_{k=1}^n g_{k-1}2^{-k}},\qquad c_3=3^{-(1-2^{-n})}.
$$

Use the real convex hull $[0,U_n]$ with kernel $-\ln|a-b|$ and
capacity $\exp(-\inf I)$. On $[-1,1]$ lift $x=\cos t$ by choosing
the two signs of the angle equally. Since
$$
 2|\cos t-\cos u|=|e^{it}-e^{iu}|\,|e^{it}-e^{-iu}|,
$$
the interval energy equals $\ln2$ plus twice the circle energy.
For any circle law $\mu$, averaging $-\ln|1-r e^{i(t-u)}|$
with $0<r<1$ gives
$\sum_{k\ge1}r^k|\int e^{ikt}\,d\mu(t)|^2/k\ge0$ by the convergent
log series. The squared distance is $(1-r)^2+r|1-e^{i(t-u)}|^2$,
so the circle energy is at least $(\ln r)/2$ for each $r$,
hence nonnegative. Uniform circle mass has zero energy by the
circle mean formula above and gives equality after projection.
Scaling yields capacity $U_n/4$.

Scaling the sets, including disk radii, multiplies each capacity
by the local absolute value of the scale. Translations and changes
of sign leave energies unchanged. In the common coordinate $s_n$
the ternary capacity acquires the factor $|P_n|_3=3^n$. Thus the
product is $c_2\,3^n c_3 U_n/4$. Passing to $s_n/P_n$ preserves
this product since the three absolute values of $P_n$ multiply
to one. This comparison fixes the horizon. It uses the real
interval, and says nothing about which center is an integer.

## Summability on a simple orbit

Let $I$ consist of the vertices of a simple positive shortcut cycle
or an infinite nonrepeating positive orbit. Each $T^k$ is injective
on $I$. Among $1,\ldots,2^k$ each length-$k$ parity string occurs
once. Indeed inputs whose difference has binary valuation $j<k$
first differ in parity at time $j$, since each step of matching
parity reduces that valuation by one.

Take $\rho=63/64$. For a string with $m\le3k/5$ odd steps the
endpoint is at most
$$
 3^m+\tfrac12\sum_{j<k}(3/2)^j=3^m+(3/2)^k-1.
$$
The first term bounds the homogeneous contribution and every
translation is at most $1/2$. Since $3^3<(2\rho)^5$ and
$3/2<2\rho$, injectivity allows at most $2(2\rho)^k$ such
starts in $I$ up to $2^k$. Summing $(3/2)^m$ over all strings
bounds the number with $m>3k/5$ by
$(5/2)^k(3/2)^{-3k/5}\le(2\rho)^k$, using
$(5/4)^5\le\rho^5(3/2)^3$. Thus the total is at most
$3(2\rho)^k$.

On $2^{k-1}<x\le2^k$ the correction
$\lg(1+1/(3x))<2^{-k}$, since $\ln2>2/3$ by integrating the
tangent to $1/t$ at $3/2$ on $[1,2]$. At 1 the correction is
less than $1/2$. Summing these shells gives
$$
 \sum_{\substack{x\in I\\ x\ {\rm odd}}}\lg(1+1/(3x))
 \le \tfrac12+3\rho/(1-\rho)<192.
$$

## Escape at the maximizing control

For any infinite schedule define
$$
 U=\sum_{i\ge0}w_i\quad\text{in the reals},\qquad
 X(\epsilon)=-\sum_{i\ge0}w_i\epsilon_i\quad\text{in }\mathbb Z_2.
$$
The second sum converges since $A_i\ge i$. Write $\mathbf1$ for
the all-one control. There exists an escaping positive shortcut orbit if and
only if some schedule has $U<\infty$ and $X(\mathbf1)$ a positive
integer.

Indeed any unbounded orbit has no repeats, so eventually leaves
every finite set. Discard initial halvings and write $x_i$ for
its successive odd states starting at $x$. There are infinitely
many, since positive integers admit only finitely many successive
halvings. Then
$$
 x+U_n=P_n x_n=x\prod_{i<n}(1+1/(3x_i))<2^{192}x.
$$
The same $P_n x_n$ tends to zero at two. This proves both
requirements. Conversely given $x=X(\mathbf1)$ a positive integer,
define $x_i=(x+U_i)/P_i$. Its denominator divides $2^{A_i}$
since $3^i U_i$ is integral. In $\mathbb Z_2$ the numerator
$x+U_i$ is minus the tail starting at $i$, of exact valuation
$A_i$. Hence $x_i$ is a positive odd integer. Subtraction gives
$2^{g_i}x_{i+1}=3x_i+1$, so the gaps are genuine. If $U<\infty$,
then $P_i=3w_i\to0$ in the reals and $x_i\to\infty$. After
each odd departure the subsequent halvings attain their minimum
at the next odd state, giving escape on the full orbit. For
example $g_i=1$ throughout gives $U=1$ but $X(\mathbf1)=-1$
by geometric summation, excluding even an eventual tail of
this form on a positive orbit.

## Interior controls and the density of free positions

Assume $U<\infty$ and write $s(\epsilon)=\sum_i w_i\epsilon_i$
in the reals. Put $V_i=\sum_{j\ge i}w_j$. Since
$w_{i+1}/w_i=2^{g_i}/3\ge2/3$, we have $V_{i+1}\ge2w_i$.
Allow arbitrary bits on $J=\{m,m+3,m+6,\ldots\}$. In any
suffix, each free weight and its two successors form a triple
of mass at least $(1+2/3+4/9)w_i=19w_i/9$. The triples are
disjoint. Thus at most $9/19$ of each suffix mass is free. After
each retained index $i$ the later retained mass is at least
$10V_{i+1}/19\ge20w_i/19$.

Given $0<z<U$, take any $m$ with $V_m\le\min(z,U-z)$.
The free mass $F$ then satisfies $F\le\min(z,U-z)$, also
true for $m=0$ at $z=U/2$ by the fraction bound. Subtracting
any assigned free subsum from $z$ leaves a target in $[0,U-F]$.
At each retained position take the weight if it fits. The
remainder stays between zero and the later retained mass,
since even a skipped weight is covered by that mass. The tails
tend to zero, proving exact completion.

With independent fair free bits this construction is measurable
by successive comparisons. For every $l,k\ge0$ with $l+k\le n$,
prescribing the first $l$ and last $k$ bits of the first $n$ bits
has probability at most
$$
 2^{-|J\cap([0,l)\cup[n-k,n))|}.
$$
Indeed all free bits in the union are prescribed. These events
impose the two disk conditions at depths $A_l,k$ by the first
and last difference formulas. Only the controls vary, with all
gaps fixed.

For the image under $X$, the first difference formula persists
on infinite strings. A disk of radius $2^{-h}$ for integer
$h\ge1$ meeting the image fixes the first $i$ bits, where $i$
is least with $A_i\ge h$. Since $2^{A_i}=3^{i+1}w_i\le3^{i+1}U$,
we have $i\ge(h-\lg U)/\lg3-1$. There are at least $(i-m)/3$
free bits among these positions. Thus with $\eta=1/(3\lg3)$
the disk mass is at most
$$
 2^{2+m/3}\max(1,U)^\eta\,2^{-\eta h}.
$$
Singletons have zero mass and every set of positive binary
diameter fits in a disk of that diameter. Summing the mass
bound over covers gives Hausdorff dimension at least $\eta$.
The probability that two independent draws agree to depth $h$
obeys the same geometric bound. Summing over $h\ge1$ gives
finite mean $-\lg|X-X'|_2$, hence positive logarithmic capacity.
At $U$ every weight is required, leaving only $\mathbf1$.

The density $1/3$ is sharp for a fixed deletion pattern that
leaves infinitely many retained positions and requires each
retained weight to be covered by the later retained mass for
all summable schedules, even if required only eventually. Test
$w_i=r^i/3$ with $r=2/3$. After each sufficiently late retained
index the free mass is at most its weight, since the full later
mass is twice that weight. Thus two consecutive free positions
cannot follow it, as $r+r^2>1$. All late free positions are
therefore isolated. From any such free position onward the
free mass is at most $3/2$ times its weight by the preceding
retained index. If the next free gap is two, the following gap
must be at least six since $1+r^2+r^7>3/2$. Pair each gap two
with its successor. The pairs are disjoint with average at
least four and remaining gaps at least three up to a bounded
end loss. This bounds the upper density by $1/3$. It gives no
optimality claim for a particular fiber.

## Rational competitors at the maximum

Let $x=X(\mathbf1)$ be integral with $U<\infty$ and suppose $X(\epsilon)=a/b\ne x$
in lowest terms with $b>0$ odd. Put $H=|a-bx|$,
$\lambda=\lg3$, $\alpha=\lg(3/2)$ and $\gamma=\ln3/\ln\lambda$.
At the first omitted bit $i$ write $h=A_i=v_2(a-bx)$ and $E=h-i$.
Then $H\ge2^h$ and
$$
 U-s(\epsilon)\ge w_i=(2/3)^h3^E/3\ge H^{-\alpha}/3.
$$
Allowing both signs of $x$, equality occurs for $g_j=1$ throughout
and only bit $i$ omitted. Here $x=-1$ and $X(\epsilon)-x$ is
$2^i/3^{i+1}$ in lowest terms.

For $x>0$ the first $h$ shortcuts have $E$ even steps separating
$E+1$ runs of odd steps, allowing empty runs. A run from $v$
has length at most $v_2(v+1)\le\lg(v+1)$ because each odd step
multiplies the state plus one by $3/2$. The next halving cannot
increase that quantity. Thus the log of state plus one at the
next run is at most $\lambda\lg(v+1)$. With $L_x=\lg(x+1)$,
$$
 h+10\le E+10+L_x\sum_{j=0}^E\lambda^j
 \le (L_x+10)\lambda^{E+1}/(\lambda-1).
$$
Raise the resulting lower bound on $\lambda^E$ to $\gamma$
to bound $3^E$. The function $(2/3)^h(h+10)^\gamma$ decreases
on $h\ge0$ since $\lambda>3/2$ gives $\gamma<3$ and
$\ln(3/2)>1/3$. Therefore replacing $h$ by $\lg H$ yields
$$
 U-s(\epsilon)\ge\frac{H^{-\alpha}}3
 \max\left\{1,\left(\frac{(\lambda-1)(10+\lg H)}
 {\lambda(L_x+10)}\right)^\gamma\right\}.
$$
This estimate excludes $H=0$. It leaves open whether a summable
schedule can attain its maximum at a positive integer.

## Appendix A. An explicit lower bound for the power difference

Returning to $U=S/d$, for $P\lg3<U\le2P$ we use
$$
 D_1/3^P\ge U\ln2-P\ln3>2^{-800}P^{-45/4}.                  \tag{8}
$$
The first step is $\ln(1+x)\le x$.

Let $\Lambda(n)$ be the least common multiple through $n$, starting at 1 for
$n=0$. Set $h=1806,\ \mathcal D=\{2,3,7,43,h\},\ C=3\prod_{d\in\mathcal
D}d^{h/d}$. The reciprocals sum to one. At each prime power $l^j$ the
contribution to the $l$-valuation of $V=n!/\prod_d\lfloor n/d\rfloor!$ is
$b-\sum_d\lfloor b/d\rfloor$ for $b=\lfloor n/l^j\rfloor$, by counting
multiples. It is nonnegative and positive when $1\le b<h$ by the nonintegral
$b/h$. Hence $\Lambda(n)\mid V\Lambda(\lfloor n/h\rfloor)$. With
$t=n-\sum_d\lfloor n/d\rfloor\le4$, bound the multinomial probability of the
specified counts on $n-t$ trials with probabilities $1/d$ by one. This gives
$V\le n^4\prod_d d^{n/d}$. By induction $\Lambda(n)\le n^4 C^{n/h}<3^n$ above
10000. Indeed $C101^h<300^h,\ 10000^4<(101/100)^{10000}$, and $x^4(100/101)^x$
decreases there by differentiation. Check $\Lambda(n)<3^n$ directly for $1\le
n\le10000$.

Use
$$
 f(t)=\frac{(t-2)^{30}(t-3)^{47}(t-4)^{32}(5t-12)^{12}(11t-24)^2}{t^{61}},
 \qquad M_0=144\cdot10^{37},\quad B_0=M_0/3^{62}>1.
$$
The factorization
$$
 (t-7+12/t)^{32}(t^2-7t+16-12/t)^{15}(5-12/t)^{12}(11-24/t)^2
$$
places $f$ in $\mathbb Z[t,12/t]$. On $[2,4]$ we have $|f|<1/M_0$. Here and
below finite comparisons are specified so they can be proved by integer
enumeration. For $b=10000,\ 2b\le j<4b$ multiply $M_0$ by
$$
 \prod_{(a,c,k)}\max(|aj-bc|,|a(j+1)-bc|)^k
$$
over the five displayed numerator factors $(at-c)^k$. Every product is less
than $b^{62}j^{61}$. This bounds the entire cell by the affine endpoint maxima
and the minimum denominator.

Choose the least positive odd $l$ with $6P B_0^{-l}\le1/2$. In $G=t f^l$ the
constant coefficient $c_0$ is negative by the alternating coefficients of a
product with positive roots, its sign being $(-1)^{62l+1}$. Also
$|c_0|\le(14/5)|f(-14/5)|^l$ by the same alternation. Consider
$$
 I=(U-2P)\int_2^3 G(t)\,dt/t+(U-P)\int_3^4 G(t)\,dt/t .
$$
The factor $t-3$ determines the sign away from zeros, so $0<I<2P M_0^{-l}$.
The constant term contributes $c_0(U\ln2-P\ln3)$. All other powers have
nonzero absolute exponent at most $62l+1$, and the endpoints are integral for
both $t$ and $12/t$. Integrating the nonconstant terms and multiplying by
$\Lambda(62l+1)$ therefore gives an integer. It is positive since the constant
contribution is negative. The same multiplier sends $I$ below $1/2$. It
follows that
$$
 U\ln2-P\ln3>(3^{62}|f(-14/5)|)^{-l}/17 .
$$
Minimality gives $B_0^l\le12P B_0^2$, including $l=1$. The rational
inequalities $(3^{62}|f(-14/5)|)^4<B_0^{45}$ and $17^4(12B_0^2)^{45}<2^{3200}$
now imply (8). Both modes of the evidence program verify the lcm and integral comparisons.
