---
name: theory/spine_potential/L15214_transfer_threshold_is_sharp_from_the_axioms/_proof
desc: |
  The preimages of the chain model and its three axioms, its zero-charge
  runs shorter than the bit length, a chain list whose score grows
  without bound, the predecessor input from base-3 intervals, and the
  count: a list off the chain is short by the margin or by the horizon,
  so a counted start divides by 3 down to a chain element above the
  floor. The lower bound is the transfer of L15213, and the consequence
  follows.
tags: []
sources: []
created: 2026-12-24T23:38:08Z
updated: 2026-12-24T23:38:08Z
---

# theory/spine_potential/L15214_transfer_threshold_is_sharp_from_the_axioms/_proof

[[theory/spine_potential/L15214_transfer_threshold_is_sharp_from_the_axioms/_index|..]]

***

This page proves
[[theory/spine_potential/L15214_transfer_threshold_is_sharp_from_the_axioms/_index|L15214]].
The definitions are those of
[[theory/spine_potential/L15213_axiomatic_count_to_orbit_transfer/_index|L15213]],
recalled below. Sections 1 to 5 and the upper bound of section 6 use
nothing else. The lower bound of section 6 is clause (a) of L15213.
Section 7 proves clause (e) from clauses (a) to (c) and the upper bound
in (d). Section 8 compares the model with $3x+1$ and is not used.

## Setting

$b(x)=\lfloor\log_2x\rfloor+1$ is the bit length. For real $t\ge0$ an
integer $z\ge1$ has more than $t$ bits exactly when
$z\ge2^{\lfloor t\rfloor}$.

**The definitions of L15213.** A *funnel system* is an infinite set
$\Omega$ of positive integers, a subset $\Omega_0$, a map
$S:\Omega\to\Omega_0$ and a charge $c:\Omega\to[0,1]$, with integers
$c_1,c_2,c_3\ge1$ such that (G) $b(Sx)\le b(x)+c_1$ for every
$x\in\Omega$; (Br) every $u\in\Omega_0$ has two distinct preimages in
$\Omega_0$, each at least $u$ and of at most $b(u)+c_2$ bits; (M) for
every $u\in\Omega_0$ and every integer $H\ge1$, at most $c_3H$
elements $x<2^H$ of $\Omega$ have $Sx=u$. Each axiom with a constant
holds with every larger constant.

A *list* of length $j\ge1$ at $y\in\Omega$ is $(y_0,\ldots,y_{j-1})$
with $y_i=S^i(y)$, when these terms are distinct. For $0\le i<j$,
$g(i,j)=\sum_{i\le k<j-1}c(y_k)$ and
$\sigma_a(i,j)=(j-i)-a\,g(i,j)$. The list *passes at $a$* when
$\sigma_a(i,j)>0$ for every $0\le i<j$. A real $a\ge0$ is
*admissible* when there are real $\Lambda,B$ with
$\sigma_a(0,j)\le\Lambda\,b(y)+B$ for every $y\in\Omega$ and every
list at $y$.

For real $A>0$, $0<\varepsilon<1$, $L>0$ and $0<\tau<1$,
$D_\tau(h)$ is the number of $y\in\Omega$ of $h$ bits that have a list
of some length $j\ge Lh$ that passes at $A$, has
$\sigma_A(0,j)\ge\varepsilon j$ and has every term at least
$2^{\lfloor\tau h\rfloor}$; and
$d_\tau=\limsup_h\log_2(1+D_\tau(h))/h$. For $v\in\Omega_0$, real
$D>0$ and an integer $H\ge1$, $N_D(v,H)$ is the number of $x<2^H$ in
$\Omega$ with $S^p(x)=v$ for some $0\le p\le DH$, and
$$
 \Phi(\lambda)=\sup_{D>0}\ \liminf_{H\to\infty}\ \frac1H\,
 \min\{\log_2N_D(v,H):v\in\Omega_0,\ b(v)\le\lambda H\}
 \qquad(\lambda>0),
$$
with $\log_20=-\infty$.

A *zero-charge run* at $x$ is a sequence $x,Sx,\ldots,S^{n-1}x$ of
$n\ge1$ terms, each of charge 0.

**The chain model.** $\Omega=\Omega_0$ is the set of positive
integers. The chain is $z_0=17$, $z_{i+1}=z_i+\lfloor z_i/2\rfloor+1$,
and $Z=\{z_0,z_1,\ldots\}$. Put $S(z_i)=z_{i+1}$, $S(1)=S(2)=1$, and
$S(x)=\lfloor x/3\rfloor$ for every other $x$, which is then at least
3. The charge is $c(z_i)=1$ when $i$ is a positive square
($i=1,4,9,\ldots$), $c(z_i)=0$ for the other $i$, and $c(x)=1$ for
$x\notin Z$.

## 1. The chain

Since $z_i/2-1/2\le\lfloor z_i/2\rfloor\le z_i/2$,
$$
 \tfrac32z_i<\tfrac{3z_i+1}2\le z_{i+1}\le\tfrac32z_i+1\le2z_i,
 \qquad z_{i+1}+2\le\tfrac32(z_i+2). \tag{1}
$$
The chain increases, so $z_i\ge17$ and
$z_{i+1}-z_i=\lfloor z_i/2\rfloor+1\ge9$. By (1),
$17\,(3/2)^i\le z_i\le19\,(3/2)^i$. Two chain elements $z<z'$ have
$z'/z>3/2$, and $z_{i+2}/z_i>9/4>2$.

## 2. The preimages and the axioms

**The preimages.** Let $u\ge1$. An element $x\in Z$, $x=z_i$, has
$Sx=z_{i+1}$, so it is a preimage of $u$ exactly when $u=z_{i+1}$. The
elements 1 and 2 are preimages of 1 only. An element $x\ge3$ off $Z$
has $Sx=\lfloor x/3\rfloor$, which is $u$ exactly when
$x\in\{3u,3u+1,3u+2\}$. These three integers are at least 3, and at
most one of them is in $Z$, since chain elements differ by at least 9.
So the preimages of $u$ are
$$
 \{3u,3u+1,3u+2\}\setminus Z,\quad\text{and }z_{i-1}\text{ if }
 u=z_i\text{ with }i\ge1,\quad\text{and }1,2\text{ if }u=1. \tag{2}
$$

**(G) with $c_1=1$.** Off $Z$, $Sx\le x$. On $Z$, $z_{i+1}\le2z_i$ by
(1). In both cases $b(Sx)\le b(x)+1$.

**(Br) with $c_2=2$.** By (2) at least two of $3u,3u+1,3u+2$ are
preimages of $u$. They are distinct and greater than $u$. For $u\ge2$,
$3u+2\le4u<2^{b(u)+2}$; for $u=1$, $3u+2=5$ has $3=b(1)+2$ bits.

**(M) with $c_3=2$.** By (2) the element 1 has the five preimages
$1,2,3,4,5$, and every $u\ge2$ has at most four, all of them at least
6: the three integers of (2) are at least 6, and a chain element is at
least 17. Let $H\ge1$. Below $2^1$ the only element is 1, a preimage
of 1 alone. Below $2^2$ the elements are 1, 2, 3, which are three
preimages of 1, and $3\le2\cdot2$. For $H\ge3$, every $u$ has at most
$5\le2H$ preimages. So at most $2H$ elements $x<2^H$ have $Sx=u$.

$\Omega$ is infinite, $S$ maps $\Omega$ into $\Omega_0=\Omega$, and
$c$ takes values in $\{0,1\}$. So the model is a funnel system with
$(c_1,c_2,c_3)=(1,2,2)$, and also with $(1,6,2)$.

## 3. Zero-charge runs

An element off $Z$ has charge 1, so a zero-charge run starts at some
$z_i$ with $i$ not a positive square, and its terms are
$z_i,z_{i+1},\ldots$. The run ends before the first index above $i$
that is a positive square. By section 1, since $17>2^4$ and
$(3/2)^2>2$,
$$
 b(z_i)>\log_2z_i\ge\log_217+i\log_2\tfrac32>4+\tfrac i2 .
$$
For $i=0$ the next square is 1, and the run has one term, while
$b(z_0)=5$. Otherwise $n^2<i<(n+1)^2$ for some integer $n\ge1$, and the
run has at most $(n+1)^2-i\le2n$ terms, while
$$
 b(z_i)>4+\frac{n^2+1}2=2n+\frac{(n-2)^2+5}2>2n .
$$
So every zero-charge run at $x$ has fewer than $b(x)$ terms. With
section 2 this is clause (a).

## 4. No slope is admissible

The chain list at $z_0$ of length $j$ is $(z_0,\ldots,z_{j-1})$. Its
terms increase, so they are distinct, and it is a list. Its inner
charge is
$$
 g(0,j)=\#\{1\le k\le j-2:\ k\text{ a square}\}
 =\begin{cases}0,&j\le2,\\ \lfloor\sqrt{j-2}\rfloor,&j\ge3,\end{cases}
$$
which is at most $\sqrt j$. Let $a\ge0$ and real $\Lambda,B$ be given.
Then $\sigma_a(0,j)\ge j-a\sqrt j$, which tends to infinity with $j$,
while $\Lambda\,b(z_0)+B=5\Lambda+B$ is fixed. So
$\sigma_a(0,j)>\Lambda\,b(z_0)+B$ for some $j$, and $a$ is not
admissible. This is clause (b).

## 5. The input and the profile

**The input.** Let $v\ge1$ and let $X\ge9v$ be real. Let $k$ be the
largest integer with $(v+1)3^k\le X$. It exists and is at least 1,
since $3(v+1)\le6v<X$. Then $(v+1)3^{k+1}>X$, so
$$
 3^k>\frac X{3(v+1)},\qquad 3^k\le\frac X{v+1}\le\frac X2,\qquad
 k<\log_2X . \tag{3}
$$
Let $I=[v3^k,(v+1)3^k)$, an interval of $3^k$ integers below $X$. For
$x\in I$ and $0\le l\le k$ put $x_l=\lfloor x/3^l\rfloor$, so
$x_{l+1}=\lfloor x_l/3\rfloor$, $x_k=v$, and $x_l\ge3v\ge3$ for
$l<k$. If no $x_l$ with $l<k$ is in $Z$, then $S(x_l)=x_{l+1}$ for
every $l<k$, and $S^k(x)=v$.

For each $l<k$ the map $x\mapsto x_l$ takes $I$ onto
$J_l=[v3^{k-l},(v+1)3^{k-l})$, and each value $3^l$ times. So at most
$3^l\,\#(Z\cap J_l)$ elements $x$ of $I$ have $x_l\in Z$.

- If $v\ge2$, two elements of $J_l$ have a ratio below
  $(v+1)/v\le3/2$, while two chain elements have a ratio above $3/2$.
  So $J_l$ holds at most one chain element. At most
  $\sum_{l<k}3^l=(3^k-1)/2$ elements of $I$ are lost, and at least
  $(3^k+1)/2>3^k/2$ remain. By (3) and $6(v+1)\le9v$,
  $3^k/2>X/(6(v+1))\ge X/(9v)$.

- If $v=1$, $J_l=[3^{k-l},2\cdot3^{k-l})$. Since $z_{i+2}>2z_i$ it
  holds at most two chain elements, and none unless
  $2\cdot3^{k-l}>17$, that is $l\le k-2$. At most
  $\sum_{l\le k-2}2\cdot3^l=3^{k-1}-1$ elements of $I$ are lost, and
  more than $\tfrac23\,3^k>\tfrac23\cdot\tfrac X6=X/9$ remain.

So at least $X/(9v)$ integers $1\le x<X$ have $S^p(x)=v$ for some
$0\le p\le k\le\log_2X$. This is the first sentence of clause (c).

**The lower bound for the profile.** Let $0<\lambda<1$ and let $H$ be
so large that $2^{(1-\lambda)H}\ge9$. A target $v$ with
$b(v)\le\lambda H$ has $v<2^{\lambda H}$, so $X=2^H>9v$. By the
input, at least $2^H/(9v)>2^{(1-\lambda)H}/9$ integers $x<2^H$ reach
$v$ within $\log_2X=H$ steps. So $N_1(v,H)>2^{(1-\lambda)H}/9$ for
every such $v$, the lower limit at $D=1$ is at least $1-\lambda$, and
$\Phi(\lambda)\ge1-\lambda$.

**The upper bound for the profile.** Let $D>0$, $0<\lambda<1$, and let
$H$ be so large that $k=\lfloor\lambda H\rfloor\ge1$. The targets with
$b(v)\le k$ are $1,\ldots,2^k-1$. Each $x<2^H$ meets at most $DH+1$
elements $S^p(x)$ with $0\le p\le DH$. So the sum of $N_D(v,H)$ over
these targets is at most $2^H(DH+1)$, and since
$2^k-1\ge2^{k-1}>2^{\lambda H-2}$, the least of them is at most
$$
 \frac{2^H(DH+1)}{2^k-1}<2^{(1-\lambda)H+2}(DH+1).
$$
Dividing $\log_2$ of it by $H$ gives at most
$1-\lambda+(2+\log_2(DH+1))/H$, which tends to $1-\lambda$. So the
lower limit is at most $1-\lambda$ for every $D$, and
$\Phi(\lambda)\le1-\lambda$. With the lower bound,
$\Phi(\lambda)=1-\lambda$ for $0<\lambda<1$. This is clause (c).

## 6. The count

**The upper bound.** Let $A>0$, $0<\varepsilon<1$, $L>0$ and
$0<\tau<1$, put $t=\lfloor\tau h\rfloor$, and let $y$ of $h$ bits be
counted by $D_\tau(h)$ through a list $(y_0,\ldots,y_{j-1})$ with
$j\ge Lh$. Call $h$ *large* when one of these holds:

- (i) $A>1-\varepsilon$ and $h>A/((A+\varepsilon-1)L)$;
- (ii) $h\ge2/\tau$ and $(L\log_23-1+\tau)\,h>1+\log_23$.

When $A>1-\varepsilon$, every $h$ above a bound is large by (i). When
$L>(1-\tau)/\log_23$, the factor $L\log_23-1+\tau$ is positive, and
every $h$ above a bound is large by (ii).

*The list meets the chain when $h$ is large.* Suppose that no term of
the list is in $Z$. Then every charge in it is 1.

- In case (i), $g(0,j)=j-1$ and $\sigma_A(0,j)=A-(A-1)j$. The margin
  $\sigma_A(0,j)\ge\varepsilon j$ says $A\ge(A-1+\varepsilon)j$. Here
  $A-1+\varepsilon>0$, so
  $$
   j\le\frac A{A+\varepsilon-1},\qquad
   h\le\frac jL\le\frac A{(A+\varepsilon-1)L},
  $$
  against (i).

- In case (ii), $t>\tau h-1\ge1$, so every term is at least
  $2^t\ge4$. The terms are off $Z$ and not 1 or 2, so
  $y_{l+1}=\lfloor y_l/3\rfloor$, and by induction
  $y_{j-1}=\lfloor y/3^{j-1}\rfloor$. From $y_{j-1}\ge2^t$ and $y<2^h$,
  $3^{j-1}2^t\le y<2^h$, so
  $$
   (j-1)\log_23<h-t<(1-\tau)h+1 .
  $$
  With $j\ge Lh$ this gives $(L\log_23-1+\tau)\,h<1+\log_23$, against
  (ii).

So for large $h$ some term of the list is in $Z$. When
$A+\varepsilon\le1$ the margin holds at every $j$ for a list off the
chain, and only the horizon can make the step work.

*The start lies over a chain element above the floor.* Let $q$ be the
least index with $y_q\in Z$, and $z=y_q$. A term 1 or 2 is followed
only by the term 1, which is not in $Z$; so no $y_l$ with $l<q$ is 1 or
2. The terms $y_l$ with $l<q$ are off $Z$ and at least 3, so
$y_{l+1}=\lfloor y_l/3\rfloor$, and by induction
$y_q=\lfloor y/3^q\rfloor$. Hence
$$
 z\,3^q\le y<(z+1)\,3^q,\qquad z\in Z,\qquad z\ge2^t,
$$
the last because $z$ is a term of the list.

*The count.* For a fixed $z$, the intervals $[z3^q,(z+1)3^q)$ that
meet $[1,2^h)$ have $z3^q<2^h$. If there are any, let $Q$ be the
largest such $q$; then they hold at most
$$
 \sum_{q\le Q}3^q=\frac{3^{Q+1}-1}2<\frac32\,3^Q<\frac32\cdot\frac{2^h}z
$$
integers. Let $z_m$ be the least chain element with $z_m\ge2^t$. By
section 1, $z_{m+n}\ge(3/2)^nz_m$, strictly for $n\ge1$, so
$\sum_{n\ge0}1/z_{m+n}<3/z_m\le3\cdot2^{-t}$. Summing over the chain
elements $z\ge2^t$,
$$
 D_\tau(h)<\frac92\,2^{h-\lfloor\tau h\rfloor}
 \qquad(h\text{ large}). \tag{4}
$$
Then $\log_2(1+D_\tau(h))<h-\tau h+1+\log_2(11/2)<(1-\tau)h+4$ for
large $h$. So $d_\tau\le1-\tau$ when $A>1-\varepsilon$ or
$L>(1-\tau)/\log_23$.

**The lower bound.** Clause (a) of L15213 says: in every funnel system,
if some real $a>A/(1-\varepsilon)$ is not admissible, then
$d_\tau\ge\Phi(\lambda)$ for every $0<\tau<1$ and every $\lambda>\tau$.
Its hypotheses hold for every $A>0$, $0<\varepsilon<1$ and $L>0$: the
model is a funnel system by section 2, and by section 4 no real
$a\ge0$ is admissible, in particular $a=A/(1-\varepsilon)+1$ is not. So
$d_\tau\ge\Phi(\lambda)=1-\lambda$ for every $\lambda$ in $(\tau,1)$,
by section 5, and letting $\lambda\to\tau$ gives $d_\tau\ge1-\tau$.
With the upper bound, $d_\tau=1-\tau$ when $A>1-\varepsilon$ or
$L>(1-\tau)/\log_23$. This is clause (d). $\blacksquare$

## 7. The consequence

Let $A>0$, $0<\varepsilon<1$, $L>0$ and $\theta:(0,1)\to\mathbb R$,
and suppose that $d_\tau\ge\theta(\tau)$ for every $\tau\in(0,1)$ in
every funnel system in which (G) holds with $c_1=1$, every zero-charge
run at every $x$ has fewer than $b(x)$ terms,
$\Phi(\lambda)\ge1-\lambda$ for $0<\lambda<1$, and some real
$a>A/(1-\varepsilon)$ is not admissible. The chain model is such a
system, by sections 2 to 5. Let $\tau\in(0,1)$ with $A>1-\varepsilon$
or $L>(1-\tau)/\log_23$. In the chain model $d_\tau\ge\theta(\tau)$,
and by the upper bound of section 6, $d_\tau\le1-\tau$. Hence
$\theta(\tau)\le d_\tau\le1-\tau$. When $L\ge1/\log_23$, every $\tau$
in $(0,1)$ has $L>(1-\tau)/\log_23$. This is clause (e). $\blacksquare$

The lower bound of section 6 is not used here. The same argument
applies to an implication that also assumes any other property the
chain model has, for instance (Br) with $c_2=2$, (M) with $c_3=2$, the
input of clause (c), or that every slope fails.

## 8. Comparison with 3x + 1

This section is not used. In the funnel system of clause (b) of
L15213, on the odd integers with $S(x)$ the odd part of $3x+1$ and
$c(x)=0$ exactly when $v_2(3x+1)=1$, the constants are $(1,6,2)$ and
$\Phi(\lambda)=1-\lambda$ for $0<\lambda<1$, the lower bound there
coming from L13795. So the chain model meets every lower bound on the
profile on $(0,1)$ that $3x+1$ meets.

A zero-charge run $x,\ldots,S^{n-1}x$ of $3x+1$ has
$S^{i+1}x=(3S^ix+1)/2$ for $i<n$, so $S^{i+1}x+1=\tfrac32(S^ix+1)$ and
$2^n(S^nx+1)=3^n(x+1)$. As $S^nx+1$ is even, $2^{n+1}$ divides $x+1$,
and $n\le\log_2(x+1)-1<b(x)$. The runs of the chain model have fewer
than $b(x)$ terms as well (section 3).

## 9. What was checked by program

The [[theory/spine_potential/L15214_transfer_threshold_is_sharp_from_the_axioms/evidence/_index|evidence]]
checks (1) on the first 3200 chain elements, (2) and the three axioms
against a full table of preimages, the runs of section 3, the inner
charge of section 4, the input of section 5 at every target for
$X=2^H$, $H\le18$, and at sampled integer $X$, the losses of section 5
start by start, the two sums of section 6, the length bound of case
(ii) of section 6, and the bound (4) on the set of starts that section 6
counts in both cases, with the starts counted through lists of bounded
length. The upper exponent, and the lower bound that clause
(a) of L15213 gives, are not tested.
