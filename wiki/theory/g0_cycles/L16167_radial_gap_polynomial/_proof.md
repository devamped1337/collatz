---
name: theory/g0_cycles/L16167_radial_gap_polynomial/_proof
desc: |
  Integrate the cyclotomic factors together on a radius. Use
  a confluent determinant, the discriminant and resultants to
  control the residual, then estimate the odd-site range.
tags: []
sources: []
created: 2026-12-27T10:44:07Z
updated: 2026-12-27T10:48:37Z
---

# theory/g0_cycles/L16167_radial_gap_polynomial/_proof

***

For [[theory/g0_cycles/L16167_radial_gap_polynomial/_index|L16167]] we
integrate along a radius to estimate the contribution of all roots of
unity at once. The other factors enter through their measure,
multiplicities and resultants.

## 1. The deviation polynomial

Write $\theta=\log_2 3$ and use $\ln$ for natural logarithms.

Let $T$ halve a positive even integer and send an odd $x$ to $(3x+1)/2$.
Count a cycle once in its least period, with $S$ shortcut steps, $p$ odd
departures, odd minimum $m_0$, odd maximum $m_1$ and
$$
 d=\gcd(p,S),\qquad P=p/d,\qquad U=S/d,\qquad H=\log_2(m_1/m_0).
$$
Write $A_j$ for the date of odd departure $j$, with $A_0=0,\ A_p=S$, and put
$$
 E_j=P A_j-Uj,\quad W=\max E_j-\min E_j,\quad
 B(Z)=\sum_{j=0}^{p-1} Z^{E_j-\min E_j}
 =R(Z)\prod_{k\ge2}\Phi_k(Z)^{a_k},\qquad r=\deg R.
$$
Here $\Phi_k$ has the primitive $k$-th roots of unity as its simple zeros
and leading coefficient one. Remove all such factors, retaining content in
$R$. There is no zero at 1. Rotation translates the cyclic list of $E_j$'s
by a constant and permutes it. Indeed $A_{j+p}=A_j+S$ gives $E_{j+p}=E_j$,
and the cut at $i$ replaces $E_j$ by $E_{i+j}-E_i$. Write $C=B/R$.

For sufficiently long nontrivial positive integer cycles we will show
$$
 S=\lceil p\theta\rceil,\qquad P>(2^{-800}p)^{4/49},\qquad
 \boxed{\quad r\ge \frac{P}{4(1+2\lceil16\log_2 p\rceil)}
 \quad\text{or}\quad H+1\ge \frac{P}{(1+\sqrt r)\,p^{o(1)}} .\quad}       \tag{1}
$$

The alternatives may overlap. The explicit loss in the second one comes
from (14).

## 2. Return words and the label test

Use gaps $g_j=A_{j+1}-A_j\ge1$ between odd sites. For any such list define
$$
 N=\sum_{j<p}2^{A_j}3^{p-1-j},\quad D=2^S-3^p,\quad
 Q_w=|D|/\gcd(D,N).
$$
For positive odd labels $z_j$ on a reduced grid $z_j/q$, with fixed
positive odd $q$ and $\gcd(z_j,q)=1$, set $e_j=2^{g_j}z_{j+1}-3z_j-1$.
Substitution gives
$$
 2^S z_p-3^p z_0=N+\sum_{j<p}2^{A_j}3^{p-1-j}e_j.            \tag{3}
$$
Here and below the native rule is the unedited shortcut. The integer
test requires $q=1$ and every $e_j=0$. Odd output then
gives the exact valuation. The native rational test has $e_j=q-1$. For a
formal native return the initial value is $N/D$ by (3), and the other cuts
give its rotations by uniqueness of the affine return. Each rotated
numerator is odd and $D$ is prime to six. At primes of $D$ the branch
slopes are units with integral translation, preserving any negative
valuation and preserving integrality. Thus the reduced denominator is
$Q_w$ throughout. In particular $D>0,\ Q_w=1$ is necessary and sufficient
for a word to give a positive integer return, possibly repeated. It does
not identify arbitrary supplied labels with that return.

On a positive integer cycle the minimum is odd since an even step decreases. Every
site is a unit modulo three since the image of an odd departure is a unit
and halving preserves units. Multiplying odd ratios gives
$$
 \eta=S-p\theta=\sum_{j<p}c(z_j),\qquad
 c(x)=\log_2(1+1/(3x)),\qquad 0<\eta,\quad S\le 2p.              \tag{4}
$$
Equality $S=2p$ requires all odd sites to be 1. The known odd singleton
gives $1,2$ in shortcut coordinates.

These tests separate statements about words from statements about labels.
The word identities apply even to a formal closing of an open word. The
positive lap estimates require the actual integer cycle in (3) and (4),
including distinct sites. The analytic polynomial estimates are
independent of labels.

| Data | Exact word or path check | Native test |
|---|---|---|
| Native 1 | $g=2,\ D=Q_w=1$ | Passes, set aside |
| $3x-1$ from $1,5,17$ | $D=-1,-1,-139,\ Q_w=1$ | $e=-2$, negative formal returns |
| $3x+5$ from $1,19,23,187$ | $D=5,5,5,5077565$, all $Q_w=5$ | $e=4$ |
| $3x+7$ from 5 and 7 | $Q_w=7,1$ | $e=6$ despite agreement modulo six. The fixed word also occurs at native 1 |
| $1/17,19/5$ | $Q_w=17,5$ | Exact rational returns, $e=16,4$. Integer counting fails on these grids |
| $5x+1$ from $1,13,17$ | Native $Q_w=23,101,101$. From 7 the first 513 odd labels are distinct | $e=2z$. No conclusion about escape from a finite trace |
| Relaxations at 445 | Three laps with $p=17,S=27,Q_w=5077565$ | Single errors $-2,-8,-24$ |
| $T_M,\ M=10^{12}+3$ | Trap with $g=1,\ D=-1$. Native first hit of 1 at step 162 | $e=-M-1$ |
| Edited increasing paths | All gaps one, formal $N=-D$ | Infinitely recurring nonzero errors, no lap |

For the 445 realizations take first images $668,664,656$, then halve repeatedly to
$167,83,41$ respectively. On the first route replace the departure from 167 by
$167\to250\to125$. Use native steps elsewhere. The trap at $M=10^{12}+3$
replaces its departure by $M\mapsto M$, so $2M-3M-1=-M-1$. For a general
affine odd rule with numerator $az+c$ the error is $(a-3)z+c-1$, proving the
table's source distinctions. The same word can occur on incompatible
grids, so a word invariant alone cannot separate the controls.

For the increasing paths take $Q=-1,\ b=2$, or $Q=2^s w$ with integer
$s\ge0$, $w$ positive odd divisible by three and $b=2^{s+1}$. At an odd
unit $x\ge5$ with $x+1=bu$ use $T(x)+Q\,1_{u\ {\mathrm{odd}}}$. Since
$T(x)+1=3bu/2$, the output plus one is divisible by $b$. For odd $u$ the
edit contributes either $-1$ with $b=2$ or $bw/2$ with odd $w$. Outputs
are units by reduction modulo three, and at least $4x/3$ even for the
signed choice. Without edits the binary valuation of $x+1$ falls by one
each step. Hence edits recur, with error $2Q$. Positive choices preserve
the output modulo $Q$. For the positive-$Q$ link test start at
$T(x)+kQ,\ 0\le k<b$ and take $s$ native steps. Their parities agree
through these departures since the initial differences are multiples of
$2^s$. Final differences from $k=0$ are $3^j w k$ for the common count $j$
of odd steps. The slope is odd, so exactly one is $-1$ modulo $b$. These
calculations concern edited tails. No lap or native convergence assertion
is inferred for them.

## 3. Arithmetic of the untwisted component

Write $M=|2^U-3^P|$. Choose $uP+vU=1$ and put $t=2^u3^v$, with rational
denominators cleared as units modulo $M$. For a prime $l$, $v_l$ denotes
its exponent in a nonzero rational number, normalized by $v_l(l)=1$. For a
polynomial $J$ put $g(J)=\gcd(M,J(t))$ in this sense. All residue
statements for $M=1$ mean trivial divisibility. Since $2^U=3^P\bmod M$, we
have $t^P=2,\ t^U=3$ there. Consequently
$$
 N\equiv 3^{p-1}t^{\min E_j}B(t)\pmod M,\qquad
 \gcd(M,N)=g(B),\qquad M/g(B)\mid Q_w .                      \tag{5}
$$
The last assertion follows by subtracting valuations since $M\mid D$.
Modulo $P$ the exponents of $B$ occupy each class $d$ times. Thus
$1+\cdots+Z^{P-1}$ divides $B$ by evaluation at the nonidentity $P$-th
roots. Its value times $t-1$ is 1 modulo $M$, so this entire forced
divisor is free of cancellation.

We recall a few elementary algebra facts with their justifications. The
identity $Z^n-1=\prod_{k\mid n}\Phi_k(Z)$ gives integrality by monic
division. Each $\Phi_n$ is irreducible over the rationals. Indeed a
primitive root and its $l$-th power for a prime $l\nmid n$ must lie in the
same monic irreducible factor. Otherwise the first factor divides a
different factor evaluated at $Z^l$, making the reductions share a factor
modulo $l$ by the power map, impossible by the derivative of $Z^n-1$.
Iteration reaches all primitive roots. Here rational factors can be taken
primitive integral by clearing denominators and using that primitive
products stay primitive, by reduction at each prime. Write
$\varphi(k)=\deg\Phi_k=k\prod_{l\mid k}(1-1/l)$, with products over
distinct primes, by inclusion-exclusion. Then $\varphi(k)^2/k\ge1/2$ by
multiplying $l^{j-2}(l-1)^2$ for prime powers $l^j\Vert k$. Also
$k/\varphi(k)\le1+\log_2 k$ by bounding the $i$-th prime divisor below by
$i+1$ and telescoping. In particular $a_k>0$ implies $k\le2W^2$.

For each $l^e\Vert M$ let $f_l$ be the order of $t$ modulo $l$. It divides
$l-1$ since multiplication by $t$ partitions the nonzero residues into
orbits of length $f_l$. It exceeds one since $t^P=2$. The exact charge is
$$
 v_l(g(\Phi_k))=
 \begin{cases}
 \min(e,v_l(t^{f_l}-1))& k=f_l,\\
 1& k=f_l l^i,\quad i\ge1,\\
 0&\text{otherwise}.
 \end{cases}                                                  \tag{6}
$$
Indeed $l$ is odd, and raising a unit congruent to 1 modulo $l$ to the
$l$-th power increases the valuation of its difference from 1 by exactly
one by binomial expansion. A power prime to $l$ preserves it. Thus the
displayed costs with the first minimum replaced by $v_l(t^{f_l}-1)$ sum
over $k\mid n$ to $v_l(t^n-1)$ for every $n$, determining each cost by
induction. For $C=B/R$, saturation at $e$ after adding the costs with
multiplicity and the residual valuation gives $g(B)$ exactly.

Independently, modulo $g(\Phi_k)$ we have $t^k=1$. Among
$2^i3^j,\ 0\le i,j\le\lfloor\sqrt{k}\rfloor$, two exponent sums $Pi+Uj$
agree modulo $k$. Unique factorization gives a nonzero difference of size
below $6^{\lfloor\sqrt{k}\rfloor}$, divisible by the gcd. Therefore
$$
 \log_2 g(C)\le(\log_2 6)\sum_k a_k\sqrt{k}.                          \tag{7}
$$
If $\varphi(f_l)>W$, none of (6) can occur since $l\nmid f_l$. All the
$l$-power required of a cycle must then divide the residual evaluation.

For an integer polynomial $J=a\prod_i(Z-\alpha_i)$, use
$\mathcal M(J)=|a|\prod_i\max(1,|\alpha_i|)$. This is multiplicative and
bounded by the circle supremum. Indeed the mean of $\ln|e^{iu}-\alpha|$ is
$\ln^+|\alpha|$ by factoring out the larger radius and integrating the
logarithm series. At equal radii take a limit from inside, using
$|1-re^{iu}|^2=(1-r)^2+4r\sin^2(u/2)$ and integrability of $\ln|u|$ at
zero. In particular $\mathcal M(R)=\mathcal M(B)\le p$. In contrast the
usual polynomial $\sum 3^{p-1-j}Z^{A_j}$ has measure $3^{p-1}$, since the
constant exceeds the sum of all other coefficients, excluding the closed
disk, and the product formula then gives the constant.

Given coprime positive integers $a,h$ with $k=|aP-hU|>0$, set
$X=2^a,Y=3^h$, interchanging them if $aP-hU<0$. Then
$$
 g(R)\mid \mathcal R_{a,h}:=|\operatorname{Res}(R,YZ^k-X)|,\qquad
 1\le\mathcal R_{a,h}\le (X+Y)^r\mathcal M(R)^k .              \tag{8}
$$
For clarity, the resultant of $J,G$ is
$a_J^{\deg G}\prod_{J(\alpha)=0}G(\alpha)$. Up to sign this is the
determinant of the coefficient map $(V,W')\mapsto VJ+W'G$ with input
degrees below $\deg G,\deg J$, respectively. For monic $J$ eliminate
multiples of $J$ by division, then evaluate at distinct roots to
diagonalize multiplication by $G$ modulo $J$. Scaling and continuity give
the formula in general. The adjugate gives an integral combination equal
to the determinant, so a common root modulo any integer implies
divisibility. Here $Yt^k=X\bmod M$. For nonvanishing, a rational factor of
the binomial of degree $s>0$ has absolute constant-to-leading ratio
$(X/Y)^{s/k}$, forcing $k\mid as,hs$, hence $k\mid s$. Thus the binomial
is irreducible, and its positive root cannot be a zero of $B$. The product
formula proves the bound, also for constant $R$. Any nonempty collection
of these resultants can be intersected by gcd.

## 4. Repulsion for the residual polynomial

We work with $p\ge2,\ p\le S\le2p$, so $W\le PS\le2p^2$ since for $i<j$
both $P(A_j-A_i)$ and $U(j-i)$ lie in $[0,PS]$. Put
$$
 L=\max(32,\lceil\log_2(2p^2+1)\rceil),\qquad b=\log_2 p,\qquad \mu=\log_2 \mathcal M(R).
$$
Let $v$ in Sections 4 through 6 denote the largest multiplicity of any
positive-degree irreducible factor of $R$, zero for a constant. The next
two estimates will be used together.

### 4.1. A logarithmic height gap by a confluent determinant

Every primitive irreducible integer factor $J$ of $R$ of degree $n>0$
satisfies
$$
 \log_2 \mathcal M(J)\ge 1/(4L^5).                    \tag{9}
$$
By multiplicativity this bounds the number of such factors, counted
with multiplicity, by $4L^5\mu$.

To prove (9), either extreme coefficient of absolute value at least two suffices
by the product formula. Neither is zero. Take $J$ monic with unit constant
in the remaining case. Its roots $\alpha_i$ are distinct by irreducibility
in characteristic zero.

We need $K=L^2$ distinct primes $q\in[8,L^4]$ for which the list
$\alpha_i^q$ has no collision. Here is a count. For $V=L^4$, the largest
binomial coefficient in row $V$ is at least $2^V/(V+1)$, and divides the
least common multiple through $V$. For each prime power the contribution
in the factorial quotient is zero or one by counting multiples. The least
common multiple is at most $V^{\pi(V)}$, where $\pi(V)$ counts primes at
most $V$. Consequently $\pi(V)\ge V/(2\log_2 V)\ge L^3/8$ since
$\log_2(V+1)\le V/2$ and $\log_2 L\le L$. Exclude primes below 8 and those
dividing $n$.

For a remaining prime with a collision, fix one root $\alpha$. The degree
$m$ of $\alpha$ over $\mathbb Q(\alpha^q)$ exceeds one and divides $n$. To
see the first assertion, the conjugate images of $\alpha^q$ are among the
$q$-th powers of the $n$ roots, and the product polynomial of these powers
is rational. Equivalently the embeddings obtained by substituting the $n$
roots have fewer than $n$ distinct restrictions, which is impossible if
the two fields coincide. The degree formula follows by multiplying
vector-space bases. The product $c$ of the $m$ relative conjugates lies in
$\mathbb Q(\alpha^q)$ and $c^q=(\alpha^q)^m$, since their minimal
polynomial divides $Z^q-\alpha^q$. Choose $i,j$ with $im+jq=1$. Then
$u=c^i(\alpha^q)^j$ is in the smaller field and $u^q=\alpha^q$. Thus
$\alpha/u$ is a nonidentity $q$-th root of unity in $\mathbb Q(\alpha)$.
For all these bad primes together the product of those roots has order the
product of the primes, by coprimality. Cyclotomic irreducibility gives
$\prod(q-1)\le n$. We removed at most $4+2\log_2 n$ primes altogether,
leaving at least $L^2$.

Use the original roots and the $K$ powered lists. For each $q$ the monic
polynomial $J_q=\prod_i(Z-\alpha_i^q)$ is integral by symmetric
polynomials and is irreducible since the embeddings give $n$ different
images. For the symmetric-polynomial fact, successively subtract the
product of elementary symmetric polynomials matching the lexicographically
top monomial of a symmetric homogeneous polynomial, with its integer
coefficient. The exponent differences of the sorted top monomial give the
powers of the elementary polynomials, so this terminates in each degree.
The lists for distinct powers, including power one, are disjoint.
Otherwise the irreducible polynomials coincide. A permutation relating two
lists of powers $a\ne b'$ would then give
$\alpha_i^{a^j}=\alpha_i^{(b')^j}$ after a permutation cycle of length
$j$, impossible for nonzero non-torsion roots. Modulo $q$, $J_q\equiv J$
by the power map on elementary symmetric polynomials (the difference
before substitution has coefficients divisible by $q$, and the symmetric
reduction preserves divisibility). Thus
$|\operatorname{Res}(J,J_q)|\ge q^n$ by writing $J_q=J+qG$.

Give each original root multiplicity $A=L$ and each other node
multiplicity one in a confluent Vandermonde matrix of size $T=n(A+K)$. At
a node $x$ of multiplicity $a$ take rows
$(\binom{j}{i}x^{j-i})_{0\le j<T}$ for $0\le i<a$, with zeros for $j<i$.
Its determinant in absolute value is $\prod_{x<y}|x-y|^{a_x a_y}$, where
$<$ is any fixed ordering of the distinct nodes and $a_x$ is the
multiplicity. Indeed the ordinary determinant is the product of
differences by alternation, degree and the top coefficient. Replace a
repeated node by $x+\epsilon l,\ 0\le l<a$, divide by its within-cluster
Vandermonde, and let $\epsilon\to0$. In the row expansions the lowest
nonzero terms use distinct orders $0,\ldots,a-1$, whose scalar determinant
cancels that divisor. This gives the stated rows and product.

Within each list the distance product is at least one, since its square up
to sign is a nonzero symmetric integer discriminant. Between lists use the
nonzero integral resultants, in particular those just bounded by $q^n$
from below. Thus the binary log of the determinant is at least
$3nAK=3nL^3$. A row of order $i$ has Euclidean norm at most
$T^{i+1/2}\max(1,|x|)^{T-1}$. Bounding the determinant by the product of
row lengths, by successively projecting off preceding rows, gives log at
most
$$
 \frac{n(A^2+K)}2\log_2 T+T(A+\sum_q q)\log_2 \mathcal M(J)
 \le \tfrac32 nL^3+4nL^8\log_2 \mathcal M(J).
$$
Here $\log_2(L+L^2)\le L/2$ for $L\ge32$ by checking 32 and
differentiating. This proves (9) by multiplicativity.

### 4.2. A bound on the circle from the discriminant

Write $\|J\|_\infty=\max_{|z|=1}|J(z)|$. We claim
$$
 \ln\|R\|_\infty\le (\ln2)\mu+3L\sqrt{rv},\qquad
 v\le\min(r,4L^5\mu).                                         \tag{10}
$$
First take a squarefree integral layer $J$ of degree $n\ge1$, leading
coefficient $a$, roots $\alpha_i$. Reflect exterior roots by setting
$\beta_i=1/\overline{\alpha_i}$ there and $\beta_i=\alpha_i$ otherwise.
Put $m_i=\max(1,|\alpha_i|)$. Then
$$
 |1-\beta_i\bar\beta_j|\ge |\alpha_i-\alpha_j|/(m_i m_j).
$$
For mixed pairs this is equality. For two interior points use
$|1-z\bar w|^2-|z-w|^2=(1-|z|^2)(1-|w|^2)$, and for two exterior points
use it after reflection. Since
$|\operatorname{Res}(J,J')|=|a|^{2n-1}\prod_{i<j}|\alpha_i-\alpha_j|^2\ge1$,
the product of the left sides over ordered distinct pairs is at least
$\mathcal M(J)^{-2n}$.

Put $\rho=1-1/(2n)$, $s_k=\sum_i\beta_i^k$. Expanding the absolutely
convergent logarithm and using $|1-\rho z|^2\ge\rho|1-z|^2$ for $|z|\le1$
gives
$$
 \sum_{k\ge1}\frac{\rho^k|s_k|^2}{k}
 =-\sum_{i,j}\ln|1-\rho\beta_i\bar\beta_j|
 \le 2n\ln\mathcal M(J)+n\ln(2n)+n .
$$
The diagonal costs at most $n\ln(2n)$ and $-\ln\rho\le1/n$ by integration
of $1/x$. For $|z|=1$, $|J(z)|=\mathcal M(J)\prod_i|1-\bar z\beta_i|$.
Apply the same radial inequality to each term, then Cauchy-Schwarz to the
logarithm series, using $\sum\rho^k/k=\ln(2n)$. This yields
$$
 \ln\|J\|_\infty \le \ln\mathcal M(J)+1+
 \sqrt{\ln(2n)(2n\ln\mathcal M(J)+n\ln(2n)+n)}
 \le\ln\mathcal M(J)+1+2L\sqrt n
$$
for layers of $R$, since $\ln(2n)\le L,\ \ln\mathcal M(J)\le\ln p\le L$.
Take layer $i$ to be the product of distinct primitive factors occurring
at least $i$ times. Their degrees sum to $r$, so their square roots sum to
at most $\sqrt{rv}$. Including the content separately yields (10), since
$v\le\sqrt{rv}$. Constants satisfy (10) directly. The bound also holds on
the disk by the maximum principle, which here follows by expanding at an
interior maximum and choosing a direction making the first nonconstant
term increase the modulus.

## 5. The radial estimate

For any integer polynomial $B$ of degree $W$ with nonnegative coefficients
and $B(0)>0$, factored as in Section 1, set
$$
 A_*=\ln B(1)+\ln\|R\|_\infty,\qquad
 J_{1/2}(k)=\sqrt{k}\prod_{l\mid k}(1-l^{-1/2}).
$$
Then
$$
 \boxed{\displaystyle\sum_{k\ge2} a_k J_{1/2}(k)
 \le \sqrt{W A_*/2}.}                        \tag{11}
$$
Here the product runs over distinct prime divisors of $k$. Repeated roots
are allowed. Nonnegativity is used on the positive radius.

For $x>0$ put $h(x)=\ln((1-e^{-x})/x)$. Then $-x/2\le h(x)\le0$, using
$\sinh(x/2)\ge x/2$ and $1-e^{-x}\le x$. The integral
$$
 I=\int_0^\infty -h(x)x^{-3/2}\,dx
$$
is finite by these bounds at zero and logarithmic growth at infinity. It
is at least $\int_1^\infty (\ln x)x^{-3/2}\,dx=4$. Write $\mu_0$ for the
Möbius function, zero on nonsquarefree integers and $(-1)^j$ on a product
of $j$ distinct primes. Expanding $\prod_{l\mid n}(1-1)$ gives
$\sum_{b\mid n}\mu_0(b)=1_{n=1}$. Inverting
$1-z^k=(1-z)\prod_{b\mid k,b>1}\Phi_b(z)$ by this identity and taking the
limit at 1 gives, for $k>1$,
$$
 \ln\frac{\Phi_k(1)}{\Phi_k(e^{-x})}
   =-\sum_{b\mid k}\mu_0(k/b) h(bx).
$$
The $\ln x$ terms cancel, and the $\ln b$ terms are exactly the limiting
constant. All values of these factors on $[0,1]$ are positive by conjugate
pairing and the factor $Z+1$. Integration and a change of variables give
exactly $I\sum_{b\mid k}\mu_0(k/b)\sqrt b=I J_{1/2}(k)$. This step
preserves the sign of the integrated contribution even when individual
logarithms change sign.

Let $F(x)=\ln(C(1)/C(e^{-x}))$, $C=B/R$. For each root of unity $\zeta$ of
$C$, $|e^{-x}-\zeta|^2\ge e^{-x}|1-\zeta|^2$. Thus $F(x)\le Wx/2$. Also
$$
 F(x)=\ln\frac{B(1)}{B(e^{-x})}+\ln\frac{R(e^{-x})}{R(1)}
 \le A_*
$$
because $B(e^{-x})\ge1,\ R(1)$ is a positive integer, and (by the disk
maximum) $R(e^{-x})\le\|R\|_\infty$. Splitting the integral at $T>0$ gives
$$
 4\sum a_k J_{1/2}(k)\le \int_0^\infty F(x)x^{-3/2}\,dx
 \le W\sqrt T+2A_*/\sqrt T .
$$
Use $T=2A_*/W$, with the constant case immediate. This proves (11).

For $W>0$ put $\beta=\max_{2\le k\le 2W^2}\sqrt{k}/J_{1/2}(k)$, and take
$\beta=1$ if $W=0$. We have
$$
 \beta\le\exp(8\sqrt{\log_2(2W^2)})\quad(W>0).
$$
Indeed $-\ln(1-1/\sqrt l)\le4/\sqrt l$ by integration, and at most
$\log_2 k$ prime divisors occur. Summing the inverse square roots of
consecutive integers up to this count costs at most $2\sqrt{\log_2 k}$.
The loss is $p^{o(1)}$ uniformly since $W\le2p^2$. In our word problem use
$$
 A=\ln p+(\ln2)\mu+3L\sqrt{rv}
 \le 2\ln p+6L^4\sqrt r,\quad
 \boxed{\quad\log_2 g(C)\le(\log_2 6)\beta\sqrt{W A/2}.\quad}          \tag{12}
$$
This follows from (7), (9), (10) and (11). One may replace $A$ by any
smaller certified upper bound for $A_*$. The appearance of $\sqrt r$
inside the outer square root is central to the exponent in (1).

**Removing the forced degree.** In (12) one can replace $W$ inside the
square root by
$$
 W'=W-r-(P-1).
$$
Indeed $G_P=1+\cdots+Z^{P-1}$ divides $C$ and is a unit at $t$ modulo $M$.
Apply the integral proof just to $C/G_P$. Its small-$x$ bound is $W'x/2$.
Its logarithmic ratio on the radius equals
$F(x)-\ln(G_P(1)/G_P(e^{-x}))\le F(x)$, so the upper bound $A_*$ is
unchanged. Hence the remaining sum of Jordan weights is at most
$\sqrt{W'A_*/2}$. If $W'=0$, there is no cyclotomic cancellation at all in
this component. Likewise the test $\varphi(f_l)>W$ in Section 3 can be
relaxed to $\varphi(f_l)>W'$ since the forced factors are units.

## 6. Period, denominator and range

The finite power estimate proved in Appendix A gives, when $P\theta<U\le2P$,
$$
 \log_2 M>P\theta-800-(45/4)\log_2 P,\qquad
 U-P\theta>2^{-800}P^{-45/4}.
$$
In particular $\log_2 M>P$ for $P\ge2048$ by $\theta>3/2$, checking 2048
and differentiating.
[[theory/g0_cycles/L16161_periodic_excess_clock/_index|L16161]] gives
$0<\eta<1$ on every nontrivial positive integer lap, so
$S=\lceil p\theta\rceil$. Combining the bounds gives
$d\,2^{-800}P^{-45/4}<1$, which proves the reduced-period bound in (1). In
particular $\log_2 p=O(\log_2 P)$. Also by (4) and $\ln 2>2/3$,
$$
 \eta\le p/(3m_0\ln2)<p/m_0,\qquad
 \log_2 m_0<800+\log_2 P+(45/4)\log_2 P.                               \tag{13}
$$
Here the bound for the minimum uses $p=dP$ and the lower bound on $\eta/d$.

For a word with $1<U/P<2$ and $2\le J<P$, choose relatively prime positive
$a,h$ with $h\le J,\ a\le2h,\ 0<|aP-hU|\le P/J$. Among the $J+1$
fractional parts of $jU/P$ two share one of $J$ equal half-open intervals.
Subtract and reduce the integer pair. The nearest integer from this
construction lies between $h$ and $2h$, and exact equality $aP=hU$ would
require $P\le J$. Here $X+Y\le 2^{2J+1}$. By (8),
$$
 \log_2 g(R)\le r(1+2J)+P\mu/J .
$$
More generally let $B_R$ be any upper bound on $\log_2 g(R)$, for instance
the logarithm of the gcd of $M$ and any selected resultants (8). Then
$$
 \log_2 Q_w\ge \log_2 M-B_R-(\log_2 6)\beta\sqrt{WA/2}.
$$
One can substitute $W'$ for $W$ inside this square root or use (6) instead
of (12) for a known factorization. If the product of the $l^e\Vert M$ with
$\varphi(f_l)>W'$ exceeds $2^{B_R}$, a native integer cycle is impossible
irrespective of range.

For cycle words set $J=\lceil16\log_2 p\rceil$ and suppose $P>J$ for the
next estimate. If $r<P/(4(1+2J))$, then $B_R<P/4+P/16<P/2$ is available.
An independent certificate for $B_R\le P/2$ needs no such degree bound.

On any nontrivial positive integer lap, consider a forward
arc of $j\le p$ odd steps from cut $i$. Equation (4) gives
$$
 \log_2(z_{i+j}/z_i)=(E_i-E_{i+j})/P-\eta j/p+
 \sum_{i\le k<i+j}c(z_k)
$$
using periodic indices. The last two terms together have absolute value at
most $\eta$. The arc from maximal $E$ to minimal $E$ gives
$H\ge W/P-\eta$. The arc from the odd minimum to the odd maximum gives
$H\le W/P+\eta$. The pairs may differ. Thus $|H-W/P|\le\eta$. Consequently
$Q_w=1$ implies
$$
 H+1>W/P\ \ge\ W'/P\ \ge\
 \frac{2[\log_2 M-B_R]_+^2}{P(\log_2 6)^2\beta^2 A}
 \ \ge\ \frac{P}{2(\log_2 6)^2\beta^2(2\ln p+6L^4\sqrt r)}
 \quad(P\ge2048,\ B_R\le P/2),                    \tag{14}
$$
where $[v]_+=\max(0,v)$. Only the final comparison requires $P\ge2048$ and
$B_R\le P/2$. For this comparison use $\log_2 M>P$ and the upper bound on
$A$ in (12). The statement of the claim uses this upper bound itself as
$A$, so the first comparison holds there as well. Here we used the
forced-degree version of (12) and took the positive part before squaring.
Since $P$ grows at least as a fixed power of $p$, we have $P>J$ and
$P\ge2048$ eventually. Also $L$ and $\beta$ are $P^{o(1)}$. This proves
(1). If the degree inequality fails then $r<P$, so $H\ge P^{1/2-o(1)}$. In
full-period units either $r\gg p^{4/49}/\log_2 p$ or $H\ge p^{2/49-o(1)}$.
For $d=p^{o(1)}$ the alternatives give $r\gg P/\log_2 p$ or
$H\ge p^{1/2-o(1)}$. When every residual irreducible degree is at most
$F$, (9) gives $r\le4FL^5\mu$, so $F\le p^{o(1)}$ implies $r\le p^{o(1)}$
and $H\ge P^{1-o(1)}$, including the constant case. Also $\mu<1/(4L^5)$
forces $R=1$ since a larger constant has measure at least two. Small
measure alone at a fixed threshold exceeding one does not supply a degree
cap here.

For comparison, a squarefree $R$ permits $A\le2\ln p+3L\sqrt r$ even
without (9). If $B_R\le P/2$ and $r\le P^{\sigma+o(1)}$ for a fixed
$0\le\sigma<2$, (14) gives $H\ge P^{1-\sigma/2-o(1)}$. For $P\ge2048$ both
bounds in (14) hold for every degree when $B_R\le P/2$. This alone gives
$H\ge P^{1/3-o(1)}$. For $r\ge P^{4/3}$ use $H+1>W/P\ge r/P$, and
otherwise take $\sigma=4/3$ above.

For arbitrary words with $S=\lceil p\theta\rceil$, $p\to\infty$,
$r=o(P/\log_2 p)$ and $\beta^2 WA=o(P^2)$, the divisor $M/g(B)$ of $Q_w$
is $M\,2^{-o(P)}$. Indeed use $J=\lceil\sqrt{Pb/\max(1,r)}\rceil<P$
eventually, making both residual costs $o(P)$, and apply (12). The cost in
(8) is $O(r+\sqrt{P b\max(1,r)})$. The reduced-period lower bound follows
for these words directly from the ceiling and Appendix A. For $d=1$ this
gives $Q_w=D\,2^{-o(p)}$. For $d>1$ it concerns only the specified
divisor.

The bound does not exclude a cycle with a large residual contribution or
a sufficiently wide range. It does not address nonperiodic
paths.

## Appendix A. A self-contained power difference estimate

For $P\theta<U\le2P$ we prove
$$
 (2^U-3^P)/3^P\ge U\ln2-P\ln3>2^{-800}P^{-45/4}.             \tag{20}
$$
The first inequality follows from $\ln(1+x)\le x$.

Let $\mathcal L(n)$ be the least common multiple from 1 through $n$, with
$\mathcal L(0)=1$. Set
$h=1806,\ \mathcal D=\{2,3,7,43,1806\},\ C_0=3\prod_{d\in\mathcal D}d^{h/d}$.
The reciprocals sum to one and every $d$ divides $h$. For
$V=n!/\prod_d\lfloor n/d\rfloor!$, counting multiples shows that a prime
power $l^i$ contributes $b-\sum_d\lfloor b/d\rfloor$ to the valuation at
$l$, with $b=\lfloor n/l^i\rfloor$. It is nonnegative, and positive when
$1\le b<h$ because $b/h$ is nonintegral. Thus
$\mathcal L(n)\mid V\mathcal L(\lfloor n/h\rfloor)$. The unused count
$t=n-\sum_d\lfloor n/d\rfloor$ is at most four. In the expansion of
$(\sum_d 1/d)^{n-t}=1$ take the single multinomial term of counts
$\lfloor n/d\rfloor$. This gives $V\le n^4\prod_d d^{n/d}$ for $n\ge1$.
The finite check uses
$\mathcal L(n)=n\mathcal L(n-1)/\gcd(n,\mathcal L(n-1))$ to verify
$\mathcal L(n)<3^n$ for $1\le n\le10000$. For larger $n$, by induction
$\mathcal L(n)\le n^4 C_0^{n/h}<3^n$, since
$C_0 101^h<300^h,\ 10000^4\,100^{10000}<101^{10000}$, and $x^4(100/101)^x$
decreases there by differentiation.

Use
$$
 f(t)=\frac{(t-2)^{30}(t-3)^{47}(t-4)^{32}(5t-12)^{12}(11t-24)^2}{t^{61}},
 \qquad M_0=144\cdot10^{37},\quad B_0=M_0/3^{62}>1 .
$$
The factorization
$$
 (t-7+12/t)^{32}(t^2-7t+16-12/t)^{15}
 (5-12/t)^{12}(11-24/t)^2
$$
puts $f$ in $\mathbb Z[t,12/t]$. To check $|f|<1/M_0$ throughout $[2,4]$,
set $b=10000$ and for each $2b\le j<4b$ check
$$
 M_0\prod_{(a,c,k)}\max(|aj-bc|,|a(j+1)-bc|)^k<b^{62}j^{61},
$$
using the five numerator factors $(at-c)^k$. Each affine maximum is at an
endpoint, and the denominator is smallest at the left endpoint. The
evidence checks all 20,000 inequalities with integers.

Take the least positive odd $l$ with $6P B_0^{-l}\le1/2$. In
$G(t)=tf(t)^l$ the constant coefficient $c_0$ is negative by alternating
signs of a product with positive roots, since its sign is $(-1)^{62l+1}$.
The same alternation gives $|c_0|\le(14/5)|f(-14/5)|^l$. Form
$$
 I=(U-2P)\int_2^3 G(t)\,\frac{dt}{t}
 +(U-P)\int_3^4 G(t)\,\frac{dt}{t}.
$$
The factor $t-3$ controls the sign away from zeros, so $0<I<2P M_0^{-l}$.
The constant contributes $c_0(U\ln2-P\ln3)$. The nonconstant powers have
absolute exponents at most $62l+1$, and the endpoints give integers for
both $t$ and $12/t$. Writing each monomial using one of these variables by
canceling pairs, integration and multiplication by $\mathcal L(62l+1)$
give an integer for the nonconstant contribution. It is positive because
the constant contribution is negative. The same multiplier sends $I$ below
$1/2$ by the choice of $l$. Hence
$$
 U\ln2-P\ln3>(3^{62}|f(-14/5)|)^{-l}/17.
$$
Minimality gives $B_0^l\le12P B_0^2$, including $l=1$. The integer or
rational checks
$$
 (3^{62}|f(-14/5)|)^4<B_0^{45},\qquad
 17^4(12B_0^2)^{45}<2^{3200}
$$
now prove (20). Dividing the linear form by $\ln2<1$ yields the bound for
$U-P\theta$.
