---
name: theory/models_computation/tao_power_rate/L15325_cycles_at_the_height_of_the_offset/_proof
desc: |
  One step of T_q sends the numerator of a word to the numerator
  of its shift. A product over the cycle bounds the least odd
  member by q. For j = floor(n/2), a first moment and a count
  of zero runs place almost all cycles between 2^n/(2 n log n)
  and n^2 2^n log n.
tags: []
sources: []
created: 2026-12-26T00:16:00Z
updated: 2026-12-26T00:16:00Z
---

# theory/models_computation/tao_power_rate/L15325_cycles_at_the_height_of_the_offset/_proof

***

For [[theory/models_computation/tao_power_rate/L15325_cycles_at_the_height_of_the_offset/_index|L15325]].
The proof uses only the definitions. On the integers
$T_q(x)=x/2$ for even $x$ and $T_q(x)=(3x+q)/2$ for odd $x$.

## 1. The cycle of a word

Let $n\ge1$, $1\le j\le n$ and $q=2^n-3^j$. Then $q$ is odd,
since $2^n$ is even and $3^j$ is odd, and
$q\equiv2^n\not\equiv0\pmod 3$. Let $\mathcal W=\mathcal W(n,j)$
be the set of words $w=(w_0,\dots,w_{n-1})$ in $\{0,1\}^n$ with
exactly $j$ letters equal to $1$, so $\#\mathcal W=\binom nj$.
For $w\in\mathcal W$ put
$$
 t_i(w)=\#\{l>i:w_l=1\},\qquad
 c_w=\sum_{i:\,w_i=1}3^{t_i(w)}2^i ,
$$
and let $\rho w=(w_1,\dots,w_{n-1},w_0)$ be the cyclic shift. A
rotation of $w$ is a word $\rho^iw$.

**Lemma 1.1.** For every $w\in\mathcal W$, $c_w$ is a positive
integer, $c_w\equiv w_0\pmod 2$ and $T_qc_w=c_{\rho w}$.

*Proof.* The sum has $j\ge1$ positive terms. The terms with
$i\ge1$ are even. The term $i=0$ occurs exactly when $w_0=1$ and
is then $3^{j-1}$, which is odd. So $c_w\equiv w_0\pmod 2$.

Let $w_0=0$. Then
$c_w/2=\sum_{i\ge1,\ w_i=1}3^{t_i(w)}2^{i-1}$. The letter $w_i$,
$i\ge1$, stands at the place $i-1$ of $\rho w$, and the letters
of $\rho w$ after it are those of $w$ after $w_i$, followed by
$w_0=0$. So the count of later ones is unchanged and
$c_w/2=c_{\rho w}$.

Let $w_0=1$. Then $t_0(w)=j-1$ and
$$
 3c_w+q=3^j+\sum_{i\ge1,\ w_i=1}3^{t_i(w)+1}2^i+2^n-3^j ,
 \qquad
 \frac{3c_w+q}2=\sum_{i\ge1,\ w_i=1}3^{t_i(w)+1}2^{i-1}+2^{n-1}.
$$
In $\rho w$ the letter $w_i$, $i\ge1$, stands at the place $i-1$
and is followed by one more letter equal to $1$, the last letter
$w_0$. That last letter stands at the place $n-1$ with no later
ones and contributes $2^{n-1}$. So the right side is
$c_{\rho w}$. $\square$

The proof does not use the sign of $q$.

**(1.2) Consequences.** By induction $T_q^ic_w=c_{\rho^iw}$ for
all $i\ge0$, and $T_q^nc_w=c_w$ since $\rho^nw=w$. The site
$T_q^ic_w$ has the parity of the first letter of $\rho^iw$, which
is $w_i$ for $i<n$. So the first $n$ sites of the orbit of $c_w$
have the parities $w_0,\dots,w_{n-1}$, and $w$ is determined by
$c_w$: the map $w\mapsto c_w$ is one-to-one on $\mathcal W$. The
cycle of $c_w$ is the set of $c_v$ for the rotations $v$ of $w$.
Its length is the number of distinct rotations of $w$. Two words
give the same cycle exactly when one is a rotation of the other.
A rotation class has at most $n$ words, so $T_q$ has at least
$\binom nj/n$ cycles of this kind, all of positive integers.

**(1.3) Reflection.** $T_{-q}(-x)=-T_q(x)$ for every integer
$x$: both sides are $-x/2$ for even $x$ and $-(3x+q)/2$ for odd
$x$. So the sets $\{-c_v\}$ are cycles of $T_{-q}$.

## 2. The least odd member

**Lemma 2.1.** Let $2j\le n$. Then $q>0$, and for every
$w\in\mathcal W$ the cycle of $c_w$ has an odd member that is at
most $q$.

*Proof.* $2^n\ge4^j>3^j$. Put $x_i=c_{\rho^iw}$ for
$0\le i\le n$, so $x_n=x_0$ and all $x_i$ are positive. Then
$\prod_{i<n}x_{i+1}/x_i=1$. The ratio is $1/2$ when $x_i$ is even
and $(3x_i+q)/(2x_i)$ when $x_i$ is odd, and exactly $j$ of the
$x_i$ with $i<n$ are odd. Hence
$$
 \prod_{i<n,\ x_i\ {\rm odd}}\Bigl(3+\frac q{x_i}\Bigr)=2^n .
$$
If every odd $x_i$ exceeded $q$, each of the $j$ factors would be
less than $4$ and the product less than $4^j\le2^n$. $\square$

**(2.2)** Let $2j\le n$. The least member $y$ of a cycle
satisfies $T_q^iy\ge y$ for all $i\ge0$, distinct cycles have
distinct least members, and by Lemma 2.1 the least member is at
most $q$. With (1.2),
$$
 \#\{1\le y\le q:\ T_q^iy\ge y\text{ for all }i\ge0\}
 \ge\frac1n\binom nj .
$$

## 3. Three counts of words

**Lemma 3.1.** Let $2j\le n+1$. Then
$\sum_{w\in\mathcal W}c_w\le\binom njj2^{n-1}$. Hence for every
real $\lambda>0$ at most $\binom njj/(2\lambda)$ words
$w\in\mathcal W$ have $c_w>\lambda2^n$.

*Proof.* Fix $i<n$. For $w$ with $w_i=1$ expand
$3^{t_i(w)}=(1+2)^{t_i(w)}$ as the sum of $2^{\#U}$ over the
subsets $U$ of $\{l>i:w_l=1\}$. Exchanging the sums,
$$
 \sum_{w\in\mathcal W:\,w_i=1}3^{t_i(w)}
 =\sum_{U\subseteq\{i+1,\dots,n-1\}}2^{\#U}\,
 \#\{w\in\mathcal W:w_i=1,\ w_l=1\text{ for }l\in U\}
 =\sum_{u\ge0}\binom{n-1-i}u2^u\binom{n-1-u}{j-1-u}.
$$
Now
$$
 \binom{n-1-u}{j-1-u}=\binom nj\prod_{v=0}^u\frac{j-v}{n-v}
 \le\binom nj\,\frac jn\,2^{-u},
$$
because $(j-v)/(n-v)\le1/2$ for $v\ge1$ when $2j\le n+1$. So the
sum is at most $\binom nj(j/n)\sum_u\binom{n-1-i}u
=\binom nj(j/n)2^{n-1-i}$. Multiplying by $2^i$ and summing over
the $n$ values of $i$ gives the first claim. The second is
Markov's inequality. $\square$

**Lemma 3.2.** Let $1\le r\le n$ and fix $r$ places. The words of
$\mathcal W$ with the letter $0$ at each of these places number
$\binom{n-r}j\le\binom nj((n-j)/n)^r$.

*Proof.* The count is clear, and it is $0$ when $r>n-j$.
Otherwise
$\binom{n-r}j/\binom nj=\prod_{v<r}(n-j-v)/(n-v)$, and each
factor is at most $(n-j)/n$. $\square$

**Lemma 3.3.** For $n\ge1$,
$\binom n{\lfloor n/2\rfloor}\ge2^n/(2\sqrt n)$ and
$\binom n{\lfloor n/2\rfloor}\ge2^n/(n+1)$.

*Proof.* The second bound holds because the central coefficient
is the largest of $n+1$ coefficients with sum $2^n$. For the
first, $\binom{2m}m\ge4^m/(2\sqrt m)$ for $m\ge1$ by induction:
it is an equality at $m=1$, and the ratio
$\binom{2m+2}{m+1}/\binom{2m}m=2(2m+1)/(m+1)$ is at least
$4\sqrt{m/(m+1)}$, since $(2m+1)^2\ge4m(m+1)$. For $n=2m$ this
gives $2^n/\sqrt{2n}$. For $n=2m+1$,
$\binom nm=\tfrac12\binom{2m+2}{m+1}\ge2^n/\sqrt{2(n+1)}$, and
$2(n+1)\le4n$. $\square$

## 4. Heights at $j=\lfloor n/2\rfloor$

Let $n\ge5$, $j=\lfloor n/2\rfloor$ and $q=2^n-3^j$. Then
$3^j\le3^{n/2}\le2^{n-1}$, because $(2/\sqrt3)^n\ge2$ for
$n\ge5$. So
$$
 2^{n-1}\le q<2^n .
$$

**(4.1) The starts that never fall below themselves.** By (2.2)
and Lemma 3.3,
$$
 \#\{1\le y\le q:\ T_q^iy\ge y\text{ for all }i\ge0\}
 \ge\frac1n\binom nj\ge\frac{2^n}{2n^{3/2}}>\frac q{2n^{3/2}} .
$$

**Lemma 4.2.** Let $\omega$ be real with $1\le\omega\le n$. Let
$\mathcal G$ be the set of words $w\in\mathcal W$ such that every
rotation $v$ of $w$ has
$$
 \frac{2^n}{2n\omega}\le c_v\le\omega n^22^n .
$$
Then $\#\mathcal G\ge(1-3/\omega)\binom nj$, and at least
$(1-3/\omega-n(n+1)2^{-n/2})\binom nj/n$ cycles of $T_q$ of
length exactly $n$ have all their members in this range.

*Proof.* Let $r$ be the least integer with $2^r\ge n\omega$. Then
$2^{r-1}<n\omega\le n^2$, so $r\le\lceil2\log_2n\rceil\le n$,
as $n\ge5$.

*Words with a high rotation.* Rotation permutes $\mathcal W$. By
Lemma 3.1 with $\lambda=\omega n^2$, for each $i<n$ at most
$\binom njj/(2\omega n^2)$ words have
$c_{\rho^iw}>\omega n^22^n$. So at most
$\binom njj/(2\omega n)\le\binom nj/(4\omega)$ words have a
rotation above $\omega n^22^n$.

*Words with a long run of zeros.* By Lemma 3.2, for each of the
$n$ starting places at most $\binom nj((n-j)/n)^r$ words have
$r$ cyclically consecutive letters $0$ from that place on. Since
$(n-j)/n\le(n+1)/(2n)$, the number of words with such a run is
at most
$$
 \binom njn2^{-r}\Bigl(1+\frac1n\Bigr)^r
 \le\binom nj\frac{e^{r/n}}\omega\le\binom nj\frac e\omega .
$$
Let $w$ have no such run and let $v$ be a rotation of $w$. Then
$v$ ends in at most $r-1$ letters $0$, so its last letter $1$
stands at a place $p\ge n-r$ and contributes $2^p$ to $c_v$.
Hence $c_v\ge2^{n-r}>2^n/(2n\omega)$.

The words outside both exceptional sets lie in $\mathcal G$, and
$1/4+e<3$. This proves the first claim.

*Short cycles.* A word with fewer than $n$ distinct rotations is
fixed by $\rho^p$ for a proper divisor $p$ of $n$, so it is
$n/p$ copies of a word of length $p\le n/2$. There are at most
$n2^{n/2}$ such words, which by Lemma 3.3 is at most
$n(n+1)2^{-n/2}\binom nj$. The set $\mathcal G$ is closed under
rotation. Its words with $n$ distinct rotations number at least
$(1-3/\omega-n(n+1)2^{-n/2})\binom nj$, and by (1.2) they fall
into cycles of length exactly $n$, with $n$ words each.
$\square$

**(4.3) Many orbits in a short range.** Let $n\ge6$ and take
$\omega=6$ in Lemma 4.2. Put $X=6n^22^n$ and $m=2^n/(12n)$. The
numbers $c_w$, $w\in\mathcal G$, are distinct integers in
$[m,X]$ whose whole orbits stay in $[m,X]$. By Lemmas 4.2 and
3.3 there are at least
$$
 \frac12\binom nj\ge\frac{2^n}{4\sqrt n}=\frac X{24n^{5/2}}
$$
of them. Here $X\le12n^2q$, $m>q/(12n)$ and $n\le1+\log_2q$.

## 5. What this forces on bounds that are uniform in the offset

Write $q_n=2^n-3^{\lfloor n/2\rfloor}$ for $n\ge6$. In each
statement below the hypothesis is assumed for every odd $q$ prime
to $3$, or only for the $q_n$.

**Proposition 5.1.** Let $C,A,g'>0$. Suppose that for all
$X,m\ge1$,
$$
 \#\{x\in\mathbb Z:1\le|x|\le X,\ |T_q^ix|\ge m
 \text{ for all }i\ge0\}\le CX\Bigl(\frac{|q|^A}m\Bigr)^{g'} .
$$
Then $A\ge1$.

*Proof.* Take $q=q_n$ and $X,m$ as in (4.3). The left side is at
least $X/(24n^{5/2})$. Since $2^n>q$, the right side is at most
$CX(12n\,q^{A-1})^{g'}$. So
$q^{(A-1)g'}\ge(24C)^{-1}(12n)^{-g'}n^{-5/2}$. If $A<1$ the left
side is at most $2^{-(n-1)(1-A)g'}$, which is smaller than the
right side for large $n$. $\square$

**Proposition 5.2.** Let $C,A>0$ and $0<g'<1$. Suppose that for
all $M\ge|q|^A$,
$$
 \#\{1\le y\le M:\ T_q^iy\ge y\text{ for all }i\ge0\}\le CM^{1-g'} .
$$
Then $A\ge1/(1-g')$.

*Proof.* Take $q=q_n$ and $M=\max(q^A,q)$. The count is
nondecreasing in $M$, so by (4.1) it is at least
$q/(2n^{3/2})$. Hence
$q\le2Cn^{3/2}\max(q^A,q)^{1-g'}$. Since $q\ge2^{n-1}$ and the
factor $n^{3/2}$ is polynomial in $n$, this fails for large $n$
unless $A(1-g')\ge1$. $\square$

**Proposition 5.3.** Let $C,A,g'>0$. Suppose that for all
$M\ge1$ the count of Proposition 5.2 is at most
$CM(|q|^A/M)^{g'}$. Then $A\ge1$.

*Proof.* At $q=q_n$ and $M=q$, (4.1) gives
$q/(2n^{3/2})\le Cq\,q^{(A-1)g'}$, which fails for large $n$ if
$A<1$. $\square$

The lower bounds (2.2) and (4.1) count cycles. So Propositions
5.2 and 5.3 hold with the number of cycles of $T_q$ that have a
member in $[1,M]$ in place of the count of starts.

## 6. Other types and negative offsets

**Negative offsets by reflection.** By (1.3), $T_{-q_n}$ has the
cycles $\{-c_v\}$ of negative integers. The count in Proposition
5.1 runs over starts of both signs, so that proposition also
holds when its hypothesis is assumed only for the offsets
$-q_n$. The same holds for a bound on the number of cycles with a
nonzero member in $[-M,M]$.

**Types with $3^j>2^n$.** Here $q<0$ and Lemma 1.1 still gives
$\binom nj/n$ cycles of positive integers. Lemma 2.1 and Section
4 do not apply: the ratio $j/n$ exceeds $\log2/\log3$, while
Lemmas 2.1 and 3.1 need $2j\le n$ and $2j\le n+1$, and
$|q|=3^j-2^n$ can be much smaller than $3^j$. No statement about
heights is proved here for the positive starts of a negative
offset.

**Other ratios.** For every type with $2j\le n$, (2.2) gives
$\binom nj/n$ cycles with least member at most $q<2^n$. The
coefficient $\binom nj$ is largest at $j=\lfloor n/2\rfloor$,
where the count is within the factor $2n^{3/2}$ of the trivial
bound $q$. So no other ratio gives a stronger statement of the
kind (4.1), up to that factor, and Propositions 5.1 to 5.3 use
only that the count is $q^{1-o(1)}$.
