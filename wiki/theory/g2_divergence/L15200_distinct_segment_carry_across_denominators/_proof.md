---
name: theory/g2_divergence/L15200_distinct_segment_carry_across_denominators/_proof
desc: |
  Superpose k periodic classes of two eight-letter cells. The cycle
  of the word has J = k lcm(1,...,k) cells, a denominator dividing
  a product of k numbers 2^(8g) - 3^(5g), and every phase below a
  linear function of k. Its lap carry is J ln(256/243), and the
  binomial bound on lcm(1,...,k) gives J >= 2^(k-1).
created: 2026-12-24T23:38:08Z
updated: 2026-12-24T23:38:08Z
---

# theory/g2_divergence/L15200_distinct_segment_carry_across_denominators/_proof

***

This proves [the claim](_index.md). It uses no other claim. The remarks
of Section 9 are outside the statement; they name L6000 and L13748 to
credit an argument that Section 9 writes out in full. The two cells
and the idea of superposing periodic classes of them are those of the
[[research/g2_divergence/growth_ceiling_l984/rational_twins_and_controls|report on superposition cycles, which uses them against the rational floor]];
the index set, the bounds and the reading as a carry are derived
here, and every step is proved below.

## 0. Conventions

$T$ is the shortcut map on the rationals with odd denominator, with
the parity of the numerator: $T(x)=x/2$ at an even $x$ and
$T(x)=(3x+1)/2$ at an odd $x$. For odd $d\ge1$,
$T_d(z)=z/2$ at an even integer $z$ and $(3z+d)/2$ at an odd one.
Put $y=x+1$. An odd step is $y\mapsto 3y/2$ and an even step is
$y\mapsto(y+1)/2$. A word is a string of letters O (odd) and E
(even). Write $v$ for the 2-adic valuation on $\mathbb Q$.

**Carry of a lap.** At an odd $z$,
$$
 T_d(z)=\tfrac32\,z\Bigl(1+\frac d{3z}\Bigr),
$$
and at an even $z$, $T_d(z)=z/2$. If $z_0,\dots,z_{N-1}$ is a cycle
of $T_d$ with $K$ odd states, multiplying over one lap gives
$z_0=z_0\,(3^K/2^N)\prod_{z_i\text{ odd}}(1+d/(3z_i))$, so
$$
 \prod_{i<N,\ z_i\text{ odd}}\Bigl(1+\frac d{3z_i}\Bigr)=\frac{2^N}{3^K}.
 \tag{0.1}
$$
If the states are pairwise distinct and $z_{N-1}$ is even, the
segment $z_0,\dots,z_{N-1}$ has $L=N-1$, and its carry
$C=\sum_{i<L,\ z_i\text{ odd}}\ln(1+d/(3z_i))$ omits only the factor
of $z_{N-1}$, which is not odd. So $C=\ln(2^N/3^K)$.

## 1. The cells

Put $\lambda=243/256$ and
$$
 W_0=\mathrm{OOOOEEOE},\qquad W_1=\mathrm{OOOOEEEO}.
$$
Read in $y$, starting from $y=Y$, the values at the eight positions
of $W_0$ are
$$
 Y,\ \tfrac32Y,\ \tfrac94Y,\ \tfrac{27}8Y,\ \tfrac{81}{16}Y,\
 \tfrac{81}{32}Y+\tfrac12,\ \tfrac{81}{64}Y+\tfrac34,\
 \tfrac{243}{128}Y+\tfrac98,
$$
and the cell ends at $\tfrac{243}{256}Y+\tfrac{17}{16}$. For $W_1$
the first seven values are the same, the eighth is
$\tfrac{81}{128}Y+\tfrac78$, and the cell ends at
$\tfrac{243}{256}Y+\tfrac{21}{16}$. So the cell $W_f$ maps
$$
 Y\mapsto\lambda Y+\delta_f,\qquad
 \delta_0=\tfrac{17}{16},\quad \delta_1=\tfrac{21}{16}=\delta_0+\tfrac14.
 \tag{1.1}
$$
Each cell has five letters O and three letters E.

## 2. The word

Fix $k\ge1$ and put $J=k\operatorname{lcm}(1,\dots,k)$ and
$g_l=kl$ for $1\le l\le k$. For $0\le j<J$ let $f_j=1$ if
$j\equiv l-1\pmod{g_l}$ for some $l$, and $f_j=0$ otherwise. Each
$g_l$ divides $J$, so $f$ extends to a sequence of period $J$. The
classes are disjoint: $j\equiv l-1\pmod{kl}$ gives $j\equiv l-1
\pmod k$, and the residues $l-1$ are distinct modulo $k$. So, for
$0\le r<k$ and $t\ge0$,
$$
 f_{r+kt}=1\iff (r+1)\mid t .
 \tag{2.1}
$$
Let $w=W_{f_0}W_{f_1}\cdots W_{f_{J-1}}$, a word of $n=8J$ letters
with $K=5J$ letters O. Then $2^n/3^K=\lambda^{-J}>1$.

## 3. The cycle of the word

Let $\varphi_{\mathrm E}(x)=x/2$ and $\varphi_{\mathrm O}(x)=(3x+1)/2$
on $\mathbb Q$, and let $\Phi$ be the composition along $w$. It is
$x\mapsto(3^Kx+c)/2^n$ with an integer $c$, and $3^K\ne2^n$, so it has
the unique fixed point $x^*=c/(2^n-3^K)$, which has an odd
denominator. Put $x_0=x^*$, $x_{i+1}=\varphi_{w_i}(x_i)$ with
indices of $w$ read modulo $n$; then $x_{i+n}=x_i$.

**Every $x_i$ follows $w$.** If $v(x)<0$ then
$v(\varphi_{\mathrm E}(x))=v(x)-1$ and
$v(\varphi_{\mathrm O}(x))=v(3x+1)-1=v(x)-1$. So a value with
$v(x_i)<0$ would give $v(x_{i+n})=v(x_i)-n\ne v(x_i)$, against
$x_{i+n}=x_i$. Hence $v(x_i)\ge0$ for all $i$. If $w_i=\mathrm E$ and
$x_i$ were odd, $v(x_{i+1})=-1$; if $w_i=\mathrm O$ and $x_i$ were
even, $3x_i+1$ would be odd and again $v(x_{i+1})=-1$. Neither
happens, so the parity of $x_i$ is the letter $w_i$ and
$x_{i+1}=T(x_i)$. The orbit of $x^*$ under $T$ is a cycle of length
dividing $n$ with parity word $w$.

**The cell starts.** Let $Y_j=x_{8j}+1$. By (1.1),
$Y_{j+1}=\lambda Y_j+\delta_{f_j}$, and $Y_{j+J}=Y_j$. Two periodic
solutions of this recursion differ by a factor $\lambda^J\ne1$ per
period, so the periodic solution is unique, and it is the convergent
series
$$
 Y_j=\sum_{i\ge1}\lambda^{i-1}\delta_{f_{j-i}}
 =\frac{\delta_0}{1-\lambda}
 +\frac14\sum_{l=1}^k\frac{\lambda^{i_l(j)-1}}{1-\lambda^{g_l}},
 \tag{3.1}
$$
where $1\le i_l(j)\le g_l$ is the least $i\ge1$ with
$j-i\equiv l-1\pmod{g_l}$. The second form uses that the $i\ge1$
with $f_{j-i}=1$ from class $l$ are $i_l(j)+g_l\mathbb Z_{\ge0}$.

**Positivity.** By (3.1), $Y_j\ge\delta_0/(1-\lambda)=272/13>1$. The
maps $y\mapsto3y/2$ and $y\mapsto(y+1)/2$ send $(1,\infty)$ into
itself, so every $y_i=x_i+1$ exceeds 1 and every $x_i>0$.

## 4. The denominator

Put $D_g=2^{8g}-3^{5g}$, so $1-\lambda^g=D_g/2^{8g}$. Then
$D_1=13$, and $D_1\mid D_g$ for every $g\ge1$, since
$a-b\mid a^g-b^g$. Each $D_g$ is odd and $D_g\equiv1\pmod3$. Let
$\Lambda=\operatorname{lcm}(D_{g_1},\dots,D_{g_k})$, which is odd,
prime to 3, and divisible by 13. By (3.1),
$\Lambda Y_j\in\mathbb Z[1/2]$. Write $Y_0=u/s$ in lowest terms; $s$
is odd because $x^*$ has an odd denominator. From
$\Lambda u/s\in\mathbb Z[1/2]$ and $\gcd(u,s)=1$ we get $s\mid\Lambda$.
Let $d=s$, the reduced denominator of $x_0=Y_0-1$. Then $d$ is odd,
$3\nmid d$, and
$$
 d\le\Lambda\le\prod_{l=1}^kD_{kl}<\prod_{l=1}^k2^{8kl}
 =2^{4k^2(k+1)} .
 \tag{4.1}
$$

**All phases have denominator $d$.** Let $x=p/d$ in lowest terms with
$d$ odd and $3\nmid d$. If $p$ is even, $x/2=(p/2)/d$ in lowest
terms. If $p$ is odd, $(3x+1)/2=((3p+d)/2)/d$, and
$\gcd((3p+d)/2,d)$ divides $\gcd(3p+d,d)=\gcd(3p,d)=1$. So $T$ keeps
the reduced denominator $d$, and every $x_i$ is $z_i/d$ with
$\gcd(z_i,d)=1$. The numerators follow $T_d$: at even $z_i$,
$x_{i+1}=(z_i/2)/d$, and at odd $z_i$,
$x_{i+1}=((3z_i+d)/2)/d$. So $(z_i)$ is a cycle of $T_d$ of positive
integers prime to $d$, with the parity word $w$.

## 5. The size of the states

Since $\lambda^{i_l(j)-1}\le1$ and $1/(1-\lambda^{g})\le1/(1-\lambda)$,
(3.1) gives
$$
 Y_j\le\frac1{1-\lambda}\Bigl(\frac{17}{16}+\frac k4\Bigr)
 =\frac{16(4k+17)}{13}.
$$
By the list of Section 1, every value of $y$ inside a cell that
starts at $Y\ge1$ is at most $\tfrac{81}{16}Y$: the first five are
$(3/2)^iY$ with $i\le4$; the sixth and seventh are below
$\tfrac{81}{16}Y$ because $\tfrac{81}{32}Y+\tfrac12\le\tfrac{81}{16}Y$
and $\tfrac{81}{64}Y+\tfrac34\le\tfrac{81}{16}Y$ for $Y\ge1$; and
$\tfrac{243}{128}Y+\tfrac98$ and $\tfrac{81}{128}Y+\tfrac78$ are below
$\tfrac{81}{16}Y$ likewise. So every phase has
$x_i=y_i-1<\tfrac{81}{16}\cdot\tfrac{16(4k+17)}{13}=\tfrac{81(4k+17)}{13}$,
and every state satisfies
$$
 z_i<\frac{81(4k+17)}{13}\,d .
 \tag{5.1}
$$

## 6. The word is primitive, and the states are distinct

**Ends of long runs.** In $W_0$ and $W_1$ the positions $0$ to $3$
carry O and position 4 carries E. The letter O at position 6 of $W_0$
stands between two letters E, and the letter O at position 7 of $W_1$
is followed by position 0 of the next cell, which is O. So in the
cyclic word $w$ the positions $p$ with $w_{p-2}w_{p-1}w_pw_{p+1}
=\mathrm{OOOE}$ are exactly the positions $p\equiv3\pmod8$.

**A rotation fixing $w$ is a multiple of $n$.** Suppose
$w_{p+r}=w_p$ for all $p$. The set of positions $p\equiv3\pmod8$ is
defined by the letters, so it is carried to itself, and $r=8P$. Then
the cell $j+P$ equals the cell $j$ as a word, and $W_0\ne W_1$, so
$f_{j+P}=f_j$ for all $j$. Write $P=ka+b$ with $0\le b<k$. The shift
by $P$ is a bijection of $\mathbb Z/J$ that carries the residue class
0 modulo $k$ onto the class $b$, and the ones of $f$ in class 0 onto
the ones in class $b$. By (2.1) class $r$ holds $J/(k(r+1))$ ones per
period, so $J/k=J/(k(b+1))$ and $b=0$. Now
$P=ka$ and, by (2.1), the set of $t$ with $(r+1)\mid t$ is invariant
under $t\mapsto t+a$ for each $r<k$. So $(r+1)\mid a$ for
$1\le r+1\le k$, hence $\operatorname{lcm}(1,\dots,k)\mid a$, $J\mid P$
and $n\mid r$.

**Distinct states.** If $x_a=x_b$ with $0\le a<b<n$, then, as
$x_{i+1}=T(x_i)$ and the sequence is purely periodic, $x_{i+b-a}=x_i$
for all $i$, and the parities give $w_{p+b-a}=w_p$ for all $p$ with
$0<b-a<n$. That contradicts the last paragraph. So the $N=n=8J$
states $z_0,\dots,z_{N-1}$ are pairwise distinct, and $K=5J$ of them
are odd.

## 7. The carry

The word $w$ has letters E, so some state $z_m$ has an even
predecessor $z_{m-1}$. Renumber the cycle from $z_m$. By (0.1) and the
paragraph after it,
$$
 C=\ln\frac{2^N}{3^K}=J(8\ln2-5\ln3)=J\ln\frac{256}{243}.
$$

**A lower bound for $J$.** For a prime $p$ and $0\le j\le k$,
Legendre's formula $v_p(m!)=\sum_{i\ge1}\lfloor m/p^i\rfloor$ gives
$$
 v_p\binom kj=\sum_{i\ge1}\Bigl(\Bigl\lfloor\frac k{p^i}\Bigr\rfloor
 -\Bigl\lfloor\frac j{p^i}\Bigr\rfloor
 -\Bigl\lfloor\frac{k-j}{p^i}\Bigr\rfloor\Bigr).
$$
Each term is 0 or 1, since $\lfloor a+b\rfloor-\lfloor a\rfloor-
\lfloor b\rfloor\in\{0,1\}$, and it is 0 when $p^i>k$. So
$v_p\binom kj\le\#\{i\ge1:p^i\le k\}=v_p(\operatorname{lcm}(1,\dots,k))$,
and $\binom k{\lfloor k/2\rfloor}$ divides $\operatorname{lcm}(1,\dots,k)$.
It is the largest of the $k+1$ coefficients $\binom kj$, whose sum is
$2^k$, so it is at least $2^k/(k+1)$. Hence
$$
 J=k\operatorname{lcm}(1,\dots,k)\ge\frac{k\,2^k}{k+1}\ge2^{k-1},
 \qquad C\ge2^{k-1}\ln\frac{256}{243}.
 \tag{7.1}
$$

## 8. The consequences

**The height.** All states are positive, so by (5.1)
$H=\max(d,z_0,\dots,z_{N-1})<\tfrac{81(4k+17)}{13}d$, and by (4.1)
$$
 \ln H<B_k:=4k^2(k+1)\ln2+\ln\frac{81(4k+17)}{13}.
 \tag{8.1}
$$
Also $H\ge N\ge8$, since the $N$ states are distinct positive
integers, so $\ln H>0$.

**A cubic bound.** The certificates $e^{0.7}>2$ and $e^5>131$ give
$\ln2<0.7$ and $\ln131<5$; also $81(4k+17)/13\le131k$ for $k\ge1$,
and $\ln k<k$. So $B_k<2.8k^2(k+1)+5+k$. As
$2.8(k+1)^3-2.8k^2(k+1)=2.8(k+1)(2k+1)\ge k+5$ for $k\ge1$,
$$
 \ln H<B_k<2.8(k+1)^3,\qquad (\ln H)^{1/3}<1.41(k+1),
 \tag{8.2}
$$
using $1.41^3>2.8$.

**The bound for $k\ge19$.** With $u=13/243$,
$\ln(256/243)=\ln(1+u)\ge u-u^2/2>0.052$; also $\ln0.052>-2.96$
(as $e^{2.96}>1/0.052$) and $\ln2>0.693$ (a partial sum of
$\ln2=\sum_{j\ge1}1/(j2^j)$). By (7.1) and (8.2),
$$
 \ln C>0.693(k-1)-2.96,\qquad \tfrac13(\ln H)^{1/3}<0.47(k+1).
$$
The difference $0.693(k-1)-2.96-0.47(k+1)=0.223k-4.123$ is positive
for $k\ge19$. So $C>\exp((\ln H)^{1/3}/3)$ for every $k\ge19$.

**No polynomial bound.** For $r>0$, (7.1) and (8.2) give
$C/(\ln H)^r>0.052\cdot2^{k-1}/(2.8(k+1)^3)^r$, which tends to
infinity with $k$. If $C\le F(\ln H)$ held on all distinct segments of
all $T_d$ with $F$ a polynomial of degree $r$, then $C/(\ln H)^r$
would be bounded on these segments, because $\ln H\ge\ln8>1$ and so
$|F(\ln H)|\le A(\ln H)^r$ for a constant $A$ (take $r\ge1$). So no
such $F$ exists. $\square$

## 9. Remarks

**The carry against the odd count.** On these segments the odd count
is $K=5J$ and $C=J\ln(256/243)=K\ln(256/243)/5$. So the carry product
$e^C$ grows exponentially in the number of odd steps, for rationals.

**The even-step excess.** With $c_0=1-\log_32$ and $E_N=N-K$ even
steps, $\ln(2^N/3^K)=\ln3\,(E_N-c_0N)$. A large lap carry is a lap
whose even steps exceed the critical count $c_0N$ by much; for these
cycles the excess is $J\ln(256/243)/\ln3$.

**A trivial upper bound.** On every distinct segment of every $T_d$,
with $Y$ its largest state, the odd states are distinct odd integers
at most $Y$, and $\ln(1+u)\le u$, so
$$
 C\le\frac d3\sum_{z\le Y,\ z\text{ odd}}\frac1z
 \le\frac d3\Bigl(1+\frac{\ln Y}2\Bigr)
 \le\frac H3\Bigl(1+\frac{\ln H}2\Bigr),
$$
by $1/(2m+1)\le\int_{2m-1}^{2m+1}dt/(2t)$ for $m\ge1$. The family
above has $C<N\le H$, since $C=J\ln(256/243)$ and $N=8J$. The proof
compares only the lower bound $2^{k-1}\ln(256/243)$ for $C$ with the
upper bound (8.1) for $\ln H$, which is of order $k^3$.

**A constant for each fixed $d$.** For every odd $d\ge1$, every segment
$z_0,\dots,z_L$ of distinct states of $T_d$ has $C<40\,d(d+3)$. The
argument is that of the
[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_proof|count of small states in L6000, where the addend is 1]].
Step 1 of the proof of clause (a) of
[[theory/g1_tower/L13748_symbolic_drift_cone_certificates_slow_escape_and_irregular_h1/_proof|L13748 has the count for every fixed odd addend q, with a constant that depends on q and is not computed]]:
at most $(2+q)2^{39\ell/40}$ states of the orbits it treats, which
repeat no state, lie in $[2^{\ell-1},2^\ell)$. What follows is that
argument for a finite segment, with its last indices counted and the
constant written out; nothing in it is new. Let $k\ge1$.

- *Parity words.* The first $k$ parities of a $T_d$-orbit biject with
  the residues of its start modulo $2^k$. On a class $r$ modulo $2^j$
  with $a$ odd letters, $T_d^j(z)=(3^az+B)/2^j$ with $B$ fixed, so the
  starts $r$ and $r+2^j$ have $j$-step images that differ by the odd
  number $3^a$, and exactly one of them has each next parity.

- *Size.* If $z\le2^k$ has $a$ odd states among its first $k$, the
  part linear in $z$ contributes $3^az/2^k\le3^a$. Each odd step adds
  $d/2$, and later steps multiply it by at most $3/2$ per odd step, so
  $T_d^k(z)\le3^a+\tfrac d2\sum_{r<a}(3/2)^r=3^a+d((3/2)^a-1)
  \le(1+d)3^a$.

- *Many odd letters.* The number $E_k$ of words of length $k$ with
  $a>3k/5$ is at most $(3/2)^{-3k/5}\sum_a\binom ka(3/2)^a
  =(5/2)^k(3/2)^{-3k/5}<2^{39k/40}$, as $5^{40}<2^{55}3^{24}$. Also
  $3^{3k/5}<2^{39k/40}$, as $3^{24}<2^{39}$.

- *Count.* At most $k$ of the indices $i\le L$ have $i>L-k$. Among the
  others with $z_i\le2^k$, at most $E_k$ have more than $3k/5$ odd
  letters, since the $z_i$ are distinct in $\{1,\dots,2^k\}$. The rest
  inject into the distinct states $z_{i+k}\le(1+d)3^{3k/5}$. With
  $k\le2^{39k/40}$ (true at $k=1,2$, then by induction from
  $(k+1)/k\le3/2<2^{39/40}$, as $3^{40}<2^{79}$), adding the three
  parts gives the bound below.

$$
 \#\{i\le L:z_i\le2^k\}\le k+(1+d)3^{3k/5}+E_k\le(d+3)2^{39k/40}.
$$

The states in $[2^j,2^{j+1})$, $j\ge0$, have reciprocal sum at most
$2^{-j}(d+3)2^{39(j+1)/40}<2(d+3)2^{-j/40}$. Since
$(59/60)^{40}>1/2$, $1-2^{-1/40}>1/60$, and summing over $j$ gives
$\sum_i1/z_i<120(d+3)$. So
$C\le\tfrac d3\sum_i1/z_i<40\,d(d+3)$. The constant grows with $d$, as
the statement requires: on the family with $d>1$,
$C/(\ln d)^r\ge C/(\ln H)^r$ is unbounded for every $r>0$.

**The maps with $-d$.** For odd $d\ge1$ let $z\mapsto z/2$ at an even
$z$ and $z\mapsto(3z-d)/2$ at an odd one; $d=1$ is the map $3x-1$. On a
segment of positive states each factor $1-d/(3z)$ at an odd $z$ is
below 1, so the sum of the $\ln(1-d/(3z))$ is at most 0 and no upper
bound for it is in question. The count above holds with a smaller
constant. The bijection of parity words uses only that the addend is
odd. If the start $z\le2^k$ and its next $k$ states are positive,
then the $k$-th image is at most $3^az/2^k\le3^a$, since the subtracted
terms only lower it. So at most
$k+3^{3k/5}+E_k\le3\cdot2^{39k/40}$ states are at most $2^k$, and the
sum over the shells gives $\sum_i1/z_i<360$ on every segment of
pairwise distinct positive states, for every $d$.

**The denominator is not 1.** If $d=1$, then by (5.1) the $8J$
distinct states are positive integers below
$81(4k+17)/13\le131k$. So $8k\operatorname{lcm}(1,\dots,k)<131k$ and
$\operatorname{lcm}(1,\dots,k)\le16$, which fails for every $k\ge5$,
where the least common multiple is at least $60$. So $d>1$ for every
$k\ge5$. For $k\le4$ the evidence computes $d$ and finds $d>1$.

These arguments prove the statement for every $k$. The
[[theory/g2_divergence/L15200_distinct_segment_carry_across_denominators/evidence/_index|exact evidence]]
builds the cycles for $k\le8$, checks the certificates used above, and
tests the remarks of Section 9 on a fixed $d$ and on the maps with
$-d$ at sample parameters.
