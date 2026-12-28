---
name: theory/models_computation/tao_power_rate/L15324_density_bounds_uniform_in_the_offset/_proof
desc: |
  Use the class translation twice. It moves the finite test to
  intervals shorter by the factor |q|, at their own level, and
  it turns each record cell of T_q into a record cell of T. A
  height then enters only through its ratio to |q|, above
  thresholds of the form c|q|.
tags: []
sources: []
created: 2026-12-26T00:16:00Z
updated: 2026-12-26T01:01:27Z
---

# theory/models_computation/tao_power_rate/L15324_density_bounds_uniform_in_the_offset/_proof

***

For [[theory/models_computation/tao_power_rate/L15324_density_bounds_uniform_in_the_offset/_index|L15324]].
The argument is that of
[[theory/models_computation/tao_power_rate/L15323_maximal_visit_sums_for_every_offset/_proof|the proof of L15323]],
with every factor of $q$ kept. It uses clause (a) of
[[theory/g2_divergence/L15322_translated_images_for_every_offset/_index|L15322]],
the statement of
[[theory/g2_divergence/L15072_translated_images_with_two_orders/_index|L15072]],
Sections 1 and 3 of the proof of L15323, and the walk estimate
`walk_averaging` (a) in
`paper/parts/p01_one_random_start/landing_law_and_densities.tex`.

**Where the offset enters.** The proof of L15323 uses $q$ in five
places.

1. *The image count.* It bounds the pairs on an interval of $2^L$
   integers by $|q|2^{sL}$, and each group of the finite test by
   $1+|q|kL2^{eL}/3$ starts. Lemma 2.1 below applies the class
   translation before the test instead. Each class modulo $|q|$
   becomes an interval of $2^L/|q|$ integers under $T$, and the
   test is run at the level of that shorter interval. The count
   is then $|q|$ times the count for $T$ on an interval of
   $2^L/|q|$ integers.
2. *The balance on record cells.* It applies the residue sum to
   an interval of length about $|q|R$ that holds a cell of about
   $R$ members. Every error term then carries a factor $|q|$.
   Lemma 3.2 below embeds each positive record cell of $T_q$ in
   a record cell of $T$. Thus the mass bound has no factor of $Q$.
3. *The width of a cell.* A member $x$ of a cell of the target
   $z$ satisfies $|x-Rz|\le|q|C_aR$. So $x\ge Rz/2$ needs
   $z\ge2|q|C_a$.
4. *The growth bounds.* The products
   $\prod(1+q/(3x_j))$ are controlled when every site is at
   least a constant times $|q|$.
5. *Signs.* A positive orbit that keeps $|x_i|>|q|/2$ stays
   positive.

Items 3 to 5 give thresholds linear in $|q|$. By item 1 a height
enters the bounds only through its ratio to $|q|$.

## 1. Constants and notation

Put $g=0.093689$ and $\theta=\log_23$. By L15072 there are an
integer $k\ge1$, a real $s<1-g$ and an integer $L_0\ge1$ such
that, for every $L\ge L_0$, every interval of $2^L$ consecutive
integers carries at most $2^{sL}$ distinct pairs
$(T^{kL}X,J_{kL}(X))$. An interval carries at least one pair, so
$s\ge0$.

Fix a real $\sigma$ with $0<\sigma<1-s$. Put
$$
 e=\min\Bigl(\frac{1-s-\sigma}2,\frac18\Bigr),\qquad
 \eta=1-s-\sigma-e,\qquad
 a=\min\Bigl(\frac e{2k},\frac1{32}\Bigr),\qquad
 C_a=\frac1{3(2^a-1)} .
$$
Then $e,\eta>0$, $s+e+\eta=1-\sigma$, $ak<e$, $a<1/16$ and
$C_a>1$.

Let $q$ be an odd integer prime to $3$ and $Q=|q|$. For a start
$x$ write $x_i=T_q^ix$, $J_i=J_i(x)$, $R_i=2^i3^{-J_i}$ and
$D_i=\log_2R_i-ai$. At $q=1$ the same letters refer to $T$. The
letters $c_1,c_2,\dots$ denote constants that depend on $\sigma$,
on $k$, $s$, $L_0$ and on the constants of the residue estimate
T1 and of `walk_averaging`. They do not depend on $q$ or on any
other variable, and they are ineffective through $L_0$.

Facts (1.1) to (1.4) below are proved in Section 1 of the proof
of L15323, where they carry the numbers (1.1), (1.2), (1.4) and
(1.5). They hold for every $q$ with no constant.

**(1.1) Reflection.** $T_q^i(-x)=-T_{-q}^ix$.

**(1.2) Signs.** $T_q$ sends no nonzero integer to $0$. A
positive orbit that keeps $|x_i|>Q/2$ stays positive. An orbit
changes sign at most once, so a cycle other than $\{0\}$
consists of integers of one sign (Section 6 of that proof).

**(1.3) Affine identity.** For every integer start and every
$i\ge0$,
$$
 R_ix_i=x+\frac q3\sum_{l<i,\ x_l\ {\rm odd}}R_l ,\qquad
 2^ix_i=3^{J_i}x+q\sum_{l<i,\ x_l\ {\rm odd}}3^{J_i-J_l-1}2^l .
$$
The second form is the first multiplied by $3^{J_i}$. Its sum is
an integer, since $J_l\le J_i-1$ when $x_l$ is odd and $l<i$.

**(1.4) Product formula.** If $x_0,\dots,x_i$ are positive then
$R_ix_i=x\prod_{l<i,\ x_l\ {\rm odd}}(1+q/(3x_l))$, and each
factor is positive.

**(1.5) Translation.** This is L15322 (a). Fix $p\ge0$, a class
$r$ modulo $Q$ and integers $c,h$ with $qc=r+2^ph$; such $c$
exists since $q$ is odd. For $x\equiv r\pmod Q$ the number
$X=(x+2^ph)/q$ is an integer, and for $0\le i\le p$
$$
 T_q^ix=q\,T^iX-3^{J_i(X)}2^{p-i}h ,\qquad J_i(x)=J_i(X).
$$
As $x$ runs through the members of the class in an interval, $X$
runs through consecutive integers. At $q=1$ and $r=0$ one may
take $c=2^ph$ for any integer $h$, and the identity reads, with
$u=-h$,
$$
 T^i(X+2^pu)=T^iX+3^{J_i(X)}2^{p-i}u ,\qquad J_i(X+2^pu)=J_i(X),
 \qquad 0\le i\le p .
$$

## 2. The finite test on classes

For an integer $L\ge0$ with $2^L\ge Q$ put
$$
 \ell=\ell(L,Q)=\max\bigl(L_0,\ \lceil\log_2\lceil2^L/Q\rceil\rceil\bigr).
$$
Then $\ell\ge L_0$ and $\lceil2^L/Q\rceil\le2^\ell$. Since
$2^L\ge Q$, $\lceil2^L/Q\rceil\le2\cdot2^L/Q$, and
$$
 2^\ell\le\max\bigl(2^{L_0},\,2\lceil2^L/Q\rceil\bigr)
 \le2^{L_0+2}\,2^L/Q . \tag{2.1}
$$
So $\ell$ is the level of an interval of about $2^L/Q$ integers.

**Lemma 2.1.** Let $L\ge0$ with $2^L\ge Q$ and $\ell=\ell(L,Q)$.
Every interval of $2^L$ consecutive integers contains at most
$c_1Q^\sigma2^{(1-\sigma)L}$ starts $x$ with $R_i(x)\le2^{e\ell}$
for all $i\le k\ell$.

*Proof.* Fix a class $r$ modulo $Q$ and apply (1.5) with
$p=k\ell$. The members of the interval in the class number at
most $\lceil2^L/Q\rceil\le2^\ell$, and their values of $X$ are
consecutive integers. So these values lie in an interval of
$2^\ell$ consecutive integers. Since $J_i(x)=J_i(X)$ for
$i\le k\ell$, also $R_i(x)=R_i(X)$ there, the right side taken
for $T$. So $x$ passes the test exactly when $X$ satisfies
$R_i(X)\le2^{e\ell}$ for all $i\le k\ell$.

Group the values of $X$ that pass by the pair
$(T^{k\ell}X,J_{k\ell}(X))=(Y,j)$. By L15072 at the level
$\ell\ge L_0$ there are at most $2^{s\ell}$ groups. In one group,
(1.3) at $q=1$ gives
$X=RY-\tfrac13\sum_{i<k\ell,\ X_i\ {\rm odd}}R_i(X)$ with
$R=2^{k\ell}3^{-j}$ fixed, and the sum lies in
$[0,k\ell2^{e\ell}]$. So a group has at most
$1+k\ell2^{e\ell}/3\le(1+k\ell)2^{e\ell}$ members. Put
$c_0=\sup_{n\ge0}(1+kn)^22^{-\eta n}$. Since $s+e+\eta=1-\sigma$,
the class contributes at most
$$
 (1+k\ell)2^{(s+e)\ell}\le c_02^{(1-\sigma)\ell}
 \le c_02^{(L_0+2)(1-\sigma)}\bigl(2^L/Q\bigr)^{1-\sigma}
$$
starts, by (2.1). Summing over the $Q$ classes, the interval
contains at most $c_1Q^\sigma2^{(1-\sigma)L}$ starts that pass,
with $c_1=c_02^{L_0+2}$. $\square$

The threshold $2^{e\ell}$ and the horizon $k\ell$ belong to the
classes, not to the interval. With the threshold $2^{eL}$ a group
could hold $(1+kL)2^{eL}$ members, and the bound would carry a
further power of $Q$.

## 3. Record cells

For integers $z$ and $t,j\ge0$ let $\bar A^q_z(t,j)$ be the set
of integers $x$ with $T_q^tx=z$, $J_t(x)=j$ and $D_t(x)>D_i(x)$
for $0\le i<t$. For $z\ge1$ put
$A^q_z(t,j)=\bar A^q_z(t,j)\cap[1,\infty)$; this is the cell
$A_z(t,j)$ of the proof of L15323. Put $R=R(t,j)=2^t3^{-j}$ and
$\mathcal L^q_z(t,j)=\#A^q_z(t,j)/R$.

**Lemma 3.1.** If $\bar A^q_z(t,j)$ is nonempty then
$R\ge2^{at}\ge1$, and every member satisfies
$|x-Rz|\le QC_aR$.

*Proof.* As for Lemma 3.1 of the proof of L15323, which uses only
(1.3): $D_t\ge D_0=0$ gives $R\ge2^{at}$, $D_t>D_i$ for $i<t$ gives
$R_i<R\,2^{-a(t-i)}$, and
$|x-Rz|=(Q/3)\sum_{i<t,\ x_i\ {\rm odd}}R_i\le QC_aR$. $\square$

**Lemma 3.2 (embedding a record cell).** For every $q$,
every $z\ge1$ and all $t,j\ge0$ there is an integer $Z'\ge1$ with
$$
 \#A^q_z(t,j)\le\#A^1_{Z'}(t,j).
$$

*Proof.* If $\bar A^q_z(t,j)$ is empty, take $Z'=1$. Let it be
nonempty. By the second form of (1.3) at $i=t$, every member satisfies
$3^jx\equiv2^tz\pmod Q$. Since $3$ is invertible modulo $Q$, all
members lie in one class $r$ modulo $Q$. Fix $c,h$ with
$qc=r+2^th$ and apply (1.5) with $p=t$. For a member $x$ the
integer $X=(x+2^th)/q$ has $J_i(X)=J_i(x)$ for $i\le t$, hence
$D_i(X)=D_i(x)$ there, and
$$
 T^tX=\frac{z+3^jh}q=:Z .
$$
So $Z$ is an integer, the same for all members, and
$X\in\bar A^1_Z(t,j)$. The map $x\mapsto X$ is one-to-one, so
$\#\bar A^q_z(t,j)\le\#\bar A^1_Z(t,j)$.

Let $u\ge0$ be an integer with $Z'=Z+3^ju\ge C_a+1$. By the last
display of (1.5) with $p=t$, the map $X\mapsto X+2^tu$ keeps
$J_i$ and $D_i$ for $i\le t$ and sends $T^tX=Z$ to $Z'$. It maps
$\bar A^1_Z(t,j)$ one-to-one into $\bar A^1_{Z'}(t,j)$. By Lemma
3.1 at $q=1$ every member of $\bar A^1_{Z'}(t,j)$ is at least
$R(Z'-C_a)\ge1$. Hence $\bar A^1_{Z'}(t,j)=A^1_{Z'}(t,j)$, and
$$
 \#A^q_z(t,j)\le\#\bar A^q_z(t,j)\le\#\bar A^1_Z(t,j)
 \le\#A^1_{Z'}(t,j). \qquad\square
$$

**Lemma 3.3.** For every $q$, every $z\ge1$, every $t\ge0$ and
every real $v$,
$$
 \sum_j\mathcal L^q_z(t,j)\le c_2,\qquad
 \sum_{(t,j):\ v\le t-\theta j<v+1}\mathcal L^q_z(t,j)\le c_2 .
$$
The second sum runs over all dates $t$ and counts $j$ in the
strip.

*Proof.* Lemmas 3.1 to 3.3 of the proof of L15323 use of the tilt
$a$ only that $0<a<1/16$. Its Lemma 3.3 at $q=1$ gives a constant
$C$ such that for every $z'\ge1$, with
$\mathcal L^1_{z'}(t,-1)=0$,
$$
 \mathcal L^1_{z'}(t+1,j)\le\tfrac12\mathcal L^1_{z'}(t,j)
 +\tfrac12\mathcal L^1_{z'}(t,j-1)+E_{z'}(t+1,j),
$$
where $0\le E_{z'}(t+1,j)\le C(1+t)^{-4}$ and $E_{z'}(t+1,j)=0$
when $A^1_{z'}(t+1,j)$ is empty. A nonempty cell at date $t+1$
has $0\le j\le t+1$. Put $\bar E(0,0)=1$, $\bar E(t,j)=Ct^{-4}$
for $t\ge1$ and $0\le j\le t$, and $\bar E(t,j)=0$ otherwise.
With $p(n,l)=2^{-n}\binom nl$ put
$$
 \ell(t,j)=\sum_{t'\le t}\sum_{j'}\bar E(t',j')\,p(t-t',j-j').
$$
Since $p(n+1,l)=(p(n,l)+p(n,l-1))/2$ and $p(0,l)=\mathbf
1_{\{l=0\}}$,
$\ell(t+1,j)=\tfrac12\ell(t,j)+\tfrac12\ell(t,j-1)+\bar E(t+1,j)$.
Also $\mathcal L^1_{z'}(0,j)=\mathbf 1_{\{j=0\}}=\ell(0,j)$. By
induction on $t$, $\mathcal L^1_{z'}(t,j)\le\ell(t,j)$ for every
$z'\ge1$. By Lemma 3.2,
$$
 \mathcal L^q_z(t,j)\le\ell(t,j)
 \qquad\text{for every }q\text{ and every }z\ge1 .
$$
The function $\ell$ does not depend on $q$ or $z$. The total mass
of $\bar E$ is $\bar M=1+C\sum_{t\ge1}(t+1)t^{-4}<\infty$, and
each row of $p$ has mass one, so $\sum_j\ell(t,j)\le\bar M$. By
`walk_averaging` (a), applied to the walk $-n+\theta l_n$ with
increments $-1$ and $\theta-1$, there is $c_w$ with
$\sum_{(n,l):\,v\le n-\theta l<v+1}p(n,l)\le c_w$ for every real
$v$. A shift by $(t',j')$ moves a unit strip to a unit strip, so
the strip mass of $\ell$ is at most $c_w\bar M$. Take
$c_2=\max(1,c_w)\bar M$. $\square$

**Lemma 3.4.** For every $q$, every $z\ge2QC_a$ and every
$X\ge1$,
$$
 \#\Bigl([1,X]\cap\bigcup_{t,j}A^q_z(t,j)\Bigr)\le8c_2X/z .
$$

*Proof.* By Lemma 3.1 a member $x\le X$ of a nonempty cell has
$x\ge R(z-QC_a)\ge Rz/2$, so $1\le R\le2X/z$. Group the cells by
$v=\lfloor t-\theta j\rfloor=\lfloor\log_2R\rfloor$, an integer
with $0\le v\le\log_2(2X/z)$. The cells with a given $v$ have
$R<2^{v+1}$ and total mass at most $c_2$ by Lemma 3.3, so they
hold at most $c_22^{v+1}$ starts. The sum over $v$ is at most
$4c_2\cdot2X/z$. $\square$

## 4. Orbits that stay large

Put $c_3=\max(2C_a,\,2/(3a\ln2))$, so $c_3>2$. Let
$N_q(X,m)=\#\{1\le x\le X:x_i\ge m\text{ for all }i\ge0\}$.

**Lemma 4.1.** For every $q$, $X\ge1$ and $m\ge c_3Q$,
$N_q(X,m)\le c_4X(Q/m)^\sigma$.

*Proof.* Let $1\le x\le X$ with $x_i\ge m$ for all $i$. By (1.4),
$$
 R_i=\frac x{x_i}\prod_{l<i,\ x_l\ {\rm odd}}
 \Bigl(1+\frac q{3x_l}\Bigr)\le\frac xm\Bigl(1+\frac Q{3m}\Bigr)^i ,
$$
so $D_i\le\log_2(x/m)+i(Q/(3m\ln2)-a)\le\log_2(x/m)-ai/2$, since
$m\ge2Q/(3a\ln2)$. Thus $D$ attains its maximum. Let $\tau$ be
the first index where it does and $z=x_\tau$. Then $z\ge m$,
$x\in A^q_z(\tau,J_\tau)$ and
$D_i(z)=D_{\tau+i}(x)-D_\tau(x)\le0$ for all $i\ge0$.

Let $z\ge m$ with $D_i(z)\le0$ for all $i$, and
$z\in[2^L,2^{L+1})$. Then $2^L>m/2\ge Q$. Put $\ell=\ell(L,Q)$.
Since $ak<e$, $R_i(z)\le2^{ai}\le2^{ak\ell}\le2^{e\ell}$ for
$i\le k\ell$. By Lemma 2.1 there are at most
$c_1Q^\sigma2^{(1-\sigma)L}$ such $z$ in $[2^L,2^{L+1})$. By
Lemma 3.4 each accounts for at most $8c_2X2^{-L}$ starts
$x\le X$, as $z\ge m\ge2QC_a$. Summing over
$L\ge\lfloor\log_2m\rfloor$,
$$
 N_q(X,m)\le8c_1c_2XQ^\sigma\sum_{L\ge\lfloor\log_2m\rfloor}2^{-\sigma L}
 \le c_4X(Q/m)^\sigma,\qquad
 c_4=\frac{8c_1c_22^\sigma}{1-2^{-\sigma}} . \qquad\square
$$

**Proof of (a).** Let $m\ge c_3Q$. Then $m>Q/2$. By (1.2) a
positive start counted in (a) has a positive orbit and is counted
by $N_q(X,m)$. By (1.1) a negative start $-x$ has
$|T_q^i(-x)|=|T_{-q}^ix|$ and is counted by $N_{-q}(X,m)$. So the
count is at most $2c_4X(Q/m)^\sigma$. Let $m<c_3Q$. The count is
at most $2X\le2X(c_3Q/m)^\sigma\le2c_3X(Q/m)^\sigma$, since
$c_3>1$ and $\sigma<1$. So (a) holds with $C=\max(2c_4,2c_3)$.

## 5. Visits

Let $y\ge1$ with $m_y\ge c_3Q$. The first paragraph of Section 5
of the proof of L15323 holds as written. For $x\in P(y)$ and
$n=t_y(x)$ the sites $x_0,\dots,x_n$ are positive. Let $\tau$ be
the first index in $[0,n]$ where $\max_{0\le i\le n}D_i$ is
attained and $z=x_\tau$. Then $x\in A^q_z(\tau,J_\tau)$,
$t_y(z)=n-\tau$ and $D_i(z)\le0$ for $0\le i\le t_y(z)$. Write
$z\leadsto y$ when $z\ge1$, $t_y(z)$ is finite and $D_i(z)\le0$
for $0\le i\le t_y(z)$. Each such $z$ lies in $P(y)$, so
$z\ge m_y\ge2QC_a$.

**Lemma 5.1.** $W(y)\le10c_2\sum_{z\leadsto y}1/z$.

*Proof.* Every $x\in P(y)$ lies in a record cell of some
$z\leadsto y$, so Lemma 3.4 bounds the first term of $W(y)$ by
$8c_2\sum_{z\leadsto y}1/z$. For the second term fix $n$. A start
$x$ with $t_y(x)=n$ lies in $A^q_z(t,j)$ for some $z\leadsto y$,
$t=n-t_y(z)$ and some $j$. By Lemma 3.1, $x\ge Rz/2$, so
$\sum_{x\in A^q_z(t,j)}1/x\le2\mathcal L^q_z(t,j)/z$. For each
$z$ only the row $t=n-t_y(z)$ enters. Summing over $j$ by Lemma
3.3 and then over $z$ gives $2c_2\sum_{z\leadsto y}1/z$.
$\square$

**Lemma 5.2.** $\sum_{z\leadsto y}1/z\le c_5(Q/m_y)^\sigma$.

*Proof.* Take $z\leadsto y$ in $[2^L,2^{L+1})$. Then
$2^{L+1}>m_y$, so $2^L>m_y/2\ge Q$. Put $r=t_y(z)$ and
$\ell=\ell(L,Q)$.

If $r\ge k\ell$ then $R_i(z)\le2^{ai}\le2^{e\ell}$ for
$i\le k\ell$, and Lemma 2.1 leaves at most
$c_1Q^\sigma2^{(1-\sigma)L}$ such $z$. They contribute at most
$c_1(Q/2^L)^\sigma$.

If $r<k\ell$, fix $r$ and $j=J_r(z)$. By (1.3) at $z$,
$R_r(z)y=z+(q/3)\sum_{i<r,\ z_i\ {\rm odd}}R_i(z)$ with
$R_i(z)\le2^{ai}$, so $|R_r(z)y-z|\le QC_a2^{ar}\le QC_a2^{e\ell}$.
Here $R_r(z)=2^r3^{-j}$ is fixed by $(r,j)$. So $z$ lies in an
interval of length $2QC_a2^{e\ell}$, which holds at most
$3QC_a2^{e\ell}$ integers. At most $(1+k\ell)^2$ pairs $(r,j)$
occur. These $z$ contribute at most
$$
 3C_a(1+k\ell)^2Q\,2^{e\ell}2^{-L}\le3C_ac_0\,Q\,2^{(e+\eta)\ell}2^{-L}
 \le c_6\,Q\bigl(2^L/Q\bigr)^{e+\eta}2^{-L}
 =c_6\bigl(Q/2^L\bigr)^{\sigma+s},
$$
by (2.1) and $e+\eta=1-\sigma-s$, with $c_6=3C_ac_02^{L_0+2}$.
Since $2^L\ge Q$ and $s\ge0$, this is at most
$c_6(Q/2^L)^\sigma$.

Sum over $L\ge\lfloor\log_2m_y\rfloor$. Both parts together give
at most $(c_1+c_6)Q^\sigma\sum_L2^{-\sigma L}\le c_5(Q/m_y)^\sigma$
with $c_5=(c_1+c_6)2^\sigma/(1-2^{-\sigma})$. $\square$

**Proof of (b).** Lemmas 5.1 and 5.2 give
$W(y)\le10c_2c_5(Q/m_y)^\sigma$ whenever $m_y\ge c_3Q$. Clause
(b) holds with $c=c_3$.

## 6. Starts that never fall below themselves

Put $c_7=\max(1,\,k/(3e\ln2))$. Let $y\ge1$ with
$y_i=T_q^iy\ge y$ for all $i\ge0$. The orbit is positive, and by
(1.4)
$$
 R_i(y)=\frac y{y_i}\prod_{l<i,\ y_l\ {\rm odd}}
 \Bigl(1+\frac q{3y_l}\Bigr)\le\Bigl(1+\frac Q{3y}\Bigr)^i .
$$
Let $y\in[2^L,2^{L+1})$ with $2^L\ge c_7Q$, and put
$\ell=\ell(L,Q)$. For $i\le k\ell$,
$\log_2R_i(y)\le k\ell Q/(3\cdot2^L\ln2)\le e\ell$. By Lemma 2.1
at most $c_1Q^\sigma2^{(1-\sigma)L}$ such $y$ lie in
$[2^L,2^{L+1})$. Let $L_*$ be the least integer with
$2^{L_*}\ge c_7Q$. Fewer than $2^{L_*}<2c_7Q$ positive integers
lie below $2^{L_*}$. Summing over $L_*\le L\le\log_2M$,
$$
 \#\{1\le y\le M:\ T_q^iy\ge y\text{ for all }i\ge0\}
 \le2c_7Q+\frac{c_1}{1-2^{-(1-\sigma)}}\,Q^\sigma M^{1-\sigma}.
$$
If $M\ge Q$ then $Q\le Q^\sigma M^{1-\sigma}$, and the count is at
most $c_8Q^\sigma M^{1-\sigma}=c_8M(Q/M)^\sigma$ with
$c_8=2c_7+c_1/(1-2^{-(1-\sigma)})$. If $M<Q$ the count is at most
$M\le M(Q/M)^\sigma$. This is the first part of (c).

**Cycles.** By (1.2) every cycle other than $\{0\}$ has one sign.
The least member of a cycle of positive integers never falls
below itself, and distinct cycles have distinct least members.
So the cycles of $T_q$ with a member in $[1,M]$ number at most
the count above. By (1.1) the cycles of negative integers of
$T_q$ are the reflections of the positive cycles of $T_{-q}$,
and $|{-q}|=Q$. This gives the factor $2$ in (c).

## 7. The two forms with the exponent $g$

Write $\gamma=1-g-s>0$.

**Proof of (d).** Since $0<g<1-s$, the value $\sigma=g$ is
allowed in (a), (b) and (c).

**Proof of (e).** Let $A>1+g/\gamma=(1-s)/\gamma$. As $\sigma$
increases to $1-s$, the quotient $\sigma/(\sigma-g)$ decreases to
$(1-s)/\gamma$. Fix $\sigma$ with $g<\sigma<1-s$ and
$\sigma/(\sigma-g)\le A$. If $m\ge Q^A$ then
$Q^\sigma\le m^{\sigma/A}\le m^{\sigma-g}$, and (a) gives the
bound $CXm^{-g}$. The same step gives $W(y)\le Cm_y^{-g}$ when
$m_y\ge\max(cQ,Q^A)$. If $M\ge Q^A$ then
$Q^\sigma M^{1-\sigma}\le M^{\sigma-g}M^{1-\sigma}=M^{1-g}$, and
(c) gives the bound $CM^{1-g}$. $\square$
