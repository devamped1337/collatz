---
name: theory/g0_cycles/L16169_cancellation_on_ceiling_words/_proof
desc: |
  Separate identical polynomial cancellation from numerical
  divisibility. Move coprime sets of dates in balanced blocks
  to compute the exact reduced denominator.
tags: []
sources: []
created: 2026-12-27T10:44:07Z
updated: 2026-12-27T10:48:37Z
---

# theory/g0_cycles/L16169_cancellation_on_ceiling_words/_proof

***

For
[[theory/g0_cycles/L16169_cancellation_on_ceiling_words/_index|L16169]] we
use the return formula and arithmetic of
[[theory/g0_cycles/L16167_radial_gap_polynomial/_proof|L16167]].
References to (3) through (14) and Appendix A below refer to that proof.

For $p$ positive gaps summing to $S$ let $A_j$ denote the date of odd
departure $j$ with $A_0=0$. Put $d=\gcd(p,S)$, $P=p/d$, $U=S/d$,
$E_j=P A_j-Uj$ and $W=\max E_j-\min E_j$. Write
$$
 B(Z)=\sum_{j<p} Z^{E_j-\min E_j}=C(Z)R(Z),\qquad r=\deg R,
$$
where $C$ contains exactly the monic cyclotomic factors with
multiplicities. The rational return has value $N/D$ and reduced
denominator $Q_w$, where
$$
 N=\sum_{j<p}2^{A_j}3^{p-1-j},\qquad D=2^S-3^p.
$$
Put $\theta=\log_2 3$. A ceiling word
satisfies $S=\lceil p\theta\rceil$. A primitive word is not a proper
power.

## 1. Exact and automatic cancellations

Every occupied exponent $E$ fixes $j$ modulo $P$, since
$E_j\equiv -Uj\pmod P$. For the corresponding $0\le j_0<P$ let $I_E$
consist of $0\le h<d$ with $E_{j_0+hP}=E$. A $d$-th root $\zeta$ is absent
if $\sum_{h\in I_E}\zeta^h=0$ for every such $E$. Write $\Lambda$ for the
number of roots that are present.

Choose Bézout coefficients $uP+vU=1$ and take $y=2^U3^{-P}$, $t=2^u3^v$.
Put $M=|2^U-3^P|$ and $g(J)=\gcd(M,J(t))$, evaluating rational
denominators as units. Over the rationals $2=t^P y^v,\ 3=t^U y^{-u}$ by
$uP+vU=1$. Hence, with $H_j=vA_j+uj$,
$$
 N=3^{p-1} t^{\min E_j}\sum_j t^{E_j-\min E_j}y^{H_j},
 \qquad D=\prod_{k\mid d} D_k,\qquad
 D_k=3^{P\varphi(k)}\Phi_k(y).
$$
The homogeneous factors are integers prime to six as their product is. At
common $E$, increasing the index by $hP$ increases $A$ by $hU$, hence
$H_j$ by $h$. Thus at a primitive $k$-th root, the coefficient of each
power of the first variable in the two-variable sum is a unit phase times
the corresponding indicator sum above. If all vanish, every coefficient
after reducing the second exponents modulo $k$ is divisible by $\Phi_k$,
by irreducibility. Reduction is valid modulo $|D_k|$ since $\Phi_k(y)=0$
there, so $y^k=1$. Consequently $D_k\mid N$. Absence of this phase
is equivalent to identical vanishing of the coefficient polynomial at
that phase. Numerical divisibility alone need not imply this vanishing. No pairwise coprimality of the $D_k$ is required.

If $d=l^a$ is a prime power greater than one, missing the primitive $d$-th
phases would force repetition. Indeed an indicator of degree below $d$
divisible by $1+Y^{d/l}+\cdots+Y^{(l-1)d/l}$ is periodic modulo $d$ with
period $d/l$, by the quotient degree. Applying this to all indicators
gives $E_{j+p/l}=E_j$, hence $A_{j+p/l}=A_j+S/l$ by periodic extension.
Differences give a repeated gap word, impossible on a least-period lap
since the shorter affine return map has positive slope and cannot have a
nontrivial periodic point (a strict increase or decrease persists under
iteration).

## 2. Examples of cancellation

### A missing composite order

For $d=6$ place the $P$ odd positions of block $h=0,\ldots,5$ at offsets
$$
0,\quad 1+(h\bmod 2),\quad 3+1_{3\mid h},\quad 5,6,\ldots,P+1
$$
from $hU$, omitting the last list when empty. The three pairs below all
have valid increasing positions within each block. The position lists have
periods $1,2,3$ in the block index, so the indicators vanish at order six
by summing repetitions. Orders one, two and three occur by the constant
and varying offsets. A repetition count must divide six since it divides
both totals, yet neither a two-block nor a three-block shift preserves the
list. Thus the words are primitive. Direct substitution and the Euclidean
algorithm give
$$
\begin{array}{c|r|r|r|r}
 (P,U)&(p,S)&D_6=\gcd(D,N)&Q_w & S=\lceil p\theta\rceil\\ \hline
 (3,5)&(18,30)&889&772015&\mathrm{no}\\
 (5,8)&(30,48)&62377&1211726191&\mathrm{yes}\\
 (17,27)&(102,162)&17358680937738889&69568008483299577411108931515055&\mathrm{yes}
\end{array}
$$
Here $D_6=2^{2U}-2^U3^P+3^{2P}$. Each ceiling decision is just
$2^{S-1}<3^p<2^S$.

### A cyclotomic factor at the identity

For gaps $1,1,1,1,1,1,2,5$, $p=8,S=13$ is a ceiling pair. The $E_j$'s are
$0,-5,-10,-15,-20,-25,-30,-27$. The counts modulo six are $2,1,1,2,1,1$.
Thus $\Phi_6$ divides $B$ by pairing opposite residues. Modulo seven,
$t=3$ since $3^8=2,\ 3^{13}=3$ there and the two exponents are coprime. It
has order six. Directly $D=1631,\ N=6433,\ \gcd(D,N)=7,\ Q_w=233$. The
entire cancellation is already supplied by this factor.

### Reversing the gaps

For the $3x-1$ lap from 17, $D=-139,\ N=2363,\ g(C)=1,\ g(R)=139$.
Reversal gives $N=13801,\ Q_w=139$. Indeed the reversed dates are
$S-A_{p-j}$ under extension, so the $E$'s are negated as a multiset. This
reciprocates $B$, preserving measure by the product formula and preserving
the cyclotomic factors. For the $3x+5$ lap from 187, $p=17,S=27$ gives
$M=D=5077565,\ N=189900931,\ g(C)=1,\ g(R)=1015513,\ r=46$. Each of the
three laps edited at 445 or 167 as in L16167 §2 has the same totals and
$g(C)=g(R)=1$. The respective degrees are $46,46,56$. The units, the
evaluation direction and the source equation all matter. To reproduce the
factor counts, form $B$ and repeatedly divide out each $\Phi_k$ of degree
at most the remaining degree for
$2\le k\le W(2+2\,\mathrm{bitlength}(W))$. Section 3 of L16167 gives this
bound from $k\le2W^2$ and $k/\varphi(k)\le1+\log_2 k$. Evaluate the
quotient and the removed factors modulo $M$.

These examples show why primitive status and ceiling status cannot rule
out whole-component cancellation, and why measure and the cyclotomic list
do not determine the reduced denominator. The integer range estimates
require the actual positive integer return.

## 3. Primitive ceiling words losing almost all denominator bits

The following construction quantifies the loss in passing from $p$ to $P$.
Fix $k\ge2$ pairwise coprime integers $2\le a_0<\cdots<a_{k-1}$, let
$d=\prod_{i<k}a_i$, and take coprime $P,U$ with
$$
 0<U-P\theta<1/d,\qquad k<P/2,\qquad U<2P .
$$
Write $X=2^U,\ Y=3^P,\ M=X-Y>0$, and use
$$
 L_a=\frac{X^a-Y^a}{X-Y},\quad V=\prod_{i<k}L_{a_i},\quad
 Z_*=\frac{X^d-Y^d}{M V},\qquad
 \Lambda=1+\sum_{i<k}(a_i-1).
$$
In block $h=0,\ldots,d-1$ start with odd positions
$hU+b_j,\ b_j=\lfloor Uj/P\rfloor,\ 0\le j<P$. The ranks $P-1-(Uj\bmod P)$
permute $0,\ldots,P-1$. For each $0\le i<k$, let $j_i$ be the position
index of rank $i$. Move that date forward one step exactly when
$a_i\mid h$.

These moves preserve strict order. At a moved site the fractional part is
at least $1-k/P>1/2$, and $U/P>3/2$, so the next gap before moving is at
least two, including the next block boundary. The first date has rank
$P-1$ and stays fixed. A repetition count $c>1$ would divide $d$,
requiring translation by $d/c$ blocks to preserve every offset list. In
each block the ordered positions are unique, so all $a_i$ would divide
$d/c$, impossible. Thus this is a primitive word of totals
$p=dP,\ S=dU=\lceil p\theta\rceil$.

Initially $E_{hP+j}=-(Uj\bmod P)$. A move increases it by $P$. Some
rank-zero sites stay fixed, so $\min E=1-P$. With $G_P=1+\cdots+Z^{P-1}$
the new polynomial is
$$
 B(Z)=d G_P(Z)+(Z^P-1)\sum_{i<k}(d/a_i)Z^i
  =G_P(Z)\underbrace{\left(d+(Z-1)\sum_{i<k}(d/a_i)Z^i\right)}_{R(Z)}.
$$
In ascending degree the coefficients in parentheses are successive
differences in the list $d,d/a_0,\ldots,d/a_{k-1},0$. They are positive.
The constant $d-d/a_0$ is at least the sum $d/a_0$ of the others. A unit-modulus zero in
the equality case would require both $Z$ and $Z^2$ to be negative real
since $k\ge2$, impossible. Thus $r=k,\ W=P-1+k$. The nonconstant block
indicators are the multiples of $a_i$ and their complements, with disjoint
ranks before and after moving. Their Fourier supports outside the identity
are exactly the nonidentity $a_i$-th roots by the geometric series. These
sets are disjoint across $i$, proving that the displayed $\Lambda$ counts
the active phases.

**Exact cancellation.** We have
$$
 \boxed{\quad \gcd(D,N)= Z_*\,g(R),\qquad Q_w=V\,M/g(R).\quad}  \tag{18}
$$
To see this, $L_a$ is the product of the homogeneous cyclotomics for
nonidentity orders dividing $a$. The orders for the different $a_i$'s are
disjoint, so $Z_*$ is the integral homogeneous product for the remaining
orders greater than one. Its dehomogenization at 1 is $d/\prod_i a_i=1$ by
the geometric sums. Thus $Z_*$ is a power of $Y$ modulo $M$ and is prime
to $M$. The $L_{a_i}$ are pairwise coprime as integers. A common prime
would make $X/Y$ an $a_i$-th and $a_j$-th root, hence 1. The two sums
would then force the prime to divide both $a_i$ and $a_j$.

Let $N_b=\sum_{j<P}2^{b_j}3^{P-1-j}$, $n_i=2^{b_{j_i}}3^{P-1-j_i}$. Each
move doubles a summand, adding its old value. Summation over all blocks
and over multiples of $a_i$ gives
$$
 N=Z_*\left(N_bV+\sum_{i<k} n_iY^{a_i-1}\frac{V}{L_{a_i}}\right).
$$
In fact the sum of $X^hY^{d-1-h}$ over these multiples is
$Y^{a_i-1}(X^d-Y^d)/(X^{a_i}-Y^{a_i})$. The parenthesis is prime to each
$L_{a_i}$, by reducing modulo it and retaining just the $i$-th summand,
whose factors are all units. Since $D=Z_*MV$, cancel $Z_*$ first. Its
coprimality with $M$ and (5) give (18), including any overlaps among other
integer factors. In particular $Q_w\ge V>1$.

Because $(X/Y)^d<2$, each $L_a$ here is between $aY^{a-1}$ and
$2aY^{a-1}$. Appendix A gives $\log_2 M=\theta P+O(1+\log_2 P)$. The lower
bound $U-P\theta>2^{-800}P^{-45/4}$ from the same appendix gives
$d<2^{800}P^{45/4}$. Since $k\le\log_2 d=O(\log_2 P)$, (8) with the approximation of L16167 §6 at
$J=\lceil\sqrt P\rceil$ gives $\log_2 g(R)=O(\sqrt P\log_2 p)$ as
$P\to\infty$. Summing the estimates for $L_{a_i}$ gives
$\log_2 V=\theta P(\Lambda-1)+\log_2 d+O(k)$. Thus
$$
 \log_2 Q_w=\theta P\Lambda+O(\sqrt P\log_2 p),\qquad
 \log_2 D=\theta p+O(1+\log_2 P).                                  \tag{19}
$$
For the second equality use $D\ge MY^{d-1}$ and $D<Y^d$. Since $k<P/2$,
the arc identity of L16167 §6 (valid for positive rational returns by
multiplication) gives $H\le W/P+\eta<5/2$. Here $\eta=S-p\theta<1$ and $H$ is the binary logarithm of
the ratio of largest to smallest rational odd label. A repetition of the orbit would repeat the gap list, so the
rational return is primitive as well.

**Choice of parameters.** There are arbitrarily large coprime pairs with
$0<U-P\theta<2/P$. Indeed $\theta$ is irrational by unique factorization.
Starting with $1/1,2/1$, successively replace the endpoint on the same
side of $\theta$ as the mediant by that mediant. The cross determinant
remains one by addition, so all fractions are reduced and the interval
width is the reciprocal product of the two denominators. Both endpoints
are replaced infinitely often since otherwise the other tends to the fixed
endpoint. At an upper replacement immediately after a lower replacement,
the current lower denominator $v$ exceeds the old upper denominator, so
the new upper denominator $P<2v$. Its distance from $\theta$ is less than
$1/(Pv)<2/P^2$. Such switches occur infinitely often.

For these pairs take the largest $k\ge2$ with
$d_k=\prod_{j=1}^k(j\,k!+1)\le P/3$, and $a_i=(i+1)k!+1$. This is defined
eventually, $k\to\infty$, and $k<P/2$. Any common prime of two factors
would divide $(j-j')k!$, hence be at most $k$, yet each factor is one
modulo every prime at most $k$. The ceiling hypothesis follows from
$d_k\le P/3$. Also $\ln d_k=k\ln(k!)+O(k\ln k)\sim k^2\ln k$ by bounding
$\sum_{j\le k}\ln j$ between the integral of $\ln x$ from 1 to $k$ and
$k\ln k$. Thus $\ln d_{k+1}/\ln d_k\to1$ and maximality gives
$d_k=P^{1-o(1)}$. Meanwhile $\ln\Lambda=O(k\ln k)=o(\ln P)$. In (19) we
now have $P=p^{1/2+o(1)},\ \Lambda=p^{o(1)}$, so $r=p^{o(1)}$, $W/P\to 1$,
$\log_2 D=(\theta+o(1))p$ and $\log_2 Q_w=p^{1/2+o(1)}$. For the
degree-two version take $a_0=n,\ a_1=n+1$ with
$n=\lfloor\sqrt{P/4}\rfloor$, so $d\le P/3$ eventually and $\Lambda=2n$.
Equation (19) yields $\log_2 Q_w=p^{3/4+o(1)}=o(p)$.

For example, use periods $(3,4,5)$ and $P=94,U=149$. The primitive ceiling
word has $p=5640,S=8940,r=3$. The bit lengths of $D$ and $Q_w$ are 8939
and 1490 respectively. In the infinite family the mixed component explains
the loss even with a very short range. The denominator exceeds one, so
this family does not give an integer cycle. It rules out extending the
near-full denominator estimate of L16167 for coprime totals to all
primitive ceiling words.
