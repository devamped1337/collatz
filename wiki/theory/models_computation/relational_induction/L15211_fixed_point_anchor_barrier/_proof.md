---
name: theory/models_computation/relational_induction/L15211_fixed_point_anchor_barrier/_proof
desc: |
  Undo a legal word from the shadow of the anchor. Its values keep
  only powers of p in their denominators, stay above the fixed
  point by a factor of the slope until they are integers, and then
  stay at least a. The price map is at most its argument at the
  fixed point and at least it at a, so its slope is at least one.
  A within-budget word from an actual start is legal at the shadow.
tags: []
sources: []
created: 2026-12-24T23:38:08Z
updated: 2026-12-24T23:38:08Z
---

# theory/models_computation/relational_induction/L15211_fixed_point_anchor_barrier/_proof

***

This proves
[[theory/models_computation/relational_induction/L15211_fixed_point_anchor_barrier/_index|L15211]],
whose notation is kept. The proof uses no other claim. Section 2 is
the transfer between a start and its anchor; for $p=2$, $q=3$ it is
clause (ii) of
[[theory/models_computation/L15007_three_adic_anchor_transfer/_index|L15007, which states the same comparison for one inverse word]],
and it is proved here for any coprime $p,q$.

## 0. Conventions

A rational number is *$q$-integral* when its reduced denominator is
prime to $q$, and *$p$-integral* likewise. The $q$-integral rationals
form a ring that contains $1/p$, because $\gcd(p,q)=1$. For an integer
$x$, $\operatorname{ord}_q(x)$ is the largest $k$ with $q^k\mid x$,
and it is infinite at $x=0$.

If $y$ and $h=g_r(y)$ are integers, then $h$ lies in the class of $r$
and $T(h)=y$. Indeed $q^{s_r}h+c_r=p^{b_r}y$, and
$p^{b_r}\mid q^{s_r}r+c_r$, so $p^{b_r}\mid q^{s_r}(h-r)$ and hence
$p^{b_r}\mid h-r$.

Each branch map $f_r$ and each letter $g_r$ is affine and increasing,
with slopes $q^{s_r}/p^{b_r}$ and $p^{b_r}/q^{s_r}$, and
$g_r(f_r(x))=x$. The marked branch has
$$
 f_*(x)-\rho=\lambda(x-\rho),\qquad g_*(y)-\rho=(y-\rho)/\lambda,
 \qquad \lambda=q^{s_*}/p^{b_*}>1 .\tag{0.1}
$$
Put $D=q^{s_*}-p^{b_*}$. Then $\gcd(D,p)=\gcd(q^{s_*},p)=1$ and
$\gcd(D,q)=\gcd(p^{b_*},q)=1$, so $\rho=-c_*/D$ is both $p$-integral
and $q$-integral, and $n-\rho=(Dn+c_*)/D$ for every integer $n$.
Hence $n$ is on the $j$-cylinder exactly when $(n-\rho)/p^{b_*j}$ is
$p$-integral. Since $\lambda>1$ and $b_*\ge1$, also $s_*\ge1$.

For a word $u=g_{r_1}\cdots g_{r_L}$ write $B_l=b_{r_1}+\dots+b_{r_l}$
and $K_l=s_{r_1}+\dots+s_{r_l}$, so $K_L=\sigma(u)$, and
$\mu_u=p^{B_L}/q^{K_L}$ is its slope. If $(x_l)$ and $(y_l)$ are the
values of $u$ from $x_0$ and $y_0$, the constants cancel and
$$
 x_l-y_l=\frac{p^{B_l}}{q^{K_l}}(x_0-y_0).\tag{0.2}
$$

## 1. The cylinder

**Lemma 1.** An integer $n$ is on the $j$-cylinder exactly when its
first $j$ steps use the branch $*$. Then
$T^j(n)=f_*^j(n)=\rho+\lambda^j(n-\rho)$.

*Proof.* The native congruence of $*$ gives
$p^{b_*}\mid(q^{s_*}r_*+c_*)-p^{b_*}r_*=Dr_*+c_*$. As
$\rho-r_*=-(Dr_*+c_*)/D$, the number $(\rho-r_*)/p^{b_*}$ is
$p$-integral. Let $n$ be on the $j$-cylinder with $j\ge1$. Then
$(n-\rho)/p^{b_*}$ is $p$-integral too. So
$n\equiv r_*\pmod{p^{b_*}}$: the integer $n$ lies in the class of
$*$, and $T(n)=f_*(n)$. By (0.1)
$T(n)-\rho=q^{s_*}(n-\rho)/p^{b_*}$, and $q$ is prime to $p$, so
$T(n)$ is on the $(j-1)$-cylinder. Induction gives the first $j$
steps.

Conversely, if the first $j$ steps of $n$ use $*$, then
$T^j(n)=f_*^j(n)$ and (0.1) gives
$q^{s_*j}(n-\rho)/p^{b_*j}=T^j(n)-\rho$, which is $p$-integral. As
$q$ is prime to $p$, $(n-\rho)/p^{b_*j}$ is $p$-integral. $\square$

## 2. Transfer within the budget

**Lemma 2.** Let $j\ge0$, let $n$ be an integer on the
$j$-cylinder, let $a$ be an integer and $e=\operatorname{ord}_q(n-a)$.
Let $u$ be a word with values in $\mathbb Z$ from $x_0=T^j(n)$ and
$\sigma(u)\le s_*j+e$. Then $u$ is legal at $y_0=f_*^j(a)$, and the
price map $F=u\circ f_*^j$, $F(x)=\delta x+\beta$, satisfies
$u(T^j(n))=F(n)$.

*Proof.* By Lemma 1, $x_0=f_*^j(n)$, so
$x_0-y_0=\lambda^j(n-a)=q^{s_*j}(n-a)/p^{b_*j}$. By (0.2)
$$
 x_l-y_l=p^{B_l-b_*j}\,q^{s_*j-K_l}(n-a).
$$
If $n=a$ this is zero. Otherwise $n-a=q^e m$ with an integer $m$,
and the right side is $p^{B_l-b_*j}q^{s_*j+e-K_l}m$ with
$s_*j+e-K_l\ge s_*j+e-\sigma(u)\ge0$. Its denominator is a power
of $p$, so it is $q$-integral. Each $x_l$ is an integer, so each
$y_l$ is $q$-integral, and $u$ is legal at $y_0$. At $l=L$ the
displayed difference is $\mu_u\lambda^j(n-a)=\delta(n-a)$, and
$y_L=F(a)$, so $x_L=F(a)+\delta(n-a)=F(n)$. $\square$

## 3. Clause (i): the anchor

Let $j\ge0$ and let $u=g_{r_1}\cdots g_{r_L}$ be legal at
$y_0=f_*^j(a)$, with values $y_0,\dots,y_L$. By (0.1),
$y_0-\rho=\lambda^j(a-\rho)$. Also
$f_*^j(a)=(q^{s_*j}a+C)/p^{b_*j}$ with an integer $C$, by induction
on $j$, so $p^{b_*j}y_0\in\mathbb Z$.

**Claim 1.** Every $y_l$ lies in $\mathbb Z[1/p]$. This holds for
$y_0$. If $y_l\in\mathbb Z[1/p]$, then
$y_{l+1}=(p^by_l-c)/q^s$ has a reduced denominator dividing
$p^iq^s$ for some $i$. It is prime to $q$, since $u$ is legal, and
$\gcd(p,q)=1$, so it divides $p^i$.

**Claim 2.** $y_l\in\mathbb Z$ for $l\ge j$. For
$y\in\mathbb Z[1/p]$ let $E(y)$ be the least $i\ge0$ with
$p^iy\in\mathbb Z$, so $E(y_0)\le b_*j$. Let $y'=g_r(y)$ with
$y'\in\mathbb Z[1/p]$, and put $t=\max(E(y)-b_r,0)$. Then
$K=p^t(p^{b_r}y-c_r)$ is an integer, because $t+b_r\ge E(y)$. Now
$p^ty'=K/q^{s_r}$ lies in $\mathbb Z[1/p]$, so $q^{s_r}$ divides
$Kp^i$ for some $i$, hence divides $K$, and $p^ty'$ is an integer.
So $E(y')\le\max(E(y)-b_r,0)\le\max(E(y)-b_*,0)$ by (F3). Induction
gives $E(y_l)\le\max(b_*(j-l),0)$.

**Claim 3.** $y_l-\rho\ge(a-\rho)\lambda^{j-l}$ for
$0\le l\le\min(j,L)$. At $l=0$ this is equality. Let it hold at some
$l<\min(j,L)$. As $j-l\ge1$, $\lambda>1$ and $a>\rho$,
$$
 y_l-\rho\ge(a-\rho)\lambda=f_*(a)-\rho ,
$$
so $y_l\ge f_*(a)$. By (F2) and (0.1),
$$
 y_{l+1}=g_{r_{l+1}}(y_l)\ge g_*(y_l)=\rho+\frac{y_l-\rho}{\lambda}
 \ge\rho+(a-\rho)\lambda^{j-l-1}.
$$

**Claim 4.** $y_L\ge a$. If $L\le j$, Claim 3 at $l=L$ gives
$y_L-\rho\ge(a-\rho)\lambda^{j-L}\ge a-\rho$. If $L>j$, Claims 2 and
3 at $l=j$ give an integer $y_j\ge a$. For $j\le l<L$, if $y_l$ is an
integer at least $a$, then $y_{l+1}=g_{r_{l+1}}(y_l)$ is an integer
by Claim 2, and (F4) gives $y_{l+1}\ge a$.

So $F(a)=u(f_*^j(a))=y_L\ge a$.

On the real line each $g_r$ is increasing with $g_r(\rho)\le\rho$ by
(F1), so it maps $(-\infty,\rho]$ into itself. As $f_*^j(\rho)=\rho$,
$F(\rho)=u(\rho)\le\rho$. This is a statement about affine maps of
the real line; legality plays no part in it.

Now
$$
 \delta=\frac{F(a)-F(\rho)}{a-\rho}\ge\frac{a-\rho}{a-\rho}=1,
 \qquad
 F(x)-x=(F(a)-a)+(\delta-1)(x-a)\ge0\quad(x\ge a).
$$
If $\delta=1$, then $F(x)-x$ is a constant, at most $0$ at $\rho$
and at least $0$ at $a$, so $F$ is the identity. This proves (i).

## 4. Clauses (ii) and (iii)

Let $n\ge a$ be on the $j$-cylinder and $e=\operatorname{ord}_q(n-a)$.
Lemma 1 gives the first $j$ steps of $n$. Let $T^k(h)=T^j(n)$ and let
$r_1,\dots,r_k$ be the branches of the first $k$ steps of $h$, with
$s_{r_1}+\dots+s_{r_k}\le s_*j+e$. The word
$u=g_{r_k}g_{r_{k-1}}\cdots g_{r_1}$ takes $T^k(h)=T^j(n)$ through
$T^{k-1}(h),\dots,h$, since $g_r(f_r(x))=x$; its values are integers
and $\sigma(u)\le s_*j+e$. By Lemma 2, $u$ is legal at $f_*^j(a)$ and
$h=F(n)$ for its price map $F$. By (i), $F(n)\ge n$ as $n\ge a$. This
proves (ii). Nothing bounds $k$ or the steps with $s_r=0$.

For (iii), $p^{b_*J}\mid Dn+c_*$ is one class of $n$ modulo
$p^{b_*J}$, because $D$ is prime to $p$, and $q^R\mid n-a$ is one
class modulo $q^R$. As $\gcd(p,q)=1$, the Chinese remainder theorem
makes them one class modulo $p^{b_*J}q^R$. Let $n\ge a$ lie in it and
let $j\le J$. Then $n$ is on the $j$-cylinder and
$\operatorname{ord}_q(n-a)\ge R$, so the budget
$s_*j+\operatorname{ord}_q(n-a)$ is at least $R$. By (ii) no $h<n$
reaches $T^j(n)$ with at most $R$ divisions.

A member $(w,u)$ of a catalogue pays $n$ only if $w$ is the word of
the first $|w|$ steps of $n$, all values of $u$ from $T^{|w|}(n)$ are
integers, and the endpoint $h$ is below $n$. By Section 0 each value
of $u$ after the first is mapped by $T$ to the value before it, by the
branch of the letter used. So $T^{|u|}(h)=T^{|w|}(n)$, and these
$|u|$ steps of $h$ use $\sigma(u)$ divisions. With $|w|\le J$ and
$\sigma(u)\le R$ this was just excluded.

## 5. Clause (iv): the mirror form

Let $T'(x)=-T(-x)$. Its branches are the classes $-r$ modulo
$p^{b_r}$, which again cover every integer once, with the same
$s_r,b_r$ and constant $-c_r$; then $f'_r(x)=-f_r(-x)$, $p^{b_r}$
divides $q^{s_r}(-r)+(-c_r)$, and $g'_r(y)=-g_r(-y)$. The marked
branch of $T'$ has fixed point $-\rho$ and the same slope $\lambda$,
and $-a>-\rho$. The hypotheses of the mirror form for $T$ at
$(\rho,a)$ are (F1) to (F4) for $T'$ at $(-\rho,-a)$:

- $g'_r(-\rho)\le-\rho$ is $g_r(\rho)\ge\rho$, which is (F1');
- $f'_*(-a)=-f_*(a)$, and for real $y\ge-f_*(a)$ the inequality
  $g'_r(y)\ge g'_*(y)$ reads $g_r(z)\le g_*(z)$ at $z=-y\le f_*(a)$,
  which is (F2');
- (F3) is unchanged;
- for integers $y\ge-a$, an integral $g'_r(y)$ is at least $-a$
  exactly when, for integers $z=-y\le a$, an integral $g_r(z)$ is at
  most $a$, which is (F4').

A word of $T$ is legal at $y$ exactly when the matching word of $T'$
is legal at $-y$, since the values change sign. The price maps
satisfy $F'(x)=-F(-x)$, as $f'^j_*(x)=-f_*^j(-x)$. Clause (i) for
$T'$ gives $F'(-\rho)\le-\rho$ and $F'(-a)\ge-a$, that is
$F(\rho)\ge\rho$ and $F(a)\le a$. Then
$$
 \delta=\frac{F(\rho)-F(a)}{\rho-a}\ge1,\qquad
 F(x)-x=(F(\rho)-\rho)+(\delta-1)(x-\rho)\ge0\quad(x\ge\rho),
$$
and if $\delta=1$ the constant $F(x)-x$ is at least $0$ at $\rho$ and
at most $0$ at $a$, so it is $0$. Lemmas 1 and 2 use none of the
hypotheses, so Section 4 runs unchanged for $T$ with $n\ge\rho$ in
place of $n\ge a$.

## 6. Clause (v): the maps $T_{(m,d)}$

Here $p=2$, $q=m$, the branch $E$ is the class $0$ modulo $2$ with
$s=0,b=1,c=0$, and $O$ is the class $1$ modulo $2$ with $s=1,b=1,c=d$;
$2\mid m+d$. The marked branch is $O$, with $\lambda=m/2>1$ and
$\rho=-d/(m-2)$. Let $d>0$, so $\rho<0$. Let $a\ge0$, so $a>\rho$,
and note $g_E(y)=2y$ and $g_O(y)=(2y-d)/m$.

- (F1): $g_E(\rho)=2\rho<\rho$ and $g_O(\rho)=\rho$.
- (F2): $f_O(a)=(ma+d)/2>0$, and for $y\ge0$,
  $2my\ge2y>2y-d$, so $2y\ge(2y-d)/m$.
- (F3): both branches have $b=1$.
- (F4) for $E$: $2y\ge y\ge a$.
- (F4) for $O$: if $y$ and $h=(2y-d)/m$ are integers, then $mh=2y-d$
  is odd, so $h$ is odd. Conversely each odd $h$ comes from the integer
  $y=(mh+d)/2$, which increases with $h$. So (F4) fails for $O$ exactly
  when $(mh+d)/2\ge a$ at the largest odd $h<a$. For even $a$ that is
  $h=a-1$, and for odd $a$ it is $h=a-2$. So (F4) fails exactly when
  $$
   (m-2)a\ge m-d\ \ (a\text{ even}),\qquad
   (m-2)a\ge 2m-d\ \ (a\text{ odd}).\tag{6.1}
  $$
  At $a=0$ this reads $d\ge m$, which is false if $d<m$. At $a=1$ it
  reads $d\ge m+2$, which is false if $d\le m$. At $a=3$ it reads
  $m+d\ge6$, which is false for $(m,d)=(3,1)$.

**No other $a\ge0$.** For $d>0$ the hypotheses hold at no integer
$a\ge0$ outside this list, because (6.1) holds there. At $a=0$ it holds
if $d\ge m$. At $a=1$ it holds if $d>m$, since then $d\ge m+2$, both
being odd. At $a=3$ it holds unless $m+d<6$, and $m+d$ is even with
$m\ge3$, so $(m,d)=(3,1)$ is the only exception. At even $a\ge2$,
$(m-2)a\ge2m-4\ge m-d$, as $m+d\ge4$. At odd $a\ge5$,
$(m-2)a\ge5m-10\ge2m-d$, as $3m+d\ge10$. In particular the list is
$0,1,3$ for $3x+1$, and it is empty for $d>m$.

An odd step is the one branch with $s=1$, so the division count of a
path is its number of odd steps. For $T=T_{(3,1)}$, $D=1$ and
$Dn+c_*=n+1$; for $5x+1$, $D=3$ and $Dn+c_*=3n+1$, with
$\rho=-1/3$.

For $3x-1$ the mirror $T'(x)=-T_{(3,-1)}(-x)$ is $T_{(3,1)}$, since
$-((3(-x)-1)/2)=(3x+1)/2$ and the parity of $x$ and $-x$ agree. By
Section 5 the mirror hypotheses for $T_{(3,-1)}$ at $(\rho,a)$ are the
hypotheses for $T_{(3,1)}$ at $(-\rho,-a)$. Here $\rho=1$, so they hold
for $-a\in\{0,1,3\}$. On the $j$-cylinder means $2^j\mid n-1$.

## 7. Clauses (vi) and (vii)

**The map $S$.** Its branches are $o$ (class $1$ modulo $2$,
$s=1,b=1,c=1$), $u$ (class $0$ modulo $4$, $s=1,b=2,c=0$) and $p$
(class $2$ modulo $4$, $s=0,b=2,c=-2$). The native congruences are
$3+1\equiv0\pmod2$, $0\equiv0$ and $2-2=0$ modulo $4$. The letters
are $V(y)=(2y-1)/3$, $U(y)=4y/3$ and $P(y)=4y+2$. The marked branch
is $o$, with $\lambda=3/2$ and $\rho=-1$. Let $a\in\{0,1,3\}$.

- (F1): $P(-1)=-2$, $U(-1)=-4/3$ and $V(-1)=-1$.
- (F2): $f_o(a)\ge1/2$, and for $y\ge0$ both $4y+2$ and $4y/3$ are at
  least $(2y-1)/3$.
- (F3): $b=1,2,2$.
- (F4): $P(y)\ge y$ and $U(y)\ge y$ for $y\ge0$, and $V$ is the letter
  $g_O$ of $T_{(3,1)}$, for which Section 6 gave (F4) at
  $a\in\{0,1,3\}$.

$D=1$, so on the $j$-cylinder means $2^j\mid n+1$, and the steps with
$s=1$ are those of the kinds $o$ and $u$.

**The maps $T_{[p]}$.** The branch $*$ is the class $p-1$ modulo $p$
with $s=1,b=1,c=1$, and for $0\le r\le p-2$ the branch $r$ is the
class $r$ with $s=0,b=1,c=-r$, which is $\lfloor x/p\rfloor$ on that
class. The congruences are $(p+1)(p-1)+1=p^2$ and $r-r=0$. Here
$q=p+1$, $\lambda=(p+1)/p$, $\rho=-1$, and $T_{[2]}=T_{(3,1)}$. The
letters are $g_r(y)=py+r$ and $g_*(y)=(py-1)/(p+1)$. Let
$a=kp+i\ge0$ with $0\le k\le i\le p-1$.

- (F1): $g_r(-1)=r-p\le-2$ and $g_*(-1)=-1$.
- (F2): $f_*(a)\ge1/p>0$, and for $y>0$,
  $py+r\ge py>(py-1)/(p+1)$.
- (F3): every $b$ is $1$.
- (F4) for $g_r$: $py+r\ge y\ge a$.
- (F4) for $g_*$: let $y\ge a$ and $h=g_*(y)$ be integers. Then
  $(p+1)h=py-1\equiv-1\pmod p$, so $h\equiv-1\pmod p$; write $h=tp-1$.
  Then $py=(p+1)(tp-1)+1=tp^2+tp-p$, so $y=t(p+1)-1$. If $h<a\le y$,
  then $tp\le a\le tp+t-1$, which forces $t\ge1$. If $t\le p-1$, then
  $tp+t-1<(t+1)p$, so $a$ has quotient $k=t$ and remainder
  $i=a-tp\le t-1=k-1$, against $k\le i$. If $t\ge p$, then
  $tp\ge p^2>p^2-1\ge a$, which is impossible. So $h\ge a$.

## 8. Clause (viii): the four systems

Each system is over $(2,3)$ with $\rho=-1$ for $X_1,X_2$,
$\rho=-11/5$ for $X_3$ and $\rho=-3$ for $X_4$, and $a=0$. In each
the classes cover every integer once, and the native congruences hold.
The numerators $q^{s_r}r+c_r$ are $-80,4,0$ for $X_1$, $0,4,32$ for
$X_2$, $4,20,0$ for $X_3$ and $0,6$ for $X_4$, in the order of the
statement; the denominators are $4,2,4$, then $4,2,4$, then $2,4,4$,
then $2,2$.

**$X_1$.** The letters are $4y+80$, $(2y-1)/3$ and $4y+2$. Then
$4(-1)+80=76>-1$, so (F1) fails. (F2): at
$f_*(0)=1/2$ the values are $82$, $0$ and $4$, and the slopes $4$ and
$4$ are at least $2/3$. (F3): $b=2,1,2$. (F4): $4y+80$ and $4y+2$ are
positive for $y\ge0$, and $(2y-1)/3$ is not an integer at $y=0,1$ and
is at least $1$ for $y\ge2$. The path
$79\to119\to179\to269\to404\to81$ has four odd steps and ends with
$(404-80)/4=81$; here $j=0$ and $\operatorname{ord}_3(81)=4$.

**$X_2$.** The letters are $4y$, $(2y-1)/3$ and $(4y-14)/9$. (F2)
asks $(4y-14)/9\ge(2y-1)/3$ for all large $y$, which fails because
the slope $4/9$ is below $2/3$. (F1): $-4$ and $-2$ are at most $-1$.
(F3): $b=2,1,2$. (F4): $4y\ge0$; $(2y-1)/3$ as for $X_1$; $(4y-14)/9$
is negative only for $y\le3$, where $4y-14\in\{-14,-10,-6,-2\}$ is
not divisible by $9$, and is nonnegative for $y\ge4$. The start $3$ is
on the $2$-cylinder ($4\mid3+1$), $T^2(3)=8$ by $3\to5\to8$, and
$2\to8$ by $(9\cdot2+14)/4$ uses two divisions; the budget is
$1\cdot2+\operatorname{ord}_3(3)=3$.

**$X_3$.** The letters are $(2y-4)/3$, $(4y-11)/9$ and $4y+3$, and
the marked branch $(9x+11)/4$ has $b_*=2$, while the first branch has
$b=1$, so (F3) fails. (F1):
$(2\rho-4)/3=-14/5$, $g_*(\rho)=\rho$ and $4\rho+3=-29/5$, all at most
$-11/5$. (F2): at $f_*(0)=11/4$ the values are $1/2$, $0$ and $14$, and
the slopes $2/3$ and $4$ are at least $4/9$. (F4): for $y\ge0$ the
letters $(2y-4)/3$ and $(4y-11)/9$ are negative only at $y\le1$ and
$y\le2$, where they are not integers, and $4y+3>0$. The start $9$ is
on the $1$-cylinder ($4\mid5\cdot9+11$), $T(9)=23$, and
$5\to14\to23$ uses $2+1=3$ divisions against the budget
$2+\operatorname{ord}_3(9)=4$.

**$X_4=T_{(3,3)}$.** Section 6 gives (F1) to (F3) for $d=3$, $m=3$,
and at $y=0$ the letter $(2y-3)/3$ gives the integer $-1<0$, so (F4)
fails. The start $3$ with $j=0$ has budget $\operatorname{ord}_3(3)=1$,
and $T(1)=3$ uses one division.

In each system $h<n$, so the conclusion of (ii) fails.
