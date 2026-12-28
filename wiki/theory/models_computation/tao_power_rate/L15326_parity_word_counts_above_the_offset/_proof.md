---
name: theory/models_computation/tao_power_rate/L15326_parity_word_counts_above_the_offset/_proof
desc: |
  Count the parity words with enough odd letters. On every
  interval of 2^L integers this count is the same binomial tail
  for every odd offset, so it replaces the image count in the
  finite test of L15324 with no factor of q. The cycles at
  q = 2^n - 3^j show that the thresholds and the exponent
  cannot be improved.
tags: []
sources: []
created: 2026-12-26T02:02:54Z
updated: 2026-12-26T02:02:54Z
---

# theory/models_computation/tao_power_rate/L15326_parity_word_counts_above_the_offset/_proof

***

For [[theory/models_computation/tao_power_rate/L15326_parity_word_counts_above_the_offset/_index|L15326]].
The argument is that of
[[theory/models_computation/tao_power_rate/L15324_density_bounds_uniform_in_the_offset/_proof|the proof of L15324]]
with its finite test replaced. That test, Lemma 2.1 there, rests
on the image count of L15072 and carries a factor $|q|^\sigma$.
Here a count of parity words takes its place, and this count is
the same for every odd offset. The proof uses fact (1.6) of
[[theory/models_computation/tao_power_rate/L15323_maximal_visit_sums_for_every_offset/_proof|the proof of L15323]];
facts (1.1) to (1.4), Lemmas 3.1 to 3.4, the first paragraph of
the proof of Lemma 4.1, the first paragraph of Section 5 and
Lemma 5.1 of the proof of L15324; and
clauses (a) and (c) and statement 2 of clause (d) of
[[theory/models_computation/tao_power_rate/L15325_cycles_at_the_height_of_the_offset/_index|L15325]].
Through Lemma 3.3 of the proof of L15324 it uses the residue
estimate T1 and the walk estimate `walk_averaging` (a) in
`paper/parts/p01_one_random_start/landing_law_and_densities.tex`.
It does not use L15072.

**Where the offset enters.**

1. *The count of words.* Nowhere. For every odd $q$ an interval
   of $2^L$ consecutive integers carries each parity word of
   length $L$ exactly once, so the number of its members with a
   given number of odd steps is a binomial coefficient (Section
   2). For starts that reach a specified target at a given
   date the binomial coefficient is an upper bound (Lemma 2.3).
2. *The record cells.* As in the proof of L15324, each positive
   record cell of $T_q$ embeds in a record cell of $T$, and a
   member $x$ of a cell of the target $z$ satisfies
   $x\ge Rz/2$ once $z\ge2|q|C_a$ (Section 3).
3. *The growth bounds.* In Section 4 the products
   $\prod(1+q/(3x_l))$ are controlled when every site is at
   least $2|q|/(3a\ln2)$. In Section 6 each factor is at most
   $1+q^+/(3\cdot2^L)$ with $q^+=\max(q,0)$. So a negative
   offset does not enter there at all, and a positive one enters
   through the factor $(1+q/(3\cdot2^L))^{L/3}$.
4. *Signs.* A positive orbit that keeps $|x_i|>|q|/2$ stays
   positive.
5. *Special offsets.* Sections 7 and 8 use the offsets
   $2^n-3^j$ of L15325 to show what cannot hold for every $q$.

Items 2 to 4 give the threshold $|q|/(\eta_0-\eta)$ of clauses
(a) and (b). Item 3 gives the term in $q$ of clause (c).

## 1. Constants and notation

Put $\theta=\log_23$ and
$H(p)=-p\log_2p-(1-p)\log_2(1-p)$ for $0<p<1$. Put
$$
 \eta_0=1-H(1/\theta),\qquad u_0=\frac1{\theta-1},\qquad
 \nu=\log_2u_0 .
$$
With $p=1/\theta$ one has $p/(1-p)=u_0$ and $1/(1-p)=1+u_0$, so
$$
 (1+u_0)\,u_0^{-1/\theta}=p^{-p}(1-p)^{-(1-p)}=2^{H(1/\theta)}
 =2^{1-\eta_0}. \tag{1.1}
$$

**(1.2) Numerical bounds.** Each bound below is an inequality
between integers, which the evidence program evaluates. Since
$3^{41}<2^{65}$ and $2^{84}<3^{53}$,
$$
 \frac{41}{65}<\frac1\theta<\frac{53}{84} .
$$
The function $H$ decreases on $[1/2,1]$. With $N=10^4$ the
inequalities
$84^{84N}>2^{9499\cdot84}(53^{53}31^{31})^N$ and
$65^{65N}<2^{9501\cdot65}(41^{41}24^{24})^N$ say that
$H(53/84)>0.9499$ and $H(41/65)<0.9501$. Hence
$$
 0.0499<\eta_0<0.0501 ,
$$
and $\eta_0=0.05004\ldots$. Since $\theta>84/53$,
$1<u_0<53/31$; the lower bound holds because $\theta<2$. As
$53^2<3\cdot31^2$, $u_0^2<3=2^\theta$. As
$53^{159}<3^{84}31^{159}$,
$u_0^3<(53/31)^3<3^{84/53}<3^\theta=2^{\theta^2}$. So
$$
 \frac\nu\theta<\frac12,\qquad\frac\nu{\theta^2}<\frac13 .
$$
Since $193^{1000}<2^{949}100^{1000}$,
$2^{1-\eta_0}>2^{0.949}>1.93$. So for every real
$\kappa\ge1-\eta_0$,
$$
 \frac1{2^\kappa-1}<\frac1{0.93}<1.1,\qquad
 \frac1{1-2^{-\kappa}}<\frac{1.93}{0.93}<2.1 .
$$

**(1.3) Geometric sums.** For real $M\ge1$, integer $L\ge0$ and
real $\kappa\ge1-\eta_0$,
$$
 \sum_{r<L}2^{\kappa r}<\frac{2^{\kappa L}}{2^\kappa-1}
 <1.1\cdot2^{\kappa L},\qquad
 \sum_{L=0}^{\lfloor\log_2M\rfloor}2^{\kappa L}
 <\frac{2^\kappa M^\kappa}{2^\kappa-1}<2.1\,M^\kappa .
$$

**Notation.** Let $q$ be an odd integer and $Q=|q|$,
$q^+=\max(q,0)$. Sections 3 to 5 and the statements on cycles
assume that $q$ is prime to $3$. For a start $x$ write
$x_i=T_q^ix$, $J_i=J_i(x)$ for the number of odd sites among
$x_0,\dots,x_{i-1}$, and $R_i=2^i3^{-J_i}$. For a real tilt
$a>0$ put $D_i=\log_2R_i-ai$ and $C_a=1/(3(2^a-1))$. The names
reflection, signs, affine identity and product formula refer to
facts (1.1) to (1.4) of the proof of L15324:

- *Reflection.* $T_q^i(-x)=-T_{-q}^ix$.
- *Signs.* Let $3\nmid q$. Then $T_q$ sends no nonzero integer
  to $0$, a positive orbit that keeps $|x_i|>Q/2$ stays positive,
  and a cycle other than $\{0\}$ consists of integers of one
  sign.
- *Affine identity.* For every integer start and every $i\ge0$,
  $2^ix_i=3^{J_i}x+q\sum_{l<i,\ x_l\ {\rm odd}}3^{J_i-J_l-1}2^l$.
- *Product formula.* If $x_0,\dots,x_i$ are positive then
  $R_ix_i=x\prod_{l<i,\ x_l\ {\rm odd}}(1+q/(3x_l))$, and each
  factor equals $2x_{l+1}/(3x_l)>0$.

The affine identity and the product formula hold for every odd
$q$: an even step halves the site and an odd step sends $x_l$ to
$(3x_l+q)/2$.

**(1.4) Parity words.** This is fact (1.6) of the proof of
L15323, whose proof uses only that $q$ is odd. For $n\ge0$ the
parities of $x_0,\dots,x_{n-1}$ depend only on $x$ modulo $2^n$,
and each word in $\{0,1\}^n$ belongs to exactly one class modulo
$2^n$. So an interval of $2^L$ consecutive integers contains
exactly one start with each parity word of length $L$, and
$J_L(x)$ is the number of letters $1$ of the word of $x$. Write
$|w|$ for the number of letters $1$ of a word $w$.

## 2. Counts of parity words

**Lemma 2.1.** For every integer $L\ge0$ and every real
$\vartheta>0$,
$$
 \#\{w\in\{0,1\}^L:\ |w|\ge L/\vartheta\}
 \le2^{(1-\eta_0)L+\nu L(1/\theta-1/\vartheta)} .
$$

*Proof.* Let $t$ be real and $u\ge1$. Each word with $|w|\ge t$
has $u^{|w|-t}\ge1$, and $\sum_wu^{|w|}=(1+u)^L$. So the number
of such words is at most $u^{-t}(1+u)^L$. Take $u=u_0$ and
$t=L/\vartheta$. By (1.1),
$$
 u_0^{-L/\vartheta}(1+u_0)^L
 =\bigl((1+u_0)u_0^{-1/\theta}\bigr)^L\,u_0^{L(1/\theta-1/\vartheta)}
 =2^{(1-\eta_0)L}\,2^{\nu L(1/\theta-1/\vartheta)} . \qquad\square
$$

**Lemma 2.2 (the tilted test).** Let $0<a<1$ and
$$
 B_a(L)=\#\{w\in\{0,1\}^L:\ |w|\ge(1-a)L/\theta\}.
$$
Then $B_a(L)\le2^{(1-\eta_0+a/2)L}$. For every odd $q$, every
interval of $2^L$ consecutive integers contains exactly $B_a(L)$
integers $z$ with $D_L(z)\le0$.

*Proof.* $D_L(z)\le0$ reads $L-\theta J_L(z)\le aL$, that is,
$J_L(z)\ge(1-a)L/\theta$. By (1.4) the interval contains each
word once, which gives the count. Lemma 2.1 with
$\vartheta=\theta/(1-a)$ has $1/\theta-1/\vartheta=a/\theta$, and
$\nu/\theta<1/2$ by (1.2). $\square$

**Lemma 2.3 (arrivals at one date).** Let $q$ be odd, $y$ an
integer and $r\ge0$. The integers $z$ with $T_q^rz=y$ have
pairwise distinct parity words of length $r$. Hence at most
$B_a(r)$ of them satisfy $D_r(z)\le0$.

*Proof.* By the affine identity at $i=r$,
$$
 3^{J_r(z)}z=2^ry-q\sum_{l<r,\ z_l\ {\rm odd}}3^{J_r-J_l-1}2^l .
$$
The word of $z$ fixes the set of odd dates $l<r$, hence every
$J_l$ with $l\le r$ and the sum. So the word, $y$ and $r$
determine $z$. As in Lemma 2.2, $D_r(z)\le0$ holds exactly when
the word has at least $(1-a)r/\theta$ letters $1$. $\square$

No interval enters Lemma 2.3: the bound holds for all such $z$
together, of both signs and of any size.

## 3. Record cells

Fix a real $\eta$ with $0<\eta<\eta_0$ and put
$$
 a=\eta_0-\eta,\qquad m_0=\frac Qa=\frac Q{\eta_0-\eta} .
$$
By (1.2), $0<a<0.0501<1/16$. Since $2^a-1\ge a\ln2$ and
$\ln2>2/3$,
$$
 2QC_a\le\frac{2Q}{3a\ln2}<m_0 ,\qquad m_0>\frac Q2 . \tag{3.1}
$$

For integers $z$ and $t,j\ge0$ let $\bar A^q_z(t,j)$ be the set
of integers $x$ with $T_q^tx=z$, $J_t(x)=j$ and $D_t(x)>D_i(x)$
for $0\le i<t$. For $z\ge1$ put
$A^q_z(t,j)=\bar A^q_z(t,j)\cap[1,\infty)$, $R=R(t,j)=2^t3^{-j}$
and $\mathcal L^q_z(t,j)=\#A^q_z(t,j)/R$. These are the record
cells of Section 3 of the proof of L15324, at the tilt $a$ fixed
here.

The proof of L15324 fixes its tilt as $\min(e/(2k),1/32)$, with
constants $e$ and $k$ that come from L15072. Its Lemmas 3.1 to
3.4 and their proofs use of that choice only that $0<a<1/16$.
Lemma 3.1 uses the affine identity and $a>0$. Lemma 3.2 uses the
class translation, which is clause (a) of
[[theory/g2_divergence/L15322_translated_images_for_every_offset/_index|L15322]],
and Lemma 3.1. Lemma 3.3 uses Lemma 3.2 and Lemmas 3.1 to 3.3 of
the proof of L15323 at $q=1$, which need only $0<a<1/16$ and
rest on T1 and on `walk_averaging` (a). Lemma 3.4 uses Lemmas
3.1 and 3.3. None of them uses L15072. So they hold at the tilt
$a=\eta_0-\eta$, with a constant $c_2\ge1$ that depends on $a$
and on the constants of T1 and of `walk_averaging`, and not on
$q$:

**(3.2)** (Lemma 3.1 there.) If $\bar A^q_z(t,j)$ is nonempty
then $R\ge2^{at}\ge1$, and every member satisfies
$|x-Rz|\le QC_aR$.

**(3.3)** (Lemma 3.3 there.) For every $q$, every $z\ge1$ and
every $t\ge0$, $\sum_j\mathcal L^q_z(t,j)\le c_2$.

**(3.4)** (Lemma 3.4 there.) For every $q$, every $z\ge2QC_a$
and every $X\ge1$,
$\#\bigl([1,X]\cap\bigcup_{t,j}A^q_z(t,j)\bigr)\le8c_2X/z$.

## 4. Orbits that stay large

Let $N_q(X,m)=\#\{1\le x\le X:x_i\ge m\text{ for all }i\ge0\}$.

**Lemma 4.1.** For every $q$, $X\ge1$ and $m\ge m_0$,
$$
 N_q(X,m)\le c_4\,X\,m^{-\eta},\qquad
 c_4=\frac{8c_22^\eta}{1-2^{-\eta}} .
$$

*Proof.* The first step is the first paragraph of the proof of
Lemma 4.1 of the proof of L15324. Let $1\le x\le X$ with
$x_i\ge m$ for all $i$. By the product formula,
$$
 R_i=\frac x{x_i}\prod_{l<i,\ x_l\ {\rm odd}}
 \Bigl(1+\frac q{3x_l}\Bigr)\le\frac xm\Bigl(1+\frac Q{3m}\Bigr)^i ,
$$
so $D_i\le\log_2(x/m)+i(Q/(3m\ln2)-a)\le\log_2(x/m)-ai/2$, since
$m\ge2Q/(3a\ln2)$ by (3.1). Thus $D$ attains its maximum. Let
$\tau$ be the first index where it does and $z=x_\tau$. Then
$z\ge m$, $x\in A^q_z(\tau,J_\tau)$ and
$D_i(z)=D_{\tau+i}(x)-D_\tau(x)\le0$ for all $i\ge0$.

Let $z\ge m$ with $D_i(z)\le0$ for all $i$, and
$z\in[2^L,2^{L+1})$. In particular $D_L(z)\le0$. By Lemma 2.2
the interval $[2^L,2^{L+1})$ contains at most
$$
 B_a(L)\le2^{(1-\eta_0+a/2)L}\le2^{(1-\eta)L}
$$
such $z$, because $a/2\le\eta_0-\eta$. By (3.4) each accounts
for at most $8c_2X/z\le8c_2X2^{-L}$ starts $x\le X$, as
$z\ge m\ge2QC_a$ by (3.1). Since $2^{L+1}>z\ge m$, only
$L\ge\lfloor\log_2m\rfloor$ occur. Summing,
$$
 N_q(X,m)\le8c_2X\sum_{L\ge\lfloor\log_2m\rfloor}2^{-\eta L}
 =\frac{8c_2X\,2^{-\eta\lfloor\log_2m\rfloor}}{1-2^{-\eta}}
 \le c_4\,X\,m^{-\eta} . \qquad\square
$$

**Proof of (a).** Let $m\ge m_0$. Then $m>Q/2$ by (3.1). By the
sign fact a positive start counted in (a) has a positive orbit
and is counted by $N_q(X,m)$. By reflection a negative start
$-x$ has $|T_q^i(-x)|=|T_{-q}^ix|$ and is counted by
$N_{-q}(X,m)$. So the count is at most $2c_4Xm^{-\eta}$.

## 5. Visits

For a positive integer $y$ let $P(y)$ be the set of positive
integers $x$ with $T_q^nx=y$ for some $n\ge0$, $t_y(x)$ the least
such $n$, $m_y=\min P(y)$ and
$$
 W(y)=\sup_{X\ge1}\frac{\#(P(y)\cap[1,X])}X
      +\sup_{n\ge0}\sum_{x\in P(y):\,t_y(x)=n}\frac1x ,
$$
as in L15323. Write $z\leadsto y$ when $z\ge1$, $t_y(z)$ is
finite and $D_i(z)\le0$ for $0\le i\le t_y(z)$. Each such $z$
lies in $P(y)$, so $z\ge m_y$. By the first paragraph of Section
5 of the proof of L15324, every $x\in P(y)$ lies in a record
cell $A^q_z(\tau,J_\tau)$ of some $z\leadsto y$ with
$t_y(z)=t_y(x)-\tau$: take for $\tau$ the first index in
$[0,t_y(x)]$ where $\max_{0\le i\le t_y(x)}D_i(x)$ is attained
and $z=x_\tau$.

**(5.1)** (Lemma 5.1 there.) If $m_y\ge2QC_a$ then
$W(y)\le10c_2\sum_{z\leadsto y}1/z$. That proof states the
hypothesis as $m_y\ge c_3Q$ and uses it only through
$z\ge m_y\ge2QC_a$, in (3.2) and (3.4); it uses (3.3) and no
other input.

**Lemma 5.2.** For every $q$ and every positive integer $y$,
$$
 \sum_{z\leadsto y}\frac1z\le c_5\,m_y^{-\eta},\qquad
 c_5=\frac{2.1\cdot2^\eta}{1-2^{-\eta}} .
$$

*Proof.* Take $z\leadsto y$ in $[2^L,2^{L+1})$ and put
$r=t_y(z)$. Since $z\ge m_y$, only $L\ge\lfloor\log_2m_y\rfloor$
occur.

If $r\ge L$ then $D_L(z)\le0$. By Lemma 2.2 at most
$B_a(L)\le2^{(1-\eta)L}$ such $z$ lie in $[2^L,2^{L+1})$.

If $r<L$ then $T_q^rz=y$ and $D_r(z)\le0$. By Lemma 2.3 at most
$B_a(r)\le2^{(1-\eta)r}$ integers $z$ have this property for a
given $r$. By (1.3) with $\kappa=1-\eta$ the dates $r<L$
together give fewer than $1.1\cdot2^{(1-\eta)L}$ such $z$.

So $[2^L,2^{L+1})$ contains at most $2.1\cdot2^{(1-\eta)L}$
integers $z\leadsto y$, and they contribute at most
$2.1\cdot2^{-\eta L}$ to the sum. Summing over
$L\ge\lfloor\log_2m_y\rfloor$ gives the claim, as in Lemma 4.1.
$\square$

Lemma 5.2 has no threshold and no constant that depends on $q$.
In the proof of L15324 the case $r<k\ell$ of its Lemma 5.2
places $z$ in an interval of length proportional to $Q$. Lemma
2.3 counts these $z$ by their words instead.

**Proof of (b).** Let $m_y\ge m_0$. Then $m_y\ge2QC_a$ by (3.1),
and (5.1) with Lemma 5.2 gives $W(y)\le10c_2c_5\,m_y^{-\eta}$.
Clauses (a) and (b) hold with
$$
 C=\max(2c_4,\,10c_2c_5)=\frac{21\,c_2\,2^\eta}{1-2^{-\eta}} .
$$

## 6. Starts that never fall below themselves

This section assumes only that $q$ is odd, except in Corollary
6.3. For an integer $L\ge0$ put
$$
 v_q(L)=\#\{y\in[2^L,2^{L+1}):\ T_q^iy\ge y
 \text{ for }0\le i\le L\},
$$
$$
 G_q(L)=\#\{w\in\{0,1\}^L:\ (3\cdot2^L+q^+)^{|w|}\ge2^{L(|w|+1)}\} .
$$
For real $M\ge1$ put
$S_q(M)=\#\{1\le y\le M:\ T_q^iy\ge y\text{ for all }i\ge0\}$.

**Lemma 6.1.** For every odd $q$ and every $L\ge0$,
$$
 v_q(L)\le G_q(L)\le2^{(1-\eta_0)L}
 \Bigl(1+\frac{q^+}{3\cdot2^L}\Bigr)^{L/3} .
$$

*Proof.* Let $y\in[2^L,2^{L+1})$ with $y_i=T_q^iy\ge y$ for
$0\le i\le L$. The sites $y_0,\dots,y_L$ are positive. By the
product formula,
$$
 R_L(y)=\frac y{y_L}\prod_{l<L,\ y_l\ {\rm odd}}
 \Bigl(1+\frac q{3y_l}\Bigr) ,
$$
and each factor is positive. If $q<0$ each factor is less than
$1$. If $q>0$ each factor is at most $1+q/(3\cdot2^L)$, since
$y_l\ge y\ge2^L$. As $y\le y_L$,
$$
 2^L3^{-J_L(y)}=R_L(y)\le\Bigl(1+\frac{q^+}{3\cdot2^L}\Bigr)^{J_L(y)},
 \qquad\text{that is,}\qquad
 2^L\le\Bigl(3+\frac{q^+}{2^L}\Bigr)^{J_L(y)} .
$$
Multiplying by $2^{LJ_L(y)}$, the word of $y$ is one of those
counted by $G_q(L)$. By (1.4) the interval $[2^L,2^{L+1})$
contains each word once, so $v_q(L)\le G_q(L)$.

Put $\lambda=\log_2(1+q^+/(3\cdot2^L))\ge0$ and
$\vartheta=\theta+\lambda=\log_2(3+q^+/2^L)$. The words counted
by $G_q(L)$ are those with $|w|\ge L/\vartheta$. Since
$1/\theta-1/\vartheta=\lambda/(\theta\vartheta)\le\lambda/\theta^2$
and $\nu/\theta^2<1/3$ by (1.2), Lemma 2.1 gives
$G_q(L)\le2^{(1-\eta_0)L}2^{\lambda L/3}$. $\square$

**Proposition 6.2.** Let $q$ be odd and $M\ge1$.

1. If $q<0$ then $S_q(M)\le2.1\,M^{1-\eta_0}$.
2. If $q>0$ then
   $S_q(M)\le2q(1+2\log_2q)+2.4\,M^{1-\eta_0}$.
3. For every real $\eta$ with $0<\eta<\eta_0$,
   $S_q(M)\le\dfrac{q^+}{3(\eta_0-\eta)}+2.1\,M^{1-\eta}$.

*Proof.* A start counted by $S_q(M)$ in $[2^L,2^{L+1})$ is
counted by $v_q(L)$, and $L\le\lfloor\log_2M\rfloor$.

*Statement 1.* By Lemma 6.1, $v_q(L)\le2^{(1-\eta_0)L}$ for all
$L$, and (1.3) with $\kappa=1-\eta_0$ gives the bound.

*Statement 2.* Let $L_*$ be the least integer $L\ge1$ with
$2^L\ge Lq$. The quotient $2^L/L$ does not decrease for $L\ge1$,
so $2^L\ge Lq$ for all $L\ge L_*$. For such $L$,
$$
 \Bigl(1+\frac q{3\cdot2^L}\Bigr)^{L/3}
 \le\Bigl(1+\frac1{3L}\Bigr)^{L/3}\le e^{1/9}<1.12 ,
$$
since $1.12^9>2.77>e$. So $v_q(L)\le1.12\cdot2^{(1-\eta_0)L}$ for
$L\ge L_*$, and by (1.3) these $L$ contribute at most
$1.12\cdot2.1\,M^{1-\eta_0}<2.4\,M^{1-\eta_0}$. Fewer than
$2^{L_*}$ positive integers lie below $2^{L_*}$. If $L_*=1$ then
$2^{L_*}=2\le2q$. Let $L_*\ge2$ and $n=L_*-1\ge1$, so
$2^n<nq$. For every integer $n\ge1$, $2^{(n+1)/2}\ge n$: this
holds for $n\le3$, and from $n=3$ on the left side grows by the
factor $\sqrt2\ge(n+1)/n$. Hence $2^n<2^{(n+1)/2}q$, that is,
$n<1+2\log_2q$, and $2^{L_*}=2\cdot2^n<2nq<2q(1+2\log_2q)$.

*Statement 3.* For $q<0$ this follows from statement 1. Let
$q>0$ and let $L_1$ be the least integer $L\ge0$ with
$2^L\ge q/(6(\eta_0-\eta))$. For $L\ge L_1$,
$q/(3\cdot2^L)\le2(\eta_0-\eta)$, so
$$
 \frac L3\log_2\Bigl(1+\frac q{3\cdot2^L}\Bigr)
 \le\frac L3\cdot\frac{2(\eta_0-\eta)}{\ln2}<(\eta_0-\eta)L ,
$$
as $\ln2>2/3$. So $v_q(L)\le2^{(1-\eta)L}$ for $L\ge L_1$ by
Lemma 6.1, and by (1.3) with $\kappa=1-\eta$ these $L$ contribute
at most $2.1\,M^{1-\eta}$. If $L_1=0$ no positive integer lies
below $2^{L_1}$. If $L_1\ge1$ then
$2^{L_1-1}<q/(6(\eta_0-\eta))$, and fewer than
$2^{L_1}<q/(3(\eta_0-\eta))$ positive integers lie below
$2^{L_1}$. $\square$

**Corollary 6.3 (cycles).** Let $q$ be odd and prime to $3$ and
$M\ge1$. Then $T_q$ has at most $S_q(M)$ cycles with a member in
$[1,M]$ and at most $S_q(M)+S_{-q}(M)$ cycles with a nonzero
member in $[-M,M]$. The latter number is at most
$$
 2Q(1+2\log_2Q)+4.5\,M^{1-\eta_0}
 \qquad\text{and}\qquad
 \frac Q{3(\eta_0-\eta)}+4.2\,M^{1-\eta}\quad(0<\eta<\eta_0).
$$

*Proof.* By the sign fact every cycle other than $\{0\}$ has one
sign. The least member of a cycle of positive integers never
falls below itself, and distinct cycles have distinct least
members. So the cycles with a member in $[1,M]$ number at most
$S_q(M)$. By reflection the cycles of negative integers of $T_q$
are the reflections of the positive cycles of $T_{-q}$. One of
$q$ and $-q$ is negative. Statements 1 and 2 give the first
bound. Statements 1 and 3, with
$M^{1-\eta_0}\le M^{1-\eta}$, give the second. $\square$

## 7. Thresholds

For $n\ge6$ put $q_n=2^n-3^{\lfloor n/2\rfloor}$, an odd integer
prime to $3$. By L15325 (c),
$$
 2^{n-1}\le q_n<2^n,\qquad
 S_{q_n}(q_n)\ge\frac{2^n}{2n^{3/2}} , \tag{7.1}
$$
and for $X=6n^22^n$ and $m=2^n/(12n)$ at least $X/(24n^{5/2})$
integers $x\in[m,X]$ have $T_{q_n}^ix\in[m,X]$ for all $i\ge0$.

**Proposition 7.1.** Let $A<1$, $\eta>0$ and $C>0$. It is
false that for every odd $q$ prime to $3$, every $X\ge1$ and
every $m\ge Q^A$,
$$
 \#\{x\in\mathbb Z:1\le|x|\le X,\ |T_q^ix|\ge m
 \text{ for all }i\ge0\}\le C\,X\,m^{-\eta} .
$$

*Proof.* For $A\le0$ the claim follows from the case $A=1/2$
since $Q^A\le Q^{1/2}$. Let $0<A<1$ and take $q=q_n$,
$X=6n^22^n$ and $m=2^n/(12n)$. Since
$Q<2^n$, $Q^A<2^{An}\le m$ as soon as $12n\le2^{(1-A)n}$. For
those $n$ the bound would give
$X/(24n^{5/2})\le CX(12n)^\eta2^{-\eta n}$, which fails for
large $n$. $\square$

**Proposition 7.2.** Let $0<\eta<\eta_0$ and $A>0$. There is a
constant $C$ such that $S_q(M)\le CM^{1-\eta}$ for every odd $q$
prime to $3$ and every $M\ge Q^A$ exactly when
$A\ge1/(1-\eta)$. The same holds for the number of cycles of
$T_q$ with a member in $[1,M]$, and for the number of cycles
with a nonzero member in $[-M,M]$.

*Proof.* Let $A\ge1/(1-\eta)$ and $M\ge Q^A$. Then
$Q\le M^{1-\eta}$. Statement 3 of Proposition 6.2 gives
$S_q(M)\le(1/(3(\eta_0-\eta))+2.1)M^{1-\eta}$, and Corollary 6.3
gives at most $(1/(3(\eta_0-\eta))+4.2)M^{1-\eta}$ cycles with a
nonzero member in $[-M,M]$. Conversely, statement 2 of L15325
(d), with $g'=\eta$, shows that such a bound for all
$M\ge Q^A$ forces $A\ge1/(1-\eta)$, for the starts and for the
cycles with a member in $[1,M]$. The cycles with a nonzero
member in $[-M,M]$ are at least as many. $\square$

**Proposition 7.3.** Let $0<\eta<1$, $B<1$ and $C>0$. It is
false that $S_q(M)\le C(q^B+M^{1-\eta})$ for every positive odd
$q$ prime to $3$ and every $M\ge1$.

*Proof.* At $q=q_n$ and $M=q$, (7.1) gives
$S_q(q)>q/(2n^{3/2})$ with $q\ge2^{n-1}$, while
$C(q^B+q^{1-\eta})\le2Cq^{\max(B,1-\eta)}$. This fails for large
$n$. $\square$

So the terms $2q(1+2\log_2q)$ and $q/(3(\eta_0-\eta))$ of
Proposition 6.2 cannot be replaced by a constant times a power
of $q$ below the first. By (7.1) a term of this kind is at least
$q/(2n^{3/2})$ at $q=q_n$, where $n\le1+\log_2q$, up to the term
in $M$.

## 8. The exponent

Let $n\ge1$, $1\le j\le n$ and $q=2^n-3^j$. For a word
$w=(w_0,\dots,w_{n-1})$ with exactly $j$ letters $1$ let
$$
 c_w=\sum_{i:\,w_i=1}3^{\#\{l>i:\,w_l=1\}}\,2^i
$$
and $\rho w=(w_1,\dots,w_{n-1},w_0)$. By L15325 (a), $q$ is odd
and prime to $3$, $c_w$ is a positive integer of the parity of
$w_0$, $T_qc_w=c_{\rho w}$, the cycle of $c_w$ is the set of the
$c_v$ for the rotations $v$ of $w$, and $T_q$ has at least
$\binom nj/n$ such cycles. Call them the cycles of type $(n,j)$.

**Lemma 8.1.** Let $n\ge1$, $1\le j\le n$ and $q=2^n-3^j$.

1. Every member of a cycle of type $(n,j)$ is at least
   $3^{j-1}$.
2. If $q>0$, the least member of each such cycle is at most
   $jq/(3\ln(1+q/3^j))$. If also $2^n<3^{j+1}$, it is less than
   $2j\,3^{j-1}$.
3. If $q<0$, the least member of each such cycle is at most
   $j\,3^{j-1}$.

*Proof.* *Statement 1.* If $i_0$ is the place of the first
letter $1$ of $w$, then $j-1$ letters $1$ follow it, and
$c_w\ge3^{j-1}2^{i_0}$.

*The product over a period.* Put $x_i=c_{\rho^iw}$ for
$0\le i\le n$. Then $x_n=x_0$, all $x_i$ are positive, $x_i$ has
the parity of $w_i$ for $i<n$, and
$\prod_{i<n}x_{i+1}/x_i=1$. The ratio is $1/2$ when $x_i$ is
even and $(3x_i+q)/(2x_i)$ when $x_i$ is odd, and exactly $j$ of
the $x_i$ with $i<n$ are odd. Hence
$$
 \prod_{i<n,\ x_i\ {\rm odd}}\Bigl(1+\frac q{3x_i}\Bigr)
 =\frac{2^n}{3^j}=1+\frac q{3^j} ,
$$
and each factor is positive. Let $y$ be the least member of the
cycle. It is odd, since an even member $x$ has the smaller
member $x/2$. So $y$ is one of the odd $x_i$.

*Statement 2.* Each factor is at most $1+q/(3y)$. So
$(1+q/(3y))^j\ge1+q/3^j$, and
$jq/(3y)\ge j\ln(1+q/(3y))\ge\ln(1+q/3^j)$. This is the first
bound. Put $\delta=q/3^j$, so the bound is
$j\,3^{j-1}\delta/\ln(1+\delta)$. The function
$\delta/\ln(1+\delta)$ increases for $\delta>0$. If
$2^n<3^{j+1}$ then $\delta<2$, and $2/\ln3<2$.

*Statement 3.* Each factor is at least $1-Q/(3y)$, which is the
factor at $x_i=y$ and so is positive. By Bernoulli's inequality
$$
 1-\frac{jQ}{3y}\le\Bigl(1-\frac Q{3y}\Bigr)^j\le1-\frac Q{3^j} ,
$$
so $y\le j\,3^{j-1}$. $\square$

**Lemma 8.2.** Let $n\ge8$ and $j=\lfloor n/\theta\rfloor$. Then
$3^j<2^n<3^{j+1}$, $2j\ge n$,
$$
 \binom nj\ge\frac{2^{(1-\eta_0)n}}{n+1}\qquad\text{and}\qquad
 \binom n{j+1}\ge\frac13\binom nj .
$$

*Proof.* $j\le n/\theta<j+1$ gives $3^j\le2^n<3^{j+1}$, and
$3^j\ne2^n$. By (1.2), $j>n/\theta-1>41n/65-1\ge n/2$, because
$17n/130\ge1$ for $n\ge8$. Put $p=j/n$, so
$1/2\le p\le1/\theta$. The numbers
$t_i=\binom nip^i(1-p)^{n-i}$, $0\le i\le n$, have sum $1$, and
$t_{i+1}\ge t_i$ exactly when $i+1\le(n+1)p=j+p$. So $t_j$ is
the largest of them and $t_j\ge1/(n+1)$. Since
$p^j(1-p)^{n-j}=2^{-nH(p)}$ and $H$ decreases on $[1/2,1]$,
$\binom nj\ge2^{nH(p)}/(n+1)\ge2^{(1-\eta_0)n}/(n+1)$. Finally
$\binom n{j+1}/\binom nj=(n-j)/(j+1)$. By (1.2),
$n-j>31n/84$ and $j+1<53n/84+1$, so the quotient exceeds
$31n/(53n+84)\ge1/3$. $\square$

**Proposition 8.3.** Let $n\ge8$ and $j=\lfloor n/\theta\rfloor$.

1. At $q=2^n-3^j>0$, $T_q$ has at least
   $2^{(1-\eta_0)n}/(n(n+1))$ cycles of positive integers in
   which every member is at least $3^{j-1}$ and the least member
   is less than $2j\,3^{j-1}$.
2. At $q=2^n-3^{j+1}<0$, $T_q$ has at least
   $2^{(1-\eta_0)n}/(3n(n+1))$ cycles of positive integers in
   which every member is at least $3^j$ and the least member is
   at most $(j+1)3^j$.

*Proof.* The cycles of types $(n,j)$ and $(n,j+1)$ number at
least $\binom nj/n$ and $\binom n{j+1}/n$. Lemma 8.2 bounds
these from below, and Lemma 8.1 gives the heights. $\square$

**Lemma 8.4.** For every $c\ge1$ there are infinitely many
$n\ge8$ such that $j=\lfloor n/\theta\rfloor$ satisfies
$0<2^n-3^j\le3^{j-1}/c$.

*Proof.* The number $1/\theta$ is irrational, since $2^n\ne3^j$
for positive integers. Write $\{t\}$ for the fractional part of
a real $t$. It suffices to show that for every
$\varepsilon>0$ some $n\ge1$ has $0<\{n/\theta\}<\varepsilon$.
Indeed, applying this again with the value $\{n/\theta\}$ just
found in place of $\varepsilon$ gives a new $n$, so there are
infinitely many; and for such $n$, with
$j=\lfloor n/\theta\rfloor$, $2^n/3^j=3^{\{n/\theta\}}$, which
is at most $1+1/(3c)$ when
$\varepsilon=\log_3(1+1/(3c))$.

Let $N>1/\varepsilon$. Two of the $N+1$ numbers $\{i/\theta\}$,
$0\le i\le N$, lie in one of the $N$ intervals
$[k/N,(k+1)/N)$. Their indices differ by some $d\ge1$, and
$d/\theta$ differs from an integer by less than $1/N$. If
$\{d/\theta\}<1/N$, take $n=d$; the fractional part is not $0$.
Otherwise $\{d/\theta\}=1-f$ with $0<f<1/N$. Let $k$ be the
integer part of $1/f$. Then $0\le1-kf<f$, and $1-kf\ne0$ since
$f$ is irrational. So $\{kd/\theta\}=1-kf$ lies in
$(0,\varepsilon)$; take $n=kd$. $\square$

**Proposition 8.5.** Let $\eta>\eta_0$.

1. There is no constant $C$ with $S_q(M)\le CM^{1-\eta}$ for
   every negative odd $q$ prime to $3$ and every $M\ge1$.
2. For every $c\ge1$ there is no constant $C$ such that, for
   every odd $q$ prime to $3$, every $X\ge1$ and every
   $m\ge cQ$, the count of clause (a) is at most $CXm^{-\eta}$.

*Proof.* Since $M\ge1$ and $m\ge1$, each bound with an exponent
$\eta$ implies the same bound with every smaller exponent. So
let $\eta_0<\eta<1$.

*Statement 1.* Let $n\ge8$, $j=\lfloor n/\theta\rfloor$,
$q=2^n-3^{j+1}$ and $M=(j+1)3^j$. The least members of the
cycles of Proposition 8.3 (2) are distinct, lie in $[1,M]$ and
never fall below themselves. So
$S_q(M)\ge2^{(1-\eta_0)n}/(3n(n+1))$. Since $3^j<2^n$,
$M^{1-\eta}\le(n+1)2^{(1-\eta)n}$. A bound
$S_q(M)\le CM^{1-\eta}$ would give
$2^{(\eta-\eta_0)n}\le3Cn(n+1)^2$, which fails for large $n$.

*Statement 2.* Let $n$ be as in Lemma 8.4, $q=2^n-3^j$,
$m=3^{j-1}$ and $X=2j\,3^{j-1}$. Then $m\ge cQ$. The least
members of the cycles of Proposition 8.3 (1) are distinct
integers in $[m,X]$ whose orbits stay at or above $m$. So the
count of (a) is at least $2^{(1-\eta_0)n}/(n(n+1))$. A bound
$CXm^{-\eta}=2Cj\,3^{(j-1)(1-\eta)}\le2Cn2^{(1-\eta)n}$ would
give $2^{(\eta-\eta_0)n}\le2Cn^2(n+1)$, which fails for large
$n$, and Lemma 8.4 supplies arbitrarily large $n$. $\square$

**Proof of (c), (d) and (e).** Clause (c) is Lemma 6.1,
Proposition 6.2 and Corollary 6.3. Clause (d) is Propositions
7.1, 7.2 and 7.3. Clause (e) is Propositions 8.3 and 8.5.
