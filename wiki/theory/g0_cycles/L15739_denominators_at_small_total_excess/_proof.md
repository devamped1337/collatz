---
name: theory/g0_cycles/L15739_denominators_at_small_total_excess/_proof
desc: |
  Carry integral relations beyond a box even if the short
  direction has a nonmonic equation. A rational root would
  require both a large degree and a large coefficient.
  Two rational integrals give elementary separation.
created: 2026-12-27T00:39:34Z
updated: 2026-12-27T00:39:34Z
---

# theory/g0_cycles/L15739_denominators_at_small_total_excess/_proof

***

We prove the [[theory/g0_cycles/L15739_denominators_at_small_total_excess/_index|denominator bounds]].
Use binary logs except for $\ln$. Write $\alpha=\log 3$.
All limits are along the words of the statement with $C$ fixed.
We use the following estimate with $\beta=409/100$.
$$
 |h\alpha-a|\gg h^{-\beta}\qquad(h\in\mathbb Z_{\ge1},\ a\in\mathbb Z).          \tag{1}
$$
The appendix proves (1) with an effective absolute constant.
Only the power matters here. Assume $Y>9T/10$ until the
small-excess corollary.

## 1. Heights and parameters

We use [[theory/g0_cycles/L15585_total_excess_of_gap_sums/_proof|Sections 1, 3, and 4 of the proof of L15585]].
Write $\sigma=\operatorname{sgn}(2^S-3^p)$ and $|x_i|=X_i/Q$
in lowest terms. Section 1 gives distinct positive integers $X_i$
prime to $6Q$, and
$$
 \begin{aligned}
 2^{g_i}X_{i+1}&=3X_i+\sigma Q,\qquad (6,Q)=1,\\
 T&\gg\rho^{-1/2}\ge\ell^4,\qquad T=O_C(p),\\
 \sum_i\min(1,r_i)&\ll p\rho,\qquad
 r_i=\operatorname{dist}(y_i,[b,b+1]).
 \end{aligned}                                                   \tag{2}
$$
Here $u\to\infty$ since $s\to\alpha$ is a sequence of rationals
of reduced denominator $u$ tending to an irrational number.
The phases $\{y_i-b\}$ are uniform on the $u$ grid midpoints.

Every positive $r_i$ is at least $1/(2u)$. If $Tu\rho=o(1)$,
all but $o(p)$ starts would stay in $[b,b+1]$ through
$k=\lceil2T\rceil$ gaps. At such a start of phase $z$ the
successive sums are $\lceil ts-z\rceil$ for $1\le t\le k$.
There are at most $k+1=o(p)$ lists, since $T=o(1/(u\rho))$
and $\rho\ge1/p$. Iterating (2) determines the initial $X_i$
modulo $2^k$ from the list. These integers are at most $2^T$
on the interval, contradicting distinctness. Thus $Tu\rho\gg1$.

For the other bound suppose along a sequence that $T$ is little-oh
of the minimum in (3) of the statement. Set $t=\log(2T)$.
We have
$$
 T=o(u),\qquad T\rho t=o(1),\qquad
 (T/u)^{\beta+1} t^\beta=o(1/(T\rho)).
$$
Indeed $t\le\min(\log(2u),\log(2/\rho))$ eventually. Choose an
integer $N$ and a positive real $w$ with
$$
 t+(T/u)^{\beta+1}t^\beta=o(N),\quad
 N\le t^{\beta+1},\quad NT\rho=o(1),\quad
 T\rho=o(w),\quad Nw=o(1),\quad w\ge N^{-2}.                     \tag{3}
$$
For instance take the rounded geometric mean of the left side
of the first comparison and $\min(t^{\beta+1},1/(T\rho))$,
then $w=N^{-2}+\sqrt{T\rho/N}$. In particular $Tw\to\infty$.
Take coprime integers $h_0,a_0$ with $1\le h_0\le N$,
$1\le a_0\le 2N$ and
$|h_0s-a_0|\le1/N$ by pigeonholing the multiples of $s$
and reducing.

## 2. Two translations

Choose an integer basis $(h,a),(h',a')$ of $\mathbb Z^2$ with
$1\le h'\le h$ and $ah'-ha'=1$. Write $K_1,K_2$ for two
side lengths. We need
$$
 K_1|hs-a|+K_2|h's-a'|\le w,\qquad
 K_1\gg Twt,\qquad K_2/(Tw)\to\infty .
$$
In fact $K_1/(Twt)\to\infty$ in both choices below.

* If $u\le T^{24}$ take $(h,a)=(u,us)$,
  $K_1=\lceil T^{26}\rceil$, and $K_2=\lfloor uw/4\rfloor$.
  The second error is $1/u$.
* If $u>T^{24}$ take a reduced approximation with
  $h\le\lfloor T^{12}\rfloor$ and $|hs-a|\le T^{-12}$.
  The circular gaps among the first $\lfloor T^{12}\rfloor+1$
  multiples give this precision. Then $h\ge T^2$, since otherwise
  $|h\alpha-a|\le T^{-12}+O_C(T^2\ell/p)=O_C(T^{-12})$,
  contradicting (1) since $2\beta<12$. The second error is at most $2/h$.
  Take both lengths $\lfloor hw/4\rfloor$.

Put $v=(3^h2^{-a},3^{h'}2^{-a'})$, a pair of units modulo $Q$.
For $e=(e_1,e_2)$ with $0\le e_i<K_i$, translate a uniform
origin $i$ by $e_1 h+e_2 h'$ to $j_e$. Call the row active if
$r_{j_e+l}\le w$ for $0\le l<n=\lceil4T\rceil$. Each row fails
with probability $O(T\rho/w)=o(1)$. No upper bound on elapsed
time is needed. Rows can even start at the same date modulo $p$.

With $\phi_l=\{y_i-b-ls\}$ call a column $l$ variable if $\phi_l$
is within $2w$ of zero on the circle. Its probability is at most
$8w$ by the midpoint grid. Require row zero active, column zero
fixed, and at most $O(Tw)$ variable columns. For a sufficiently
large constant Markov's inequality retains at least three quarters
of origins. Each row is still active with probability at least half.
For active rows,
$$
 y_{j_e+l}=b+\phi_l-e_1(hs-a)-e_2(h's-a')+z_{el},
$$
where $z_{el}\in\{-1,0,1\}$ and vanishes on fixed columns.
In particular $A_{j_e}-A_i=e_1a+e_2a'$.

Use digits $0,\ldots,P$ with $P=\lceil T\rceil^{200}$ at active
positions. Record their sum and, in every variable column, their
sum weighted by $2^{1+z_{el}}$. There are at most $2^E$ possible
records per origin with $E=O(Twt)=o(T)$ by counting each sum.
For any difference $(c_e)$ of arrays with the same record, setting
inactive entries to zero, we have
$$
             \sum_e c_e X_{j_e}=0,\qquad
             \sum_e c_e v^e=0\pmod Q.                             \tag{4}
$$
Indeed $\sum_e c_e2^{A_{j_e+l}-A_{j_e}}=0$ at every column.
Iterate (2) through $n$ steps as in L15585 (11). The first sum
is divisible by $2^n$ and has modulus at most
$K_1K_2P2^{T+w}<2^n$. Now reduce (2) modulo $Q$ along each
translation and cancel $X_i$. This is where the finite calculation
departs from the real estimate in L15585.

## 3. Keeping integral relations

Use indeterminates $X,V$. Take all nonzero differences in (4)
as polynomial generators. On each axis some realization has
at least half its positions active. On the first, binary digits
already give a collision as $K_1/2>E$. On the second use
$(K_2/2)\log(P+1)>E$. In the large $u$ case binary digits suffice
there too. Adjoin the two pure equations after stripping initial
zero powers. They still vanish at $v$ modulo $Q$. Both have
nonzero constant term. The first is monic with unit constant
after adjusting the sign, as is the second in the large $u$ case.

Work in the rational algebra modulo these generators. Both variables
are invertible. The monomials in the original box span by division
by the two pure equations over the rationals. In the doubled box
of side lengths $2K_1,2K_2$ the kernel is spanned by fitting
monomial shifts of the generators. Indeed reduce the multipliers
modulo the pure equations first. Their products with the generators
fit the doubled box and division inside it uses only fitting shifts.

Let $B$ send columns of this box to their images in coordinates
of the lattice they generate, of rank $f$. Put $m=4K_1K_2$.
By the argument of L15585, Section 3,
$$
 f\ll Tw,\qquad \log|\det U|\ll E+1                              \tag{5}
$$
for every nonsingular full minor $U$. We give details also for
the loss of modulus. For an independent uniform digit vector $Z$
on the doubled box the joint entropy of
$(BZ,Z(v)\bmod Q)$ is at most $8E$. On each of the four translates
the restricted sum is determined by its record by (4), so apply
L15585 (6) and subadditivity. This proves the dimension bound
using $f$ independent columns.

A second digit vector in radix $P+1$ at most doubles that entropy
and gives a uniform cube of side $(P+1)^2$. Modulo the columns of
$U$ each residue has a representative $Bz$ with
$\|z\|_\infty\le mP$ by rounding in a real basis of kernel shifts
and the selected coordinate axes. Likewise every residue in the
image of the integral kernel under evaluation modulo $Q$ has a
kernel representative this small by rounding in the kernel shifts
alone. The kernel shifts used in rounding vanish modulo $Q$.
In the first case translate a most
probable residue class by the representatives, in the second a
most probable joint value. The translates are disjoint inside a
cube enlarged by $mP$ on either side. Its volume ratio is below
two since $m^2/P=o(1)$. As the largest probability is at least
$2^{-16E}$ this proves (5) and bounds the kernel image by
$2^{16E+1}$. Thus for some $R\mid Q$,
$$
 \log(Q/R)\le16E+1,\qquad
 Bz=0,\ z\in\mathbb Z^m\ \Longrightarrow\ z(v)=0\bmod R .          \tag{6}
$$

**Extension beyond the box.** Let $d$ be the degree of the monic
equation in $X$. For $n\ge f$ use the integral kernel $K(n)$
on $d$ slots $1,X,\ldots,X^{d-1}$ with $V$-powers $0$ through $n$.
Then
$$
                       K(n+1)=K(n)+VK(n).                         \tag{7}
$$
The zero algebra is immediate. Otherwise Cayley-Hamilton for
multiplication by $V$ gives image rank $f$. The image is free
over the integers, so the kernel splits off and has codimension
$f$ after reduction modulo every prime.

Work over the rationals or reduce these integral kernels modulo
any prime. Order positions by slot then exponent. The leading
positions at degree $n$ remain leading both unshifted and shifted
by one in the sum on the right of (7). There are $f$ missing
positions in all, so no slot is entirely missing. In each slot
a run of $a$ missing positions can leave only $a-1$ missing
interior positions and at most one missing endpoint in the next
slot of length $n+2$. Every available parent of a missing
position must be missing. Hence the right side has codimension
at most $f$, proving equality over each field. The integral
index is finite by the rational case and divisible by no prime
by the reductions and the splitting. This proves (7).

Since $K_2>f$ eventually, (6) holds at $n=f$ in these slots.
It extends to all $n$ by (7). Every integral Laurent identity
of the algebra therefore holds modulo $R$ at $v$, by clearing
negative powers and dividing by the monic equation in $X$.
There is no modular division by the leading coefficient in $V$.

## 4. The degree cost of a rational root

For multiplication by a unit $U$ of the algebra, let $m_U$ be
the log Mahler measure of its primitive integral characteristic
polynomial. This means clearing denominators and removing content,
then taking the log of the absolute leading coefficient plus the
sum of positive logs of the root moduli, with multiplicity.
For $U=X,V$ respectively,
$$
                         m_U\ll Twt/K_i .                          \tag{8}
$$
Indeed take a basis from the original box. Form the determinant
in lattice coordinates of its images under $U^{K_i}-zI$.
Its coefficient sum in absolute value is at most $2^{f+O(E+1)}$
by (5). It is a nonzero integral multiple up to sign of the
primitive characteristic polynomial for $U^{K_i}$. Mahler measure
is at most the coefficient sum. To see this, average the log
modulus on circles of radius tending down to one and missing
all roots. Each linear factor contributes the log of the larger
of the radius and the root modulus by the power series for
$\ln(1-z)$ inside the unit disk. The log measure of the primitive
polynomial for the power is $K_i m_U$ by the primitive powering
argument in L15585, Appendix C, applied to each irreducible
factor with multiplicity. This proves (8).

Triangularize the two commuting multiplication matrices together
over a splitting field, using a common eigenvector and induction
on the quotient. Each diagonal pair $(x,y)$ occurs with all
conjugates at equal multiplicity. Indeed choose a rational linear form separating the distinct
pairs and all their conjugates in the common splitting field.
Only finitely many slopes are forbidden. Its matrix has rational
characteristic polynomial, so conjugate values have equal
multiplicity and each specifies a unique pair. Thus $m_X,m_V$ sum $d'\mathfrak h(x),d'\mathfrak h(y)$,
respectively, over these pair orbits with multiplicity, where
$d'$ is the orbit size and $\mathfrak h$ denotes log Mahler measure
of a primitive minimal polynomial divided by its degree.
Since $x$ is an algebraic unit, for integers $i,j$,
$$
                m_{X^i V^j}\le |i|m_X+|j|m_V .                    \tag{9}
$$
For the finite part, in the product over one orbit for $x^i y^j$,
each coefficient becomes integral on multiplying by the leading
coefficient of the primitive polynomial of $y^j$ to the power
$d'/[\mathbb Q(y^j):\mathbb Q]$. This is the subset-product
argument in L15585, Appendix C, grouping the conjugates into
that many copies and using integrality of $x^i$. For the other
part use the positive-log inequality on each pair. Inversion
preserves height by reversing the polynomial and powers scale
height as in (8).

Write $(h_0,a_0)=i(h,a)+j(h',a')$ and let $F$ be the primitive
characteristic polynomial for $X^iV^j$. Then
$$
 j=ah_0-ha_0,\qquad |j|\le h/N+N|hs-a|\le 2h/N,\qquad |i|\le N/h+|j|\le 3h/N.
$$
By (8) and (9) its log measure is $O(Tt/N)=o(T)$.
By Cayley-Hamilton and the integral extension,
$$
                     F(3^{h_0}2^{-a_0})=0\bmod R .                \tag{10}
$$

Suppose this value were zero over the rationals. If $u>T^{24}$
both coordinates are algebraic units, impossible at that rational
number. Otherwise $h=u$ and $0<|j|=u|h_0s-a_0|$ since $h_0<u$.
For a diagonal pair with $x^iy^j=3^{h_0}2^{-a_0}$ take norms
from the field of this pair to the rationals. The norm of $x$
is a unit, so the valuations at two and three and coprimality of
$h_0,a_0$ give $|j|\mid d'$. The reduced numerator or denominator
of the norm of $y$ contains $3^{h_0d'/|j|}$. Both are bounded by
$2^{d'\mathfrak h(y)}$ by the constant and leading coefficients of its
primitive polynomial. Hence
$$
 h_0\le d'\mathfrak h(y)\le m_V\ll Tt/u,\qquad |j|\le d'\le f\ll Tw .
$$
Keeping the degree bound as well as the height bound is decisive.
Since $N\le t^{\beta+1}$ and $t=O_C(\ell)$, the slope error
$O_C(N\ell/p)$ is $o(N^{-\beta})$. By (1),
$$
 Tw\gg |j|\gg u h_0^{-\beta}\gg u(u/(Tt))^\beta .
$$
This would give $1\ll w(T/u)^{\beta+1}t^\beta=o(1)$ by (3).

Thus (10) gives a nonzero integer multiple of $R$ after clearing
$2^{a_0 f}$. Its log modulus is at most
$m_{X^i V^j}+f(1+\max(a_0,h_0\alpha))=o(T)$ by $f\ll Tw$.
This also covers dimension zero with $F=1$. Now (6) yields
$Y=o(T)$, contradicting $Y>9T/10$. This proves (3) of the
statement since $Y\gg T$.

For the simpler minimum, put $a_*=\log(2/\rho)$,
$\lambda=\log(2u)$, $B=\min(1/(\rho a_*),u/\lambda^\gamma)$,
and $\gamma=(\beta-1)/(\beta+1)$. The ratio of the third term
to $B$, raised to $\beta+2$, is at least
$$
 (u/B)^{\beta+1} a_*/\lambda^\beta .
$$
For $a_*\ge\lambda/2$ this is at least $1/2$ by the choice of
$\gamma$. Otherwise $B\le1/\rho<\sqrt{2u}$ and the ratio tends
to infinity. When $1/\rho\ge u\lambda^\beta$, the third term
is at least $u$, and $1/(\rho a_*)\gg u$ by monotonicity.
The small-excess corollary follows by excluding the complementary
case $Y\le9T/10$ with L15585. If $u=p$, use $\rho\ge1/p$
and monotonicity to get $1/(\rho a_*)\le p/\ell\le u/\lambda^\gamma$.

## Appendix. Separation of the two logarithms

This proof of (1) is independent of the cycle argument. We give a
finite estimate for the cost of clearing denominators, then cancel
a common set of primes from two integrals. Their residues have
opposite signs. This ensures a nonzero integer whichever sign
the logarithmic form has.

### A. A two-sided factorial estimate

Let $L(m)=\operatorname{lcm}(1,\ldots,m)$ with $L(0)=1$ and
$\psi(x)=\ln L(\lfloor x\rfloor)$. We prove
$$
              .9983x-O(1)\le\psi(x)\le1.0017x+O(1).               \tag{11}
$$
First $L(m)\le4^m$ by induction. Indeed $L(m)$ divides
$L(\lceil m/2\rceil)\binom m{\lfloor m/2\rfloor}$, since each
prime power above the ceiling and at most $m$ contributes a
carry. The binomial coefficient is at most $2^m$, and at most
$2^{m-1}$ for odd $m$ by symmetry.

In this appendix put $D=85001$, $B=200000$, $H=B+2-D$, and
$R=80000000$. Use the Möbius function $\mu$ and set
$$
 w_d=\mu(d)\min(1,(B+1-d)/H)\quad(1\le d\le B),\qquad
 c=D\sum_d w_d/d,\qquad
 g(i)=\sum_d w_d\lfloor i/d\rfloor-c\lfloor i/D\rfloor.
$$
For $1\le i<D$, $g(i)=1$ by summing the divisor identity for
$\mu$ through $i$. With $P(x)=\ln(\lfloor x\rfloor!)$ write
$$
 J(x)=\sum_d w_d P(x/d)-cP(x/D)
     =Ax+O(\ln(2x)),\qquad A=\sum_d w_d\ln(D/d)/d .
$$
Indeed integration of $\ln t$ gives
$P(x)=x\ln x-x+O(\ln(2x))$ for $x\ge1$, and the terms in
$x\ln x-x$ cancel. Counting multiples of each prime power gives
$$
 \psi(x)-J(x)=
 \sum_{q^k\le x/D}(1-g(\lfloor x/q^k\rfloor))\ln q
$$
over primes $q$ and integers $k\ge1$.

The [[theory/g0_cycles/L15739_denominators_at_small_total_excess/evidence/_index|integer sweep and rational bounds]]
give $2.200<c<2.201$, $.999968<A<.999969$. Bound
$\pm(g(i)-1)$ on each block $[j,k]$ starting at $D+1000l$,
$l\ge0$, ending at $\min(j+999,R-1)$, $j<R$. Use the maximum of
$$
 \pm\left(\sum_d w_d\lfloor i/d\rfloor-1-\tfrac{11}5\lfloor i/D\rfloor\right)
$$
there, plus $\lfloor k/D\rfloor/1000$. From $R$ on use
$4+\max(\sum_{w_d>0} w_d,-\sum_{w_d<0}w_d)$ for both signs.
Indeed only fractional parts remain after the linear terms
cancel. Take the running maximum with zero for each sign and
write $\Delta_j^\pm$ for its increments at block starts and $R$.
The same finite check gives
$$
              \sum_j\Delta_j^+/j<.001455,\qquad
              \sum_j\Delta_j^-/j<.001670 .
$$
If $\psi(x)\le Ux+O(1)$ then the corresponding sums of prime
weights are bounded by
$\sum_j\Delta_j^\pm\psi(x/j)\le Ux\sum_j\Delta_j^\pm/j+O(1)$.
The minus sign gives an upper estimate for $\psi(x)$.
Starting at $U=2$ and using $.999969+.001670U$ gives successively
$U=1.004$, then $1.003$, then $1.0017$. For the lower estimate
use $.999968-.001455(1.003)>.9983$. Each strict margin absorbs
the logarithmic error effectively, for instance by maximizing
$K\ln(2x)-\epsilon x$ for $x\ge1$. This proves (11).

### B. Two rational integrals

Put $t=(x-35)^2$, $Z=x(70-x)=1225-t$. For an integer $s\ge1$
and $j=0,1$ use
$$
 f=\frac{t^{13}(t-25)^{14}(t-49)^{14}}{Z^{27}},\qquad
 R_j=(25-t)Z^{j-1} f^s .
$$
Let $J_{1j},J_{2j}$ be the integrals of $R_j\,dx$ over
$[35,40]$ and $[40,42]$. They are respectively positive and
negative. By symmetry the principal parts together are
$$
 \sum_{l=1}^{m} A_{jl}\big(x^{-l}+(70-x)^{-l}\big),
 \qquad m=27s+1-j .
$$
The polynomial part is integral by division in $Z$ and has
degree at most $28s+2$ in $x$. Integrating the simple poles gives
$$
 J_{ij}=A_{j1}L_i+U_{ij},\qquad
 L_1=\ln(4/3),\quad L_2=\ln(9/8),\qquad U_{ij}\in\mathbb Q.
$$

We first clear all $A_{j1},U_{ij}$ by $70\cdot2^{10s}L(28s+3)$.
In fact $70\cdot2^{10s} A_{jl}/840^{l-1}$ is integral.
The numerator over $Z^m$ has roots $35,30,40,28,42$ of
multiplicities $26s,14s+1,14s+1,14s,14s$. For $q=2,3,5,7$
take $r=3,1,1,1$ respectively. At $x=q^r u$, summing
$\min(r,v_q(\text{root}))$ with multiplicity shows that every
numerator coefficient gains valuation at least
$V=98s,28s,54s,54s$ respectively. These satisfy
$V+10s[q=2]\ge27s(r+v_q(70))$. Since
$(1-q^r u/70)^{-m}$ has $q$-integral coefficients, extraction at
degree $m-l$ after removing $x^{-m}$ gives
$$
 v_q(A_{jl})\ge V-m v_q(70)-r(m-l)
             \ge r(l-1)-v_q(70)-10s[q=2].
$$
No other prime divides a coefficient denominator. All endpoint
distances to either pole divide $840$. The remaining integration
divisors are at most $28s+3$, as required.

In the formal change $x/(70-x)=-v$ we have
$$
 t=1225(1+v)^2/(1-v)^2,\qquad Z=-4900v/(1-v)^2,\qquad
 dx/Z=dv/(70v).
$$
Thus $A_{j1}$ is the constant coefficient of
$(25-t)Z^j f^s/70$ in $v$. This preserves the residue since
$dx/x=dv/v$ plus a regular differential and derivatives have
zero residue. Each polynomial $1225(1+v)^2-a(1-v)^2$ for
$a=0,25,49$ has positive coefficients. After removing the sign
$(-1)^{1+j-27s}$ and the factor $v^{j-27s}$ we have a positive
multiple of their product with respective powers $13s,14s+1,14s$
times $(1-v)^{-2(14s+1+j)}$. All coefficients are positive,
including that of degree $27s-j$. The two residues therefore
have opposite nonzero signs.

On $0\le t\le49$ the finite mesh gives $|f|<2^{-104.78}$.
At $v=2591/10000$ the substituted value satisfies
$|f|<2^{181.18}$. Positivity after removing the common sign
bounds the residue by the whole absolute series at this point.
The remaining factors are bounded independently of $s$, so
$$
             |J_{ij}|\ll 2^{-104.78s},\qquad
             |A_{j1}|\ll 2^{181.18s}.                              \tag{12}
$$

### C. Removing primes from both rows

For a prime $q>7$ with $q\le27s$ and $q^2>28s+3$ let $a',b',d'$
be the least nonnegative residues of $13s,14s,27s$ modulo $q$.
We can remove $q$ from the clearing factor if
$$
 a'>q/2,\qquad a'+b'<q,\qquad b'\le(q-5)/2.                         \tag{13}
$$
Indeed work in characteristic $q$ and replace $dx$ by
$t^{(q-1)/2}dt/(2(x-35)^q)$. Up to a constant and rational
$q$th powers the resulting differential is
$$
 t^{a'-(q+1)/2}(t-25)^{b'+1}(t-49)^{b'}
                 (1225-t)^{q-1-d'+j}\,dt .
$$
All exponents are nonnegative. Since $d'=a'+b'$ the total
degree is $b'+(q-1)/2+j\le q-2$. Integrate each monomial
in the field and restore the $q$th powers, whose derivatives
vanish. Thus $R_j$ is a rational derivative modulo $q$.
Its Laurent coefficients at powers congruent to $-1$ modulo
$q$ vanish, both at the finite poles and for the polynomial
terms in descending powers of $x$ at infinity. Reduction of
the partial fractions is legitimate since $q$ does not divide
70. Each coefficient whose integration costs a factor $q$
is therefore divisible by $q$ locally, and no divisor costs
$q^2$. Endpoint powers are units at $q$. This works for both
rows and both moments.

To select primes divide $[1/200,1]$ at the points $k/(27i)$
in range, $k=26,14,27$, $i$ a positive integer. For each open
cell $(l,h)$ put $v=1/(27y)$ at its midpoint $y$. Keep it if
$$
 \lfloor26v\rfloor\ \text{is odd},\qquad
 \lfloor13v\rfloor+\lfloor14v\rfloor=\lfloor27v\rfloor,\qquad
 .9983h>1.0017l .
$$
The floor tests are constant throughout the cell. At
$y=q/(27s)$ they give the first two conditions of (13), hence
$b'<q/2$. Omit $q-2b'=1,3$, at most two primes per cell since
$q-2b'=(1+2\lfloor14v\rfloor)q-28s$. The size restrictions on
$q$ hold throughout these cells for all sufficiently large $s$.

Let $\Delta_s$ be the product of the selected primes satisfying
these restrictions. For $X\ge2$ the contribution of powers of
exponent at least two to $\psi(X)$ is $O(\sqrt X\log^2 X)$
by counting bases and exponents. Omitting endpoints and the two
exceptions costs $O(\log(2s))$ per cell. Thus (11) gives
$$
 \frac{\ln L(28s+3)-\ln\Delta_s}{27s}
 \le \frac{28}{27}1.0017-\sum_{(l,h)}(.9983h-1.0017l)+o(1).
$$
The sum is over the 38 retained cells. The constant on the right
is below $.990629$, so the left side is below $.99065$ eventually
with an effective cutoff. For smaller $s$ we may use
$L(28s+3)\le4^{28s+3}$ and enlarge the implied constant below.
Since $\ln2>.693147$ we obtain a
common clearing integer
$$
 D_s=70\cdot2^{10s} L(28s+3)/\Delta_s\ll2^{27s\cdot1.7998},
 \qquad D_s U_{ij},\ D_s A_{j1}\in\mathbb Z.                        \tag{14}
$$

### D. The sign test

For $3h/2<a<2h$ write
$$
 \Lambda=a\ln2-h\ln3=(2a-3h)L_1+(a-2h)L_2,\qquad
 I_j=(2a-3h)J_{1j}+(a-2h)J_{2j}>0 .
$$
The form is nonzero by unique factorization. Choose $j$ so that
$A_{j1}$ has sign opposite to $\Lambda$. Then
$D_s(I_j-A_{j1}\Lambda)$ is a strictly positive integer.
By (12) and (14), $D_s I_j\le K h\,2^{-(104.78-27\cdot1.7998)s}$
for an effective absolute $K\ge1$. Take
$$
 s=\left\lceil\frac{\log h+\log K+2}{104.78-27\cdot1.7998}\right\rceil .
$$
It follows that $|\Lambda|\ge1/(2D_s|A_{j1}|)$. The exponent
in the resulting lower bound is
$$
 \frac{181.18+27\cdot1.7998}{104.78-27\cdot1.7998}
      =\frac{1148873}{280927}<\frac{409}{100}.
$$
Outside this interval the form has absolute value at least
$h\min(\ln(9/8)/2,\ln(4/3))$. Dividing by $\ln2$ proves (1).
