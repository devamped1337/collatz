---
name: theory/models_computation/L15209_loss_sums_of_invariant_sets_of_3x_plus_d/_proof
desc: |
  Divide by d to reduce the pair n, n+|d| to adjacent 2-adic starts
  of 3x+1, which almost surely merge. Apply harmonic rigidity at the
  modulus |d|. An invariant set outside the chains that leave the
  positive integers contains a target prime to 6, whose predecessors
  have positive lower density. Cut by one residue type.
tags: []
sources: []
created: 2026-12-24T23:38:08Z
updated: 2026-12-26T07:20:57Z
---

# theory/models_computation/L15209_loss_sums_of_invariant_sets_of_3x_plus_d/_proof

***

This proves
[[theory/models_computation/L15209_loss_sums_of_invariant_sets_of_3x_plus_d/_index|L15209]].
The notation is that of the card. The proof uses
[[theory/models_computation/source_elimination/L12442_almost_sure_affine_coalescence/_index|L12442 for the merging of adjacent 2-adic starts, in (a) only]],
[[theory/models_computation/L15208_harmonic_rigidity_of_invariant_sets/_index|L15208 for the structure of a set with a finite loss sum, in (b)]],
[[theory/models_computation/tao_power_rate/L14133_density_from_the_least_invariant_element/_index|L14133 for the density of invariant sets of $3x+1$, in (c)]]
and
[[theory/models_computation/tao_power_rate/L14213_signed_arrivals_in_prescribed_residues/_index|L14213 for the density of the predecessors of a target prime to 6 under $g_d$, $d\ne1$, in (c)]].

Throughout $d$ is odd, $D=|d|$ and $g=g_d$. The complement of an
invariant set in the positive integers is invariant, and so is the
intersection of two invariant sets, directly from the definition.

## 1. Clause (a): merging at distance D

**The 2-adic map.** Let $T$ be the shortcut map of $3x+1$, extended to
$\mathbb Z_2$ by the same formulas, and extend $g$ in the same way.
The odd number $d$ is a unit of $\mathbb Z_2$, so $x$ and $x/d$ have
the same parity. For even $x$, $d\,T(x/d)=x/2$. For odd $x$,
$d\,T(x/d)=d(3x/d+1)/2=(3x+d)/2$. Hence

$$
g(x)=d\,T(x/d)\qquad(x\in\mathbb Z_2), \tag{1}
$$

and the orbits of $x$ under $g$ and of $x/d$ under $T$ have the same
parities.

**The input.** L12442 begins: "For every fixed
integer d>=0 and c, let X be Haar distributed on Z_2 and Y=3^d X+c.
For the shortcut 3x+1 map, almost surely there exists a finite common
clock t with T^t(X)=T^t(Y) and a_X(t)=d+a_Y(t)", where $a_X(t)$ and
$a_Y(t)$ count the odd steps among the first $t$. Its $d$ is an
exponent. Take that exponent 0 and $c=1$: for almost every $X$ the
starts $X$ and $X+1$ meet at some time $t$ with equal odd counts.

**Merged classes.** For $t\ge0$ let $M_t$ be the set of
$x\in\mathbb Z_2$ for which $g^t(x)=g^t(x+D)$ and the first $t$
iterates of $x$ and of $x+D$ (times $0$ to $t-1$) contain equally many
odd numbers.

*The sets $M_t$ increase.* Equal values at time $t$ are followed by
equal parities and equal values.

*Their union has measure 1.* Let $x$ be Haar distributed. If $d>0$ put
$X=x/d$. Then $x/d=X$ and $(x+D)/d=X+1$. If $d<0$ put $X=(x+D)/d$.
Then $(x+D)/d=X$ and $x/d=X+1$, because $D/d=-1$. In both cases $X$ is
Haar distributed, since multiplication by a unit and translation
preserve Haar measure. By (1) and the input, almost every $x$ lies in
some $M_t$.

*$M_t$ is a union of classes modulo $2^t$.* Let $x\in\mathbb Z_2$, let
$k\in\mathbb Z_2$, and let $u$ be the number of odd steps in the first
$t$ steps from $x$. Then the first $t$ parities of $x+2^tk$ are those
of $x$, and

$$
g^t(x+2^tk)=g^t(x)+3^uk . \tag{2}
$$

This is clear for $t=0$. For $t\ge1$ the starts $x$ and $x+2^tk$ have
the same parity, and one step takes the difference $2^tk$ to
$2^{t-1}k$ or to $2^{t-1}\cdot3k$; induction on $t$ gives (2). Let
$x\in M_t$. Then $x$ and $x+D$ have the same $u$. By (2) for both
starts, the values at time $t$ of $x+2^tk$ and of $x+2^tk+D$ are the
common value $g^t(x)=g^t(x+D)$ plus $3^uk$, and the odd counts are
unchanged. So $x+2^tk\in M_t$.

Let $m_t$ be the number of classes modulo $2^t$ in $M_t$. Then
$m_t/2^t$ is the Haar measure of $M_t$, and it tends to 1.

**Integers.** If $x\ge D$ is an integer, then $g(x)\ge x/2$, because
$(3x+d)/2\ge(3x-D)/2\ge x$ for odd $x$. Let $t\ge0$ and
$n\ge2^tD$. By induction on $i$,

$$
g^i(n)\ge2^{t-i}D\ge1\qquad(0\le i\le t), \tag{3}
$$

and the same holds for $n+D$. Let $E$ be invariant for $g$ and let
$n\ge2^tD$ lie in $M_t$. All iterates in (3) are positive, so
invariance applies at each step:

$$
n\in E\iff g^t(n)\in E\iff g^t(n+D)\in E\iff n+D\in E .
$$

So the set of $n\ge1$ for which exactly one of $n$, $n+D$ lies in $E$
is contained, up to finitely many elements, in the complement of
$M_t$, a union of $2^t-m_t$ classes modulo $2^t$. Its upper density is
at most $1-m_t/2^t$ for every $t$. So it is zero.

**Other distances.** Let $d$ be prime to 3, and let $E$ be the set of
positive multiples of $d$. For even $x$, $d\mid x\iff d\mid x/2$. For
odd $x$, $d\mid(3x+d)/2\iff d\mid3x\iff d\mid x$. So $E$ is invariant.
Let $k\ge1$ with $d\nmid k$. For every positive multiple $n$ of $d$,
$n\in E$ and $n+k\notin E$. These $n$ have density $1/D>0$. This
proves (a). $\square$

## 2. Clause (b)

Let $d$ be prime to 6.

**Unions of types.** Let $R\subseteq\mathbb Z/D$ with $2R=R=3R$ and
let $E$ be the set of positive integers with residue in $R$. Since 2
and 3 are units modulo $D$, $r\in R\iff2r\in R\iff3r\in R$. Modulo
$D$, $2g(x)$ is $x$ for even $x$ and $3x+d\equiv3x$ for odd $x$. So
$x\in E\iff g(x)\in E$ whenever both are positive, and $E$ is
invariant. For $t=\pm d$, $2n+t\equiv2n\pmod D$. So $n\in E$ and
$2n+t\ge1$ give $2n+t\in E$. No $n$ is a loss, and
$\mathcal L_d(E)=\mathcal L_{-d}(E)=0$.

**A finite loss sum.** Let $E$ be invariant with
$\mathcal L_t(E)<\infty$ for $t=d$ or $t=-d$. Apply L15208 with
$a=3$, $q=D$, $\varepsilon q=t$ and $f=1_E$. Its hypotheses hold:

- $a=3$ is not a power of 2, $q$ is odd, and $\gcd(q,3)=1$.
- (A1) and (A2). L15208 states them for the indicator of a set $E$
  that is invariant in the sense used here, for the map $x/2$,
  $(ax+c)/2$ with odd $c$, every positive divisor $q$ of $c$ and both
  signs, with $s=(c+a\varepsilon q)/2$. With $a=3$ and $c=d$ this is
  $s=(d+3t)/2$. It is $2d$ for $t=d$ and $-d$ for $t=-d$, a multiple
  of $q$ in both cases. In formulas, (A1) is $f(2n)=f(n)$ from
  $g(2n)=n$, and (A2) is $f(2n+t)=f(3n+s)$ from
  $g(2n+t)=(3(2n+t)+d)/2=3n+s$.
- (H) is the finiteness of the sum of $f(n)(1-f(2n+t))/n$ over the
  $n\ge1$ with $2n+t\ge1$. That sum is $\mathcal L_t(E)$.

L15208(a) gives a set $R$ of residues modulo $D$ with $2R=R=3R$ such
that $n\in E\iff n\bmod D\in R$ for all $n$ outside a set of natural
density zero. This is the second half of (b). $\square$

## 3. Clause (c)

Let $d$ be prime to 6. Write $U_d$ for the set of positive odd
multiples $u$ of 3 with $3u<-d$. Then $X_d=\{u2^k:u\in U_d,\ k\ge0\}$.
For $u\in U_d$ put $C_u=\{u2^k:k\ge0\}$.

**The set $X_d$.** For $d>0$ the set $U_d$ is empty. For $d<0$ the
condition is $3u<D$. For $-7\le d<0$, $D\le7<9\le3u$, so $U_d$ is
empty. For $d\le-11$, $3\cdot3=9<11\le D$, so $3\in U_d$. In all cases
$U_d$ is finite. Each $C_u$ has at most $1+\log_2N$ members up to
$N\ge1$. So $X_d$ is a finite union of sets of natural density zero,
and it has natural density zero.

**The chains are invariant.** Let $u\in U_d$. Then $3u+d<0$, so
$g(u)=(3u+d)/2\le-1$. Let $x\ge1$ with $g(x)\ge1$. If $x$ is even,
then $x=u2^k$ with $k\ge1$ if and only if $x/2=u2^{k-1}$, since $u$
is odd; so $x\in C_u\iff g(x)\in C_u$. If $x$ is odd, then $x\ne u$,
because $g(u)<1$, so $x\notin C_u$. And $2g(x)=3x+d$ is prime to 3,
because $3\nmid d$, so $g(x)$ is not a multiple of 3 and
$g(x)\notin C_u$. So $C_u$ is invariant. A point lies in the union
$X_d$ exactly when it lies in one of the $C_u$, so $X_d$ is invariant
as well.

**A member prime to 6.** Let $F$ be an invariant set that is not
contained in $X_d$, and take $x\in F\setminus X_d$. For even $y$,
$g(y)=y/2\ge1$, so halving $x$ until it is odd gives an odd $u\in F$
with $x=u2^j$. Since $x\notin X_d$, $u\notin U_d$. If $3\nmid u$, then
$u$ is a member of $F$ prime to 6. Otherwise $3\mid u$ and
$3u\ge-d$, and $3u\ne-d$ since $3\nmid d$. So $3u+d$ is even and
positive, $y=g(u)\ge1$, and $y\in F$. Since $2y=3u+d$ is prime to 3,
halving $y$ until it is odd gives a member $z$ of $F$ prime to 6.

**Density.** Let $F$ and $z$ be as above.

For $d=1$, L14133 states that for every nonempty set $B$ of positive
integers with $x\in B\iff T(x)\in B$ for all $x\ge1$ the natural
density $d(B)$ exists and $d(B)\ge c/(2\min B)$ with an absolute
$c>0$. Since $T(x)\ge1$ for $x\ge1$, these are the invariant sets of
$g_1=T$, and $F$ has positive density.

For $d\ne1$, L14213 is stated for the map $T_c$, which is $x/2$ on
even $x$ and $(3x+c)/2$ on odd $x$, so $T_c=g_c$. Its statement
reads: "Take a signed integer $c$ and positive integer $z$, each
prime to six", with $q=|c|$, $D=z+q$ in its notation and
$m=\log(X/D)$; "All bounds are uniform for $m$ sufficiently large";
it counts centers $X/2<x<3X/4$ in one prescribed class modulo
$2^d3^e$, $0\le d,e\le\delta m$, puts $V=X/(D2^d3^e)$, and "A visit
from above means that every site before the hit exceeds $z$". Its
display (1) is

$$
\#\{x\text{ visiting }z\text{ from above by }H_*
\text{ with last odd predecessor }a\}\gg V .
$$

Its $d$ and $e$ are exponents of the class, not the offset of this
page. Take both 0, so that the class contains every integer, and take
$c=d$. The hypotheses hold: $d$ and $z$ are prime to 6 and $z\ge1$.
So there are $\kappa>0$ and $X_0$ such that for every $X\ge X_0$ at
least $\kappa X/(z+D)$ integers $x\in(X/2,3X/4)$ have $g^k(x)=z$ for
some $k\ge0$ with $g^i(x)>z$ for $0\le i<k$. Each such $x$ lies in
$F$: for $i<k$ both $g^i(x)$ and $g^{i+1}(x)$ are at least $z\ge1$,
so invariance gives $g^i(x)\in F\iff g^{i+1}(x)\in F$, and
$g^k(x)=z\in F$. For $N\ge3X_0/4$ take $X=4N/3$. Then
$(X/2,3X/4)=(2N/3,N)\subseteq[1,N]$, so

$$
\#\bigl(F\cap[1,N]\bigr)\ge\frac{4\kappa}{3(z+D)}\,N ,
$$

and $F$ has positive lower density. This proves the first sentence
of (c).

**The equivalence.** Let $E$ be invariant.

*A set that agrees with a union of types off $X_d$ has finite loss
sums.* Let $U$ be a union of types with residue set $R$ and with
$E\triangle U\subseteq X_d$, and let $t\in\{d,-d\}$. Let $n$ be a
loss of $E$ at step $t$. If $n\notin U$, then
$n\in E\setminus U\subseteq X_d$. If $n\in U$, then
$2n+t\equiv2n\pmod D$ and $2R=R$, so $2n+t\in U$; as
$2n+t\notin E$, it lies in $U\setminus E\subseteq X_d$. It is odd, and
the odd members of $X_d$ are the elements of $U_d$, so $n=(u-t)/2$
with $u\in U_d$. Hence

$$
\mathcal L_t(E)\le\sum_{n\in X_d}\frac1n
+\sum_{\substack{u\in U_d\\u>t}}\frac2{u-t}
=\sum_{u\in U_d}\frac2u+\sum_{\substack{u\in U_d\\u>t}}\frac2{u-t},
$$

a finite sum of finitely many terms.

*A finite loss sum gives agreement off $X_d$.* Let
$\mathcal L_d(E)$ or $\mathcal L_{-d}(E)$ be finite, and let $U$ be
the union of types that (b) provides, so that $E\triangle U$ has
density zero. For a residue type $\rho\subseteq\mathbb Z/D$ let $W$ be
the set of positive integers with residue in $\rho$. It is invariant
by (b). The complement of $X_d$ is invariant, and so are
$V_1=(W\cap E)\setminus X_d$ and $V_2=(W\setminus E)\setminus X_d$,
as intersections of invariant sets. Neither meets $X_d$, so each is
empty or not contained in $X_d$. The type $\rho$ lies in $R$ or is
disjoint from it. If it is disjoint, then $V_1\subseteq E\setminus U$
has density zero, so by the first sentence of (c) it is empty, and
$W\cap(E\triangle U)=W\cap E\subseteq X_d$. If $\rho\subseteq R$, then
$V_2\subseteq U\setminus E$ has density zero, so it is empty, and
$W\cap(E\triangle U)=W\setminus E\subseteq X_d$. The sets $W$ cover
$\mathbb Z_{>0}$. So $E\triangle U\subseteq X_d$.

For $d\ge-7$ the set $X_d$ is empty, and the third condition says
$E=U$. For $d=1$ there is one residue type modulo 1, and the unions of
types are $\emptyset$ and $\mathbb Z_{>0}$.

**The chain of 3.** Let $d\le-11$, so $3\in U_d$, and let
$E=C_3=\{3\cdot2^k:k\ge0\}$. It is invariant by the paragraph on
chains. It has at most $1+\log_2N$ members up to $N$, so its natural
density is zero. Every loss lies in $E$, so for $t=\pm d$

$$
\mathcal L_t(E)\le\sum_{k\ge0}\frac1{3\cdot2^k}=\frac23 .
$$

A nonempty union of types contains every positive integer of some
residue class modulo $D$, so its density is at least $1/D>0$. As $E$
is nonempty with density zero, it is not a union of types. For
$d=-11$ every member is a loss at step 11, since $2n+11\ge17$ is odd,
so that sum is $2/3$. At step $-11$ the losses are the members
$n\ge6$, since $2n-11$ is odd, at least 1 for $n\ge6$, and equal to 3
only at $n=7\notin E$; that sum is $1/3$. $\square$

## 4. Clause (d)

Let $g=g_{-1}$, so $g(x)=x/2$ for even $x$ and $(3x-1)/2$ for odd $x$.
It maps positive integers to positive integers, and $X_{-1}$ is empty.
By (c), with one residue type modulo 1, an invariant $E$ that is
neither empty nor $\mathbb Z_{>0}$ has neither $\mathcal L_1(E)$ nor
$\mathcal L_{-1}(E)$ finite. The terms are positive, so both sums are
$\infty$.

**The three basins.** The map $g$ has the cycles

$$
1\to1,\qquad5\to7\to10\to5,
$$

$$
17\to25\to37\to55\to82\to41\to61\to91\to136\to68\to34\to17 .
$$

They are disjoint. A start $x$ reaches a given cycle if and only if
$g(x)$ does: if $x$ lies on the cycle, so does $g(x)$, and otherwise
the visit comes after time 0. So each basin is an invariant set. An
orbit that enters one cycle never leaves it, so the three basins are
disjoint. Each contains its cycle, so each is nonempty and different
from $\mathbb Z_{>0}$, and both of its loss sums are infinite.
$\square$
