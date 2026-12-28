---
name: theory/models_computation/L15204_no_p1_certificate_of_any_size/_proof
desc: |
  Finitely many forced verdicts on one chain of integers contradict
  each other for N states. Inclusion of rows turns a certificate
  into a strict order. For T in other bases, an automatic set
  absorbs the orbits that start below the threshold.
tags: []
sources: []
created: 2026-12-24T23:38:08Z
updated: 2026-12-24T23:38:08Z
---

# theory/models_computation/L15204_no_p1_certificate_of_any_size/_proof

***

This page proves
[[theory/models_computation/L15204_no_p1_certificate_of_any_size/_index|L15204]].
Part (i) uses only the definition and Corollary 0.3 of
[[theory/models_computation/L347_automatic_certificate_kills/_index|L347]],
and the forced pairs are proved again in Section 1. Part (ii) uses
[[theory/models_computation/L15203_no_synchronous_separator_of_orbit_pairs/_index|L15203(ii) and (iv)]].
Part (iii) is proved here. Part (iv) uses part (iii) and
[[theory/models_computation/L14156_synchronous_comparisons_along_halted_orbits/_index|L14156]].

Throughout, $f$, $H$, $k$ and $N_0$ are as on the card. An orbit pair
above $B$ is a pair $(n,f^t(n))$ with $t\ge1$ and $f^i(n)>B$ for
$0\le i<t$. In a certificate the image stands first: clause (a) says
$U(f(n),n)$.

## 1. The forced pairs

**Lemma 1.** Let $U$ satisfy (a), (b) and (c) at $N_0$, and let $(z,w)$
be an orbit pair above $N_0-1$. Then $U(w,z)$ holds and $U(z,w)$ does
not.

*Proof.* Let $w=f^t(z)$, where $f^i(z)\ge N_0$ for $0\le i<t$. For
$t=1$ the first assertion is (a). For $t>1$ the pair $(f(z),w)$ is an
orbit pair above $N_0-1$ with $t-1$ steps, so $U(w,f(z))$ by induction,
and (b) with $n=z$ gives $U(w,z)$. For the second assertion suppose
$U(z,f^t(z))$. Clause (b) with $n=f^{t-1}(z)$ gives
$U(z,f^{t-1}(z))$. After $t$ such steps $U(z,z)$, against (c).
$\square$

For $f=T$ and $k=2$ this is Corollary 0.3 of L347. If a certificate of
L347 is given on nonnegative integers, its restriction to positive
integers satisfies (a), (b) and (c), and Lemma 1 applies.

If $U$ is a certificate at $N_0$, it is one at every larger threshold,
since (a) and (b) are then required for fewer $n$.

## 2. A chain for $T$

**Lemma 2.** Let $y\ge1$ be prime to 3. There are $\ell,j\ge1$ and an
integer $x$ prime to 3 with
$$
 x<T(x)<\dots<T^\ell(x)=2^jy,\qquad y<x<2^j .
$$

*Proof.* Choose $\ell\ge1$ with $(3/2)^\ell>2y$. The number 2 generates
the units modulo $3^{\ell+1}$. Indeed $v_3(4^{3^r}-1)=r+1$ for $r\ge0$,
because $u\equiv1\pmod{3^s}$, $s\ge1$, gives
$u^3-1=(u-1)(u^2+u+1)$ with $u^2+u+1=(u-1)^2+3u$ divisible by 3 and not
by 9. So 4 has order $3^\ell$ modulo $3^{\ell+1}$. The order of 2 is
even, since it is even modulo 3, so the order of 4 is half of it. The
order of 2 is therefore $2\cdot3^\ell$, the number of units. Hence some
$j\ge1$ has
$$
 2^jy\equiv-1\pmod{3^{\ell+1}} .
$$
Put $h=(2^jy+1)/3^\ell$ and $x=2^\ell h-1$. The integer $h$ is odd and
divisible by 3. By induction on $i$,
$$
 T^i(x)=3^i2^{\ell-i}h-1\qquad(0\le i\le\ell),
$$
since this number is odd for $i<\ell$ and
$(3(3^i2^{\ell-i}h-1)+1)/2=3^{i+1}2^{\ell-i-1}h-1$. The values increase,
and the last one is $2^jy$. As $3\mid h$, the number $x$ is
$\equiv-1\pmod3$. Finally $x\ge3\cdot2^\ell-1>2^\ell>(3/2)^\ell>y$, and
$$
 x<2^\ell h=(2/3)^\ell(2^jy+1)<\frac{2^jy+1}{2y}\le2^{j-1}+\tfrac12<2^j .
 \qquad\square
$$

Let $\lambda(n)$ be the number of binary digits of $n\ge1$. Fix
$N,N_0\ge1$ and an integer $y_0\ge N_0$ prime to 3. For $1\le l\le N$
let $y_l$ and $j_{l-1}$ be the numbers $x$ and $j$ of Lemma 2 for
$y=y_{l-1}$. Then $N_0\le y_0<y_1<\dots<y_N$, and
$\lambda(y_l)\le j_{l-1}$ because $y_l<2^{j_{l-1}}$. Put
$$
 w_{i,l}=2^{\lambda(y_i)}y_{l-1}\quad(0\le i<l\le N),\qquad
 w_l=2^{\lambda(y_l)}y_{l-1}\quad(1\le l\le N).
$$

- The pair $(w_{i,l},y_i)$ is an orbit pair of $T$ above $N_0-1$. The
  orbit of $w_{i,l}$ halves down to $y_{l-1}$. From $y_m$ it increases
  to $2^{j_{m-1}}y_{m-1}$ and halves down to $y_{m-1}$, for
  $m=l-1,\dots,i+1$. All sources are at least $y_0\ge N_0$.
- The pair $(y_l,w_l)$ is an orbit pair of $T$ above $N_0-1$. The orbit
  of $y_l$ increases to $2^{j_{l-1}}y_{l-1}$ and halves down to $w_l$,
  since $\lambda(y_l)\le j_{l-1}$. It has at least one step, as
  $w_l\ge2^{\lambda(y_l)}>y_l$.

So it is a forced verdict at $N_0$ to refuse $(w_{i,l},y_i)$ and to
accept $(w_l,y_l)$. These are $N(N+1)/2+N=N(N+3)/2$ verdicts.

## 3. Proof of part (i)

Suppose a complete automaton with at most $N$ states gives all these
verdicts. It reads the columns of the pair low digit first, with zeros
after the end of the shorter numeral. For $z,u\ge1$ the word of
$(2^{\lambda(z)}u,z)$ consists of $\lambda(z)$ columns with a zero of
the first number and a digit of $z$, followed by the digits of $u$, each
paired with a zero. Let $\sigma(z)$ be the state after the first
$\lambda(z)$ columns. The rest of the word depends on $u$ only. So
$\sigma(z)=\sigma(z')$ implies that $(2^{\lambda(z)}u,z)$ and
$(2^{\lambda(z')}u,z')$ get the same verdict, for every $u\ge1$.

Two of the $N+1$ states $\sigma(y_0),\dots,\sigma(y_N)$ agree, say
$\sigma(y_i)=\sigma(y_l)$ with $i<l$. With $u=y_{l-1}$ the pairs
$(w_{i,l},y_i)$ and $(w_l,y_l)$ get the same verdict. The first must be
refused and the second accepted, which is a contradiction.

A P1 certificate of L347 with $N$ states is a complete automaton of this
kind that decides $U$, so by Lemma 1 it gives all the verdicts. Hence there is
none, for any $N$ and $N_0$. $\square$

## 4. Padding and rows

Let $k\ge2$, and let $\lambda_k(n)$ be the number of base-$k$ digits of
$n\ge1$. Call an automaton over pairs of base-$k$ digits
**padding-stable** for a relation $R$ on the positive integers if, for
all $x,y\ge1$ and every $L\ge\max(\lambda_k(x),\lambda_k(y))$, it
accepts the first $L$ columns of $(x,y)$, with zeros above both
numerals, exactly when $R(x,y)$.

**Lemma 3.** A relation is synchronous in base $k$, with either
padding, exactly when a padding-stable automaton for it exists.

*Proof.* Let $\pi$ be the padding symbol and $V$ the set of the words
of all pairs of positive integers at the least common length. It is a
regular language. Let $h$ replace $\pi$ by 0 in each column. On $V$ the
map $h$ is injective, since the pair can be read off the image. If an
automaton decides $R$ on $V$, let $L_0$ be the regular set of the words
of $V$ that it accepts. Then $h(L_0)(0,0)^*$ is regular. A word of
columns with zeros above the numerals of a pair $(x,y)$ is the image of
the word of $(x,y)$ in $V$, whose last column is not $(0,0)$, followed
by columns $(0,0)$. So it lies in this set exactly when $R(x,y)$.
Conversely, if $L_1$ is the language of a padding-stable automaton for
$R$, then $V\cap h^{-1}(L_1)$ is regular and is the set of the words in
$V$ of the pairs in $R$. $\square$

Hence synchronous relations are closed under complement, finite unions
and reversal of the pair. If $R$ is synchronous and $m\ge1$ is fixed,
the row $\{y:R(m,y)\}$ is an automatic set. The first number has the
finitely many digits of $m$ and then zeros, and a finite automaton can
supply them while it reads $y$. If $y$ ends before $m$ does, the
remaining columns are those digits of $m$ paired with zeros, so the state
at the end of $y$ fixes the verdict.
Finite sets are automatic. If $G$ is automatic, the relation $y\in G$
in $(x,y)$ is synchronous.

**Lemma 4.** Let $U$ be synchronous in base $k$. The relation $P(n,m)$
that holds when $\{x\ge1:U(x,m)\}$ is a proper subset of
$\{x\ge1:U(x,n)\}$ is synchronous in base $k$, irreflexive and
transitive.

*Proof.* Proper inclusion is irreflexive and transitive. Let $A$ be a
padding-stable automaton for $U$ with state set $Q$, transition map
$\delta$, start $q_0$ and accepting set $F$. After $L$ columns of
$(n,m)$ let $\Sigma_L\subseteq Q\times Q\times\{0,1\}$ consist of the
triples $(p,q,\varepsilon)$ obtained from the integers
$0\le x<k^L$. Here $p$ and $q$ are the states of $A$ after $L$ columns
of $(x,m)$ and of $(x,n)$, and $\varepsilon=1$ exactly when $x>0$. Then
$\Sigma_0=\{(q_0,q_0,0)\}$. If the next column of $(n,m)$ is $(u,v)$,
the set $\Sigma_{L+1}$ consists of all
$$
 (\delta(p,(t,v)),\ \delta(q,(t,u)),\ \varepsilon')\qquad
 (p,q,\varepsilon)\in\Sigma_L,\ 0\le t<k,
$$
where $\varepsilon'=1$ exactly when $\varepsilon=1$ or $t>0$. So
$\Sigma_L$ is the state of a finite automaton that reads $(n,m)$.

Let $\Sigma^*$ be the closure of $\Sigma_L$ under this rule with
$u=v=0$. If $L\ge\max(\lambda_k(n),\lambda_k(m))$, then the elements of
$\Sigma^*$ with $\varepsilon=1$ are the states reached from all $x\ge1$
with $L'\ge L$ columns, where $L'\ge\lambda_k(x)$. By
padding-stability $p\in F$ exactly when $U(x,m)$, and $q\in F$ exactly
when $U(x,n)$. So $P(n,m)$ holds exactly when $\Sigma^*$ contains no
$(p,q,1)$ with $p\in F$, $q\notin F$ and contains some $(p,q,1)$ with
$p\notin F$, $q\in F$. This is a condition on $\Sigma_L$, and it gives
a padding-stable automaton for $P$. $\square$

## 5. Proof of part (iii)

Let $U$ be a certificate for $f$ in base $k$ at $N_0$, and let $P$ be
the relation of Lemma 4. Let $n\ge N_0$ and $m=f(n)$. By (b) every $x$
with $U(x,m)$ has $U(x,n)$. The number $x=m$ has $U(m,n)$ by (a) and not
$U(m,m)$ by (c). So $P(n,f(n))$.

Conversely let $P$ be a synchronous strict order that contains
$(n,f(n))$ for every $n\ge N_0$, and put $U(x,y)=P(y,x)$. It is
synchronous. Clause (a) reads $P(n,f(n))$. For (b) let $n\ge N_0$ and
$U(x,f(n))$, that is $P(f(n),x)$. Then $P(n,x)$ by transitivity, which
is $U(x,n)$. Clause (c) is irreflexivity. $\square$

## 6. Proof of part (ii)

Let $f,H,B,a,b,c,d,k$ be as in part (ii) and suppose that $U$ is a
certificate for $f$ in base $k$ at some $N_0\le B+1$. Then $U$ is a
certificate at $B+1$. Let $S$ be the complement of $U$ on the positive
integers. It is synchronous by Section 4. By Lemma 1 at the threshold
$B+1$, $S$ contains every orbit pair above $B$ and the reverse of none.
L15203(ii) says that no relation synchronous in base $k$ does this.
Its hypotheses on $f,H,B,a,b,c,d$ and $k$ are those assumed here.

Suppose now that $f(cy)=y$ for every $y>B$ and $f(n)=(an+b)/d$ for every
$n>B$ with $d\mid an+b$. Let $B'\ge B$. For $y>B'$ the pair $(cy,y)$ is
one step with source $cy>B'$, and for $n>B'$ with $d\mid an+b$ the pair
$(n,(an+b)/d)$ is one step with source $n>B'$. So the assumptions of
L15203 hold at $B'$ as well. As $B'$ can be any integer above $B$, no
threshold admits a certificate.

For $T_{a,b}$ with $a\ge3$ and $b\ge2-a$ odd, L15203(iv) states that the
assumptions hold with $H=\emptyset$, $c=d=2$ and every $B\ge0$. The
bases are the powers of 2. $\square$

## 7. Proof of part (iv)

Let $k\ge2$, and suppose that $T$ has a certificate in base $k$ at some
threshold. Then it has one at $B+1$ for some $B\ge1$. By part (iii)
there is a synchronous strict order $P$ in base $k$ that contains
$(n,T(n))$ for every $n>B$. By transitivity $P$ contains every orbit
pair of $T$ above $B$. We enlarge $P$ to a relation that satisfies the
hypothesis of L14156.

**An absorbing set.** Put
$$
 M=\{T(n):1\le n\le B,\ T(n)>B\},\qquad
 G=\{1,\dots,B\}\cup M\cup\bigcup_{m\in M}\{y\ge1:P(m,y)\}.
$$
The set $M$ is finite, so $G$ is automatic in base $k$ by Section 4. If
$n\le B$ is even, then $T(n)=n/2\le B$. So every $m\in M$ is
$(3n+1)/2$ for an odd $n$. Then $2m\equiv1\pmod3$, and $m$ is prime to
3.

*(1) If $n\le B$, then $T^t(n)\in G$ for every $t\ge0$.* Let $s\le t$ be
the last index with $T^s(n)\le B$. If $s=t$, the claim holds. Otherwise
$m=T^{s+1}(n)$ lies in $M$, and the terms with indices $s+1,\dots,t$
exceed $B$. If $t=s+1$, then $T^t(n)=m\in G$. If $t>s+1$, then
$(m,T^t(n))$ is an orbit pair above $B$, so $P(m,T^t(n))$ and
$T^t(n)\in G$.

*(2) Some positive integer prime to 3 is not in $G$.* Suppose that all
of them are in $G$. Then $M$ is not empty, since otherwise $G$ is
finite. Let $m\in M$ and choose $j\ge1$ with $2^jm$ larger than $B$ and
than every element of $M$. As $2^jm$ is prime to 3, it is in $G$, so
$P(m',2^jm)$ for some $m'\in M$. The orbit of $2^jm$ halves down to
$m$, with all sources larger than $m>B$. So $P(2^jm,m)$, and
$P(m',m)$ by transitivity. Thus every $m\in M$ has some $m'\in M$ with
$P(m',m)$. Repeating this in the finite set $M$ returns to an element
already met, and transitivity gives $P(m,m)$ for that element. This
contradicts irreflexivity.

**The enlarged relation.** Let $R(x,y)$ hold if $P(x,y)$ or $y\in G$.
It is synchronous in base $k$ by Section 4. It contains every halted
pair, that is, every $(x,T^r(x))$ with $r\ge1$ and $T^i(x)>1$ for
$0\le i<r$. If all these sources exceed $B$, this is an orbit pair above
$B$ and lies in $P$. Otherwise some source $T^i(x)$ with $i<r$ is at
most $B$, and $T^r(x)\in G$ by (1).

So $R$ satisfies the hypothesis of L14156: it is a relation on the
positive integers that contains every halted pair, and a finite
automaton recognizes it on canonical base-$k$ numerals, low digit first,
with equal powers of $k$ aligned and the high end of the shorter numeral
padded. By (2) choose $y\notin G$ prime to 3. By L14156 the set $W_y$
has positive lower density, so it has an element. This is an odd $u>y$
such that, for $v=T^r(u)$ with the least $r\ge1$ for which $T^r(u)$ is
even, $(u,y)$ is a halted pair and $R(v,u)$ holds.

*$u$ is not in $G$.* Suppose $u\in G$. If a source on the path from $u$
to $y$ is at most $B$, then $y\in G$ by (1). Otherwise $(u,y)$ is an
orbit pair above $B$, so $P(u,y)$ and $u>B$. As $u\in G$, either
$u\in M$ or $P(m,u)$ for some $m\in M$. In both cases $P(m,y)$ for some
$m\in M$, so $y\in G$. Both cases are false.

So $R(v,u)$ gives $P(v,u)$. Since $u\notin G$, also $u>B$. The sites
$u,T(u),\dots,T^{r-1}(u)$ are odd, and $T(n)>n$ for odd $n$, so they are
at least $u>B$. Hence $(u,v)$ is an orbit pair above $B$, and $P(u,v)$.
Transitivity gives $P(u,u)$, against irreflexivity. This proves that $T$
has no certificate in base $k$ at any threshold. By part (iii) there is
also no synchronous strict order in base $k$ that contains $(n,T(n))$
for all $n\ge N_0$. $\square$
