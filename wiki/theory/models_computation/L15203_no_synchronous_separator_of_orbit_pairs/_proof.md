---
name: theory/models_computation/L15203_no_synchronous_separator_of_orbit_pairs/_proof
desc: |
  The growing branch lands exactly on c^j y from a start with
  fewer digits. A chain of such landings and a repeated automaton
  state turn a forced pair into the reverse of an orbit pair.
tags: []
sources: []
created: 2026-12-24T23:38:08Z
updated: 2026-12-24T23:38:08Z
---

# theory/models_computation/L15203_no_synchronous_separator_of_orbit_pairs/_proof

***

This page proves
[[theory/models_computation/L15203_no_synchronous_separator_of_orbit_pairs/_index|L15203]]
and uses its notation. The proof uses no other claim. The numbers
$a,b,c,d$ and the map $f$ are as in the statement. Put $e=a-d\ge1$,
$g(n)=(an+b)/d$ and
$$
 U(n)=en+b .
$$
Since $\gcd(a,d)=1$ and $\gcd(a,c)=1$, both $e$ and $c$ are prime to
$a$. For a prime $p$ write $v_p$ for the exponent of $p$.

Orbit pairs compose. If $(n,m)$ and $(m,p)$ are orbit pairs above $B$,
so is $(n,p)$, because the sources of the joined path are those of the
two paths.

## 1. Powers of $c$ near one

**Lemma 1.** There is an $s\ge1$ such that for every $N\ge s$ each
integer $u\equiv1\pmod{a^s}$ is congruent modulo $a^N$ to a power
$c^i$, $i\ge0$.

*Proof.* Let $t$ be the order of $c$ modulo $a$ if $a$ is odd, and
modulo $4a$ if $a$ is even. In the second case $c$ is odd, so the
order exists. Put $\kappa=c^t>1$. For a prime $p\mid a$ let
$e_p=v_p(a)$ and $\gamma_p=v_p(\kappa-1)$. Then $\gamma_p\ge1$, and
$\gamma_2\ge2$ if $a$ is even.

Fix $p$ and write $\gamma=\gamma_p$, $\kappa=1+p^\gamma u$ with
$p\nmid u$. We claim
$$
 v_p(\kappa^m-1)=\gamma+v_p(m)\qquad(m\ge1).
$$
If $p\nmid m$, then $\kappa^m-1=(\kappa-1)(1+\kappa+\dots+\kappa^{m-1})$
and the second factor is $\equiv m\not\equiv0\pmod p$. It remains to
see that raising to the power $p$ increases the exponent by exactly
one, which can then be repeated. For odd $p$,
$$
 \kappa^p=1+p^{\gamma+1}u+\tbinom p2p^{2\gamma}u^2+\cdots .
$$
The third term has exponent at least $2\gamma+1\ge\gamma+2$, and the
later ones at least $3\gamma\ge\gamma+2$. For $p=2$,
$\kappa^2=1+2^{\gamma+1}u+2^{2\gamma}u^2$ with
$2\gamma\ge\gamma+2$. This proves the claim.

So for $m\ge\gamma_p$ the order of $\kappa$ modulo $p^m$ is
$p^{m-\gamma_p}$. Take
$$
 s=\max_{p\mid a}\lceil\gamma_p/e_p\rceil
$$
and $N\ge s$, so that $e_pN\ge\gamma_p$ for every $p\mid a$. The orders
of $\kappa$ modulo the $p^{e_pN}$ are powers of distinct primes. By the
Chinese remainder theorem the order of $\kappa$ modulo $a^N$ is their
product $\prod_pp^{e_pN-\gamma_p}$. The residues modulo $a^N$ that are
$\equiv1\pmod{p^{\gamma_p}}$ for every $p\mid a$ form a group with the
same number of elements, and it contains the powers of $\kappa$. Hence
it consists of the powers of $\kappa$. If $u\equiv1\pmod{a^s}$, then
$u\equiv1\pmod{p^{\gamma_p}}$ for every $p$, since
$e_ps\ge\gamma_p$. $\square$

## 2. The set $Y$

Put $b_a=\prod_{p\mid a}p^{v_p(b)}$ and $b=b_ab'$. Then
$\gcd(b',a)=1$. With $s$ from Lemma 1 put
$$
 A=b_aa^s .
$$

**Lemma 2.** An integer $y\ge1$ lies in $Y$ exactly when
$A\mid U(c^jy)$ for some $j\ge0$. In particular every $n\ge1$ with
$A\mid U(n)$ lies in $Y$. The set $Y$ is a nonempty union of residue
classes modulo $A$, and $y\in Y$ implies $c^my\in Y$ for $m\ge0$.

*Proof.* If $y\in Y$, choose $N$ with $A\mid a^N$ and use the
definition of $Y$.

Conversely let $A\mid ec^{j_0}y+b$. For $p\mid a$ we have
$v_p(A)>v_p(b)$, so $v_p(ec^{j_0}y)=v_p(b)$ and $v_p(y)=v_p(b)$.
Hence $y=b_ay'$ with $\gcd(y',a)=1$ and
$$
 ec^{j_0}y'\equiv-b'\pmod{a^s}.
$$
Let $N\ge s$. All of $e,c,y',b'$ are units modulo $a^N$. The unit
$-b'(ec^{j_0}y')^{-1}$ modulo $a^N$ is $\equiv1\pmod{a^s}$, so by
Lemma 1 it is congruent to some $c^i$. Then
$ec^{j_0+i}y'\equiv-b'\pmod{a^N}$, and multiplication by $b_a$ gives
$a^N\mid b_aa^N\mid ec^{j_0+i}y+b$. For $N<s$ use the exponent found
for $s$. So $y\in Y$.

The condition $A\mid ec^jy+b$ depends on $y$ modulo $A$ only. It holds
with $j=0$ for $y\equiv-be^{-1}\pmod A$, where $e$ is invertible
because $A$ has only primes of $a$. So $Y$ is a nonempty union of
classes. If $y\in Y$ and $a^N\mid ec^jy+b$, then $j$ may be replaced
by $j+i\omega$, where $\omega$ is the order of $c$ modulo $a^N$ and
$i\ge0$. Taking $j\ge m$ shows $c^my\in Y$. $\square$

The last remark also shows that the exponent $j$ in the definition of
$Y$ can be taken arbitrarily large.

## 3. Landing on $c^jy$

For an integer $n$,
$$
 d\mid an+b\iff d\mid U(n),\qquad\text{and then}\qquad
 U(g(n))=\frac{a\,U(n)}d .
$$
The first part holds because $U(n)=an+b-dn$. For the second,
$$
 U(g(n))=\frac{e(an+b)+bd}d=\frac{ean+ab}d=\frac{a(en+b)}d .
$$

**Lemma 3.** Let $y\in Y$ and let $v\ge1$ and $C\ge0$ be integers.
There are integers $\ell\ge1$, $j\ge v$ and $x>C$ such that
$g^i(x)$ is an integer in $Y$ for $0\le i\le\ell$,
$d\mid a\,g^i(x)+b$ for $0\le i<\ell$, and
$$
 x<g(x)<\dots<g^\ell(x)=c^jy,\qquad x<c^{j-v}.
$$

*Proof.* Choose $\ell\ge1$ with $(a/d)^\ell\ge2c^vy$. By the
definition of $Y$, with an $N$ for which $b_aa^{s+\ell}\mid a^N$, there
are arbitrarily large $j$ with $b_aa^{s+\ell}\mid U(c^jy)$. Take such
a $j\ge v$ so large that also
$$
 c^{j-v}>2|b|,\qquad (d/a)^\ell c^jy>|b|+C,\qquad U(c^jy)>0 .
$$
Put
$$
 W=\frac{U(c^jy)}{a^\ell},\qquad x=\frac{d^\ell W-b}e .
$$
Then $W$ is a positive integer divisible by $A=b_aa^s$. Also $x$ is an
integer, since $a\equiv d\pmod e$ gives
$d^\ell W\equiv a^\ell W=ec^jy+b\equiv b\pmod e$. By construction
$U(x)=d^\ell W$. By induction on $i$ and the two facts above, for
$0\le i\le\ell$ the number $g^i(x)$ is an integer with
$$
 U(g^i(x))=a^id^{\ell-i}W,
$$
and $d$ divides this for $i<\ell$. For $i=\ell$ this is
$U(c^jy)$, and $U$ is injective, so $g^\ell(x)=c^jy$. For $i<\ell$ the
difference $U(g^{i+1}(x))-U(g^i(x))=a^id^{\ell-i-1}(a-d)W$ is
positive, so the values increase.

For the size, put $\theta=(d/a)^\ell\in(0,1)$. Then
$$
 x=\frac{\theta(ec^jy+b)-b}e=\theta c^jy-\frac{(1-\theta)b}e,
$$
so $|x-\theta c^jy|<|b|$. Hence $x>\theta c^jy-|b|>C$, and
$$
 x<\theta c^jy+|b|\le\tfrac12c^{j-v}+|b|<c^{j-v}.
$$
All $g^i(x)$ are therefore positive. As $A\mid W$, Lemma 2 puts each of
them in $Y$. $\square$

## 4. The chain and the forced pairs

Let $k^q=c^v=:K$ and let $\lambda(n)$ be the number of base-$K$ digits
of $n\ge1$, so $n<K^{\lambda(n)}\le Kn$.

Fix $y_0\in Y$ with $y_0>B$ and an integer $Q\ge1$. For
$l=1,\dots,Q$ apply Lemma 3 to $y=y_{l-1}$, with this $v$ and with
$C=y_{l-1}$. Call the start $y_l$ and the exponent $j_{l-1}$. Then
$y_l\in Y$ and $B<y_0<y_1<\dots<y_Q$.

*Every member reaches the previous one.* The points of the path
$y_l,g(y_l),\dots$ before its end are at least $y_l>B$ and satisfy
$d\mid an+b$. By the assumption on the growing branch,
$(y_l,c^{j_{l-1}}y_{l-1})$ is an orbit pair above $B$. By the
assumption on the descent, $(c^iy,c^{i'}y)$ is an orbit pair above $B$
for $y>B$ and $i>i'\ge0$.

*First kind.* For $0\le i<l\le Q$ the pair
$$
 (K^{\lambda(y_i)}y_{l-1},\;y_i)\qquad\qquad(\alpha_{i,l})
$$
is an orbit pair above $B$. Descend first from
$K^{\lambda(y_i)}y_{l-1}$ to $y_{l-1}$. Then follow the chain from
$y_{l-1}$ to $y_i$, if $l-1>i$.

*Second kind.* For $1\le l\le Q$ put $w_l=K^{\lambda(y_l)}y_{l-1}$.
The pair
$$
 (y_l,\;w_l)\qquad\qquad(\beta_l)
$$
is an orbit pair above $B$. Indeed $K^{\lambda(y_l)}\le c^vy_l<
c^{j_{l-1}}$ by Lemma 3, so $v\lambda(y_l)<j_{l-1}$. The orbit goes
from $y_l$ to $c^{j_{l-1}}y_{l-1}$ and then down to
$c^{v\lambda(y_l)}y_{l-1}=w_l$. Moreover
$w_l\ge K^{\lambda(y_l)}>y_l$.

*All entries lie in $E(y_0)$.* They are of the form $y_m$ or
$c^my_{l-1}$, which lie in $Y$ by Lemma 2. Each is $y_0$ or reaches
$y_0$ by an orbit pair above $B$.

## 5. Proof of part (i)

The assertion on $Y$ is Lemma 2. Let a finite automaton decide $S$ on
$E(y_0)$. Determinize and complete it, let $Q$ be its number of
states, and take the chain of Section 4 for this $Q$. Let $\pi$ be the
padding symbol, a zero or a new one.

Let $z,u\ge1$. The base-$k$ numeral of $K^{\lambda(z)}u$ consists of
$q\lambda(z)$ zeros followed by the numeral of $u$. As
$z<K^{\lambda(z)}=k^{q\lambda(z)}$, the numeral of $z$ has at most
$q\lambda(z)$ digits. So the paired word of $(K^{\lambda(z)}u,z)$
consists of

- $q\lambda(z)$ columns that hold a genuine zero of the first number,
  and a digit of $z$ or, after its end, the symbol $\pi$;
- the digits of $u$, each paired with $\pi$.

The first block depends on $z$ only. Let $\sigma(z)$ be the state after
it. The second block depends on $u$ only. Hence
$$
 \sigma(z)=\sigma(z')\implies
 \big[(K^{\lambda(z)}u,z)\text{ is accepted}\iff
 (K^{\lambda(z')}u,z')\text{ is accepted}\big]
$$
for all $u\ge1$.

Two of the $Q+1$ states $\sigma(y_0),\dots,\sigma(y_Q)$ are equal, say
$\sigma(y_i)=\sigma(y_l)$ with $i<l$. The pair $(\alpha_{i,l})$ is an
orbit pair above $B$ with both entries in $E(y_0)$, so it is in $S$
and is accepted. The implication with $u=y_{l-1}$, $z=y_i$ and
$z'=y_l$ shows that $(K^{\lambda(y_l)}y_{l-1},y_l)=(w_l,y_l)$ is
accepted. Both entries lie in $E(y_0)$, where the automaton is
correct, so $S(w_l,y_l)$. By $(\beta_l)$ the pair $(y_l,w_l)$ is an
orbit pair above $B$, so $S(y_l,w_l)$. With $z=y_l$ and $w=w_l$ we have
$w>z>y_0$, which proves (i). $\square$

## 6. Proof of parts (ii) and (iii)

*Part (ii).* By Lemma 2 there are $y_0\in Y$ with $y_0>B$, as large as
we like. If $S$ is synchronous on $\mathbb Z_{>0}$ and contains every
orbit pair above $B$, then (i) gives an orbit pair $(z,w)$ above $B$
whose reverse is in $S$. The sequence $z,w,z,w,\dots$ shows that $S$
is not well founded. If $S$ is transitive and contains $(n,f(n))$ for
$n>B$, then by induction on the number of steps it contains every
orbit pair above $B$. Transitivity applied to $S(z,w)$ and $S(w,z)$
gives $S(z,z)$, with $z\in Y$ and $z>y_0$. As $y_0$ can be arbitrarily
large, infinitely many such $z$ occur.

*Part (iii).* Let $x\in E(y_0)$. If $x\in V$, follow the orbit from $x$
to $y_0$. Its sources exceed $B$, so they lie outside $H$, and
$f(V\setminus H)\subseteq V$ puts every point of the path in $V$, also
$y_0$. This is false, so $E(y_0)\cap V=\emptyset$.

Suppose now that the descent and the branch are single steps, as
stated. Let $S$ be a transitive relation on $Y\setminus V$ that is
synchronous there and contains $(n,f(n))$ for every $n>B$ with
$n,f(n)\in Y\setminus V$. Take the chain of Section 4. The orbits used
there consist of the points $g^i(y_l)$ and $c^my_l$. All of them lie in
$Y$ by Lemmas 2 and 3. All of them reach $y_0$ or equal it, so by the
preceding paragraph none lies in $V$. Consecutive points are joined by
single steps of $f$ with source above $B$, so transitivity puts every
pair $(\alpha_{i,l})$ and $(\beta_l)$ in $S$. Section 5 uses no other
members of $S$, and all entries lie in $Y\setminus V$. It gives
$S(w_l,y_l)$ and $S(y_l,w_l)$ for some $l$, hence $S(y_l,y_l)$. So $S$
is not irreflexive. $\square$

## 7. Proof of part (iv)

Let $a\ge3$ and $b\ge2-a$ be odd and $f=T_{a,b}$. For odd $n\ge1$ the
number $an+b\ge a+b\ge2$ is even, so $f$ maps the positive integers to
themselves. Take $H=\emptyset$, $c=d=2$ and any $B\ge0$. Then $b\ne0$,
$a>2$ and $\gcd(a,4)=1$. For $y>B$ we have $f(2y)=y$ and $2y>B$. The
condition $2\mid an+b$ means that $n$ is odd, and then
$f(n)=(an+b)/2$. So both assumptions hold, by single steps. The bases
$k$ with $k^q=2^v$ are the powers of 2.

Let $a=3$. The order of 2 modulo 3 is 2 and $v_3(2^2-1)=1$, so $s=1$ in
Lemma 1. By Lemma 2 and its proof, $y\in Y$ means that $y=b_3y'$ with
$b_3=3^{v_3(b)}$, $3\nmid y'$ and $2^jy'\equiv-b'\pmod3$ for some $j$.
Since 1 and 2 are the powers of 2 modulo 3, the last condition always
holds. So $Y=\{y:v_3(y)=v_3(b)\}$. For $b=1$ this is the set of
integers prime to 3.

If $T$ is halted at 1 and $B\ge1$, then no orbit pair above $B$ has 1
among its sources, so the orbit pairs above $B$ are the same.

*The sets $Y$ named on the card.* For $a=5$ the order of 2 modulo 5 is
4 and $v_5(2^4-1)=1$, so again $s=1$, and every unit modulo 5 is a
power of 2. Hence $Y=\{y:v_5(y)=v_5(b)\}$. For $a=7$ and $b=1$ the
order of 2 modulo 7 is 3 and $v_7(2^3-1)=1$, so $s=1$ and $Y$ is given
by $5\cdot2^jy\equiv-1\pmod7$. The solutions for $j=0,1,2$ are
$y\equiv4,2,1$. $\square$

## 8. Four assumptions that are needed

The assumptions $\gcd(a,c)=1$, the descent, the growing branch and
$b\ne0$ are each needed, as the four examples below show. The bound
$d\ge2$ is not used: Sections 1 to 6 read the same for $d=1$, where
$e=a-1$ and $d\mid an+b$ always holds. The condition $\gcd(a,d)=1$
excludes no other branch. If a prime $p$ divides $a$ and $d$ but not
$b$, no $n$ satisfies $d\mid an+b$. If $p$ divides $a$, $b$ and $d$,
cancelling it changes neither $g$ nor the integers $n$ with
$d\mid an+b$. For $b=0$ the set $Y$ is empty, since
$a^N\mid(a-d)c^jy$ means $a^N\mid y$.

In each example below the relation $\succ$ is a strict order, contains
every step $(n,f(n))$ and is synchronous, in base $c$ in the first and
fourth examples and in base 2 in the others. By transitivity it contains
every orbit pair, and by irreflexivity it contains the reverse of none.
So part (ii) fails for these maps.

*Slope with a prime of $c$.* Let $a,c,d\ge2$ and $b$ be integers with
$a>d$ and $\gcd(a,d)=1$, and let some prime $p$ divide $a$ and $c$ but
not $b$. Let $B\ge0$ satisfy $(a-d)(B+1)+b>0$. We give a map with
$H=\emptyset$ that satisfies every assumption except $\gcd(a,c)=1$. Put
$$
 f(n)=\begin{cases}
  n/c&\text{if }c\mid n\text{ and }n/c>B,\\
  \min\{m>n:c\nmid m\}&\text{otherwise.}
 \end{cases}
$$
For $a=4$, $b=1$, $d=3$, $c=2$ and $B=0$ this is $n/2$ on even $n$ and
$n+2$ on odd $n$.

The number $b$ is not zero, since $p\nmid b$. The descent holds, since
$f(cy)=y$ for $y>B$. For the branch let $n>B$ with $d\mid an+b$ and put
$m=(an+b)/d$. Then $d(m-n)=(a-d)n+b>0$, so $m>n$. Also
$dm=an+b\equiv b\not\equiv0\pmod p$, so $p\nmid m$ and $c\nmid m$. The
orbit of $n$ first divides by $c$ as long as the quotient exceeds $B$. It
arrives at some $n'$ with $B<n'\le n$ to which the second rule applies.
From there it runs in increasing order through all integers above $n'$
that are not divisible by $c$. One of them is $m$, and every point of
the path exceeds $B$. So $(n,m)$ is an orbit pair above $B$.

Let $x\succ y$ if $c\mid x$ and $c\nmid y$, or both are divisible by $c$
and $x>y$, or neither is and $x<y$. This is a strict total order. The
step $n\to n/c$ goes from a multiple of $c$ to a smaller multiple or to
a number that is not a multiple. The other step ends at a number that is
not a multiple of $c$, and it starts at a multiple of $c$ or at a smaller
number that is not one. An automaton in base $c$ sees in the first column
which of the two numbers are multiples of $c$, and it keeps the outcome
of the last unequal column.

*No descent.* Let $H=\{2\}$, $f(n)=(3n+1)/2$ for odd $n$ and
$f(n)=n-2$ for even $n>2$. The growing branch is present with
$(a,b,d)=(3,1,2)$ and every $B\ge2$. The descent fails for every
$c\ge2$ at each odd $y>B$. If $c$ is even, the orbit of $cy$ has only
even members. If $c$ is odd, the orbit of $cy$ increases through odd
numbers above $y$ until it becomes even, and then stays even. Let
$x\succ y$ if $(v_2(x+1),x)$ is lexicographically larger than
$(v_2(y+1),y)$. For odd $n$ we have $f(n)+1=3(n+1)/2$, so the first
entry drops by one. For even $n>2$ it stays zero and the number drops.
The number $v_2(x+1)$ is the length of the initial run of digits 1,
low digit first. An automaton compares the two runs, and in case of
equality keeps the outcome of the last unequal column.

*No growing branch.* Let $H=\{1\}$, $f(n)=n/2$ for even $n$ and
$f(n)=(n+1)/2$ for odd $n>1$. Here $f(2y)=y$, and $>$ contains every
step.

*Branch with $b=0$.* Let $a,c,d\ge2$ be pairwise coprime integers with
$a>d$, let $b=0$ and let $B\ge0$ be any integer. We give a map with
$H=\emptyset$ that satisfies every assumption except $b\ne0$. For
$n\ge1$ let $\nu(n)$ be the largest $i$ with $c^i\mid n$.

- If $d\mid n$, put $f(n)=an/d$.
- If $d\nmid n$ and $c\mid n$, write $n=c^ia^lu$ with $i=\nu(n)\ge1$
  and $a\nmid u$. If some $r$ with $0\le r\le l$ has
  $c^{i-1}d^ra^{l-r}u>B$, take the largest such $r$ and let $f(n)$ be
  this number.
- In all other cases let $f(n)$ be the least $m>n$ divisible by neither
  $c$ nor $d$.

The form $c^ia^lu$ exists and is unique, since $a^l$ is the largest
power of $a$ that divides $n/c^i$, and $c\nmid u$ because $i=\nu(n)$ is
maximal. For $a=5$, $d=3$, $c=2$ and $B=0$ the map is $5n/3$ on
the multiples of 3, it sends $2^i5^lu$ to $2^{i-1}3^lu$ for $i\ge1$ and
$u$ prime to 30, and it sends an integer prime to 6 to the next one.

The branch is a single step. For the descent let $y>B$. Write
$y=c^id^ra^tu$, where $i=\nu(y)$ and the exponents $r$ and $t$ are the
largest possible. As $a,c,d$ are pairwise coprime, none of them divides
$u$. Put $l=r+t$. From $cy=c^{i+1}d^ra^tu$ the first rule applies $r$
times and leads to $c^{i+1}a^lu$ through increasing values. This number
is not divisible by $d$, so the second rule applies to it. It leads to
$c^id^{r'}a^{l-r'}u$ with the largest $r'\le l$ for which this exceeds
$B$. Since $y$ has this form with $r$ in place of $r'$, we have
$r'\ge r$. Then the first rule applies $r'-r$ times and leads to $y$,
again through increasing values. All sources exceed $B$, so $(cy,y)$ is
an orbit pair above $B$.

Let $x\succ y$ if $\nu(x)>\nu(y)$, or $\nu(x)=\nu(y)$ and $x<y$. This
is a strict total order, and it contains every step. The first rule
keeps $\nu$, since $d\,f(n)=an$ and $c$ is prime to $a$ and $d$, and it
increases the number. The second rule lowers $\nu$ by exactly one, since
$c\nmid u$ and $c$ is prime to $a$ and $d$. The third rule ends at a
larger number with $\nu=0$. It starts at a number with $\nu=0$ or at a
multiple of $c$. The number $\nu(x)$ is the length of the initial run
of zeros of $x$ in base $c$, low digit first. An automaton compares the
two runs, and in case of equality keeps the outcome of the last unequal
column.
