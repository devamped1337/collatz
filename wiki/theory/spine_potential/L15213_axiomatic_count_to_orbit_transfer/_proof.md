---
name: theory/spine_potential/L15213_axiomatic_count_to_orbit_transfer/_proof
desc: |
  Long passing lists at high heads, a side branch that no small element
  reaches, a root moved down to a least term, and the count with any
  predecessor profile, from three axioms on the map. Then the odd map
  3x + 1 as an instance, its exact profile, the order of the counts in
  their parameters, and the same axioms for 3x - 1 and 5x + 1.
tags: []
sources: []
created: 2026-12-24T23:38:08Z
updated: 2026-12-26T07:20:57Z
---

# theory/spine_potential/L15213_axiomatic_count_to_orbit_transfer/_proof

[[theory/spine_potential/L15213_axiomatic_count_to_orbit_transfer/_index|..]]

***

This page proves
[[theory/spine_potential/L15213_axiomatic_count_to_orbit_transfer/_index|L15213]].
Sections 1 to 6 prove clause (a) and use nothing but the axioms. They
carry the construction in sections 1 to 5 of the proof of
[[theory/spine_potential/L15000_depth_count_threshold_one_half/_proof|L15000]]
over to an abstract map, and are written out in full, so nothing is
taken from that page as a premise. Sections 7 and 8 prove clause (b).
They use the definition of an admissible slope and clause (a) of
[[theory/spine_potential/L13523_power_saving_run_slope_reduction/_index|L13523]],
and the count for a general target in the statement of
[[theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound/_index|L13795]]
at $e=0$. Section 9 proves clause (c). Section 10 checks the axioms for
$3x-1$ and $5x+1$; no clause uses it.

## Setting

$b(x)=\lfloor\log_2x\rfloor+1$ is the bit length. For real $t\ge0$ an
integer $z\ge1$ has more than $t$ bits exactly when
$z\ge2^{\lfloor t\rfloor}$.

**Funnel systems.** $\Omega$ is an infinite set of positive integers,
$\Omega_0\subseteq\Omega$, $S:\Omega\to\Omega_0$ is a map and
$c:\Omega\to[0,1]$ is a charge. There are integers $c_1,c_2,c_3\ge1$
with these properties.

- **(G)** $b(Sx)\le b(x)+c_1$ for every $x\in\Omega$.
- **(Br)** Every $u\in\Omega_0$ has two distinct preimages
  $p,p'\in\Omega_0$ with $p,p'\ge u$ and $b(p),b(p')\le b(u)+c_2$.
- **(M)** For every $u\in\Omega_0$ and every integer $H\ge1$, at most
  $c_3H$ elements $x<2^H$ of $\Omega$ have $Sx=u$.

**Lists.** Write $y_i=S^i(y)$. A list of length $j\ge1$ at
$y\in\Omega$ is $(y_0,\ldots,y_{j-1})$ when these terms are distinct.
For $0\le i\le j$ put
$$
 g(i,j)=\sum_{i\le k<j-1}c(y_k),\qquad
 \sigma_a(i,j)=(j-i)-a\,g(i,j).
$$
The last term of a list is not charged, and $g(j,j)=0$. The list
*passes at $a$* when $\sigma_a(i,j)>0$ for every $0\le i<j$. Since
$c\ge0$, a list that passes at $a$ passes at every $a'$ with
$0\le a'\le a$. A suffix of a list is a list at its first term, and a
suffix of a list that passes at $a$ passes at $a$. A real $a\ge0$ is
*admissible* when there are real $\Lambda,B$ with
$\sigma_a(0,j)\le\Lambda\,b(y)+B$ for every $y\in\Omega$ and every list
at $y$.

**The count.** For real $A>0$, $0<\varepsilon<1$, $L>0$ and
$0<\tau<1$, $D_\tau(h)$ is the number of $y\in\Omega$ of $h$ bits that
have a list of some length $j\ge Lh$ that passes at $A$, has
$\sigma_A(0,j)\ge\varepsilon j$, and has every term at least
$2^{\lfloor\tau h\rfloor}$. Put
$d_\tau=\limsup_h\log_2(1+D_\tau(h))/h$; so $d_\tau\ge0$.

**The profile.** For $v\in\Omega_0$, real $D>0$ and an integer
$H\ge1$, $N_D(v,H)$ is the number of $x<2^H$ in $\Omega$ with
$S^px=v$ for some $0\le p\le DH$. With $\log_20=-\infty$, and with $H$
tending to infinity through the integers, put
$$
 \Phi(\lambda)=\sup_{D>0}\ \liminf_{H\to\infty}\ \frac1H\,
 \min\{\log_2N_D(v,H):v\in\Omega_0,\ b(v)\le\lambda H\}
 \qquad(\lambda>0).
$$
$\Omega_0$ is not empty, since $S$ maps $\Omega$ into it. So for large
$H$ the minimum is over a finite set that is not empty.

**The constants of the proof of (a).** Let $a>A/(1-\varepsilon)$ be not
admissible and let $\lambda>\tau$. If $\Phi(\lambda)\le0$, then
$d_\tau\ge0\ge\Phi(\lambda)$. So let $0<\varphi<\Phi(\lambda)$. By the
definition of $\Phi$ there are $D>0$ and an integer $H_0\ge1$ with
$$
 N_D(v,H)\ge2^{\varphi H}\qquad
 (H\ge H_0,\ v\in\Omega_0,\ b(v)\le\lambda H). \tag{1}
$$
Fix $\eta$ with $\tau<\eta<1$ and $\tau/\eta<\lambda$, and then
$\eta<\eta'<\eta_1<1$. Put
$$
 \mu=1-\frac Aa-\varepsilon,\qquad
 C=\frac{2D}\tau+\frac{2D\eta}{\tau(1-\eta)}+1,\qquad
 K=\max\Bigl(\frac{(A+1)C}\mu,\ \frac{2L}\tau,\ 1\Bigr). \tag{2}
$$
Here $\mu>0$ because $a>A/(1-\varepsilon)$. All these numbers are fixed
from now on. Also $a>A$, so a list that passes at $a$ passes at $A$.

## 1. The earliest maximum

**Lemma 1.** Let $(y_0,\ldots,y_{r-1})$ be a list, and put
$f(j)=\sigma_a(0,j)$ for $1\le j\le r$ and $f(0)=0$. Let $j^*$ be the
least $j$ at which $f$ is largest. If $j^*\ge1$, the first $j^*$ terms
pass at $a$.

*Proof.* For $i=0$, $\sigma_a(0,j^*)=f(j^*)>f(0)=0$. Let $0<i<j^*$.
Splitting the sum of the charges at the term $y_{i-1}$,
$g(0,j^*)=g(0,i)+c(y_{i-1})+g(i,j^*)$. So
$\sigma_a(i,j^*)=f(j^*)-f(i)+a\,c(y_{i-1})\ge f(j^*)-f(i)>0$.
$\blacksquare$

## 2. Long lists at high heads

For real $K'>0$ call a pair $(v,j)$ a *$K'$-list* with head $v$ when
$j\ge K'b(v)$, the list of length $j$ at $v$ exists and passes at $a$,
and each of its terms has more than $\eta_1b(v)$ bits. A $K'$-list is a
$K''$-list for every $K''\le K'$.

**Step A.** *For every $K'>0$ there is a $K'$-list.* The slope $a$ is
not admissible with $\Lambda=K'/(1-\eta_1)$ and $B=0$. So some list
$(x_0,\ldots,x_{r-1})$ has
$\sigma_a(0,r)>K'b(x_0)/(1-\eta_1)$. Put $i_0=0$, and let $i_{k+1}$ be
the least $i>i_k$ with $b(x_i)\le\eta_1b(x_{i_k})$, while there is one.
The block $k$ runs from its head $v_k=x_{i_k}$ to the term before
$x_{i_{k+1}}$, or to $x_{r-1}$ for the last $k$. Each term of the block
has more than $\eta_1b(v_k)$ bits. The block is a list at $v_k$; let
$r_k$ be its length and $g_k$ the sum of the charges of its terms other
than the last. The sum $g(0,r)$ contains each $g_k$, and the other
charges in it are $\ge0$. So
$$
 \sum_kb(v_k)\le b(x_0)\sum_{k\ge0}\eta_1^k=\frac{b(x_0)}{1-\eta_1},
 \qquad
 \sigma_a(0,r)\le\sum_k(r_k-a\,g_k). \tag{3}
$$
Hence some block has $r_k-a\,g_k>K'b(v_k)$. Apply Lemma 1 to it. There
$f(j^*)\ge f(r_k)>K'b(v_k)>0$, so $j^*\ge1$, and
$j^*\ge f(j^*)>K'b(v_k)$. So $(v_k,j^*)$ is a $K'$-list.

**Step B.** *For every $K'$ and $V$ there is a $K'$-list whose head has
at least $V$ bits.* Suppose that every $K'$-list has a head of fewer
than $V$ bits. By Step A there are $K_m$-lists with $K'\le K_m\to\infty$.
Their heads are among finitely many integers, so one $v$ is the head of
$K_m$-lists of lengths tending to infinity. Then the terms $y_i=S^i(v)$
are all distinct, and they tend to infinity. Choose $m_0$ with
$b(y_i)\ge V$ for every $i\ge m_0$, and $i_0\ge m_0$ such that
$y_{i_0}$ is the least of the $y_i$ with $i\ge m_0$. Take one of the
lists at $v$ with a length $j\ge i_0+K'b(y_{i_0})$. Its suffix from
$y_{i_0}$ on is a list of length $j-i_0\ge K'b(y_{i_0})$ that passes at
$a$, and each of its terms is at least $y_{i_0}$. So
$(y_{i_0},j-i_0)$ is a $K'$-list with a head of at least $V$ bits, a
contradiction.

**Step C.** *For every $V$ there are $y\in\Omega_0$ with $b(y)\ge V$ and
an integer $j\ge K\,b(y)$ such that the list of length $j$ at $y$
passes at $a$ and each of its terms has more than $\eta'b(y)$ bits.*
Take a $2K$-list $(v,j_0)$ with $b(v)$ large. If $v\in\Omega_0$, take
$y=v$ and $j=j_0$. If not, drop the first term: $y=Sv\in\Omega_0$ and
$j=j_0-1$, which is at least 1 for $b(v)$ large. The remaining list
passes at $a$. As a term of the list, $y$ has more than $\eta_1b(v)$
bits, which exceeds $V$ for $b(v)$ large. By (G),
$b(v)\ge b(y)-c_1$. So each term has more than
$\eta_1(b(y)-c_1)\ge\eta'b(y)$ bits once $b(y)$ is large, and
$j\ge2K(b(y)-c_1)-1\ge K\,b(y)$ once $b(y)\ge2c_1+1$, as $K\ge1$.

For a list of Step C, $j>a\,g(0,j)$ gives
$$
 \sigma_A(0,j)=j-A\,g(0,j)\ge\Bigl(1-\frac Aa\Bigr)j
 =(\varepsilon+\mu)\,j. \tag{4}
$$

## 3. A side branch that no small element reaches

Call $u\in\Omega$ *periodic* when $S^ku=u$ for some $k\ge1$. If $u$ is
periodic, so is every $S^iu$. Hence every element whose orbit holds a
nonperiodic term is nonperiodic. Two distinct preimages of $y$ are not
both periodic: both would lie on the one cycle through $y$, and $S$ is
injective on a cycle.

Let $y\in\Omega_0$, let $Y\ge1$ be an integer and put
$r=\lceil\log_2(Y+1)\rceil$, so $2^r>Y$. By (Br) $y$ has a nonperiodic
preimage $t_0\in\Omega_0$ with $t_0\ge y$ and $b(t_0)\le b(y)+c_2$.
From $t_0$ go up $r$ levels, each time to the two preimages of (Br).
This gives $2^r$ elements $u$ of $\Omega_0$ with $S^ru=t_0$. They are
distinct, since $u$ determines its orbit and with it every choice.

No $x\in\Omega$ has two of them on its orbit. For let $S^ix=u$ and
$S^{i'}x=u'$ with $i\le i'$. Then $S^{i+r}x=t_0=S^{i'+r}x$, and $t_0$ is
nonperiodic, so $i=i'$ and $u=u'$. At most $Y<2^r$ elements of $\Omega$
are at most $Y$. So one of the $2^r$ elements, call it $v_0$, is on the
orbit of no $x\le Y$ in $\Omega$. In particular $v_0>Y$. It is
nonperiodic,
$$
 b(v_0)\le b(y)+c_2(r+1), \tag{5}
$$
and the $r+1$ terms from $v_0$ to $t_0$ are at least $y$, because a
preimage of (Br) is at least its image.

## 4. The root moved down

**Order of the choices.** The constants of (1) and (2) are fixed. Let
$Y$ be so large that every integer $n\ge(\eta/\tau)\log_2Y-1$ has
$$
 n\ge H_0+c_1,\qquad \frac{\tau(n+1)}\eta\le\lambda(n-c_1). \tag{6}
$$
This is possible since $\tau/\eta<\lambda$. Put
$r=\lceil\log_2(Y+1)\rceil$. Then let $V$ be so large, in terms of $Y$
too, that $b(y)\ge V$ implies
$$
 (\eta'-\eta)\,b(y)\ge\eta\,c_2(r+1),\qquad c_2(r+1)\le b(y). \tag{7}
$$
Take $y$ and $j$ from Step C for this $V$, and $t_0$ and $v_0$ from
section 3. By (5) and (7), $b(v_0)\le2b(y)$. The *end* is the last term
$y_{j-1}$ of the list at $y$.

**Roots.** A *root* is a $v\in\Omega_0$ such that $S^iv=v_0$ for some
$i\ge0$ and every term from $v$ to the end has more than $\eta\,b(v)$
bits. The index $i$ is unique because $v_0$ is nonperiodic. The terms
from $v$ to the end are the $i$ terms before $v_0$, the $r+1$ terms from
$v_0$ to $t_0$ and the $j$ terms of the list. A root is nonperiodic and
is on the orbit of no $x\le Y$ in $\Omega$, because both hold for
$v_0$. In particular every root exceeds $Y$.

The element $v_0$ is a root. By (5) and (7),
$\eta\,b(v_0)\le\eta\,b(y)+\eta\,c_2(r+1)\le\eta'b(y)$. The terms from
$v_0$ to $t_0$ have at least $b(y)>\eta'b(y)$ bits, and the terms of the
list have more than $\eta'b(y)$ bits.

**The family of a root.** For a root $v$ put
$H=\lfloor\eta\,b(v)/\tau\rfloor$, so
$$
 \tau H\le\eta\,b(v)<\tau(H+1). \tag{8}
$$
Since $b(v)>\log_2v>\log_2Y$, $H\ge(\eta/\tau)\log_2Y-1$, and (6) holds
for $n=H$. With (8), $b(v)<\tau(H+1)/\eta\le\lambda(H-c_1)$ and
$H-c_1\ge H_0$. So by (1) at least $2^{\varphi(H-c_1)}$ elements
$x<2^{H-c_1}$ of $\Omega$ reach $v$ in at most $DH$ steps. For each take
the terms from $x$ to $v$ as its *path*. The start determines the path,
because $v$ is nonperiodic. If $x\notin\Omega_0$, then $x\ne v$; replace
$x$ by $Sx$ and shorten the path by its first term. After this every
term of every path is in $\Omega_0$, and by (G) every start has at most
$H$ bits.

A start $u$ comes from at most $1+c_3(H-c_1)\le(1+c_3)H$ of the $x$:
from $u$ itself and, by (M), from at most $c_3(H-c_1)$ preimages below
$2^{H-c_1}$. Let $\mathcal P(v)$ be the set of the distinct starts, each
with its path. Then
$$
 |\mathcal P(v)|\ge\frac{2^{\varphi(H-c_1)}}{(1+c_3)H}. \tag{9}
$$

**One step down.** Suppose that some path of $\mathcal P(v)$ has a term
with at most $\eta\,b(v)$ bits. Let $v'$ be the least term of that path.
Then $v'\in\Omega_0$, $b(v')\le\eta\,b(v)$, and $v$, hence $v_0$, is on
its orbit. The terms from $v'$ to $v$ are at least $v'$, so they have at
least $b(v')>\eta\,b(v')$ bits. The terms from $v$ to the end have more
than $\eta\,b(v)\ge b(v')$ bits. So $v'$ is a root, and $v$ is reached
from it in at most $DH\le D\eta\,b(v)/\tau$ steps.

**The last root.** Start at $v_0$ and step down while a step is
possible. The bit lengths of the roots are positive integers, each at
most $\eta$ times the one before, so the steps end. Let $v$ be the last
root. Every term of every path of $\mathcal P(v)$ has more than
$\eta\,b(v)$ bits. The number of steps from $v$ to $v_0$ is at most
$$
 \sum_{k\ge0}\frac{D\eta}\tau\,\eta^k\,b(v_0)
 =\frac{D\eta}{\tau(1-\eta)}\,b(v_0). \tag{10}
$$

## 5. The starts are counted

Let $x$ be a start in $\mathcal P(v)$ at the last root $v$, with $H$ as
in (8). Its orbit runs along its path to $v$, then to $v_0$, to $t_0$,
to $y$, and through the list. Let $p\ge1$ be the number of terms before
$y$ and $j'=j+p$; so $x_{p-1}=t_0$ and $x_p=y$. The path has at most
$DH$ steps, (10) bounds the steps from $v$ to $v_0$, and there are $r+1$
steps from $v_0$ to $y$. By (8) and since $v$ is $v_0$ or lower,
$H\le b(v)/\tau\le b(v_0)/\tau$. With $b(v_0)\le2b(y)$ and
$r+1\le b(y)$ from (7), and with (2),
$$
 p\le\frac D\tau b(v_0)+\frac{D\eta}{\tau(1-\eta)}b(v_0)+r+1
 \le C\,b(y),\qquad
 \mu j\ge\mu K\,b(y)\ge(A+1)\,p. \tag{11}
$$

The first $j'$ terms of the orbit of $x$ form a list for which $x$ is
counted by $D_\tau(b(x))$, as follows.

*The terms are distinct.* Let $x_i=x_{i'}$ with $0\le i<i'<j'$. If
$i\le p-1$, then
$S^{i'-i}t_0=x_{p-1+i'-i}=S^{p-1-i}x_{i'}=S^{p-1-i}x_i=t_0$, so $t_0$ is
periodic, which it is not. If $i\ge p$, both are terms of the list at
$y$, which are distinct.

*The list passes at $A$.* A suffix that starts at an index $i\ge p$ is
a suffix of the list at $y$, which passes at $A$. A suffix that starts
at an index $i<p$ holds the whole list at $y$ and $q=p-i\le p$ earlier
terms. Each charge is at most 1, so its inner charge is at most
$g(0,j)+q$, with $g$ taken at $y$. By (4) and (11) its score at $A$ is
at least
$$
 (j+q)-A\,g(0,j)-A\,q\ \ge\ (\varepsilon+\mu)\,j+q-A\,q
 \ >\ \mu j-A\,p\ >\ 0 .
$$

*The margin.* The same estimate at $i=0$, $q=p$, with (11) and
$\varepsilon<1$, gives the score
$$
 \sigma_A(0,j')\ge(\varepsilon+\mu)\,j+(1-A)\,p
 \ge\varepsilon j+(A+1)\,p+(1-A)\,p
 =\varepsilon j+2p\ge\varepsilon j' .
$$

*The length.* $b(x)\le H\le b(v_0)/\tau\le2b(y)/\tau$, and
$j'\ge j\ge K\,b(y)\ge2L\,b(y)/\tau\ge L\,b(x)$.

*The floor.* The terms from $x$ to $v$ have more than $\eta\,b(v)$ bits
because $v$ is the last root, and those from $v$ to the end because $v$
is a root. By (8), $\eta\,b(v)\ge\tau H\ge\tau\,b(x)$. So every term is
at least $2^{\lfloor\tau b(x)\rfloor}$.

Moreover $x>Y$, because $v_0$ is on the orbit of $x$.

## 6. The count

By section 5 every start in $\mathcal P(v)$ is counted by
$D_\tau(b(x))$, with $\log_2Y<b(x)\le H$. So there is an $h$ with
$\log_2Y<h\le H$ and $D_\tau(h)\ge|\mathcal P(v)|/H$. By (9),
$$
 \log_2D_\tau(h)\ge\varphi(H-c_1)-\log_2\bigl((1+c_3)H^2\bigr).
$$
As $Y\to\infty$, $H\ge(\eta/\tau)\log_2Y-1$ tends to infinity, while
$\varphi,c_1,c_3$ are fixed. So for large $Y$ the right side is
positive, and $h\le H$ gives
$$
 \frac{\log_2(1+D_\tau(h))}h\ \ge\
 \varphi-\frac{\varphi c_1+\log_2((1+c_3)H^2)}H,\qquad h>\log_2Y .
$$
Letting $Y\to\infty$ gives $d_\tau\ge\varphi$. Here $\varphi$ was any
number in $(0,\Phi(\lambda))$, so $d_\tau\ge\Phi(\lambda)$. This is
clause (a). $\blacksquare$

**Where the hypotheses enter.** (G) is used for the dropped term of
Step C and for the size of a shortened start. (Br) gives the side
branch, which keeps every root above $Y$; without it the roots could
end at a small element, and the counted starts would not have
unboundedly many bits. (M) bounds how many starts are shortened to the
same one. The clock $DH$ of the profile enters through (10) and (11)
only: $p$ must be at most a constant times $b(y)$, with a constant that
is fixed before $K$.

## 7. The odd map 3x + 1 as an instance

Let $\Omega$ be the odd positive integers, $\Omega_0$ those prime to 3,
$S(x)=(3x+1)/2^{v_2(3x+1)}$, and $c(x)=1$ when $v_2(3x+1)>1$ and
$c(x)=0$ otherwise.

**The axioms hold with $(c_1,c_2,c_3)=(1,6,2)$.** $2^eS(x)=3x+1$ is 1
modulo 3, so $S(x)$ is prime to 3.

- (G): $S(x)\le(3x+1)/2\le2x$.
- (Br): let $u$ be odd and prime to 3. Its preimages are the integers
  $(2^eu-1)/3$ with $e\ge1$, and these $e$ are those of one parity. For
  three successive such $e$ the preimages are $p$, $4p+1$ and $16p+5$,
  in three different classes modulo 3. The interval $[2,7]$ holds three
  exponents of each parity. So two of these preimages are prime to 3.
  Each has $p\ge(4u-1)/3\ge u$ and $p<2^7u/3<2^6u$.
- (M): a preimage $x<2^H$ of $u$ has $2^e\le2^eu=3x+1<2^{H+2}$, so
  $1\le e\le H+1$. Different preimages have different $e$, so there are
  at most $H+1\le2H$.

**Distinct odd terms and repeats.** Let $T$ be the shortcut map,
$T(x)=x/2$ for even $x$ and $(3x+1)/2$ for odd $x$. For odd $y$ the odd
terms of the $T$-orbit of $y$ are $y_0,y_1,\ldots$ in order. *If
$y_0,\ldots,y_{j-1}$ are distinct, the states $T^s(y)$ from $s=0$
through the time of $y_{j-1}$ are distinct.* For let two of them, at
times $s<s'$, be equal. The first odd states at or after $s$ and $s'$
are then equal, and both are among $y_0,\ldots,y_{j-1}$. So they are one
and the same term $w$, and the two states are $2^kw$ and $2^{k'}w$ with
$k>k'\ge0$. These differ, a contradiction. The converse is clear.

**Admissible slopes.** In L13523, $O_t(n)$ is the number of odd terms
among the first $t$ terms of the $T$-orbit of $n$, $N_t(n)$ the number
of maximal odd runs that start before $t$, $\rho(n)$ the time of the
first repeat, and $a\ge0$ is admissible when
$O_t(n)\le a\,N_t(n)+\Lambda\log_2(n+1)+B$ for some real $\Lambda,B$,
every $n\ge1$ and every finite $0\le t\le\rho(n)$. *This holds exactly
when $a$ is admissible in the sense of the Setting.* In both
definitions $\Lambda$ and $B$ may be taken $\ge0$.

Let $t\le\rho(n)$ be finite and let $z_0,\ldots,z_{r-1}$ be the odd
terms among the first $t$. If $r=0$, then $O_t(n)=N_t(n)=0$ and the
bound holds. Let $r\ge1$. The $z_k$ are successive odd terms and are
distinct, so they form a list at $z_0$, and $z_0\le n$, since the terms
before $z_0$ are even. The term $z_0$ starts a run, and $z_{k+1}$ starts
a run exactly when $v_2(3z_k+1)>1$. So $N_t(n)=1+g(0,r)$ and
$$
 O_t(n)-a\,N_t(n)=\sigma_a(0,r)-a. \tag{12}
$$
If $\sigma_a(0,r)\le\Lambda\,b(z_0)+B$ on every list, then (12) and
$b(z_0)\le\log_2(n+1)+1$ give the bound of L13523. Conversely let
$(y_0,\ldots,y_{j-1})$ be a list at an odd $y$, and let $t$ be one more
than the time of $y_{j-1}$. The states before $t$ are distinct, so
$t\le\rho(y)$, and (12) with $r=j$ and $\log_2(y+1)\le b(y)$ turns the
bound of L13523 into $\sigma_a(0,j)\le\Lambda\,b(y)+B+a$.

**The count of L13529.** For $(A,\varepsilon,L)=(9/4,1/64,16)$ the
count $D_\tau(h)$ of this page is the count $D_\tau(h)$ of
[[theory/spine_potential/L13529_core_above_floor_slope/_index|L13529]]
and of
[[theory/spine_potential/L15000_depth_count_threshold_one_half/_index|L15000]].
Their cores are the lists that pass at $9/4$. With $G_{j-1}=g(0,j)$
their condition $16\,G_{j-1}\le7j$ is $144\,G_{j-1}\le63j$, that is
$j-\tfrac94G_{j-1}\ge j/64$. The value of $A/(1-\varepsilon)$ is
$\tfrac94\cdot\tfrac{64}{63}=\tfrac{16}7$. No clause of either claim is
used here.

## 8. The profile of 3x + 1, and clause (b)

**The lower bound.** Let $0<\lambda<1$, and put $H_0=3750000000$. The
count in the statement of L13795 for a general target, at $e=0$, says:
for a positive odd $z$ prime to 3 and a real $X$ with
$\log_2(X/z)\ge H_0+2^{27}$, at least $X/(2^{H_0}z)$ odd integers $x$
in $(X/4,X)$ first reach $z$ within $\ln(x/z)/\ln(4/3)$ Syracuse steps.
At $e=0$ there is one residue class,
and the condition $0\le e\le(\log_2(X/z)-H_0)/2048$ holds. A Syracuse
step is the map $S$. Let $v\in\Omega_0$ have $b(v)\le\lambda H$ and take
$z=v$, $X=2^H$. Then $\log_2(X/v)>(1-\lambda)H$, which is at least
$H_0+2^{27}$ for all large $H$. The number of steps is at most
$$
 \frac{\ln(x/v)}{\ln(4/3)}=\frac{\log_2(x/v)}{2-\log_23}\le3H ,
$$
because $27<32$ gives $2-\log_23>1/3$. So
$N_3(v,H)\ge2^{(1-\lambda)H-H_0}$ for every such $v$ and all large $H$,
and $\Phi(\lambda)\ge1-\lambda$.

[[theory/models_computation/tao_power_rate/L13782_first_visits_in_ternary_classes/_index|L13782]]
at $e=0$ gives the same bound by the same lines, with $D=2^{2^{256}}$ in
the place of $2^{H_0}$: it has the count $X/(Dz)$ for $X\ge Dz$ and the
same bound on the steps. It is not used here.

**The upper bound.** The double count is that of section 7 of the proof
of L15000, written for a profile. Fix $D>0$ and $0<\lambda<1$, and let
$k=\lfloor\lambda H\rfloor\ge4$. The odd integers prime to 3 are those
that are 1 or 5 modulo 6. So the number $q$ of $v\in\Omega_0$ below
$2^k$ is at least $2\lfloor2^k/6\rfloor\ge(2^k-5)/3\ge2^k/6$. Each
$x<2^H$ meets at most $DH+1$ different elements within $DH$ steps. So
the sum of $N_D(v,H)$ over these $q$ elements is at most
$2^H(DH+1)$, and the least of them is at most
$$
 \frac{6\cdot2^H(DH+1)}{2^k}\le12\,(DH+1)\,2^{(1-\lambda)H}.
$$
Hence the lower limit in the definition of $\Phi$ is at most
$1-\lambda$ for every $D$, and $\Phi(\lambda)\le1-\lambda$. So
$\Phi(\lambda)=1-\lambda$ for $0<\lambda<1$.

**The implication.** Let $A/(1-\varepsilon)<7/3$ and $L>0$, and suppose
that $d_\tau<1-\tau$ for one $\tau$ in $(0,1)$. If the slope $7/3$ were
not admissible, clause (a) with $a=7/3$ would give
$d_\tau\ge\Phi(\lambda)=1-\lambda$ for every $\lambda$ in $(\tau,1)$,
hence $d_\tau\ge1-\tau$. So $7/3$ is admissible, in the sense of L13523
by section 7. Clause (a) of L13523 says that an admissible slope at most
$7/3$ gives L527. This is clause (b). $\blacksquare$

**Inputs with a power loss.** L15000 states its predecessor input as a
property $P(\alpha,\beta)$, with $\beta\ge0$: for some $D\ge2$, every
odd $v$ prime to 3 and every real $X\ge Dv$, at least
$X^\alpha/(Dv^\beta)$ odd $x<X$ reach $v$ in at most $D\log_2X$ odd
steps. At $X=2^H$ and $b(v)\le\lambda H<H$ this gives
$N_D(v,H)\ge2^{(\alpha-\beta\lambda)H}/D$ for large $H$, so
$\Phi(\lambda)\ge\alpha-\beta\lambda$. So clause (a) of L15000 is the
case $(9/4,1/64,16)$ of clause (a) here, with this lower bound for
$\Phi$ and $\lambda\to\tau$. This remark is not used above.

## 9. The parameters: clause (c)

**The order.** Let $A\le A'$, $\varepsilon\le\varepsilon'$ and
$L\le L'$, and let $y$ of $h$ bits be counted at
$(A',\varepsilon',L')$ through a list of length $j$. The list passes at
$A'$, hence at $A$. It has
$\sigma_A(0,j)\ge\sigma_{A'}(0,j)\ge\varepsilon'j\ge\varepsilon j$ and
$j\ge L'h\ge Lh$, and the floor is the same. So $y$ is counted at
$(A,\varepsilon,L)$. This holds in every funnel system and uses no
axiom.

**A short horizon.** Take the system of section 7, $0<L<1$ and any
$A,\varepsilon,\tau$. Let $h$ be so large that
$m=\lceil Lh\rceil\le h-1$. For every integer $k$ with
$2^{h-1-m}<k\le2^{h-m}$ the integer $y=2^mk-1$ is odd and has $h$ bits.
For $0\le i<m$ put $w_i=3^i2^{m-i}k-1$, which is odd. For $i\le m-2$,
$3w_i+1=2w_{i+1}$ with $w_{i+1}$ odd. So $y_i=w_i$ for $i<m$, and
$c(y_i)=0$ for $i\le m-2$. The terms increase, since
$w_{i+1}=(3w_i+1)/2>w_i$. So they are distinct and at least
$y\ge2^{h-1}\ge2^{\lfloor\tau h\rfloor}$. All inner charges of this list
of length $m\ge Lh$ are 0. So it passes at $A$, and
$\sigma_A(0,m)=m\ge\varepsilon m$. Hence
$$
 D_\tau(h)\ge2^{h-1-\lceil Lh\rceil}\ge2^{(1-L)h-2},\qquad
 d_\tau\ge1-L . \tag{13}
$$
If $d_\tau<1-\tau$, then $1-L<1-\tau$ when $L<1$, so $L>\tau$; and for
$L\ge1$ this is clear. This is clause (c). $\blacksquare$

## 10. The axioms for 3x - 1 and 5x + 1

These two maps satisfy the axioms with any charge, so clause (a) holds
for them with their own profiles. The Collatz conjecture's analogue
fails for both: $3x-1$ has the cycle $5,7$ and $5x+1$ the cycle
$13,33,83$ of odd terms. $\Omega$ is the set of odd positive integers.

**$S(x)$ the odd part of $3x-1$, $\Omega_0$ the odd integers prime to
3, constants $(1,6,2)$.** $3x-1$ is 2 modulo 3, so $S(x)$ is prime
to 3. (G): $S(x)\le(3x-1)/2<2x$. (Br): the preimages of $u$ are the
integers $(2^eu+1)/3$, for the $e\ge1$ of one parity. For three
successive such $e$ they are $p$, $4p-1$ and $16p-5$, in three classes
modulo 3. So two of the three with $2\le e\le7$ are prime to 3, and each
has $(4u+1)/3\ge u$ as a lower bound and is at most
$(2^7u+1)/3\le43u<2^6u$. (M): $2^e\le3x-1<2^{H+2}$ for $x<2^H$, so there
are at most $H+1\le2H$ preimages below $2^H$.

**$S(x)$ the odd part of $5x+1$, $\Omega_0$ the odd integers prime to
5, constants $(2,12,3)$.** $5x+1$ is 1 modulo 5, so $S(x)$ is prime
to 5. (G): $S(x)\le(5x+1)/2\le3x<4x$. (Br): 2 generates the units
modulo 5, so the preimages of $u$ are the integers $(2^eu-1)/5$, for the
$e\ge1$ of one class modulo 4. The next one after $p$ is $16p+3$, which
is $p+3$ modulo 5. So three successive ones are in three classes modulo
5, and at most one of them is a multiple of 5. The interval $[3,14]$
holds three exponents of each class modulo 4. Those preimages are at
least $(8u-1)/5\ge u$ and less than $2^{14}u/5<2^{12}u$. (M):
$2^e\le5x+1<2^{H+3}$ for $x<2^H$, so there are at most $H+2\le3H$
preimages below $2^H$.

## 11. What was checked by program

The [[theory/spine_potential/L15213_axiomatic_count_to_orbit_transfer/evidence/_index|evidence]]
checks the axioms of sections 7 and 10 on small integers, Lemma 1 on
short words of charges, the identity (12) on small orbits, and the
construction of sections 3 to 5 on the predecessors collected in
the model systems with constants (2), on examples with roots that
move down, and on planted lists of the three odd maps. The search
bounds the bit lengths of intermediate states and the number of
candidates. The program also computes the count of
$3x+1$ on small shells and compares it with section 9. The upper
exponents in clauses (a) and (b), and the input L13795, are not tested.
