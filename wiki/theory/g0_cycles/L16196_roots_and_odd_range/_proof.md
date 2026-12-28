---
name: theory/g0_cycles/L16196_roots_and_odd_range/_proof
desc: |
  A lattice choice bounds the common divisor at order one.
  Radial integration then forces a large range and concentrates
  residual roots near one when the denominator is small. A separate
  estimate on integer cycles proves the ceiling condition.
tags: []
sources: []
created: 2026-12-27T11:48:32Z
updated: 2026-12-27T11:48:32Z
---

# theory/g0_cycles/L16196_roots_and_odd_range/_proof

***

For [[theory/g0_cycles/L16196_roots_and_odd_range/_index|L16196]] we use (7)
and (8) of
[[theory/g0_cycles/L16194_two_logarithms_and_reduced_period/_index|L16194]]
for the size of the reduced period. Sections 2 and 3 of
[[theory/g0_cycles/L16195_active_phases_and_denominator_growth/_proof|the proof of the phase bound]]
supply the return algebra and the identity-order resultant. The
[[theory/g0_cycles/L16196_roots_and_odd_range/evidence/_index|finite checks]]
distinguish integer orbits from relaxed data.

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

Here is the notation from
[[theory/g0_cycles/L16195_active_phases_and_denominator_growth/_index|L16195]].
The odd return with prescribed gaps has initial value $N/D$ and the same
reduced denominator $Q_w$ at every cut. In the positive case, (11) gives
$|H-W/P|\le\eta=S-p\theta$. In particular $\eta<1$ under the ceiling
condition. Write
$$
 X=2^U,\quad Y=3^P,\quad M=|X-Y|,\quad
 uP+vU=1,\quad t=2^u3^v.
$$
Then $M$ is coprime to six. For $g(F)=(M,F(t))$ use the invertible
denominators to interpret the gcd. The algebra in Section 2 gives
$M/g(B)\mid Q_w$, $t^P\equiv2$ and $t^U\equiv3$ modulo $M$, and
$\lg M=\theta P+O(\lg P)$ on the ceiling. Also $G_P=1+\cdots+Z^{P-1}$ divides
$C$ and $(t-1)G_P(t)\equiv1\bmod M$. For a nonzero polynomial
$J=a\prod_i(Z-\alpha_i)$ the measure is
$\mathcal M(J)=|a|\prod_i\max(1,|\alpha_i|)$. The circle mean of the logarithm
gives $\mathcal M(R)\le\sqrt{pd}$ as in Section 2.

Let $b=\tfrac12\lg(pd)$. For any fixed $0<\epsilon<1$, impose
$$
 r\le (1-\epsilon)\theta P/\lg(pd). \tag{4}
$$
For sufficiently long ceiling words under (4), either
$$
 \lg Q_w\ \ge\ c_\epsilon P,\qquad
 c_\epsilon=\tfrac12\theta(1-\sqrt{1-\epsilon}),
$$
or
$$
 H+1\ \ge\ P^{1-o(1)}/(1+\sqrt r). \tag{5}
$$
If $r=o(P/\lg p)$ and $H+1\le P^{1/2-\epsilon}$, one has the stronger
$\lg Q_w\ge(\theta-o(1))P$. There is a second version of (4) allowing **linear
residual degree**. If $\lg\mathcal M(R)\le1$ and
$r\le (2\theta-2-\epsilon)P/\lg7$, (5) holds unless $\lg Q_w\ge\epsilon P/2$.
Here $\mathcal M$ denotes Mahler measure.

In either version, on the small denominator branch, fix any $0<\delta<1$.
Counting with multiplicity, let
$$
 m_\delta=\#\{\alpha:R(\alpha)=0,\ |1-\alpha|\le P^{-1+\delta}\}.
$$
Then
$$
 \boxed{\quad (1+m_\delta)(H+1)\ \ge\ P^{1-o(1)}.\quad} \tag{6}
$$
In particular $m_\delta\le P^{1/2-\nu}$ gives exponent $1/2+\nu-o(1)$ for
$0<\nu\le1/2$, even at the degree threshold. A square-root-size excursion with
a small denominator requires $P^{1/2-o(1)}$ roots in **every** such shrinking
disk. The unrestricted range exponent in this argument remains one half. For
bounded $H$, both versions give exponential lower bounds in $P$, uniformly
over all gcds.

Every nontrivial positive integer cycle in least period is a primitive ceiling
word with $Q_w=1$. Thus, in particular, for sufficiently large such cycles
$$
 \boxed{ r>p^{8/41}\quad\text{or}\quad H>p^{4/41}. } \tag{9}
$$

## 4. The base factor and the degree threshold

Apply the identity-order resultant of Section 3 to $R$ in place of $F_1$. This
argument uses no short width condition. Since $R\mid B$ and $B$ has positive
values on the positive real axis, the irreducible binomial in Section 3 cannot
divide $R$. At a prime power dividing $g(R)$ both $R$ and the binomial vanish
at $t$, so the nonzero resultant is divisible by $g(R)$. Its root product
bounds its modulus by $(2^a+3^h)^r\mathcal M(R)^k$. With $k=|aP-hU|>0$,
$(a,h)=1$, we have
$$
 \lg g(R)\le r\lg(2^a+3^h)+k\lg\mathcal M(R). \tag{19}
$$
On the ceiling, for the linear degree version use $a=2,h=1$, so $k=2P-U>0$ for
large $p$. The cost is at most $r\lg7+(2-\theta)P\le(\theta-\epsilon)P$.

For (4), suppose first $r\ge1$. In the plane of $(h,aP-hU)$ these integer
pairs form a lattice with fundamental area $P$, generated by $(1,-U),(0,P)$.
The closed diamond
$$
 \theta r |h|+b|aP-hU|\le\sqrt{2\theta r bP}
$$
contains a nonzero lattice point. Indeed its area is $4P$. Enlarge it slightly
and halve the dimensions. Translating the pieces in fundamental parallelograms
to one parallelogram gives overlap by area, so a nonzero difference lies in
the enlarged diamond by convexity and symmetry. Pass to the original by
finiteness in a bounded region. Under (4) the right side is at most
$\theta\sqrt{1-\epsilon}P$. Thus $h=0$ is impossible eventually,
$0<|h|=O(\sqrt{P\lg p})<P$ and $0<k<P$. Change sign and reduce to get
$h>0,\ a>0$. Since $a\le\theta h+(h+k)/P$, we have
$\lg(2^a+3^h)\le1+\max(a,\theta h)<\theta h+3$, so
$$
 \lg g(R)\le \sqrt{2\theta r bP}+3r. \tag{20}
$$
If $r=0$, $\lg g(R)\le b$. In particular (4) gives a cost at most
$\theta\sqrt{1-\epsilon}P+o(P)$, with $o(P)$ cost if $r=o(P/\lg p)$.

Write $C'=C/G_P,\ W'=\deg C'=W-r-P+1$. For $g(\Phi_n)$ one has
$t^n=1\bmod g(\Phi_n)$. Among $0\le i,j\le\lfloor\sqrt n\rfloor$, two values
$Pi+Uj$ coincide modulo $n$. The distinct integers $2^i3^j$ from those pairs
agree modulo this gcd. Thus $\lg g(\Phi_n)\le(\lg6)\sqrt n$. If $a_n'$ counts
the copies in $C'$, (12) and gcd submultiplicativity give
$$
 \lg Q_w\ge \lg M-\lg g(R)-(\lg6)\sum_{n>1} a_n'\sqrt n. \tag{21}
$$
The right side bounds from below the log of a divisor of $Q_w$ and need not
account for its other factors.

## 5. Localizing the radial bound

Throughout, $W\le PS\le2p^2$ on the ceiling since for $i<j$ both $P(A_j-A_i)$
and $U(j-i)$ lie in $[0,PS]$. In this section $p^{o(1)}$ in an upper bound
denotes a uniform subpower factor, which can change at different occurrences.
By (8) these are also $P^{o(1)}$.

### 5.1. A circle bound

We first prove
$$
 \ln\|R\|_\infty\le (1+\sqrt r)\,p^{o(1)},\qquad
 \|R\|_\infty=\max_{|z|=1}|R(z)|. \tag{22}
$$
Here are details ensuring uniformity even with repeated roots. Set
$b_0=\max(32,\lceil\lg(2p^2+1)\rceil)$. Every nonconstant primitive
irreducible factor $J$ of $R$ satisfies
$$
 \lg\mathcal M(J)\ge 1/(4b_0^5). \tag{23}
$$
Either extreme coefficient of magnitude at least two suffices. Otherwise
normalize to monic with unit constant. Its roots $\alpha_i$, $1\le i\le m$,
are distinct by characteristic zero, nonzero and not roots of unity.

Select $K=b_0^2$ different primes $q\in[8,b_0^4]$ such that the $q$-th powers
of the roots are distinct within each list. To justify the selection, for
$V=b_0^4$ the largest binomial coefficient in row $V$ is at least $2^V/(V+1)$
and divides $\operatorname{lcm}(1,\ldots,V)$, because each prime power
contributes zero or one to the factorial difference of floors. Thus
$V^{\pi(V)}\ge2^V/(V+1)$, giving $\pi(V)\ge V/(2\lg V)\ge b_0^3/8$. Remove the
four small primes and primes dividing $m$. If a remaining prime gives a
collision, then for a fixed root $\alpha$ the relative degree
$j=[\mathbb Q(\alpha):\mathbb Q(\alpha^q)]$ exceeds one, since two embeddings
agree on the smaller field. Also $j\mid m$ by multiplying bases. The product
$c$ of the $j$ relative conjugates is in the smaller field, with
$c^q=(\alpha^q)^j$. Taking integers $i,l$ with $ij+lq=1$, we have
$u'=c^i(\alpha^q)^l$ there with $(u')^q=\alpha^q$. Thus $\alpha/u'$ is a
primitive $q$-th root of unity in $\mathbb Q(\alpha)$. Multiplying these roots
for all collision primes gives a root of order their product, so
$\prod(q-1)\le m$ by cyclotomic irreducibility. At most $4+2\lg m$ primes have
been removed, leaving enough.

For each selected prime $J_q=\prod_i(Z-\alpha_i^q)$ is integral by symmetry
and irreducible by the $m$ distinct images. The symmetric polynomial fact here
follows by subtracting products of elementary symmetric polynomials to
eliminate the largest lexicographic monomial of each homogeneous degree. Its
sorted exponent differences give the powers in that product, so this integral
reduction terminates. It also proves $J_q\equiv J\bmod q$ by the power map on
symmetric functions. Distinct lists including the original are disjoint.
Otherwise their irreducible polynomials coincide, giving a permutation
relating the $a$-th and $b'$-th powers for $a\ne b'$. Going around a
permutation cycle of length $l$ forces $\alpha_i^{a^l}=\alpha_i^{(b')^l}$,
impossible. In particular $|\operatorname{Res}(J,J_q)|\ge q^m$ by substituting
$J_q=J+qG$ in the product formula.

Give each original root weight $b_0$ and each powered root weight one. With
$T=m(b_0+K)$ use rows $(\binom ji z^{j-i})_{0\le j<T}$ for $0\le i<w_z$ at a
node of weight $w_z$, with zeros for $j<i$. The absolute determinant is the
product over unordered node pairs of $|z-z'|^{w_z w_{z'}}$. For weight one
this follows by alternation, degree and leading coefficient. For general
weights replace a node by $z+l\epsilon$, $0\le l<w_z$, divide by the
within-group Vandermonde and let $\epsilon\to0$. The first nonzero multilinear
terms have distinct orders $0,\ldots,w_z-1$ and their scalar determinant
cancels this divisor. Within each list the squared product of differences up
to sign is a nonzero symmetric integer. Between lists use the integral
resultants. Thus the log to base two is at least $3mb_0K$. Each row has length
at most $T^{i+1/2}\max(1,|z|)^{T-1}$. Orthogonal projection successively
bounds the determinant by the product of lengths, giving an upper log of
$$
 \tfrac12m(b_0^2+K)\lg T+T(b_0+\sum_q q)\lg\mathcal M(J)
 \le \tfrac32m b_0^3+4m b_0^8\lg\mathcal M(J).
$$
We used $\lg(b_0+b_0^2)\le b_0/2$ from $32$ onward by differentiation. This
proves (23). Hence the number of factors with multiplicity is $O((\lg p)^6)$
by the measure bound.

For one such $J$ with leading coefficient $a$, put $m_i=\max(1,|\alpha_i|)$,
reflecting exterior roots to $\beta_i=1/\overline{\alpha_i}$ and keeping
interior and boundary roots. Then
$$
 |1-\beta_i\overline{\beta_j}|\ge|\alpha_i-\alpha_j|/(m_i m_j).
$$
This is equality in the mixed case, and otherwise follows from
$|1-z\bar w|^2-|z-w|^2=(1-|z|^2)(1-|w|^2)$ after reflection if needed. The
ordered off-diagonal product is at least $\mathcal M(J)^{-2m}$ by
$|\operatorname{Res}(J,J')|\ge1$ for the derivative $J'$. Indeed the ordered
product before dividing by $m_i m_j$ is at least $|a|^{-(2m-1)}$.

Take $\rho=1-1/(2m)$. For $|z|\le1$, $|1-\rho z|^2\ge\rho |1-z|^2$ by
subtraction. Expanding the logarithm series gives
$$
 \sum_{k\ge1}\frac{\rho^k}{k}\left|\sum_i\beta_i^k\right|^2
 =-\sum_{i,j}\ln|1-\rho\beta_i\overline{\beta_j}|
 \le 2m\ln\mathcal M(J)+m\ln(2m)+m .
$$
Here $-\ln\rho\le1/m$, and the diagonal costs at most $m\ln(2m)$. On the unit
circle $|J(z)|=\mathcal M(J)\prod_i|1-\bar z\beta_i|$. Use the same radial
inequality and Cauchy-Schwarz in the series with $\sum\rho^k/k=\ln(2m)$. This
bounds $\ln\|J\|_\infty$ by $\ln\mathcal M(J)+1+O(\sqrt m\ln(2p))$. Summing
using (23) proves (22), including content. The disk maximum bound used below
follows by expanding at a hypothetical interior maximum and choosing a
direction increasing the modulus in the first nonconstant term.

### 5.2. Integral for cyclotomic factors

Put $F(x)=\ln(C'(1)/C'(e^{-x}))$, where $C'$ continues to mean the quotient by
$G_P$. For $x>0$, $h(x)=\ln((1-e^{-x})/x)$ lies between $-x/2$ and zero by
$\sinh(x/2)\ge x/2$. For $x\ge1$ we have $-h(x)=\ln x+O(e^{-x})$.
Thus $I=\int_0^\infty -h(x)x^{-3/2}\,dx$ is finite and at
least 4 by integrating $\ln x$ on $[1,\infty)$ with this weight. Write $\mu_0$
for the Möbius function, zero on nonsquarefree integers and $(-1)^j$ on
products of $j$ different primes. Since $\sum_{a\mid n}\mu_0(a)=1_{n=1}$ by
expansion, factoring $1-Z^n$ and subtracting the limit at 1 gives
$$
 \ln(\Phi_n(1)/\Phi_n(e^{-x}))=-\sum_{a\mid n}\mu_0(n/a)h(ax)
 \quad(n>1).
$$
The $\ln x$ terms cancel and all factors are positive on this radius by
conjugate pairing. Integration termwise shows
$$
 \int_0^\infty F(x)x^{-3/2}\,dx
 = I\sum_{n>1} a_n'\sqrt n\prod_{q\mid n}(1-q^{-1/2}). \tag{24}
$$
Each inverse prime product is $p^{o(1)}$, since $n\le2W^2$ by the totient
bound and the sum of $4/\sqrt q$ over its prime divisors is
$O(\sqrt{\lg(2W)})$, bounding the negative log of the product.

For each unit root $\zeta$, $|e^{-x}-\zeta|^2\ge e^{-x}|1-\zeta|^2$. Also
$B(e^{-x})\ge1,\ R(1)\ge1$, and $G_P(1)\ge G_P(e^{-x})$. Hence
$$
 F(x)\le \min\left(W'x/2,\ \ln p+\ln(R(e^{-x})/R(1))\right). \tag{25}
$$
With $A_*=\ln p+\ln\|R\|_\infty$, splitting at $2A_*/W'$ gives
$$
 \sum_{n>1}a_n'\sqrt n\prod_{q\mid n}(1-q^{-1/2})
 \le \sqrt{W'A_*/2}. \tag{26}
$$
The case $W'=0$ is immediate. For positive $W'$ the integral of the minimum
equals $4\sqrt{W'A_*/2}$, and we divide by $I\ge4$. Equations (19) to (22) and
(26) show that on either small denominator branch the sum in (21) is
$\gg_\epsilon P$, with the contribution including $\lg6$ at least
$c_\epsilon P-o(P)$ in the first case and $\epsilon P/2-o(P)$ in the second.
This forces $W\ge P^{2-o(1)}/(1+\sqrt r)$. By (11) this gives (5). When
$r=o(P/\lg p)$ and $H+1\le P^{1/2-\epsilon}$, $W\le P^{3/2-\epsilon}$ gives
$\sum_n a_n^\prime\sqrt n\le P^{1-\epsilon/2+o(1)}$ by (26). Thus both costs
in (21) are $o(P)$, proving the stronger denominator assertion.

### 5.3. A local root test

Set $s=P^{-1+\delta}$. The number of residual roots at distance at most $y$
from 1 satisfies, for $0<y\le1$,
$$
 N_R(y)\ll (1+\sqrt r)p^{o(1)}+r y.
$$
Indeed take the circle centered at 1 of radius $2y$. The circle log mean minus
$\ln R(1)$ equals $\sum_{\alpha}\ln^+(2y/|1-\alpha|)$ by the same single-root
integral as in Section 2. The circle maximum is at most
$\|R\|_\infty (1+2y)^r$ by applying the disk maximum also to the reversed
polynomial. Each root counted contributes at least $\ln 2$ to the mean
difference, which proves the claim. Summing dyadic shells from $s$ to 1 and
handling larger distances trivially gives
$$
 \sum_{|1-\alpha|>s}|1-\alpha|^{-1}
 \le p^{o(1)}(r+(1+\sqrt r)/s). \tag{27}
$$
All roots of $R$ have $|1-\alpha|\ge1/(2W)$ for $W>0$, since for a smaller
distance every $Z^j,\ 0\le j\le W$, differs from 1 by at most
$(1+1/(2W))^W-1<1$, excluding zeros of $B$.

For $0<x<s$, compare individual factors at $e^{-x}$ and 1. Each of the
$m_\delta$ close roots costs at most $\ln(1+2W)$ and the rest cost at most $x$
times (27). In (25) use $\min(u,v+w)\le\min(u,v)+w$ for $w\ge0$. Integrate the
minimum of $W'x/2$ and $\ln p+m_\delta\ln(1+2W)$ as in (26). Integrate the
linear error only to $s$, and above $s$ use (22). This proves
$$
 \sum a_n'\sqrt n\le p^{o(1)}
 \left(\sqrt{W'(1+m_\delta)}+r\sqrt s+(1+\sqrt r)/\sqrt s\right). \tag{28}
$$
For $r=O(P)$ the last two terms even with subpower losses are $o(P)$ because
their respective exponents $(1+\delta)/2$ and $1-\delta/2$ are both below one
for fixed $0<\delta<1$. Thus (21) forces (6) by (11). This localization only
needs (22) for the global circle bound.

## 8. Ceiling condition for integer cycles

Use the shortcut $T(x)=x/2$ on evens and $T(x)=(3x+1)/2$ on odds. To apply the
ceiling estimates to a nontrivial positive integer cycle we prove $0<\eta<1$
by partitioning the shortcut dates. Let the cycle be nontrivial and in least
period. All labels are distinct within a lap, the minimum is odd by the even
decrease, and every site is a unit modulo three since an odd departure
produces one and halving preserves it. Put $N_0=9\cdot2^{15}=294912$. For
every odd integer $3\le x<N_0$, the verifier applies at most 1000 shortcut
steps, requiring a strict drop. The maximum first drop is 164. Even starts
decrease, so induction proves convergence below $N_0$, forcing all cycle sites
to be at least $N_0$.

Index all shortcut labels as $x_i$ periodically, and put
$$
 n_i=\lfloor\lg(x_i/9)\rfloor,\quad L_i=i+n_i,\quad d_i=1_{x_i\ge12\cdot2^{n_i}} .
$$
An even step keeps $L$ fixed. An odd step increases it by $1+d_i$, since the
image reaches $18\cdot2^{n_i}$ exactly at the indicated integer threshold and
remains below $36\cdot2^{n_i}$. Hence the intervals $[L_i,L_{i+1})$ at odd
labels partition the integer dates modulo $S$ as $L_{i+S}=L_i+S$.

Write $Z=\sum_{\rm odd}1/x_i$, $r_{it}=x_i/x_{i+t}$. Each even step increases
the reciprocal by $1/x_i$, and on an odd step its decrease is
$(1-2/(3+1/x_i))/x_i\le(1/3+1/N_0)/x_i$. Telescoping yields
$\sum_{\rm all}1/x_i\le(4/3+1/N_0)Z$. Subtract twelve times the whole sum from
$45Z$, use the partition, then discard negative terms. This gives
$$
 (2899/100)Z\le\sum_{\rm odd}F_i/x_i,\qquad
 F_i=[45-12(r_{i,n_i}+d_i r_{i,n_i+1})]_+ ,
$$
where the bracket means the positive part and $45-12(4/3+1/N_0)>2899/100$.

A parity list of length $n$ fixes one residue modulo $2^n$. Indeed a
difference of exact valuation $j$ preserves the first $j$ parities and then
gives opposite parities, by division by two and multiplication by an odd
number on each matched step. Counting residues gives the bijection. With $j$
odd steps in the first $n$ departures, set
$z_{nj}=1000\cdot2^n/(1001\cdot3^j)$. For $15\le n\le400$,
$(1+1/(3N_0))^{401}<1001/1000$ gives $r_{i,n}\ge z_{nj}$ and
$r_{i,n+1}\ge 2z_{nj}$ or $2z_{nj}/3$ for an even or odd extra step, by
multiplication.

In $[9,12)2^n$ at most two of the three possible lifts are units modulo three.
Their reciprocal sum is at most $2^{-n}(1/9+1/10)$. In $[12,18)2^n$ use each
extended list of length $n+1$ separately. The same reasoning gives
$2^{-n}(1/12+1/14)$. Distinctness is essential here. For $n\ge401$, positivity
of $F_i$ requires $2^n/(3+1/N_0)^j<45/12<9$, so its indicator is at most
$3((3+1/N_0)^j/2^n)^{1/2}$. Summing over all lists bounds their eligible count
by $3\cdot2^n(966/1000)^n$ using the binomial theorem and
$\sqrt{3+1/N_0}<1732052/10^6,\ \sqrt2>1414213/10^6$. The whole octave has at
most six unit lifts per list. Use $F_i\le45$ and $x_i\ge9\cdot2^n$ there.

We have $\ln2>693147/10^6$ by integrating the geometric series for $2/(1-z^2)$
through the term $2z^{18}$ to $1/3$. By Section 2, $\eta< Z/(3\ln2)$. Using
the odd first bit in the finite part and $K=10^8/(2079441\cdot2899)$, we
obtain
$$
 \eta<K\left(\sum_{n=15}^{400}\frac{2^{-n}}{1260}
 \sum_{j=1}^n\binom{n-1}{j-1}
 \big(266[45-12z_{nj}]_++195([45-36z_{nj}]_++[45-20z_{nj}]_+)\big)
 +90\,\frac{(966/1000)^{401}}{1-966/1000}\right).
$$
Rounding each outer summand and the tail separately upward after scaling by
$10^{12}K$ gives $961919560568$ for the finite sum and $41533303$ for the
tail. Thus $0<\eta<961961093871/10^{12}<1$. This proves the ceiling. Applying
the degree alternative with $\epsilon=1/2$, $Q_w=1$, and (8) shows that
failure of (4) gives $r\gg p^{1/(1+\kappa)}/\lg p$, and otherwise
$H\ge p^{1/(2+2\kappa)-o(1)}$. Here $1/(1+\kappa)>8/41$, so even after division by $\lg p$ the
first lower bound eventually exceeds $p^{8/41}$. The analogous strict
margin in the second bound gives $H>p^{4/41}$. This proves (9).

## 9. Controls, finite certificates, and scope

The algebraic tests refer to formal words. For Section 8, use odd positive
integer labels $z_j$ with least-period closure and zero errors
$e_j^\prime=2^{g_j}z_{j+1}-3z_j-1$ on every edge, as in (10) of the phase
proof. On a reduced rational grid of fixed odd denominator $q$ the
corresponding numerator errors equal $q-1$. The analytic estimates require no
dynamics beyond their stated word hypotheses. The examples distinguish formal
word identities from these label requirements.

| Supplied data | Native word calculation | Label or path test |
|---|---|---|
| Native singleton | Gap 2, $D=N=Q_w=1$ | Trivial cycle set aside |
| $3x-1$ from 1, 5, 17 | $D=-1,-1,-139$, all $Q_w=1$ | Error $-2$, negative formal returns |
| $3x+5$ from 19 and supplemental 1, 23, 187 | All $Q_w=5$ | Error 4 |
| $3x+7$ from 5 and supplemental 7 | $Q_w=7,1$ | Error 6 even though the source agrees modulo six. The word at 7 is also the native singleton word |
| $1/17,\ 19/5$ | Native rational denominators 17, 5 | Errors 16, 4 on numerator labels. The integer count does not apply |
| $5x+1$ from 1, 13, 17 | Native denominators 23, 101, 101 | Error $2z$. From 7 the first 513 odd labels are distinct, with no escape inference |
| Relaxations at 445 | Three words with $p=17,S=27,Q_w=5077565$ | Single errors $-2,-8,-24$ |
| $T_M$, here $M=10^{12}+3$ | Fixed trap with gap 1, $D=-1$ | Error $-M-1$. Native first hit of 1 is at shortcut step 162 |
| Edited chain | Every finite all-ones gap list has $N=-D$ | Edited growing tails, no closed lap |

The affine errors are $(a-3)z+c-1$ for numerator $az+c$. For 445 take first
images $668,664,656$ and halve to $167,83,41$ respectively. On the first route
use $167\to250\to125$. All other steps are native. The first route changes the
edge at 167. The other two change the edge at 445. Period and denominator
tests cover 103 cuts in total across the closed examples.

For the edited chain write $b=2,\ Q=-1$ or $b=2^{s+1},\ Q=2^s w$ with $s\ge0$
integral and $w$ odd positive divisible by three. At an odd $x\ge5$ prime to three with
$x+1=bu$, take $T(x)+Q{\bf1}_{u\ {\rm odd}}$. The identity $T(x)+1=3bu/2$ preserves
the congruence $x\equiv-1\bmod b$ after correction. When $u$ is odd
the correction contributes precisely $b/2\bmod b$, and otherwise no
correction is needed. The output is also prime to three since $T(x)$
is two modulo three and the change is zero or minus one modulo three. Even the smaller output is at least $4x/3$. Without edits the
valuation of $x+1$ decreases by one each step, so errors $2Q$ recur infinitely
often. Positive edits preserve the native output modulo $Q$. In the positive
link test take $T(x)+kQ$, $0\le k<b$, and iterate $s$ native steps.
Differences preserve these parities, leaving final differences $3^jw k$ from
the initial choice $k=0$, where $j$ is the common odd count. The slope is a
unit modulo $b$, so exactly one final value is ready. The verifier uses starts
$5,7,11,13,17,23$, $0\le s\le8$, $w=3,9,15,75$, six signed tests and 216
positive links. For the 64-step tail tests only, small ready seeds are raised
to at least five by adding multiples of $3b$.

The finite comparison checks (26) also before removing $G_P$, using the larger
sum of absolute coefficients in place of the circle maximum. The same proof uses $W-r$ or
its relaxation $W$. For the signed Möbius sum in (24) take upper or lower
square-root endpoints by sign from integer square roots at scale $2^{24}$,
giving an upper bound. For a lower bound on $\ln n$, split off $2^j$ with
$j=\lfloor\lg n\rfloor$, use the lower estimate on $\ln2$ in Section 8, and
integrate the first five terms of the geometric series for $2/(1-z^2)$ up to
$(n-2^j)/(n+2^j)$.

The finite tests certify the indicated constants and examples. They do not
extrapolate a period cutoff. The arguments leave open large residual degree,
and at low degree they allow large excursions with many near-identity roots.
No assertion about all nonperiodic trajectories follows.
