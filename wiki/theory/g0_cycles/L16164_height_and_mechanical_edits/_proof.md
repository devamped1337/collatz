---
name: theory/g0_cycles/L16164_height_and_mechanical_edits/_proof
desc: |
  Use both directions of parity separation to count factors and odd
  endpoints. Bound the width and frequency of lifted heights by coding
  the incoming words. A symmetric integral and finite continued
  fractions supply the required block lengths.
tags: []
sources: []
created: 2026-12-27T10:44:58Z
updated: 2026-12-27T10:47:00Z
---

# theory/g0_cycles/L16164_height_and_mechanical_edits/_proof

***

For [[theory/g0_cycles/L16164_height_and_mechanical_edits/_index|L16164]] we first
consider nonconstant positive rational returns with odd denominator. A primitive word is
a binary word that is not a proper power. A necklace identifies
rotations. All period statements use primitive words unless powers
are explicitly allowed.

Let $S$ count shortcut steps and $p$ count odd departures in a least lap. Write
$\lg=\log_2$, $\lambda=\lg3$, $s=S/p$, $\eta=S-p\lambda$, $\Lambda=\eta\ln2$,
$\delta=2^\eta-1$, $D=2^S-3^p$. A ceiling date has $0<\eta<1$. For the odd positions
$A_j$ in chronological order, extend $A_{j+p}=A_j+S$ and put
$$
 H_j^o=sj-A_j-\min_{0\le k<p}(sk-A_k).
$$
Write $m=\gcd(S,p)$, $S=ma$, $p=mn$, $X=p2^S/(3D)$ and let
$d_r$ be the number of mismatches with the cyclic shift by $r$.

## 1. The exact equations and tests of the hypotheses

The shortcut is $T(x)=x/2$ on evens and $(3x+1)/2$ on odds. Odd-denominator rationals
use numerator parity in lowest terms. For an odd-to-odd path on labels $z_i/r$ with
gaps $g_i$, put $A_j=\sum_{i<j}g_i$ and
$$
 N_g(e)=\sum_{j<p}2^{A_j}3^{p-1-j}e_j,\qquad
 e_i=2^{g_i}z_{i+1}-3z_i-r.
$$
Successive substitution gives
$$
 2^S z_p-3^p z_0-rN_g(1)=N_g(e).
$$
Test the local errors individually, exact odd valuations, positivity, closure, $D>0$
and reduced denominator one for the integer problem. Set aside the odd fixed point 1.
On $2^{g_i}z_{i+1}=b z_i+c_i r$ the error is $(b-3)z_i+(c_i-1)r$. A word
from an edited map can still be tested on its own formal native solution.

| Control | Exact separation and scope |
|---|---|
| $3x-1$ at 1, 5, 17 | Errors $-2$, gaps $1,12,1112114$, $D=-1,-1,-139$. Formal denominator one gives negative native labels. |
| $3x+5$ at 1, 19, 23, 187, 347 | Errors 4. Formal native denominators all five. The first three have $D=5$, the last two have $D=5077565$. Dividing the states by five gives genuine rational returns. |
| $3x+7$ at 5, 7 | Errors 6 survive the mod-six match. The native denominators are 7 and 1. At 7 the formal word is the native fixed word at a different label. |
| $1/17,19/5$ | Errors zero, gaps $25,113$, denominators 17 and 5. The first is outside the ceiling. The second is included in the rational ceiling count. |
| $5x+1$ at 1, 13, 17 | Errors $2z_i$, formal denominators 23, 101, 101. The 512 odd steps from seven are an open prefix only. The drift and tilt for three cannot be applied to the actual law. |
| 445 | Native gap three gives 167. The 17-gap laps through 167, 83, 41 use one changed edge each, with errors $-2,-8,-24$. For the first use $167\to125$ at gap two, for the others change the departure from 445 at gap four or five. Each has formal denominator 5077565. |
| $T_M$ | At $M=10^{12}+3$ the fixed trap has gap one, error $-M-1$, $D=-1$. Agreement at 27 and below a high cutoff gives no law at the trap. |
| Congruence and signed edits | The chains have an endpoint term, repeated edits and no lap permutation. Neither the minimum argument nor any cyclic word or date count applies to them. |

Here $N_g(1)$ uses the all-ones vector. The strings in the table
give successive gap sizes. The modified branches use the indicated
odd numerator followed by division by two, with even steps unchanged.
The trap fixes $M$ instead of applying the odd branch there.

For the congruence edit, allow zero in the following parity calculation.
If $J_t(x)$ counts odd departures before $t$, then
$$
 T^t(x+2^t u)=T^t(x)+3^{J_t(x)}u
$$
for nonnegative integers. Indeed the parity prefixes agree, and the differences
propagate by the successive linear parts. Each binary prefix gives exactly one residue
modulo $2^t$. Inductively the two lifts have opposite parities after $t$ steps since
the slope is odd.

For the congruence chain take $k\ge0$ integral, $Q=2^k w$, $w$ positive odd divisible by three.
Ready means $x+1$ divisible by $2^{k+1}$. On a ready odd unit use the ready member of
$T(x),T(x)+Q$. Exactly one works since $T(x)+1=3(x+1)/2$. The chain stays among units
modulo three and grows at least by $3/2$. It needs infinitely many edits, since
otherwise the finite two-adic order of $x+1$ would decrease forever. At an unready odd
unit one can link to this chain using $T(x)+jQ$ for $0\le j<2^{k+1}$. After $k$
native steps these candidates vary with odd slope $3^J w$ by the parity identity
above, so exactly one reaches readiness. The signed version chooses the odd member of
$T(x),T(x)-1$ starting at 5. It preserves units and grows at least by $4/3$ for
$x\ge5$. This tests the escaping paths, without using any density claim about the
surrounding maps.

These controls distinguish a change of law from loss of positivity,
integrality or closure. In particular a formal word with a positive
native solution must use that solution's own reduced denominator.
The two edited chains give no closing identity. The integer exclusions
require every native equation and all the other integer hypotheses.

## 2. Exact returns and local observations

Let $w_i$ be the periodic binary shortcut word and $j_i$ its count of ones before $i$,
with $j_{i+S}=j_i+p$. At every date put
$$
 H_i=sj_i-i-\min_{0\le r<S}(sj_r-r),\quad W=\max H_i.
$$
A minimum precedes a one since zeros descend. Hence $H_{A_j}=H_j^o$. The notation
$H_i$ below always uses a shortcut date. A one increases height by $s-1$, a zero
decreases it by one.

A positive lap has $p>0$ because repeated halving strictly decreases
a positive label. Substitution gives $D x_0=N$ with $N>0$, so $D>0$.
Conversely any binary word with $p>0$ and $D>0$ has the unique cyclic solution
$$
 x_0=N/D,\qquad N=\sum_{i:w_i=1}2^i3^{p-1-j_i},
 \qquad 2x_{i+1}=3^{w_i}x_i+w_i.
$$
Rotate to obtain all labels. Their common reduced denominator $q=D/\gcd(N,D)$ is prime
to six, since so is $D$ and both multipliers are units at its primes. Writing
$v_i=qx_i$, reduction modulo two recovers $w_i$ and all $v_i$ are units modulo three
by looking after a one and halving. In particular the odd-to-odd gaps have their exact
prescribed valuations. Thus equal rational states force equal forward tapes.
Primitivity makes all dates distinct, and different primitive necklaces have disjoint
states. Exact clearing by a positive integer $c$ means $q\mid c$, so $q$ can be replaced
by $c$ in upper bounds on label size.

With $Z=\sum_{w_i=1}2^{-H_i}$, substitution at the cut $i$ gives
$$
 x_i=\frac{2^{H_i}}{3\delta}\sum_{0\le r<S:w_{i+r}=1}
 2^{-H_{i+r}}2^{(\eta/p)(j_{i+r}-j_i)} ,
 \qquad \frac1{3\delta}\le x_i\le X2^{H_i}.                 \tag{1}
$$
Indeed $r-\lambda(j_{i+r}-j_i)=H_i-H_{i+r}+(\eta/p)(j_{i+r}-j_i)$ and
$1\le Z\le p$. For $0<\eta<1$, $X=p(1+\delta)/(3\delta)<p/\Lambda$.
Multiplying the step ratios gives
$$
 \Lambda=\sum_{w_i=1}\ln(1+q/(3v_i)).
                                                               \tag{2}
$$
The same product calculation on any positive integer lap gives $D>0$ and $S\le2p$
since odd steps at most double and even steps halve. There is at least one odd step
since a lap of halvings alone strictly decreases.

On a fixed grid $q$, two common blocks of $b$ bits with $J$ ones transport the difference of their labels
by $3^J/2^b$. Thus the initial difference is divisible by $2^b$, the final one by
$3^J$. In particular, for
$$
 b=y+\lceil W\rceil,\qquad y=\max(0,\lceil\lg(qX)\rceil)
$$
the $S$ length-$b$ factors are all distinct, since positive labels are at most $2^b$.
Here $W>0$ since $s>1$. With $P_w(b)$ counting distinct cyclic factors, this yields
$$
 P_w(b)=S,\qquad S\le b\,d_r\quad (0<r<S).                    \tag{3}
$$
Each of the $S$ windows must see a mismatch with its shift and each mismatch is seen
$b$ times counting multiplicity. In the other direction, any set of odd endpoints with
$v_i\le3^k$ has distinct preceding $k$-gap words. Their total bit lengths need not be
specified in advance. Equal gap words have equal total length and
exactly $k$ ones, so the difference of ending labels is a multiple
of $3^k$ of smaller absolute value. This forces identical endpoints.

We use a flip to mean a cyclic exchange of adjacent unlike letters. A flip $10\to01$
starting at date $i$ away from the seam lowers the intermediate raw height by $s$ and
changes $N$ by $2^i3^{p-1-j_i}$. This changes its residue by a unit at every prime of
$D$. At every cut other than the intermediate one the same formula after rotation
makes the real return increase. The difference has exactly the indicated outgoing
two-adic and incoming three-adic orders since $D$ is prime to six. At a common
clearing, the dates $i+\lfloor\lg(cx_i)\rfloor$ at those cuts cannot decrease.
Individual dates can stay fixed.

## 3. Mechanical words, edits and the cost of adjacent exchanges

Use the lower mechanical word
$$
 u_i=\lfloor(i+1)p/S+\phi\rfloor-\lfloor ip/S+\phi\rfloor
$$
or the ceiling version. For rational slope these are rotations of the same word.
Indeed the phases form a grid of $a=S/\gcd(S,p)$ points and each coding is constant
between consecutive grid breakpoints, with ties taken from one side. The $a$ phase
translates are obtained by rotating. The word repeats $m=\gcd(S,p)$ times and its base
is primitive by coprimality. The same breakpoint argument at length $b$ gives
$P_u(b)\le b+1$, and telescoping gives $W_u<s$.

**Exact denominator.** For the base $a/n$, moving phase forward by $1/a$ raises just
one of the $a$ prefix floors per lap, hence swaps two adjacent letters, possibly at
the seam. The new word is a rotation by $n^{-1}\bmod a$. Choose the seam outside
the pair, including for $a=2$ where the two letters themselves form the linear word.
The numerators differ by a unit modulo $2^a-3^n$ and have the same gcd with it by
rotation. That gcd is one. Powers have the same reduced denominator by uniqueness of
the return. The only positive integer base has $2^a-3^n=1$ and is $(2,1)$. Indeed
$a\ge3$ would give $3^n\equiv7\bmod8$, impossible. These finite rational words are the
Christoffel case.

**Quantitative cost.** Let $d$ be any number of nonmatches in a unit insertion,
deletion and substitution alignment with a mechanical reference, and $K$ any number of
cyclic adjacent exchanges realizing the word from such a reference. Independent
rotations are allowed. Then
$$
\begin{aligned}
 S&\le (1+d)\big(y+\lceil s(1+d/2)\rceil\big)+1,\\
 S&\le (1+2K)\big(y+\lceil s(1+\sqrt{2K})\rceil\big)+1.
\end{aligned}
\tag{4}
$$
For the first assertion keep the current height fixed on blanks. The difference
changes only on nonmatches by at most $s$. Its net change is zero, so its oscillation
is at most $sd/2$. Consequently $W\le s(1+d/2)$. At most $bd$ length-$b$ windows
in the target meet a nonmatch, counting a blank between letters when the window spans
that boundary. All others belong to the reference language. This works also across the
seam by repeating the alignment. Apply (3).

For exchanges, at each boundary let $e_i$ count the signed changes in units of $s$ to
the raw height, allowing a common additive constant to reset the seam. Then
$\sum|e_i|\le K$ and $|e_{i+1}-e_i|=|w_i-u_i|\le1$. Translate toward zero if the
range misses zero. For range $[-l,r]$ with $l,r\ge0$, visiting both extrema and
returning costs at least $l^2+r^2$ in absolute sum. Each intermediate positive and
negative level is traversed twice and each extreme once. Thus the range length is at
most $\sqrt{2K}$. At most $2K$ bits have changed, so (3) gives the second inequality.

By §6, $y=O(\lg S)$ at ceiling dates for $q$ polynomial in $S$. In (4) this
gives $d=\Omega(\sqrt S)$ and $K=\Omega(S^{2/3})$, since smaller orders along
any subsequence would give $o(S)$ on the right. At ceiling dates, (4) forces
exponential growth of $q$ in $S$ for either cost bounded by a fixed constant.

**Low factor counts.** At ceiling dates, if $W=O(\lg S)$ and $q$ is polynomial,
(3) forces $S$ distinct factors at some $b=O(\lg S)$, necessarily
$b\ge\lg S$. Even edit distance to any periodic reference of the same length
with $P(k)\le C(k+1)^C$ is $\Omega(S)$, with constants depending on $C$ and the
two growth bounds. Otherwise along a subsequence $d=o(S)$. Assign blanks to the next
target letter. At least half the length-$b$ windows have at most
$r=\lceil 2bd/S\rceil=o(b)$ nonmatches by averaging. Such a window comes from a
reference factor of length at most $b+r$ and at most $r$ exceptional columns in at
most $b+r$ positions. One can specify the two lengths, positions and one of at most
six column types per exception. The number is at most
$$
 C(b+r+1)^{C+2}\sum_{j=0}^r\binom{b+r}{j}6^j=2^{o(b)}=S^{o(1)} .
$$
For the estimate use $\sum_{j\le r}\binom Nj\le2^{N H_2(r/N)}$ for
$r\le N/2$, by summing Bernoulli probabilities at bias $r/N$ and bounding each
term's individual word probability below. Here $H_2(x)=-x\lg x-(1-x)\lg(1-x)$
with endpoint values zero. This contradicts (3).

## 4. Two all-period exclusions at odd cuts

We use three numerical facts proved in §§5 and 6 for a hypothetical nontrivial integer
cycle. It is on the ceiling, the denominator $n=p/\gcd(S,p)$ of the reduced direction
is at least 4961, and there is a positive integer $k$ with
$$
 3^k>4p/\Lambda,\qquad \lg(2(k+1))+0.271(k+1)<\lg p.          \tag{5}
$$
Rotate the minimum of $H^o$ to rank zero and put
$$
 f_j=\{sj\},\qquad L_j=\lfloor H^o_j\rfloor,\qquad
 A_j=\lfloor sj\rfloor-L_j,\qquad A_0=0.
$$
The $f_j$ form the uniform $1/n$ grid with multiplicity $m$. A $k$-gap word is
specified by the reference floor differences on the block and its $k+1$ lifts $L_j$.
The floor differences have at most $k+1$ patterns by varying the initial phase. Also
$L_{j+1}-L_j\le1$ because $s\le2$ and gaps are positive.

For the counts we use the following elementary coding inequality. If each
distinguishable object has a positive weight $P_i$ with total at most one, then
$\lg M\le M^{-1}\sum_i-\lg P_i$ for $M$ objects. This follows from
the arithmetic-geometric mean inequality, or summing $\ln x\le x-1$ at
$x=MP_i$.

**Width.** Suppose all odd heights are at most $1+\beta$, $\beta=0.27$. Then $L_j$ is
binary and free only where $f_j\le\beta$. Each odd endpoint has label below $3^k$ by
(1),(5). All $p$ preceding gap words are distinct. As a function of starting phase,
the joint pattern of floor differences and free positions has at most $2(k+1)$ values.
Indeed each translated fractional part wraps once and passes the other end of the
allowed arc once. More precisely on the ordered finite phase grid record changes at
the wrap and at the first point strictly past $\beta$ for each coordinate. This
handles coincident breakpoints. Floor differences are fixed between wraps.

Give each pattern weight $1/(2(k+1))$ and split equally among the $2^F$ lift choices
when $F$ positions are free. The mean $F$ over the $p$ starts is at most
$(k+1)(\beta+1/n)$. The coding inequality gives
$$
 \lg p\le\lg(2(k+1))+(k+1)(\beta+1/n),
$$
contradicting (5). For rational ceiling returns with this width the same coding bound
holds taking $3^k>4qp/\Lambda$. In particular, as $p\to\infty$ on the ceiling,
$n\to\infty$ because each fixed reduced direction allows only finitely many multiples.
Indeed bounded $n$ would bound $a$ too. By §6 the least such $k$
satisfies $\lambda k\le\lg q+5.65\lg p+113+\lambda$.
Substitution in the coding inequality gives
$$
 \liminf\frac{\lg q}{\lg p}\ \ge\ \frac{\lambda}{0.27}-5.65>0.22 .
$$
It suffices to consider bounded $\lg q/\lg p$ subsequences, on which the
pattern term is $O(\lg\lg p)$.

**Density of lifted positions.** Now place no width bound. Suppose at most $p/34$
ranks have $L_j>0$. Restrict to $k$-gap blocks starting and ending at zero lift. There
are $M\ge16p/17$ of them. Their endpoints have $H_j^o<1$ and hence their preceding
blocks are distinct by (1),(5). The average number $R$ of positive positions per
retained block is at most $(k+1)/32$ by incidence counting.

For a fixed support of size $R$ there are at most $4^R$ lifts. In a run of $r$
positive entries between zeros, the first rise is exactly one. On the remaining $r$
transitions the nonnegative deficits $1-(L_{i+1}-L_i)$ sum to $r+1$. There are
$\binom{2r}{r-1}\le4^r$ such lists by placing $r-1$ dividers. Multiply over runs. Give
a reference pattern weight $1/(k+1)$, encode the support by independent Bernoulli
weights of bias $1/32$ and assign each admissible lift a further factor $4^{-R}$. The
mean cost increases with the mean support size, so
$$
 \lg(16p/17)\le\lg M\le \lg(k+1)+(k+1)(H_2(1/32)+2/32)
 <\lg(k+1)+0.270(k+1).
$$
This contradicts (5). In particular the conclusion concerns the number of displaced
ranks even if the sum of their displacements is very large.

**Size of an excluded family.** At each sufficiently large coprime upper principal or
intermediate date with $0<\eta<1$, start with $A_j=\lfloor sj\rfloor$. Advance
any subset of the ranks with $0<\{sj\}\le0.27$ by one date. The preceding reference
gap is two since $s-1>0.27$, and the following gap is one since $s-1+0.27<1$
eventually. No two eligible ranks are adjacent. The changes independently swap these
gaps and preserve positivity and the height minimum. There are
$2^{\lfloor0.27p\rfloor}$ distinct marked lists, all primitive by coprimality, all
within the excluded width. The binary word encoded by every list has exactly $S-p$
cyclic runs of ones, since all gaps are one or two and exactly $S-p$ are two. Thus the
exclusions reach exponentially many words with linearly many runs. They do not require
a bounded number of rise and descent groups.

## 5. Reduced directions and continued fractions

For a nontrivial positive integer lap,
[[theory/g0_cycles/L16161_periodic_excess_clock/_index|L16161]]
gives $0<\eta<1$ and minimum greater than $2^{21}$.
By (2) and $\ln(1+z)\le z$,
$$
 \frac{1054}{665}<\lambda<\frac Sp
 <\frac{\ln3+1/(3\cdot2^{21})}{\ln2}<\frac{6809}{4296}.
$$
The outer fractions have determinant one, as certified with the logarithm intervals.
Expanding $(a,n)$ in these two columns gives positive integer coefficients by
inversion, so $n\ge665+4296=4961$.

For precision we give the continued-fraction facts used here. Apply integer part and
reciprocal remainder repeatedly. Starting with columns $(0,1),(1,0)$ form each new
column as the digit times the last plus the previous one. Consecutive determinants
have magnitude one by induction. Substitution gives the value
$(xP_i+P_{i-1})/(xQ_i+Q_{i-1})$ at a complete quotient $x$ following $P_i/Q_i$. The
signed errors $P_i-\alpha Q_i$ therefore alternate, with the previous error $-x$
times the current one, and
$$
 |P_i-\alpha Q_i|=\frac1{xQ_i+Q_{i-1}}\le\frac1{Q_{i+1}} .
$$
For an irrational the inequality is strict and $x>1$. For a finite fraction this holds
before the last column, with equality allowed. The last error is zero. The
denominators satisfy $Q_{i+2}\ge2Q_i$ once indexing begins at the initial integer
part. For an irrational and $0<b<Q_{i+1}$,
$$
 |u-\alpha b|\ge |P_i-\alpha Q_i|\quad (u\in\mathbb Z).          \tag{6}
$$
Expand $(u,b)$ in the basis of columns $i,i+1$. Its first coefficient is nonzero. If
both coefficients are nonzero they have opposite signs, so their errors add in
magnitude. This proves (6), including unreduced pairs. Irrationality of $\lambda$
follows from prime factorization. An intermediate column replaces a digit by a smaller
positive integer and stops. The determinant argument applies to its finite expansion
even when the last digit is one.

## 6. Logarithm separation and the effective block length

We prove, for integers $p\ge1$, $p\le S\le2p$,
$$
 |S\ln2-p\ln3|>2^{-111}p^{-4.65}.                            \tag{7}
$$
If $S\le3p/2$ or $S=2p$, the absolute form is at least
$p\min(\ln(9/8)/2,\ln(4/3))>p/18$ by integrating $1/x$. Otherwise put
$$
 L_1=\ln(4/3),\quad L_2=\ln(9/8),\qquad
 \Lambda=(2S-3p)L_1+(S-2p)L_2 .
$$
The coefficients have opposite signs and absolute sum at most $p$.

### An elementary clearing bound

Let $A(b)=\operatorname{lcm}(1,\ldots,b)$, $A(0)=1$. We need $A(b)\le3^b$. Put
$H=1806$, $E=\{2,3,7,43,H\}$ with reciprocal sum one. In
$V=b!/\prod_{d\in E}\lfloor b/d\rfloor!$, the contribution from a prime
power $l^j$ to the valuation at $l$ is $z-\sum_d\lfloor z/d\rfloor$ for
$z=\lfloor b/l^j\rfloor$, by counting multiples. It is nonnegative and at least
one for $1\le z<H$ due to the last fractional part. Thus
$A(b)\mid V A(\lfloor b/H\rfloor)$. The factorial arguments in the
denominator sum to $b-e$ with $0\le e\le4$. The term for these counts in the
multinomial expansion of $(\sum 1/d)^{b-e}$ is at most one, so
$V\le b^4\prod d^{b/d}$ for $b\ge1$. Inductively
$A(b)\le b^4 C_0^{b/H}$ with $C_0=3\prod d^{H/d}$. Integer tests
give $C_0\,101^H<300^H$, $10000^4<(101/100)^{10000}$ and $A(b)<3^b$ for
$1\le b\le10000$. The ratio $x^4(100/101)^x$ decreases thereafter by
differentiation. This closes induction.

### Symmetric integral

For a positive integer $r$, set $j=0$ for even $r$ and $j=1$ for odd $r$, $e=1-j$.
With $t=(x-35)^2$, $Z_0=x(70-x)=1225-t$ take
$$
 f=\frac{t(t-25)(t-49)}{Z_0^2},\qquad
 R=(25-t)^e Z_0^{j-1} f^r.
$$
Let $J_1,J_2$ integrate $R\,dx$ over $[35,40],[40,42]$ respectively. The first is
positive and the second negative. For even $r$ the factor $25-t$ changes sign at 40.
For odd $r$ the factor $f^r$ does. We first treat $\Lambda>0$. The case $\Lambda<0$
below uses only odd $r$.

Symmetry and partial fractions give a polynomial plus
$$
 \sum_{l=1}^{2r+1-j} A_l(x^{-l}+(70-x)^{-l}).
$$
To see this, subtract the negative powers at both poles, leaving a polynomial. The
polynomial part has integer coefficients by long division since the denominator has
leading coefficient a unit. Its degree is at most $2(r+e-1+j)$, in particular at most
$2r+2$. Integration of the simple pair gives $A_1 L_i$ on interval $i$, using
$\ln(x/(70-x))$.

For every $l$,
$$
 70\cdot 2^r A_l/840^{l-1}\in\mathbb Z.
$$
Here are valuation details. Put $M=2r+1-j$ and substitute $x=l_0^h u$ at primes
$l_0=2,3,5,7$ with $h=3,1,1,1$ respectively. The numerator after taking denominator
$Z_0^M$ has roots $35,30,40,28,42$ of multiplicities $2r,r+e,r+e,r,r$, up to sign. The
common valuation in the substituted coefficients is at least $7r,2r,4r,4r$
respectively by summing the truncated root valuations. In the expansion of
$(70-l_0^h u)^{-M}$ after extracting $70^{-M}$ the coefficients have nonnegative
valuation, by the geometric series and multiplication. Write $V_{l_0}$ for the listed
valuation lower bound. Comparing coefficients of $u^{M-l}$ in the expansion of
$x^M R(x)$ gives
$$
 v_{l_0}(A_l)\ge V_{l_0}-(h+v_{l_0}(70))M+hl
 \ \ge\ h(l-1)-v_{l_0}(70)-r\,1_{l_0=2}.
$$
No other prime occurs in denominators at zero. Every endpoint distance from either
pole divides 840. Integrating higher powers and the polynomial therefore shows
$$
 Q=70\cdot2^r A(2r+3),\qquad QA_1,\ Q(J_i-A_1L_i)\in\mathbb Z,
 \qquad Q<2^{12+4.2r}.
$$

For the sign and size of $A_1$ substitute $x/(70-x)=-v$ formally. Then
$$
 t=1225(1+v)^2/(1-v)^2,\qquad Z_0=-4900v/(1-v)^2,\qquad
 dx/Z_0=dv/(70v).
$$
The coefficient of $dx/x$ at zero is preserved since every other monomial differential
is a derivative with zero residue, and $dx/x=dv/v$ plus regular terms. Thus $A_1$ is
the constant coefficient of $(25-t)^e Z_0^j f^r/70$ after substitution.
For $b=0,25,49$ the polynomials $1225(1+v)^2-b(1-v)^2$ have strictly positive
coefficients. Removing the signed monomial leaves those numerator factors divided by
$(1-v)^{2(r+e+j)}$ up to a positive constant. The required ordinary coefficient has
index $2r-j\ge0$, so the sign is $(-1)^{e+j}=-1$. At $v=2591/10000$ the substituted
$1225<t<3700$, $|f|<2^{13}$. Positivity after removing the sign bounds the absolute
coefficient by evaluation of the entire absolute Laurent series there. Hence
$|A_1|<2^{6+13r}$.

On $0\le t\le49$, $|f|<2^{-7.9}$. Bisect from $[0,49]$ until each cell $[l,u]$
satisfies
$$
 \left(\frac{u\max(|l-25|,|u-25|)(49-l)}{(1225-u)^2}\right)^{10}<2^{-79}.
$$
This takes 34 leaves of depth at most seven. Since $Z_0\ge1176$, the remaining factor
of $R$ has magnitude at most one. Thus $|J_i|<2^{3-7.9r}$.

**Both signs.** For $\Lambda<0$ we need $A_1>0$. Keep $e$ unchanged and switch $j$ to
$1-j$ in the differential. All algebraic assertions above hold with the same $Q$,
since $M\le2r+1$ and the polynomial degree bound $2r+2$ still applies. The direct
bounds on the integral and residue would lose a constant factor in the case $e=j=1$.
We avoid that case by using only odd $r$ here. Then $e=j=0$, so $|A_1|<2^{-6+13r}$ and
$|J_i|<2^{-7-7.9r}$ since $5/1176<2^{-7}$.

In either case $I=(2S-3p)J_1+(S-2p)J_2>0$ and $Q(I-A_1\Lambda)$ is a positive integer.
For $\Lambda>0$ take $r=\lceil(\lg p+16)/3.7\rceil$. Then $QI<1/2$, giving
$$
 |\Lambda|>2^{-19-17.2r}>2^{-111}p^{-4.65}
$$
since $17.2/3.7<4.65$ and $19+17.2+16(17.2/3.7)<111$. For $\Lambda<0$ take the first
positive odd $r\ge(\lg p+6)/3.7$. Again $QI<1/2$ and $|\Lambda|>2^{-7-17.2r}$.
Here $7+34.4+6(17.2/3.7)<111$. This proves (7).

### Dyadic ranges for (5)

All decimal bounds are rational. Write $U=2^{6144}$. For $q=3,2$ respectively compute
lower integer bounds for $U\ln2,U\ln3$ by summing $\lfloor2U/(j q^j)\rfloor$ for
odd $1\le j<6144$. Add 3073 for upper bounds. Indeed integrating $2/(1-z^2)$ to
$1/q$ gives the odd series, whose scaled tail is at most
$2U/(6145q^{6145}(1-q^{-2}))<1$. This gives $0.693147<\ln2<0.693148$ and
$1.58496<\lambda<1.58497$.

Generate the continued fraction of $\lambda$ from the bounding quotients of these
intervals. At every step require the same integer parts, subtract them and invert the
interval. There are 1195 certified columns through the first with denominator at least
$2^{2048}$. For each column $(c,d)$ let $g>0$ be the lower bound for $U|c\ln2-d\ln3|$
obtained by subtracting intervals. The endpoints separate strictly at each column.

For $2^t\le p<2^{t+1}$, $12\le t<2048$, use the last column with
$d<2^{t+1}$. Equation (6) gives $\Lambda\ge g/U$ for the positive forms under
consideration. Take $k$ by increasing a running integer from one until
$3^k g>U2^{t+3}$. At each range the test
$$
 (2(k+1))^{1000}<2^{1000t-271(k+1)}
$$
passes. The least value of the right exponent minus the bit length on the left is 1258
at $t=12,k=19$. For $t\ge2048$ take $k=\lceil(565t+11965)/158\rceil$. Since
$\lambda>1.58$, (7) gives $3^k>4p/\Lambda$. Also $k+1<3.58t+78$. The log of twice this
affine upper bound is below 14 at 2048, with derivative below $1/1000$ thereafter.
Adding $0.271(3.58t+78)$ stays strictly below $t$ by the origin and slope checks. This
proves (5) for $p\ge4961$.

## 7. Scope of the finite checks

The logarithm intervals, dyadic tests, lcm and integral estimates
above use integer or rational comparisons. The small necklace
enumeration through $p=8$ also includes powers. For the edit
calculation on prefixes one either deletes the final letter, inserts
one or pairs the two final letters, paying one for a mismatch.
These options exhaust the last alignment column. For the exchange
test the prefix differences in the numbers of ones can be centered
by their median. This minimizes their absolute sum since any move
away from the median increases at least as many distances as it
decreases. The resulting lower cost need not come with a sequence
of exchanges.

The width estimate leaves larger widths possible. These arguments
give necessary tests on closed returns and do not exclude escape.
