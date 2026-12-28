---
name: theory/spine_potential/paid_excursion/L15210_live_price_gives_excursion_under_carry_exponent/_proof
desc: |
  Apply the price at the last minimum of the coefficient, bound the
  value there by the carry exponent, and absorb the maximum. For
  sharpness, a walk in phases that raises the coefficient once per
  phase and closes each phase just below its starting level. For
  integer maps, a harmonic sum over odd integers prime to a.
tags: []
sources: []
created: 2026-12-24T23:38:08Z
updated: 2026-12-26T07:20:57Z
---

# theory/spine_potential/paid_excursion/L15210_live_price_gives_excursion_under_carry_exponent/_proof

***

This is the author-recorded proof of [the claim](_index.md), in its
notation. Clause (b) uses one claim,
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328, for a lower bound on the distance of a multiple of log_3 2 from the integers]],
in Lemma 1. Everything else is proved here.

## 1. Facts about one orbit

Fix an $(a,b)$-system, $z\in Z$, and write $x_t$, $\lambda_t$, $\Pi_t$
for $x(T^tz)$, $\lambda_t(z)$, $\Pi_t(z)$.

**(F1)** For $s,v\ge0$, $\lambda_{s+v}(z)=\lambda_s(z)\lambda_v(z_s)$
and $\Pi_{s+v}(z)=\Pi_s(z)\Pi_v(z_s)$, because the first $v$ states of
the orbit of $z_s$ are $z_s,\dots,z_{s+v-1}$.

**(F2)** $x_t=x_0\,\lambda_t\,\Pi_t$. A step with $w=0$ multiplies the
value by $\frac12$, and a step with $w=1$ from the value $x$ multiplies
it by $\frac a2\bigl(1+\frac b{ax}\bigr)$. The product of these factors
over the first $t$ steps is $\lambda_t\Pi_t$. All values are positive,
so every factor $1+\frac b{ax_i}$ is positive.

**(F3)** If $z_\rho$ is the first state equal to an earlier one,
$z_\rho=z_\mu$ with $\mu<\rho$, then the orbit is periodic from $\mu$
on. So for every $t\ge0$ there is $t'$ with $x_t=x_{t'}$ and
$z_0,\dots,z_{t'}$ pairwise distinct: take $t'=t$ if
$z_0,\dots,z_t$ are pairwise distinct, and otherwise the $t'$ with
$\mu\le t'<\rho$ and $t'\equiv t$ modulo $\rho-\mu$.

## 2. Proof of (a)

Let U$(K,\delta)$ and P$(C,A)$ hold and $e=1-(A+1)\delta>0$. Fix
$z\in Z$, put $n=x_0\ge1$, and let $L\ge0$ with $z_0,\dots,z_L$ pairwise
distinct. Put $Y=\max(x_0,\dots,x_L)\ge1$, and let $0\le v\le L$.

**The split.** Let $s$ be the largest index in $[0,v]$ at which
$\lambda_i$, for $0\le i\le v$, takes its least value. Then
$\lambda_s\le\lambda_0=1$. For $1\le i\le v-s$, the choice of $s$ gives
$\lambda_{s+i}>\lambda_s$, so $\lambda_i(z_s)>1$ by (F1). Hence $v-s$ is
a live time of $z_s$. The states $z_s,\dots,z_v$ are pairwise distinct,
so P$(C,A)$ applies to $z_s$ at time $v-s$, and

$$
\lambda_v=\lambda_s\,\lambda_{v-s}(z_s)\le\lambda_{v-s}(z_s)
\le C\,(x_s+1)^A .\tag{1}
$$

**The value at the split.** The segment $z_0,\dots,z_s$ is distinct,
with largest value at most $Y$. By (F2), $\lambda_s\le1$ and
U$(K,\delta)$, $x_s=n\lambda_s\Pi_s\le nKY^\delta$. Since
$KY^\delta\ge1$,

$$
x_s+1\le(n+1)\,K\,Y^\delta .\tag{2}
$$

**Absorbing the maximum.** By (F2), U$(K,\delta)$ on $z_0,\dots,z_v$,
(1) and (2),

$$
x_v=n\,\lambda_v\,\Pi_v\le n\cdot C\,(n+1)^AK^AY^{A\delta}\cdot
KY^\delta\le C\,K^{A+1}(n+1)^{A+1}\,Y^{(A+1)\delta}.
$$

This holds for every $v\le L$, so $Y$ is at most the right side. As
$Y^{(A+1)\delta}>0$ and $e>0$,

$$
Y\le\bigl(C\,K^{A+1}\bigr)^{1/e}(n+1)^{(A+1)/e}.\tag{3}
$$

The bound does not depend on $L$. For any $t\ge0$ take $t'$ from (F3)
and use (3) with $L=t'$:

$$
x_t+1=x_{t'}+1\le\bigl(CK^{A+1}\bigr)^{1/e}(n+1)^{(A+1)/e}+1
\le\Bigl(\bigl(CK^{A+1}\bigr)^{1/e}+1\Bigr)(n+1)^{(A+1)/e}.
$$

This is (a). $\qquad\blacksquare$

## 3. The hover and its waiting time

Put $\theta=\log_32$. Then $\frac12<\theta<1$, since $3<2^2$.

**The hover at level $l>0$** is the rule that takes the step
$x\mapsto(3x+1)/2$ if $\lambda<2l$, and $x\mapsto x/2$ if
$\lambda\ge2l$. Suppose $l\le\lambda<3l$. If $\lambda<2l$, the new
coefficient $\frac32\lambda$ lies in $[\frac32l,3l)$. If
$\lambda\ge2l$, the new coefficient $\frac12\lambda$ lies in
$[l,\frac32l)$, and the step after it is $x\mapsto(3x+1)/2$. So the
hover keeps $\lambda$ in $[l,3l)$, and of two consecutive steps at least
one is $x\mapsto(3x+1)/2$. In the coordinate
$y=\log_3(\lambda/l)\in[0,1)$ the first case is
$y\mapsto y+1-\theta$ and the second is $y\mapsto y-\theta$. So one step
of the hover is the rotation $y\mapsto y-\theta$ modulo 1.

**Lemma 1.** Let $0<\eta<1$ and $M=\lceil1/\eta\rceil$. For every real
$y$ and every open arc $I$ of length $\eta$ of the circle
$\mathbb R/\mathbb Z$, there is an integer $i$ with
$0\le i\le721\,M^{143/10}$ and $y-i\theta\in I$.

*Proof.* By Dirichlet's theorem there are integers $1\le q\le M$ and $p$
with $\beta:=|q\theta-p|\le\frac1{M+1}$. Here $M\ge2$, so
$\beta\le\frac13$. If $p\le0$, then $|q\theta-p|\ge\theta>\frac12$,
which is false; so $p\ge1$. Also $p\le q\theta+\frac13<q+1$, so
$p\le q$. L328 states that $|\log_23-\frac{p'}{q'}|>1/(360\,q'^{143/10})$
for all integers $p'$ and all integers $q'\ge1$. With $p'=q$ and
$q'=p$,

$$
\beta=\theta\,|q-p\log_23|=\theta\,p\,\Bigl|\log_23-\frac qp\Bigr|
>\frac{\theta}{360\,p^{133/10}}\ge\frac1{720\,M^{133/10}} .
$$

So $0<\beta<\frac1M\le\eta$. The points $y-jq\theta$, $j=0,1,2,\dots$,
move around the circle by steps of the fixed length $\beta$ in one
direction. Let $I$ be entered in that direction at its endpoint $u$, and
let $c\in[0,1)$ be the distance from $y$ to $u$ in that direction. Let
$j$ be the least integer with $j\beta>c$. Then
$j\ge1$ and $c<j\beta\le c+\beta<c+\eta$, so $y-jq\theta\in I$. And
$j\le\frac c\beta+1<\frac1\beta+1$, so

$$
i=jq\le M\Bigl(\frac1\beta+1\Bigr)\le M\bigl(720\,M^{133/10}+1\bigr)
\le721\,M^{143/10}.\qquad\square
$$

## 4. Proof of (b): the walk

**Reduction.** Put $\delta_0=\min(\delta,1)$ and $B=\frac1{\delta_0}-1$.
As $(A+1)\delta\ge1$, $\delta>0$, and $0\le B\le A$: if $\delta<1$ this
is $\frac1\delta\le A+1$, and if $\delta\ge1$ it is $B=0$. Since
$Y\ge1$ and $x+1\ge1$, U$(16,\delta_0)$ gives U$(16,\delta)$, and
P$(3\cdot2^B,B)$ gives P$(3\cdot2^A,A)$. So it suffices to build a walk
with U$(16,\delta_0)$ and P$(3\cdot2^B,B)$, where
$(B+1)\delta_0=1$.

**Construction.** Let $x_0\ge2^{120}$, $\lambda_0=1$, and write
$\lambda_t,\Pi_t$ for $\lambda_t(0),\Pi_t(0)$ and
$Q_t=x_t/\lambda_t=x_0\Pi_t$. A step $x\mapsto x/2$ leaves $Q$
unchanged, and a step $x\mapsto(3x+1)/2$ from $x_t$ multiplies it by
$1+\frac1{3x_t}$. So $Q_t$ is nondecreasing. The walk runs in phases
$k=0,1,2,\dots$. Phase $k$ starts at time $d_k$, with $d_0=0$. Write
$l_k=\lambda_{d_k}$, $q_k=Q_{d_k}$ and $\epsilon_k=q_k^{-1/20}$.

1. Take $R_k=\lfloor B\log_{3/2}q_k\rfloor$ steps $x\mapsto(3x+1)/2$.

2. Take steps $x\mapsto x/2$ until $\lambda<2l_k$.

3. Hover at level $l_k$ until both $Q\ge2q_k$ and
   $2l_k(1-\epsilon_k)<\lambda<2l_k$.

4. Take one step $x\mapsto x/2$. This ends the phase, at time
   $d_{k+1}$.

After Step 2, $l_k\le\lambda<2l_k$: the coefficient is at least $l_k$
after Step 1, and each halving of Step 2 starts from
$\lambda\ge2l_k$. So the hover of Step 3
starts, and stays, in $[l_k,3l_k)$. By Step 4,

$$
l_k(1-\epsilon_k)<l_{k+1}<l_k .\tag{4}
$$

**Each phase ends.** It is shown by induction on $k$ that phase $k$
is defined and ends, and that

$$
2q_k\le q_{k+1}\le4q_k,\qquad \tfrac12\le l_k\le1 .\tag{5}
$$

Let the phases before $k$ be so. Then $q_j\ge2^jx_0\ge2^{j+120}$ for
$j\le k$, so $\epsilon_j\le2^{-6}2^{-j/20}$ and

$$
\sum_{j<k}\epsilon_j<\frac{2^{-6}}{1-2^{-1/20}}\le\frac{32}{64}=\frac12,
$$

where $1-2^{-1/20}\ge\frac1{32}$ because $(\frac{32}{31})^{20}\le2$. By
(4), $1\ge l_k\ge\prod_{j<k}(1-\epsilon_j)\ge1-\sum_{j<k}\epsilon_j
\ge\frac12$.

At every time $t$ with $d_k\le t<d_{k+1}$, that is, up to the start of
Step 4, $\lambda\ge l_k\ge\frac12$ and $Q\ge q_k$. So at these times

$$
x=\lambda Q\ge\tfrac12q_k .\tag{6}
$$

*Steps 1 and 2.* After $j$ steps of Step 1 the value is at least
$(\frac32)^j\frac{q_k}2$. So the logarithm of $Q$ grows in Step 1 by at
most $\sum_{j\ge0}\frac{2}{3q_k}(\frac23)^j=\frac2{q_k}$, and Step 2
leaves $Q$ unchanged. As $\exp(2/q_k)<2$, Step 3 starts with $Q<2q_k$.

*$Q$ reaches $2q_k$.* Suppose the hover ran forever with $Q<2q_k$. Then
$x=\lambda Q<6l_kq_k$ throughout, and at least every second step would
multiply $Q$ by at least $1+\frac1{18l_kq_k}$, so $Q$ would be unbounded.
This is false. At the first time with $Q\ge2q_k$, (6) gives
$Q\le2q_k(1+\frac2{3q_k})$.

*The arc is met.* From that time on, wait for
$2(1-\epsilon_k)<\lambda/l_k<2$. In the coordinate $y$ this is an open
arc of length $\eta=-\log_3(1-\epsilon_k)$. Since
$\epsilon_k\le\frac1{64}$, $\eta<1$. Since $\ln3<\frac{10}9$,
$\eta\ge\epsilon_k/\ln3>\frac9{10}\epsilon_k$. So with
$M=\lceil1/\eta\rceil$ and $1\le\frac1{64\epsilon_k}$,

$$
M\le\frac1\eta+1\le\Bigl(\frac{10}9+\frac1{64}\Bigr)\frac1{\epsilon_k}
<\frac87\,q_k^{1/20}.
$$

By Lemma 1 the wait is at most $721\,M^{143/10}$ steps. As
$(\frac87)^{143/10}<8$ and $721\cdot8<2^{13}$, this is at most
$2^{13}q_k^{143/200}$, which is at most $q_k$ because
$q_k^{57/200}\ge2^{120\cdot57/200}>2^{13}$. During the wait each step
multiplies $Q$ by at most $1+\frac2{3q_k}$, by (6). So at the end of the
phase

$$
2q_k\le Q\le2q_k\Bigl(1+\frac2{3q_k}\Bigr)\exp(2/3)<4q_k ,
$$

which is (5) for $k$.

**Values.** A time $t$ is in phase $k$ if $d_k\le t<d_{k+1}$. By (5),
$q_k\ge2^kx_0$, and by (6) every value in phase $k$ is at least
$\frac12q_k\ge1$. So all $x_t\ge1$ and $x_t\to\infty$. In particular $x_t+1\le
C'(x_0+1)^\gamma$ fails for some $t$, whatever $C'$ and $\gamma$ are.

**The peak of a phase.** At the end of Step 1 of phase $k$,
$\lambda=l_k(\frac32)^{R_k}$, and
$\frac23q_k^B<(\frac32)^{R_k}\le q_k^B$. So the value there is at least

$$
l_k\cdot\tfrac23\,q_k^B\cdot q_k\ge\tfrac13\,q_k^{B+1}.\tag{7}
$$

If $\delta<1$, then $B>0$, and $\lambda$ is there at least
$\frac13q_k^B$, which is unbounded in $k$. Throughout phase $k$,

$$
l_k\le\lambda\le3\,l_k\,q_k^B ,\tag{8}
$$

since $\lambda\le l_kq_k^B$ in Steps 1 and 2 and $\lambda<3l_k$ in
Step 3.

**P$(3\cdot2^B,B)$.** Let $d_k\le j<d_{k+1}$. By (F1),
$\lambda_v(j)=\lambda_{j+v}/\lambda_j$. By (4) and (8),
$\lambda_{d_{k+1}}=l_{k+1}<l_k\le\lambda_j$, so $\lambda_v(j)<1$ at
$v=d_{k+1}-j$. A live time $u$ of $j$ is therefore below $d_{k+1}-j$, so
$j+u$ lies in phase $k$, and by (8) and (6)

$$
\lambda_u(j)\le\frac{3l_kq_k^B}{l_k}=3q_k^B\le3\,(2x_j)^B
\le3\cdot2^B(x_j+1)^B .
$$

**U$(16,\delta_0)$.** The states of this system are the indices, so
every segment is distinct. Take a segment from $i$ to $j\ge i$, with
largest value $Y$. By (F2) its carry is $\Pi_{j-i}(i)=Q_j/Q_i$. Let $j$
lie in phase $k$, so $Q_j\le q_{k+1}\le4q_k$.

- If $k=0$, then $Q_j/Q_i\le4q_0/q_0=4$.

- If $k\ge1$ and $i\ge d_{k-1}$, then
  $Q_j/Q_i\le4q_k/q_{k-1}\le16$.

- If $k\ge2$ and $i<d_{k-1}$, the segment contains all of phase $k-1$.
  By (7) and $B+1=1/\delta_0$, $Y\ge\frac13q_{k-1}^{1/\delta_0}$, that
  is $q_{k-1}\le(3Y)^{\delta_0}\le3Y^{\delta_0}$. As $Q_i\ge x_0$,
  $Q_j/Q_i\le16q_{k-1}/x_0\le\frac{48}{x_0}Y^{\delta_0}\le Y^{\delta_0}$.

Since $Y\ge1$, the carry is at most $16\,Y^{\delta_0}$ in every case.

**The case $\delta\ge1$.** Then $B=0$, and by (8) and (5)
$\frac12\le\lambda_t\le3$ for all $t$. So
$\lambda_v(t)=\lambda_{t+v}/\lambda_t\le6$.

**Irrational starts.** By induction on $t$,
$x_t=\lambda_tx_0+r_t$ with $r_t$ rational. Let $s<t$. If
$\lambda_s=\lambda_t$, then $3^{O_t-O_s}=2^{t-s}$, which is false for
$t>s$. So $\lambda_s\ne\lambda_t$, and both are rational. If
$x_s=x_t$, then $x_0=(r_t-r_s)/(\lambda_s-\lambda_t)$ is rational. So
for irrational $x_0$ the $x_t$ are pairwise distinct.

**The equivalence.** Let $A,\delta\ge0$. If $(A+1)\delta<1$, (a) gives
$C'$ and $\gamma$ for every $(a,b)$-system with U$(K,\delta)$ and
P$(C,A)$. If $(A+1)\delta\ge1$, the walk is a $(3,1)$-system with
U$(16,\delta)$ and P$(3\cdot2^A,A)$ and an unbounded orbit, so no $C'$
and $\gamma$ exist for it. $\qquad\blacksquare$

## 5. Proof of (c)

$T$ maps the positive integers to themselves: at odd $x\ge1$,
$ax+b$ is even and at least $a+b\ge2$. So this is an $(a,b)$-system.

**$b<0$.** Every factor $1+\frac b{ax_i}$ of the carry is positive by
(F2) and less than 1. So $\Pi_L\le1$, which is U$(1,0)$.

**Lemma 2.** Let $a\ge3$ be odd and put $f=\frac{\varphi(a)}{2a}$. With
$g$ as in the claim, for every real $X\ge1$ the sum of $\frac1m$ over
the odd integers $1\le m\le X$ prime to $a$ is at most $g+f\ln X$.

*Proof.* Let $D(X)$ be the number of these $m$. As $a$ is odd, they are
the integers prime to $2a$, and each interval of $2a$ consecutive
integers holds $\varphi(2a)=\varphi(a)$ of them. So $D(X)-fX$ has period
$2a$ on $X\ge0$. It decreases between consecutive such $m$. Its largest
value on $[0,2a)$ is therefore attained at $X=0$, where it is 0, or at
some $r\in R$, where it is $N(r)-fr$. At $r=1$ this is $1-f>0$. So
$D(X)\le fX+E$ with $E=\max_{r\in R}(N(r)-fr)$ and $g=f+E$. By partial
summation

$$
\sum_{m\le X}\frac1m=\frac{D(X)}X+\int_1^X\frac{D(t)}{t^2}\,dt
\le f+\frac EX+f\ln X+E\Bigl(1-\frac1X\Bigr)=g+f\ln X.\qquad\square
$$

**$b>0$ and $\gcd(a,b)=1$.** Let $x_0,\dots,x_L$ be pairwise distinct
with largest value $Y$. If no $x_i$ with $i<L$ is odd, $\Pi_L=1$.
Otherwise let $x_{i_0}$ be the first odd one. For a prime $q$ dividing
$a$, $2x_{i_0+1}=ax_{i_0}+b\equiv b\not\equiv0$ modulo $q$. If
$q\nmid x_i$, then $q\nmid x_{i+1}$ at an even $x_i$, and also at an odd
one, by the same congruence. So all $x_i$ with $i>i_0$ are prime to $a$.
The odd $x_i$ with $i<L$ are then distinct odd integers in $[1,Y]$, all
prime to $a$ except possibly $x_{i_0}$. If $x_{i_0}$ is not prime to
$a$, it is an odd integer above 1, so $1/x_{i_0}\le\frac13$. By Lemma 2
the sum of $1/x_i$ over the odd $x_i$ with $i<L$ is at most
$g+\frac13+f\ln Y$. Since $\ln(1+u)\le u$,

$$
\ln\Pi_L\le\frac ba\sum\frac1{x_i}
\le\frac ba\Bigl(g+\frac13\Bigr)+\frac{b\,\varphi(a)}{2a^2}\ln Y .\tag{9}
$$

This is the bound of (c), with $b_1=b$ and $J=0$.

**$b>0$ in general.** Suppose an odd $s$ divides $b$ and all states of
the orbit from $x_i$ on, and put $\beta=b/s$. Then $y_j=x_j/s$, $j\ge i$,
is an orbit of the map of the pair $(a,\beta)$, with the same parities.
Let $h=\gcd(a,\beta)$. At an odd $y_j$ with $j\ge i$,
$y_{j+1}=(ay_j+\beta)/2$ is divisible by the odd number $h$. This
divisibility is kept: $y/2$ is divisible by the odd $h$ if $y$ is, and
$(ay+\beta)/2$ always is. So $sh$ divides $b$ and all states after the next odd
step. Start with $s=1$, and repeat at each odd step while $h>1$. Each
repetition multiplies $s$ by $h>1$, whose prime factors divide $a$, so
$s$ stays a divisor of $b/b_1$, and there are at most $J$ repetitions.
When $h=1$, $\beta$ has no prime factor in common with $a$, so
$\beta=b_1$ and $s=b/b_1$. Hence $b/b_1$ divides every state after the
$J$-th odd step, and from the start if $J=0$.

Let $x_0,\dots,x_L$ be pairwise distinct with largest value $Y$. The
first $J$ odd steps, or all of them if there are fewer, contribute at
most $(1+\frac ba)^J$ to the carry, as every value is at least 1. If
there are more, let $x_i$ be the state after the $J$-th odd step (and
$i=0$ if $J=0$). The carry of the segment $x_i,\dots,x_L$ is the product
of
$1+\frac b{ax_j}=1+\frac{b_1}{ay_j}$ over its odd states before
$x_L$, where $y_j=x_jb_1/b$. So it is the carry of the segment
$y_i,\dots,y_L$ for the pair $(a,b_1)$. These $y_j$ are pairwise
distinct and at most $Y$, and $\gcd(a,b_1)=1$, so (9) for $(a,b_1)$
bounds it by $\exp(\frac{b_1}a(g+\frac13))\,Y^\delta$ with
$\delta=\frac{b_1\varphi(a)}{2a^2}$. This proves U$(K,\delta)$.

**The two examples.** For $a=3$: $R=\{1,5\}$, $f=\frac13$, and
$N(r)-fr$ is $\frac23$ and $\frac13$. So $g=\frac13+\frac23=1$,
$\delta=\frac2{18}=\frac19$ and $K=\exp((1+1/3)/3)=\exp(4/9)$. For $a=5$:
$R=\{1,3,7,9\}$, $f=\frac25$, and $N(r)-fr$ is $\frac35,\frac45,
\frac15,\frac25$. So $g=\frac25+\frac45=\frac65$,
$\delta=\frac4{50}=\frac2{25}$ and
$K=\exp((6/5+1/3)/5)=\exp(23/75)$.

**The consequences.** The price in the last part of (c) holds at every
live time, so it gives P$(C,A)$. For $3x+1$, $e=1-\frac{A+1}9=\frac{8-A}9$,
which is positive exactly for $A<8$. Clause (a) gives the exponent
$(A+1)/e=9(A+1)/(8-A)$ and the constant
$(C\,\exp(4(A+1)/9))^{9/(8-A)}+1$. For $5x+1$,
$e=1-\frac{2(A+1)}{25}=\frac{23-2A}{25}$, which is positive exactly for
$A<\frac{23}2$. Clause (a) gives the exponent $25(A+1)/(23-2A)$ and the
constant $(C\,\exp(23(A+1)/75))^{25/(23-2A)}+1$. L9002 is the
statement that there are $C\ge1$ and $A\ge1$ for which the price holds
at every positive $m$ and every nonnegative $u$ before the first time
with $\lambda_u<1$; these $u$ are the live times. $\qquad\blacksquare$

## 6. What the proof uses

- L328, in Lemma 1 only, so in clause (b) only. Lemma 1 needs a bound
  $|\log_23-\frac{p'}{q'}|>c\,q'^{-\mu}$ with some fixed $c>0$ and
  $\mu$; the values $\frac1{360}$ and $\frac{143}{10}$ enter the number
  $2^{120}$.

- Of L9002, its statement: it is the hypothesis in (c).

- Pairwise distinctness of the states, in (c), so that their odd values
  are distinct integers. The upper bound on the carry is false along
  repeated laps of a cycle: on the cycle $1,2$ of $3x+1$ each lap
  multiplies the carry by $\frac43$.
