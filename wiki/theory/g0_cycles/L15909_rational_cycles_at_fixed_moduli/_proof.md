---
name: theory/g0_cycles/L15909_rational_cycles_at_fixed_moduli/_proof
desc: |
  Choose the exponent residues, keep a long repeated
  block and compute the change in the full numerator.
tags: []
sources: []
created: 2026-12-27T09:20:15Z
updated: 2026-12-27T09:20:15Z
---

# theory/g0_cycles/L15909_rational_cycles_at_fixed_moduli/_proof

***

Use the notation of the [statement](_index.md). The
integer $g$ in (a) need only divide both totals.

## 1. Meeting the two congruences

Take consecutive continued fraction convergents $p'/r'$
and $p/r$ to $\alpha$. We recall the facts needed here.
The continued fraction is infinite by unique factorization.
The usual numerator and denominator recursion adds the
preceding column to a positive multiple of the current
column, so consecutive columns have determinant of
absolute value one, with alternating sign, and $r$ tends
to infinity. Substitution of the next complete quotient
$z>1$ gives $\alpha=(pz+p')/(rz+r')$. Thus
$|r\alpha-p|=1/(rz+r')<1/r$, and the preceding error
has opposite sign and $z$ times the magnitude.

For (a) choose $r>24L(L+1)$ and put $\beta=(2-\alpha)/L$.
Solve
$$
 vr-up=3-\lfloor r\beta\rfloor,\qquad r<u\le2r .
$$
The class of $u$ modulo $r$ is unique. The resulting $v$
is a positive integer, and
$$
 \frac1r<v-u\alpha+\beta
   =\frac{3+\{r\beta\}}r-u(\alpha-p/r)<\frac6r.
$$
With $k_0=Lu+1$, $S_0=Lv+2$, this gives
$$
 L^2<k_0(S_0-\alpha k_0)<12L(L+1).
$$
Indeed $Lr<k_0\le2Lr+1$. Set $(k,S)=g(k_0,S_0)$.
Multiplication preserves the prescribed classes and
multiplies the middle quantity by $g^2$. Keep only
$k>288$ and $0<\delta=S-\alpha k<1/2$, which hold
eventually.

For (b) take $p/r<\alpha<p'/r'$ with $r>r'$. Solve
$$
 a(r,p)+b(r',p')\equiv(1,2)\pmod L .
$$
The determinant permits unique classes $a,b$ modulo $L$
and no prime dividing $L$ divides both. Take $L\le a<2L$.
Choose $b$ in the specified class with $4L\le b<4L+La$
and $\gcd(a,b)=1$. Indeed for each prime dividing $a$
but not $L$ require $b\equiv1$ modulo that prime. The
combined modulus divides $La$. In particular $b<4L^2$.
Use $(k,S)=a(r,p)+b(r',p')$ now as an exact identity.
The determinant gives $\gcd(k,S)=1$. Write
$e=r\alpha-p$ and $e'=p'-r'\alpha$. We have $0<e<e'$
and $re'+r'e=1$, whence
$$
 \frac1{2r}<e'<\frac1r,\qquad
 \frac Lr<be'-ae<\frac{4L^2}r,\qquad
 Lr\le k<5L^2r.
$$
This proves the required bounds on $k\delta$. Again
keep $k>288$ and $\delta<1/2$.

For either choice, reduction of powers modulo $Q_0$
gives $D\equiv4-3\equiv1\pmod{Q_0}$. Even $S$ gives
the same residue modulo three. Also $D$ is odd, hence
prime to $6Q$. Since $0<\delta\ln2<1$,
$$
 \tfrac12\delta\ln2<1-\exp(-\delta\ln2)=D/2^S<\delta\ln2 .
$$
This completes (1). The eventual product and separation
bounds follow from $\delta<C/k$ and $S>k$.

## 2. Every rotated value

Write $s=S/k$. We have $3/2<s<8/5+1/576<5/3$
by $2^3<3^2$ and $3^5<2^8$. The first four floor gaps
are $1,2,1,2$. The edit changes these to $1,3,1,1$.
The unedited list has $S-k$ twos. The edited list has
one three and $S-k-2$ twos, proving the count and least
period. In (b) even the unedited list has least period
by coprimality, since a repeat count divides both totals.

Let $A_0=0$, $A_{j+1}=A_j+a_j$ with periodic gaps.
Relative to the floor prefixes only $A_2,A_3$ increase,
each by one, every period. Thus for either list and every
rotation, $A_{i+j}-A_i$ differs from $js$ by less than
two. For $0\le j<k$, it differs from $j\alpha$ by less
than three. Iterating the recurrence around the lap gives
$$
 N_i=\sum_{j=0}^{k-1}3^{k-1-j}2^{A_{i+j}-A_i},\qquad
 x_i=N_i/D,\qquad 2^{a_i}N_{i+1}=3N_i+D .                       \tag{5}
$$
These formulas also construct the solution. The first
summand shows $N_i$ is odd and the last shows $3\nmid N_i$.
The gcd with $D$ is invariant by (5), so
$q=D/\gcd(D,N_0)$. The exact valuation of $3x_i+1$ is
$a_i$ because $x_{i+1}$ is odd. A repeated state would
repeat the gap list at a smaller shift. Thus the sites
are distinct and clearing by either denominator gives
the claimed offset cycle.

Each summand divided by $3^{k-1}$ lies between $1/8$
and $8$. Use $3^k<2^S<2\cdot3^k$ and (1) to obtain
$$
 \frac{k^2}{48C}<x_i<\frac{16k^2}{3L^2\ln2}<2k^2 ,
$$
where $\ln2>2/3$ follows by integrating the strict
convexity bound for $1/x$ at the midpoint of $[1,2]$.

## 3. A long repeated block

At most $t+2$ cyclic windows of $t$ gaps meet either
changed gap, since their indices differ by two. On the
remaining starts, at most $t+1$ different blocks occur.
Indeed, as $w=\{is\}$ varies in $[0,1)$, the floors
$\lfloor w+js\rfloor$ for $1\le j\le t$ have at most
$t$ breakpoints in total, with the right value at ties.
Since $k-t-2>t+1$, two such blocks coincide. Their sum
$B$ is at least $\lfloor ts\rfloor$.

Write $Y_i=qx_i$, distinct odd integers. For the two
starts $i,h$, subtraction of the iterated recurrences gives
$$
 3^t(Y_i-Y_h)=2^B(Y_{i+t}-Y_{h+t}).
$$
The right side is a multiple of $2^{B+1}$, so
$2^{B+1}\le |Y_i-Y_h|<2qk^2$. This proves (2), since
$t\ge(k-5)/2>2\log_2 k$ for $k>288$ by monotonicity
of the difference. The same argument works with no
edits. In particular $q\gg 2^{S/2}/k^2$.

## 4. A divisor that survives the edit

For $g>1$ put $U=2^{S/g}$, $V=3^{k/g}$ and
$H=(U^g-V^g)/(U-V)$. The unedited floor list consists
of $g$ copies of the base list, so grouping (5) by
copies makes its initial numerator a multiple of $H$.
The edit increases that numerator by exactly
$$
 2^3 3^{k-3}+2^4 3^{k-4}=40\cdot3^{k-4}.                        \tag{6}
$$
No prime dividing $H$ divides (6). Indeed $H\mid D$,
and besides being prime to six, $D$ is prime to five
since $2^S$ is $\pm1$ and $3^k$ is $\pm2$ modulo five.
Thus $H\mid q$. Its leading term $U^{g-1}$ gives (3)
since all other terms are positive.

Finally consider the unedited coprime totals in (b).
Choose integers $v,w$ with $kv+Sw=1$. Modulo $D$ the
unit $z=2^v3^w$ satisfies $z^k=2$ and $z^S=3$. Therefore
$$
 3^{1-k}N_0\equiv\sum_{j=0}^{k-1}z^{-(jS\bmod k)}
             =\sum_{i=0}^{k-1}z^{-i}\pmod D.
$$
Multiplication by $1-z^{-1}$ gives $1-2^{-1}$,
a unit. This proves $q=D$ in this case.

## 5. Preserving the divided step

Take the positive representatives of $x_i$ modulo
$M=\operatorname{lcm}(16,8Q)$. These are defined because
$q$ is prime to $M$. They are odd and satisfy
$3z_i+1\equiv2^{a_i}z_{i+1}\pmod M$. Since $a_i\le3$,
reduction modulo 16 gives the exact valuation, and
$2^{a_i}Q\mid M$ permits division with modulus $Q$
remaining. This proves (4).
