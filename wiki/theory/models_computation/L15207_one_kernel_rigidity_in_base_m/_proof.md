---
name: theory/models_computation/L15207_one_kernel_rigidity_in_base_m/_proof
desc: |
  Forward orbits turn base-m sections into shifted base-a
  sections, which gives (a). For (b), follow orbits backward: the
  integers with arbitrarily long histories off the multiples of m
  form a union of classes modulo a power of a. Sections on these
  classes lie in the base-m kernel, so Cobham's theorem makes f
  periodic there. Multiplying by m and applying g then remove the
  factors of am from the period.
tags: []
sources: []
created: 2026-12-24T23:38:08Z
updated: 2026-12-24T23:38:08Z
---

# theory/models_computation/L15207_one_kernel_rigidity_in_base_m/_proof

***

This proves the clauses of
[[theory/models_computation/L15207_one_kernel_rigidity_in_base_m/_index|L15207]].
The proof uses one claim,
[[theory/models_computation/L15206_periodic_sections_force_residue_types/_index|L15206(a), the classification of eventually periodic invariant functions by residue types]],
and one published theorem, Cobham's. The notation is that of the
card, recalled in Section 0.

## 0. Notation and the two inputs

Fix $m\ge2$, $a\ge2$ with $\gcd(a,m)=1$, and integers
$c_1,\dots,c_{m-1}$ with $ar+c_r\equiv0\pmod m$. Put
$t_r=(ar+c_r)/m$, $g(mn)=n$ and $g(mn+r)=an+t_r$ for
$1\le r\le m-1$. So
$$
 m\,g(x)=ax+c_r\qquad\text{for }x\equiv r\not\equiv0\pmod m,
 \tag{0.1}
$$
and this defines $g$ on all integers. Put $C=\max_r|c_r|$. Since
$c_r\equiv-ar\not\equiv0\pmod m$, every $c_r$ is nonzero. Positive
maps, invariant functions, eventually invariant functions, $\gamma^*$,
residue types and type functions are as on the card. For a positive
map $g$ sends positive integers to positive integers, and $f$ is
invariant exactly when $f(g(x))=f(x)$ for every $x\ge1$.

The $b$-kernel $K_b(f)$ consists of the sections $n\mapsto f(b^in+s)$
on $n\ge1$, with $i\ge0$ and $0\le s<b^i$.

**(0.2) If $K_b(f)$ is finite then $f$ has finitely many values.**
Every $x\ge1$ has a leading base-$b$ digit $d$, so $x=b^id+s$ with
$1\le d\le b-1$ and $0\le s<b^i$. So $f(x)=u(d)$ for a member $u$ of
$K_b(f)$, and there are finitely many pairs $(u,d)$.

**The value at zero.** For a function $h$ on $n\ge0$ let
$K^0_b(h)$ be the set of its sections $n\mapsto h(b^in+s)$ on
$n\ge0$. Extend $f$ by $f(0)=f(1)$.

**(0.3) $K^0_b(f)$ is finite if and only if $K_b(f)$ is finite.** A
member of $K^0_b(f)$ is determined by its restriction to $n\ge1$,
which lies in $K_b(f)$, and by its value at 0, which is a value of
$f$. So by (0.2) $K^0_b(f)$ is finite when $K_b(f)$ is finite.
Conversely, restriction to $n\ge1$ maps $K^0_b(f)$ onto $K_b(f)$.

**L15206(a).** If $f$ is eventually invariant and eventually
periodic, then $f$ is a type function. Conversely every type
function is invariant.

**Cobham's theorem.** Let $b,b'\ge2$ be multiplicatively
independent: no $b^i$ with $i\ge1$ equals a $b'^j$ with $j\ge1$. If a
sequence on $n\ge0$ with finitely many values is computed by a finite
automaton from the base-$b$ digits of $n$ and by one from the
base-$b'$ digits of $n$, then it is eventually periodic. The numbers
$m$ and $a$ are multiplicatively independent, since they are coprime
and at least 2.

## 1. Kernels and automata

Lemma 1 is the standard kernel criterion, Theorem 6.6.2 of the book
[[../library/allouche_shallit_2003_automatic_sequences/_index|by Allouche and Shallit on automatic sequences]].
A proof is given here, so the book is not used.

**Lemma 1.** Let $h$ be a function on $n\ge0$ with finitely many
values. Then $K^0_b(h)$ is finite if and only if a finite automaton
computes $h(n)$ from the base-$b$ digits of $n$.

*Proof.* Let $K^0_b(h)$ be finite. Take its members as states, $h$ as
the initial state, let the digit $d$ send $u$ to $n\mapsto u(bn+d)$,
and let the output at $u$ be $u(0)$. Reading $d_0,\dots,d_{l-1}$ in
this order leads from $h$ to
$n\mapsto h(b^ln+d_0+d_1b+\dots+d_{l-1}b^{l-1})$, whose value at 0 is
$h(\sum d_jb^j)$. So the automaton computes $h(n)$ from the digits of
$n$, lowest digit first, and zeros added at the high end do not
change the output. For each value $v$ the set of words with output
$v$ is a regular language. The reversal of a regular language is
regular. Combining the automata of the finitely many reversed
languages gives an automaton that reads the highest digit first.

Conversely let a finite automaton compute $h$. By the same reversal
it may be taken to read the lowest digit first. For $n\ge1$ the
digits of $b^in+s$, lowest first, are the $i$ digits of $s$ followed
by the digits of $n$. So $h(b^in+s)$ for $n\ge1$ depends only on $n$
and on the state reached after the $i$ digits of $s$. Hence there are
finitely many sections on $n\ge1$, and finitely many on $n\ge0$ since
$h$ has finitely many values. $\square$

So Cobham's theorem gives:
$$
 K^0_m(h)\text{ and }K^0_a(h)\text{ finite}\ \Longrightarrow\ h
 \text{ is eventually periodic}\tag{1.1}
$$
for a function $h$ on $n\ge0$ with finitely many values.

**Lemma 2.** A type function $f$ has at most $\gamma^*$ members in
$K_m(f)$ and at most $\gamma^*$ in $K_a(f)$.

*Proof.* Write $f(n)=H(n\bmod\gamma^*)$. Modulo $\gamma^*$ the
numbers $m$ and $a$ are units and all $c_r$ equal $c$. As $H$ is
constant on residue types, $H(my)=H(y)$, and
$H(ay+c)=H(m^{-1}(ay+c))=H(y)$ for all $y$. So, with inverses modulo
$\gamma^*$, $H(mn+s)=H(n+m^{-1}s)$ and
$H(an+s)=H(n+a^{-1}(s-c))$. Applying the first equality $i$ times to
$H(m^in+s)$, or the second $j$ times to $H(a^jn+s)$, gives
$n\mapsto H(n+x)$ for some $x\in\mathbb Z/\gamma^*$. There are at
most $\gamma^*$ such functions. $\square$

Lemma 2 proves the "if" parts of (a) and (b) and the bounds on the
card. By L15206(a) every type function is invariant, so each type
function does occur in (a) and (b).

## 2. Clause (a)

Here $g$ is any map of type $(m,a,c)$, positive or not.

**Lemma 3.** Let $i\ge0$ and $0\le s<m^i$. There are $0\le k\le i$,
$0\le s'<a^k$ and an integer $\varepsilon$ with
$|\varepsilon|\le C$ such that for every integer $n$
$$
 g^i(m^in+s)=a^k(n+\varepsilon)+s' .
$$
For $n\ge C$ the iterates $g^h(m^in+s)$, $0\le h\le i$, are all at
least $n-C$.

*Proof.* Write $x=m^in+s$. The residues modulo $m$ of
$x,g(x),\dots,g^{i-1}(x)$ depend only on $s$. Indeed, if
$g^h(x)=A_hm^{i-h}n+s_h$ with $h<i$ and $A_h,s_h$ independent of $n$,
then the residue of $g^h(x)$ is that of $s_h$, and $g^{h+1}(x)$ has
the same form with $A_{h+1}\in\{A_h,aA_h\}$. Let $j_1<j_2<\dots<j_k$
be the steps $j<i$ at which $g^j(x)\not\equiv0\pmod m$, with residues
$r_1,\dots,r_k$. For $0\le h\le i$ let $k_h$ be the number of
$j_l<h$. By (0.1) and induction on $h$,
$$
 g^h(x)=\frac{a^{k_h}x}{m^h}+\beta_h,\qquad
 \beta_h=\sum_{l\le k_h}c_{r_l}\frac{a^{k_h-l}}{m^{h-j_l}} .
$$
As $j_l<j_{l+1}<\dots<j_{k_h}<h$, $h-j_l\ge k_h-l+1$. With
$v=k_h-l$,
$$
 |\beta_h|\le C\sum_{v=0}^{k_h-1}\frac{a^v}{m^{v+1}}\le C\,a^{k_h}.
 \tag{2.1}
$$
The last step holds because every term $a^v/m^{v+1}$ is at most
$a^v/2$ and $\sum_{v<K}a^v\le a^K$. For $n\ge C$ this gives
$g^h(x)\ge a^{k_h}n-Ca^{k_h}\ge n-C$, using $x/m^h\ge n$.

At $h=i$ and $k=k_i$, $g^i(x)=a^kn+\rho$ with
$\rho=a^ks/m^i+\beta_i$, an integer independent of $n$. By (2.1)
$-Ca^k\le\rho<a^k+Ca^k$. Write $\rho=a^k\varepsilon+s'$ with
$0\le s'<a^k$. Then $-C\le\varepsilon\le C$. $\square$

**Proof of (a), "only if".** Let $f$ be eventually invariant with
threshold $n_0\ge0$ and let $K_a(f)$ be finite. By (0.2) $f$ has a
finite set $A$ of values. Put $N=C+1+m(n_0+1)$. Let $0\le s<m^i$ and
$n\ge N$. By Lemma 3 every iterate $y=g^h(m^in+s)$ with $h\le i$ is at
least $m(n_0+1)$. If $m\mid y$ then $f(y)=f(g(y))$. If $y=mn'+r$ with
$r\ne0$ then $n'\ge n_0$, and again $f(y)=f(g(y))$. Hence
$$
 f(m^in+s)=f\bigl(a^k(n+\varepsilon)+s'\bigr)=u(n+\varepsilon)
 \qquad(n\ge N),
$$
where $u\in K_a(f)$ is the section $n\mapsto f(a^kn+s')$ and
$n+\varepsilon\ge1$. So a member of $K_m(f)$ is determined by $u$, by
$\varepsilon$ and by its values at $1\le n<N$:
$$
 |K_m(f)|\le|K_a(f)|\,(2C+1)\,|A|^{N}.
$$
So $K_m(f)$ and $K_a(f)$ are finite. By (0.3) so are $K^0_m(f)$ and
$K^0_a(f)$, and by (1.1) $f$ is eventually periodic. L15206(a) says
that $f$ is a type function. $\square$

## 3. Classes with long histories

From here to the end of Section 5 the map $g$ is positive. Define
sets $R_k\subseteq\mathbb Z/a^k$. Let $R_0=\mathbb Z/1$. For $k\ge0$
let $y\in R_{k+1}$ when there are $\ell\ge1$, an index $r$ and an
integer $z$ with
$$
 m^\ell y\equiv c_r+az\pmod{a^{k+1}},\qquad z\bmod a^k\in R_k .
 \tag{3.1}
$$
The right side depends only on $z$ modulo $a^k$. An integer *lies in
$R_k$* when its class does.

- (R1) Multiplication by $m$ permutes $R_k$. Let (3.1) hold and let
  $o$ be the order of $m$ modulo $a^{k+1}$. Then
  $m^{\ell-1+o}(my)\equiv m^\ell y$ and $\ell-1+o\ge1$, so
  $my\in R_{k+1}$. Thus $mR_{k+1}\subseteq R_{k+1}$, with equality
  because $m$ is a unit modulo $a^{k+1}$ and the set is finite.

- (R2) If $y$ lies in $R_{k+1}$ then it lies in $R_k$. For $k=0$ this
  is clear. For $k\ge1$, (3.1) holds modulo $a^k$, and $z$ lies in
  $R_{k-1}$ by induction.

- (R3) If $x$ lies in $R_k$ and $m\nmid x$, then $g(x)$ lies in
  $R_{k+1}$. This is (0.1), which is (3.1) with $\ell=1$ and $z=x$.

- (R4) $R_k$ is not empty, by induction with $\ell=1$ and $r=1$.

**Lemma 4.** There is $w\ge1$ such that for every $k\ge1$ every
integer $u\equiv1\pmod{a^w}$ is congruent modulo $a^k$ to a power
$m^j$ with $j\ge0$.

*Proof.* Put $a^\circ=a$ if $a$ is odd and $a^\circ=2a$ if $a$ is
even. In both cases $\gcd(m,a^\circ)=1$. Let $d$ be the order of $m$
modulo $a^\circ$ and $M=m^d$, so $M>1$ and $a^\circ\mid M-1$. For a
prime $p\mid a$ let $\alpha_p\ge1$ be the exponent of $p$ in $a$ and
$\sigma_p\ge1$ its exponent in $M-1$. If $2\mid a$ then
$\sigma_2\ge2$.

If $M'=1+p^\sigma u$ with $p\nmid u$, $\sigma\ge1$, and $\sigma\ge2$
when $p=2$, then $M'^p-1$ has exactly $\sigma+1$ factors $p$. Indeed
$M'^p=1+p^{\sigma+1}u+\sum_{2\le i<p}\binom pip^{i\sigma}u^i+p^{p\sigma}u^p$.
The middle terms are divisible by $p^{1+2\sigma}$, and
$p\sigma\ge\sigma+2$ in both cases. So all terms after the second are
divisible by $p^{\sigma+2}$. Hence for $t\ge\sigma_p$ the order of $M$
modulo $p^t$ is $p^{t-\sigma_p}$: the power $M^{p^i}-1$ has exactly
$\sigma_p+i$ factors $p$.

Choose $w\ge1$ with $w\alpha_p\ge\sigma_p$ for every $p\mid a$. If
$k\le w$ then $u\equiv1=m^0\pmod{a^k}$. Let $k>w$. By the Chinese
remainder theorem the order of $M$ modulo $a^k$ is the product of the
coprime numbers $p^{k\alpha_p-\sigma_p}$. The powers of $M$ lie in
the group of classes modulo $a^k$ that are 1 modulo $p^{\sigma_p}$
for every $p\mid a$. That group has
$\prod_pp^{k\alpha_p-\sigma_p}$ elements, so the powers of $M$ fill
it. It contains $u$. $\square$

**Lemma 5.** There is $e\ge1$ such that for every $k\ge e$ the set
$R_k$ is a union of classes modulo $a^e$: if $y$ lies in $R_k$ and
$y'\equiv y\pmod{a^e}$, then $y'$ lies in $R_k$.

*Proof.* For a prime $p\mid a$ and an integer $x$ let $v_p(x)$ be the
exponent of $p$ in $x$. Let $\alpha_p=v_p(a)\ge1$, as in Lemma 4, and
let $B_p=\max_rv_p(c_r)$, which is finite as $c_r\ne0$. Choose
$b\ge0$ with $b\alpha_p\ge B_p$ for every $p\mid a$, take $w$ from
Lemma 4, and put $e=w+b$. Let $k\ge e$, let $y$ lie in $R_k$, and let
$y'=y+a^et$. Take $\ell,r,z$ with
$m^\ell y\equiv c_r+az\pmod{a^k}$ and $z$ in $R_{k-1}$.

For each $p\mid a$, $v_p(y)\le B_p$ or $v_p(az)\le B_p$. Otherwise
$p^{B_p+1}$ divides $y$ and $az$. It also divides $a^k$, since
$k\alpha_p\ge(b+1)\alpha_p>B_p$. So it divides $c_r$, against the
choice of $B_p$. Let $P_0$ be the set of $p\mid a$ with
$v_p(y)\le B_p$, and $P_1$ the set of the others.

We look for integers $u_0,u_1$, both congruent to 1 modulo $a^w$,
with
$$
 m^\ell y'\equiv u_0\,(c_r+a\,u_1z)\pmod{a^k}.\tag{3.2}
$$
It suffices to find them modulo $p^{k\alpha_p}$ for each $p\mid a$.

- For $p\in P_0$ take $u_1\equiv1$ and
  $u_0\equiv1+a^et/y\pmod{p^{k\alpha_p}}$. The quotient $a^et/y$ is a
  $p$-adic integer divisible by $p^{e\alpha_p-B_p}$, and
  $e\alpha_p-B_p\ge w\alpha_p$. The right side of (3.2) is
  $u_0m^\ell y=m^\ell y'$ modulo $p^{k\alpha_p}$.

- For $p\in P_1$ take $u_0\equiv1$ and
  $u_1\equiv1+m^\ell a^et/(az)\pmod{p^{k\alpha_p}}$. As
  $v_p(az)\le B_p$, the quotient is again divisible by
  $p^{w\alpha_p}$. The right side is
  $c_r+az+m^\ell a^et\equiv m^\ell y'$ modulo $p^{k\alpha_p}$.

By Lemma 4 there are $j_0,j_1\ge0$ with $u_0\equiv m^{j_0}$ and
$u_1\equiv m^{j_1}$ modulo $a^k$. By (R1) $m^{j_1}z$ lies in
$R_{k-1}$. So the class $y_1$ with
$m^\ell y_1\equiv c_r+a\,m^{j_1}z\pmod{a^k}$ lies in $R_k$. By (3.2)
$y'\equiv m^{j_0}y_1$, which lies in $R_k$ by (R1). $\square$

**The set $\mathcal R$.** Fix $e$ from Lemma 5. For $k\ge e$ let
$S_k\subseteq\mathbb Z/a^e$ be the set of classes modulo $a^e$ of the
members of $R_k$. By (R2) $S_{k+1}\subseteq S_k$, and by (R4) these
finite sets are not empty. So there are $k_0\ge e$ and $S$ with
$S_k=S$ for all $k\ge k_0$. Put
$$
 \mathcal R=\{x\ge1:\ x\bmod a^e\in S\}.
$$
By Lemma 5 and (R2) a positive integer is in $\mathcal R$ if and only
if it lies in $R_{k_0}$, and then it lies in every $R_k$.

- (S1) $\mathcal R$ is a nonempty union of classes modulo $a^e$ in
  the positive integers.

- (S2) If $x\in\mathcal R$ then $mx\in\mathcal R$, by (R1).

- (S3) If $x\in\mathcal R$ and $m\nmid x$, then $g(x)\in\mathcal R$.
  By (R3) $g(x)$ lies in $R_{k_0+1}$, hence in $R_{k_0}$, and
  $g(x)\ge1$ because $g$ is positive.

- (S4) For every $x\ge1$ some iterate $g^i(x)$ is in $\mathcal R$.
  The number $x$ lies in $R_0$. If an iterate $y$ lies in $R_k$ and
  $m\nmid y$, then $g(y)$ lies in $R_{k+1}$ by (R3). If $m\mid y$,
  then $g(y)=y/m$ lies in $R_k$ by (R1). An orbit of positive
  integers has infinitely many members that are not multiples of
  $m$, since repeated division by $m$ ends. So some iterate lies in
  $R_{k_0}$.

## 4. Sections on these classes have finite kernels

**Lemma 6.** Let $k\ge1$ and let $1\le v\le a^k$ lie in $R_k$. There
are $L\ge1$ and $1\le s<2m^L$ with
$$
 g^L(m^Ln+s)=a^kn+v\qquad\text{for all }n\ge0 .
$$
For invariant $f$ this gives $f(m^Ln+s)=f(a^kn+v)$ for all $n\ge0$.

*Proof.* Put $v_0=v$. For $i=1,\dots,k$ suppose $v_{i-1}$ is an
integer that lies in $R_{k-i+1}$. By (3.1) there are $\ell_i\ge1$ and
$r_i$ such that
$$
 v_i=\frac{m^{\ell_i}v_{i-1}-c_{r_i}}a\tag{4.1}
$$
is an integer that lies in $R_{k-i}$. Adding to $\ell_i$ a multiple
of the order of $m$ modulo $a^{k-i+1}$ changes $v_i$ by a multiple of
$a^{k-i}$, so $\ell_i$ can be taken as large as we like. From (4.1),
$av_i\equiv-c_{r_i}\equiv ar_i\pmod m$, so $v_i\equiv r_i\pmod m$ and
$g(v_i)=(av_i+c_{r_i})/m=m^{\ell_i-1}v_{i-1}$. Hence
$g^{\ell_i}(v_i)=v_{i-1}$, and of these $\ell_i$ steps only the first
is at a non-multiple of $m$.

Put $L_i=\ell_1+\dots+\ell_i$. By (4.1) and induction on $i$,
$$
 v_i=\frac{m^{L_i}}{a^i}(v-\delta_i),\qquad
 \delta_i=\sum_{h=1}^i\frac{a^{h-1}c_{r_h}}{m^{L_h}},\qquad
 |\delta_i|\le\frac{Cka^{k-1}}{m^{\ell_1}} .
$$
Choose $\ell_1$ so large that the last bound is below 1. As
$1\le v\le a^k$, every $v_i$ is positive, and
$$
 v_k<\frac{m^{L_k}(v+1)}{a^k}\le m^{L_k}\Bigl(1+\frac1{a^k}\Bigr)
 <2m^{L_k}.
$$
Put $L=L_k$ and $s=v_k$. Then $g^L(s)=v$, and exactly $k$ of the $L$
steps are at non-multiples of $m$. For $n\ge0$ and $0\le j\le L$,
$$
 g^j(m^Ln+s)=g^j(s)+a^{\kappa_j}m^{L-j}n,
$$
where $\kappa_j$ is the number of those steps before step $j$. This
holds at $j=0$. For $j<L$ the two numbers $g^j(m^Ln+s)$ and $g^j(s)$
are congruent modulo $m$, so $g$ applies the same branch to both, and
the difference is divided by $m$, or multiplied by $a$ and divided by
$m$. At $j=L$ this is the claim. All numbers on the orbit are
positive, so invariance applies at every step. $\square$

**Lemma 7.** Let $f$ be invariant with $K_m(f)$ finite. Let
$1\le v\le a^e$ with $v\in\mathcal R$, and put $h(n)=f(a^en+v)$ for
$n\ge0$. Then $h$ has finitely many values, and $K^0_a(h)$ and
$K^0_m(h)$ are finite.

*Proof.* By (0.2) and (0.3), $f$ with $f(0)=f(1)$ has finitely many
values, and $K^0_m(f)$ is finite.

A member of $K^0_a(h)$ is $n\mapsto h(a^jn+s)=f(a^{e+j}n+v')$ with
$0\le s<a^j$ and $v'=a^es+v$. Here $1\le v'\le a^{e+j}$ and
$v'\equiv v\pmod{a^e}$, so $v'\in\mathcal R$ and $v'$ lies in
$R_{e+j}$. By Lemma 6 the member is $n\mapsto f(m^Ln+s')$ with
$1\le s'<2m^L$. If $s'<m^L$ it is a member $u$ of $K^0_m(f)$. If
$s'\ge m^L$ it is $n\mapsto u(n+1)$ for the member $u$ of $K^0_m(f)$
with offset $s'-m^L$. So $|K^0_a(h)|\le2|K^0_m(f)|$.

A member of $K^0_m(h)$ is $n\mapsto h(m^in+s)=f(m^ia^en+v')$ with
$0\le s<m^i$ and $v'=a^es+v$, so $1\le v'\le m^ia^e$. Write
$v'=m^iq+s'$ with $0\le s'<m^i$ and $0\le q\le a^e$. The member is
$n\mapsto u(a^en+q)$, where $u\in K^0_m(f)$ is the section with offset
$s'$. So $|K^0_m(h)|\le(a^e+1)|K^0_m(f)|$. $\square$

## 5. Clause (b)

Let $g$ be positive, let $f$ be invariant, and let $K_m(f)$ be
finite. By Lemma 7 and (1.1), for each of the finitely many
$v\in\mathcal R$ with $1\le v\le a^e$ the function
$n\mapsto f(a^en+v)$ is eventually periodic. Let $M$ be $a^e$ times a
common eventual period. Then there is $X$ with
$$
 f(x)=f(x')\quad\text{for }x,x'\in\mathcal R,\ x,x'\ge X,\
 x\equiv x'\pmod M.\tag{5.1}
$$

**Step 1 (removing $m$).** Write $M=M_mM_0$, where every prime
factor of $M_m$ divides $m$ and $\gcd(M_0,m)=1$. Let
$x,x'\in\mathcal R$ with $x\equiv x'\pmod{M_0}$. For large $N$,
$M_m\mid m^N$, so $m^Nx\equiv m^Nx'\pmod M$. By (S2) both numbers are
in $\mathcal R$, and they are at least $X$ for large $N$. So
$f(x)=f(m^Nx)=f(m^Nx')=f(x')$. Thus on all of $\mathcal R$, $f$
depends only on $x\bmod M_0$. Write $M_0=A_0p$, where every prime
factor of $A_0$ divides $a$ and $\gcd(p,a)=1$. Then $p$ is prime to
$am$. It need not be a prime number.

**Step 2 (removing $a$).** Suppose that on $\mathcal R$ the function
$f$ depends only on $x\bmod Bp$, where every prime factor of $B$
divides $a$. Put $B_1=B/\gcd(B,a)$, so that $B\mid aB_1$. We show
that on $\mathcal R$ it depends only on $x\bmod B_1p$.

- (i) Let $x,x'\in\mathcal R$ be non-multiples of $m$ that are
  congruent modulo $m$ and modulo $B_1p$. As $\gcd(m,B_1p)=1$,
  $x-x'=mB_1pk$ for an integer $k$. By (0.1), with the same $r$ for
  both, $g(x)-g(x')=aB_1pk$, which is divisible by $Bp$. By (S3) both
  images are in $\mathcal R$. So $f(x)=f(g(x))=f(g(x'))=f(x')$.

- (ii) Let $x,x'\in\mathcal R$ with $x\equiv x'\pmod{B_1p}$. The
  number $a^eBp$ is prime to $m$. So there are $i,i'\ge0$ with
  $x_1=x+ia^eBp\equiv1$ and $x_1'=x'+i'a^eBp\equiv1\pmod m$. Both are
  in $\mathcal R$ by (S1), $f(x_1)=f(x)$ and $f(x_1')=f(x')$ by the
  assumption, and $x_1\equiv x_1'$ modulo $m$ and modulo $B_1p$. By
  (i), $f(x_1)=f(x_1')$. So $f(x)=f(x')$.

If $B>1$ then $\gcd(B,a)>1$ and $B_1<B$. Starting from $B=A_0$ and
repeating, we reach $B=1$. So $f(x)=H(x\bmod p)$ for
$x\in\mathcal R$, with a function $H$. The numbers $a$, $m$ and $p$
are pairwise coprime. So by (S1) and the Chinese remainder theorem
every class $z$ modulo $p$ and every class $r$ modulo $m$ have a
common member in $\mathcal R$. In particular $H$ is defined on all of
$\mathbb Z/p$.

**Step 3 ($f$ is periodic).** For $x\in\mathcal R$ with
$x\equiv z\pmod p$, (S2) and $f(mx)=f(x)$ give $H(mz)=H(z)$. For
$x\in\mathcal R$ with $x\equiv z\pmod p$ and
$x\equiv r\not\equiv0\pmod m$, (S3) and $f(g(x))=f(x)$ give
$H(m^{-1}(az+c_r))=H(z)$. These hold for all $z$ and all $r$. So for
every $y\ge1$, in $\mathcal R$ or not,
$$
 H(g(y)\bmod p)=H(y\bmod p),\tag{5.2}
$$
by the first relation if $m\mid y$ and by the second if
$m\nmid y$. Let $x\ge1$. By (S4) some $g^i(x)$ is in $\mathcal R$. By
invariance and (5.2),
$$
 f(x)=f(g^i(x))=H(g^i(x)\bmod p)=H(x\bmod p).
$$
So $f$ is periodic. It is invariant, hence eventually invariant, and
L15206(a) says that it is a type function. $\square$

## 6. Clause (c) and the map $3x+1$

Let $f$ be the indicator of $E=\{3\cdot2^k:k\ge0\}$. The set $E$ is
infinite and its gaps are unbounded, so $f$ is not eventually
periodic. In particular it is no type function for any map.

**The 2-kernel.** Clearly $f(2n)=f(n)$. The only odd member of $E$ is
3, so $f(2n+1)$ is 1 at $n=1$ and 0 for $n\ge2$. Write $1_{\{1\}}$
for this section. Consider $n\mapsto f(2^in+s)$ on $n\ge1$ with
$0<s<2^i$, and write $s=2^js'$ with $s'$ odd. It equals
$n\mapsto f(2^{i-j}n+s')$. If $i-j=1$ then $s'=1$ and this is
$1_{\{1\}}$. If $i-j\ge2$ then $2^{i-j}n+s'$ is odd and at least 5,
so the section is 0. With $s=0$ the section is $f$. So $K_2(f)$
consists of $f$, $1_{\{1\}}$ and 0.

**The map $3x+1$.** Here $t_1=2$ and the relation is
$f(2n+1)=f(3n+2)$ for $n\ge0$. The right side is 0, since 3 does not
divide $3n+2$. The left side is 1 only for $n=1$. So $f$ is
eventually invariant, and its only failing relation is $f(3)=f(5)$.

**Type $(2,3,-11)$.** Here $t_1=(3-11)/2=-4$, so the map is not
positive. The relation is $f(2n+1)=f(3n-4)$ for the $n\ge0$ with
$3n-4\ge1$, that is, for $n\ge2$. The left side is 0 as $2n+1\ge5$ is
odd, and the right side is 0 as 3 does not divide $3n-4$. So $f$ is
invariant.

**Type $(2,a,c)$ and $3x+1$.** For type $(2,a,c)$ there is one
offset, so $\gamma=|c|$ and $c\equiv0$ modulo $\gamma^*$. A residue
type is then an orbit of the group generated by $x\mapsto2^{-1}x$ and
$x\mapsto2^{-1}ax$, which is generated by multiplication by 2 and by
$a$. If $c=\pm1$ then $\gamma^*=1$, and a type function is constant.
For $(2,3,1)$ the map is the shortcut $T(2n)=n$, $T(2n+1)=3n+2$,
which is positive. So (b) says that a $T$-invariant function with
finite 2-kernel is constant.
