---
name: theory/models_computation/L15206_periodic_sections_force_residue_types/_proof
desc: |
  A least eventual period loses its prime factors of m and of a,
  then two translations bound it by the conductor. Periodic tails
  off the multiples of m make f periodic on the set V of integers
  whose class mod a is some c_r m^k. Multiplying by m and applying g
  strip the factors of am from that period. The function is then
  periodic, and (a) finishes.
tags: []
sources: []
created: 2026-12-24T23:38:08Z
updated: 2026-12-26T07:20:57Z
---

# theory/models_computation/L15206_periodic_sections_force_residue_types/_proof

***

This proves the two clauses of
[[theory/models_computation/L15206_periodic_sections_force_residue_types/_index|L15206]].
The proof uses no claim on file and no published theorem. Clause
(b) uses clause (a) in its last step. The notation is that of the
card, recalled in Section 0.

## 0. Notation

Fix $m\ge2$, $a\ge2$ with $\gcd(a,m)=1$, and integers
$c_1,\dots,c_{m-1}$ with $ar+c_r\equiv0\pmod m$. Put
$t_r=(ar+c_r)/m$ and
$$
 g(mn)=n,\qquad g(mn+r)=an+t_r\quad(1\le r\le m-1),
$$
so $m\,g(x)=ax+c_r$ for $x\equiv r\not\equiv0\pmod m$. The map is
positive when every $t_r\ge1$; then $g$ maps positive integers to
positive integers. A function $f$ on the positive integers, with
values in a set $A$, is eventually invariant when $f(mn)=f(n)$ for
all $n\ge1$ and there is $n_0$ with $f(mn+r)=f(an+t_r)$ for all
$n\ge n_0$ and all $r$. It is invariant when $f(mn)=f(n)$ for all
$n\ge1$ and the second relation holds for all $r$ and all $n\ge0$
with $an+t_r\ge1$. For a positive map this says $f(g(x))=f(x)$ for
every $x\ge1$.

Put $\gamma=\gcd\{(m-1)c_r,\ c_r-c_s\}$. Since $\gcd(a,m)=1$ and
$r\not\equiv0$, $c_r\equiv-ar\not\equiv0\pmod m$, so $c_r\ne0$ and
$\gamma\ne0$. Let $\gamma^*$ be the largest divisor of $\gamma$
prime to $am$. For $q\mid\gamma^*$ all $c_r$ are congruent modulo
$q$ to one class $c$, and $m$ is a unit modulo $q$. Put
$$
 \mu(x)=m^{-1}x,\qquad \alpha(x)=m^{-1}(ax+c)\qquad\text{on }\mathbb Z/q,
$$
and let $G_q$ be the group they generate. Both are permutations,
since $a$ and $m$ are units modulo $q$. A residue type is a
$G_{\gamma^*}$-orbit in $\mathbb Z/\gamma^*$.

(0.1) For $q\mid q'\mid\gamma^*$, reduction
$\mathbb Z/q'\to\mathbb Z/q$ carries $\mu$ and $\alpha$ of
$\mathbb Z/q'$ to $\mu$ and $\alpha$ of $\mathbb Z/q$. So it
carries each $G_{q'}$-orbit into one $G_q$-orbit, and a function of
$n\bmod q$ that is constant on $G_q$-orbits is a function of
$n\bmod q'$ that is constant on $G_{q'}$-orbits.

(0.2) A translation $\tau$ preserves a function $H$ on
$\mathbb Z/q$ when $H(z+\tau)=H(z)$ for all $z$. If $\tau$ preserves
$H$, so does $\gcd(q,\tau)$, which is an integer combination of $q$
and $\tau$.

## 1. Clause (a)

Let $f$ be eventually invariant and eventually periodic, with least
eventual period $q$: there is $N$ with $f(n+q)=f(n)$ for $n\ge N$,
and no smaller positive integer has this property for any $N$.
Write $H$ for the function on $\mathbb Z/q$ with $f(n)=H(n\bmod q)$
for $n\ge N$.

**No prime factor of $m$ divides $q$.** Let a prime $p$ divide $m$
and $q$. Then $q\mid mq/p$, so for large $n$
$$
 f(n+q/p)=f(mn+mq/p)=f(mn)=f(n).
$$
So $q/p$ is an eventual period, against minimality.

**The relations on residues.** Since $\gcd(q,m)=1$, every class
modulo $q$ holds arbitrarily large integers of each class modulo
$m$. Take $y\in\mathbb Z/q$ and $1\le r\le m-1$. Choose a large
$x=mn+r$ with $x\equiv y\pmod q$. Then $f(x)=f(an+t_r)$ and
$an+t_r=(ax+c_r)/m\equiv m^{-1}(ay+c_r)\pmod q$. Choosing a large
$x\equiv y$ and using $f(mx)=f(x)$ gives the first relation below:
$$
 H(my)=H(y),\qquad H\bigl(m^{-1}(ay+c_r)\bigr)=H(y)
 \quad(1\le r\le m-1).\tag{1.1}
$$

**No prime factor of $a$ divides $q$.** Let a prime $p$ divide $a$
and $q$. Then $a\cdot q/p\equiv0\pmod q$, so the map
$y\mapsto m^{-1}(ay+c_1)$ takes the same value at $y$ and at
$y+q/p$. By (1.1), $H(y+q/p)=H(y)$ for all $y$, so $q/p$ is an
eventual period of $f$, against minimality. Hence $\gcd(q,am)=1$,
and $a$ is a unit modulo $q$.

**Two translations.** Applying the first relation of (1.1) to the
second gives
$$
 H(ay+c_r)=H\bigl(m\cdot m^{-1}(ay+c_r)\bigr)=H(y)\quad\text{for all }y,r.
 \tag{1.2}
$$
For two indices $r,s$, (1.2) gives $H(ay+c_r)=H(ay+c_s)$. As $y$
runs over $\mathbb Z/q$ so does $z=ay+c_r$, so the translation by
$c_s-c_r$ preserves $H$. Next, (1.2) at $my$ and the first relation
of (1.1) give $H(amy+c_r)=H(my)=H(y)$, while (1.1) applied to (1.2)
gives $H(amy+mc_r)=H(ay+c_r)=H(y)$. So
$H(z+c_r)=H(z+mc_r)$ for every $z=amy$, that is, for every $z$,
since $am$ is a unit. Hence the translation by $(m-1)c_r$ preserves
$H$. If a translation by $\tau$ preserves $H$, then by (0.2) so does
$\gcd(q,\tau)$, which is then an eventual period of $f$, so
$\gcd(q,\tau)=q$ and $q\mid\tau$. Therefore $q$ divides every
$(m-1)c_r$ and every $c_r-c_s$, so $q\mid\gamma$. As $q$ is prime to
$am$, $q\mid\gamma^*$.

**$q$ is a period everywhere.** Let $n\ge1$. Choose $s$ with
$m^sn\ge N$. Since $f(mx)=f(x)$ for every $x\ge1$ and $q\mid m^sq$,
$$
 f(n)=f(m^sn)=f(m^sn+m^sq)=f(m^s(n+q))=f(n+q).
$$
So $f(n)=H(n\bmod q)$ for every $n\ge1$.

**$H$ is constant on $G_q$-orbits.** The first relation of (1.1)
with $y=m^{-1}x$ is $H(\mu(x))=H(x)$. As $c_r\equiv c\pmod q$, the
second is $H(\alpha(y))=H(y)$.

**Converse.** Let $q\mid\gamma^*$, let $H$ on $\mathbb Z/q$ be
constant on $G_q$-orbits, and put $f(n)=H(n\bmod q)$. From
$H\circ\mu=H$, $H(mx)=H(x)$, so $f(mn)=f(n)$. For $x=mn+r$ with
$n\ge0$,
$$
 an+t_r=\frac{ax+c_r}m\equiv m^{-1}(ax+c)=\alpha(x)\pmod q,
$$
so $f(an+t_r)=H(\alpha(x))=H(x)=f(mn+r)$ whenever $an+t_r\ge1$. So
$f$ is invariant. Taking $q=\gamma^*$, every function of
$n\bmod\gamma^*$ that is constant on residue types is invariant,
and in particular eventually invariant and periodic. With (0.1)
at $q'=\gamma^*$ applied to the direct part, this gives the
classification.
$\square$

## 2. Clause (b)

Let $g$ be positive, let $f$ be invariant, and for each $r$ let
$n\mapsto f(mn+r)$ be eventually periodic. Let $P$ be a common
eventual period of these $m-1$ sections. No relation between the
$c_r$ and $a$ is assumed.

**The set $V$.** As $\gcd(a,m)=1$, $m$ is a unit modulo $a$. Let
$\langle m\rangle$ be the subgroup it generates in
$(\mathbb Z/a)^\times$, and let
$$
 C=\bigcup_{r=1}^{m-1}c_r\langle m\rangle\subseteq\mathbb Z/a,
 \qquad V=\{x\ge1:\ x\bmod a\in C\}.
$$
The classes in $C$ need not be units. Three properties are used.

- (V1) $V$ is a nonempty union of classes modulo $a$ in the positive
  integers, since $m\ge2$ gives at least one $c_r$.

- (V2) If $x\in V$ then $mx\in V$, since $mC=C$.

- (V3) If $x\ge1$ and $x\equiv r\not\equiv0\pmod m$, then
  $g(x)\in V$. Indeed $m\,g(x)=ax+c_r\equiv c_r\pmod a$, so
  $g(x)\equiv m^{-1}c_r$ lies in $C$ modulo $a$, and $g(x)\ge1$
  because $g$ is positive.

For a set $S$ of positive integers and $M\ge1$, say that $f$ is
eventually $M$-periodic on $S$ when there is $X$ with $f(x)=f(x')$
for all $x,x'\in S$ with $x,x'\ge X$ and $x\equiv x'\pmod M$.

**Step 1 (eventual periodicity on $V$).** Two integers
$x\equiv x'\pmod{mP}$ that are not multiples of $m$ have the same
$r$ and write $x=mn+r$, $x'=mn'+r$ with $n\equiv n'\pmod P$. So $f$
is eventually $mP$-periodic on the non-multiples of $m$.

Let $y\in V$. Then $y\equiv c_rm^{-\ell}\pmod a$ for some $r$ and
some $\ell\ge1$, because $\langle m\rangle$ is finite and so every
element of it is $m^{-\ell}$ with $\ell\ge1$. Hence
$a\mid m^\ell y-c_r$. The condition depends only on $y\bmod a$, so
fix for each class $u\in C$ one such pair $(\ell_u,r_u)$. For
$y\equiv u\pmod a$ put $x=(m^\ell y-c_r)/a$ with
$(\ell,r)=(\ell_u,r_u)$. Then
$$
 ax=m^\ell y-c_r\equiv-c_r\equiv ar\pmod m,
$$
so $x\equiv r\pmod m$ since $a$ is a unit modulo $m$, and
$$
 g(x)=\frac{ax+c_r}m=m^{\ell-1}y .\tag{2.1}
$$
For large $y$, $x\ge1$, and invariance gives
$f(y)=f(m^{\ell-1}y)=f(g(x))=f(x)$. Write $y=u_0+ak$ with $u_0$ the
representative of $u$ in $\{1,\dots,a\}$. Then $x=x_u+m^\ell k$ with
an integer $x_u$ fixed by $u$, so $x\bmod mP$ depends only on
$k\bmod mP$, and $x$ is a non-multiple of $m$ that is large when $k$
is. Hence $f(y)=f(y')$ for large $y,y'\in V$ with
$y\equiv y'\pmod{amP}$, which share $u$. So $f$ is eventually
$M$-periodic on $V$ with $M=amP$.

**Step 2 (removing $m$).** Write $M=M_mM_0$, where every prime
factor of $M_m$ divides $m$ and $\gcd(M_0,m)=1$. Let $x,x'\in V$
with $x\equiv x'\pmod{M_0}$. For every large $N$, $M_m\mid m^N$, so
$M=M_mM_0$ divides $m^N(x-x')$. By (V2) $m^Nx$ and $m^Nx'$ are large
members of $V$. By Step 1 and invariance,
$$
 f(x)=f(m^Nx)=f(m^Nx')=f(x').
$$
So on all of $V$, $f$ depends only on $x\bmod M_0$. Write $M_0=A_0p$,
where $\gcd(p,a)=1$ and every prime factor of $A_0$ divides $a$. As
$\gcd(M_0,m)=1$, $p$ is prime to $am$.

**Step 3 (removing $a$).** Suppose that on $V$ the function $f$
depends only on $x\bmod Bp$, where every prime factor of $B$ divides
$a$. Then $B$ is prime to $m$. Put $B_1=B/\gcd(B,a)$. Then $Bp$
divides $aB_1p$.

- (i) Let $x,x'\ge1$ be non-multiples of $m$ with $x\equiv x'$
  modulo $m$ and modulo $B_1p$. They have the same $r$. As
  $\gcd(m,B_1p)=1$, $x-x'=mB_1pk$ for an integer $k$, and
  $g(x)-g(x')=a(x-x')/m=aB_1pk$ is divisible by $Bp$. By (V3)
  both $g(x)$ and $g(x')$ lie in $V$, so
  $f(x)=f(g(x))=f(g(x'))=f(x')$.

- (ii) Let $x\equiv x'\pmod{B_1p}$ with $x,x'\in V$. The number
  $aBp$ is prime to $m$, so there are $0\le i,i'<m$ with
  $x_1=x+iaBp\equiv1$ and $x_1'=x'+i'aBp\equiv1\pmod m$. Both lie in
  $V$, being congruent to $x$ and $x'$ modulo $a$. As
  $x_1\equiv x\pmod{Bp}$, $f(x_1)=f(x)$, and likewise
  $f(x_1')=f(x')$. Now $x_1\equiv x_1'\equiv1\not\equiv0$ modulo
  $m$, and $x_1\equiv x_1'\pmod{B_1p}$ because $B_1\mid B$. By (i),
  $f(x_1)=f(x_1')$. So $f(x)=f(x')$.

So on $V$, $f$ depends only on $x\bmod B_1p$, and every prime factor
of $B_1$ divides $a$. If $B>1$ then $\gcd(B,a)>1$ and $B_1<B$.
Starting from $B=A_0$ and repeating, $B$ reaches 1.

**Step 4 ($f$ is periodic).** Now $f(x)=H(x\bmod p)$ for every
$x\in V$, for a function $H$ on $\mathbb Z/p$. Since $p$, $a$ and
$m$ are pairwise coprime, (V1) and the Chinese remainder theorem
show that every class $z$ modulo $p$ and every $r$ hold some $x\in V$
with $x\equiv z\pmod p$ and $x\equiv r\pmod m$; in particular $H$ is
defined on all of $\mathbb Z/p$. For $x\in V$ with $x\equiv z$,
$mx\in V$ and $f(mx)=f(x)$ give $H(mz)=H(z)$. For $x\in V$ with
$x\equiv z\pmod p$ and $x\equiv r\not\equiv0\pmod m$, (V3) and
invariance give
$$
 H(z)=f(x)=f(g(x))=H\bigl(m^{-1}(az+c_r)\bigr).\tag{2.2}
$$
Let $x\ge1$ with $x\equiv r\not\equiv0\pmod m$, in $V$ or not. By
(V3), $g(x)\in V$, so by (2.2)
$$
 f(x)=f(g(x))=H\bigl(m^{-1}(ax+c_r)\bigr)=H(x\bmod p).
$$
Every $x\ge1$ is $m^ix_0$ with $m\nmid x_0$, and
$f(x)=f(x_0)=H(x_0)=H(m^ix_0)$ by $H(mz)=H(z)$. So $f$ is periodic
with period $p$.

**Step 5 (the modulus).** The function $f$ is invariant, hence
eventually invariant, and periodic. Let $q$ be its least eventual
period. By clause (a), $\gcd(q,am)=1$, $q\mid\gamma^*$ and
$f(n)=H_q(n\bmod q)$ with $H_q$ constant on $G_q$-orbits. By the
choice of $P$, $f(x+mP)=f(x)$ for all large $x$ that are not
multiples of $m$. As $\gcd(q,m)=1$, every class modulo $q$ holds
arbitrarily large $x\equiv1\pmod m$. So the translation by $mP$
preserves $H_q$, and by (0.2) so does the translation by
$\gcd(q,mP)$, which is then an eventual period of $f$. By
minimality $q\mid mP$, and $q\mid P$ since $\gcd(q,m)=1$. Hence $q$
divides $d=\gcd(P,\gamma^*)$. By (0.1) at $q'=d$, $f$ is a function
of $n\bmod d$ constant on $G_d$-orbits, and at $q'=\gamma^*$ it is a
function of $n\bmod\gamma^*$ constant on residue types. $\square$

## 3. Type $(2,a,c)$ and the map $3x+1$

**Type $(2,a,c)$.** Here $a$ and $c$ are odd, $t_1=(a+c)/2$, and the
map is positive exactly when $c\ge2-a$. There is one offset, so
$\gamma=|c|$. For $q\mid\gamma^*$ one has $c\equiv0\pmod q$, so
$\mu(x)=2^{-1}x$ and $\alpha(x)=2^{-1}ax$ on $\mathbb Z/q$. Hence
$G_q$ is multiplication by the subgroup generated by 2 and $a$ in
$(\mathbb Z/q)^\times$. If $c\ge2-a$, $f$ is invariant, and
$n\mapsto f(2n+1)$ is eventually periodic with period $P$,
clause (b) says that $f$ is
a function of $n\bmod\gcd(P,\gamma^*)$ invariant under
multiplication by 2 and by $a$. For $c=\pm1$, $\gamma^*=1$ and $f$
is constant.

**The map $3x+1$.** For $(m,a,c)=(2,3,1)$, $g(2n)=n$ and
$g(2n+1)=3n+2$ is the shortcut $T$. It is positive and $\gamma^*=1$,
so there is one residue type. Clause (b) says that an invariant $f$
with $n\mapsto f(2n+1)=f(3n+2)$ eventually periodic is constant on
the positive integers.
