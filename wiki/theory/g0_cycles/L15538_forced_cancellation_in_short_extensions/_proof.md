---
name: theory/g0_cycles/L15538_forced_cancellation_in_short_extensions/_proof
desc: |
  Repeat two contracting words and choose the period to force
  all small prime divisors into the return denominator. A short
  integer obtained by evaluating at an auxiliary input forces
  cancellation for each suffix.
tags: []
sources: []
created: 2026-12-26T11:47:46Z
updated: 2026-12-26T11:47:46Z
---

# theory/g0_cycles/L15538_forced_cancellation_in_short_extensions/_proof

***

For [[theory/g0_cycles/L15538_forced_cancellation_in_short_extensions/_index|L15538]]
we construct one longer prefix at a time. We use
[[theory/g0_cycles/L15537_cycle_minima_in_a_prescribed_prefix/_index|L15537]]
only for the count without a denominator restriction.
Write $F_W$ for the composition along a word $W$ in
departure order. When the input is real, this notation
always applies the prescribed branches formally.

## 1. Two contractions

Choose two words
$$
 U=1^{K'}0^{P'-K'},\qquad V=1^K0^{P-K},
$$
where
$$
 0<P-K\theta<P'-K'\theta<1,\qquad K>K'\ge1,
 \qquad P-K\not\equiv P'-K'\pmod2 .
$$
Put $B=3^K-2^K$, $D=2^P-3^K$, and define $B',D'$ likewise.
Their respective fixed points are $u=B'/D'$ and $v=B/D$.
Indeed $K$ ones take $y$ to $(3/2)^K(y+1)-1$, and the
remaining zeros divide by $2^{P-K}$.

We can arrange $u>x$ and $v-u>2^{K'}$. For either chosen
parity the integer $\lceil(\theta-1)K\rceil=P-K$ can have
that parity with the upper gap $P-\theta K$ arbitrarily
small, at arbitrarily large $K$. This follows by rotating
by $\theta-1$ modulo two. For any irrational step, the
pigeonhole principle gives positive multiples at arbitrarily
small nonzero circular distance from zero. Repeating one
such multiple through a turn gives arbitrarily fine meshes
after every starting index. Since
$$
             v=\frac{1-(2/3)^K}{2^{P-\theta K}-1},
$$
first choose $U$ and then $V$ with smaller gap and opposite
parity, meeting the two real inequalities.

Set
$$
 d=KP'-PK'>0,\qquad F=D'B-B'D=DD'(v-u).
$$
For the sign of $d$, compare $K(P'-\theta K')$ with
$K'(P-\theta K)$. Modulo three, $F$ is
$2^{K'+P}-2^{K+P'}\ne0$. Also
$$
       F=D'(2^P-2^K)-D(2^{P'}-2^{K'}),
$$
so $v_2(F)=K'$ because $D,D'$ are odd and $K>K'$.
Consequently the odd part of $F$ exceeds $DD'$.

## 2. The lengths at one stage

Start from an admissible word $W$ of length $k_0$, weight
$a_0$, and carry $C_0^*$, so
$F_W(y)=(3^{a_0}y+C_0^*)/2^{k_0}$. The new prefix will be
$$
                   W U^a V^M 1^s .                         \tag{1}
$$
Each whole contracting block maps an input at least $x$
to a value between the input and its fixed point above $x$.
During the block the values first rise and then fall. Hence
(1) remains admissible, for any positive repetition counts.

For now fix positive integers $m,n$ and put $R=dPK$. Choose
$$
 s=Rmj,\qquad t=Rnj-a_0,\qquad L\equiv-k_0\pmod R
$$
at arbitrarily large positive integers $j$, requiring
$$
 L-\theta t-(\theta-1)s-\log_2((v+1)/x)\in I_0             \tag{2}
$$
for a fixed closed interval $I_0$ of positive length inside
$I$. After division by $R$ this is rotation modulo one
with irrational step $\theta n+(\theta-1)m$ and a fixed
translation. Thus these choices exist, with $t,L>0$.
Set
$$
 a=\frac{(P-K)s+P(t+a_0)-K(L+k_0)}d .
$$
The numerator is divisible by $R$, so $a$ is a multiple
of $PK$. For fixed $W,m,n$ along these choices,
$$
 L=\theta t+(\theta-1)s+O(1),\qquad
 a=\frac{P-K\theta}d(s+t)+O_W(1).
$$
In particular $a\to\infty$. The definitions give
$$
 \frac{k_0+aP'+s+L}{P}=\frac{a_0+aK'+s+t}K=q ,
$$
a positive integer, since both numerators are multiples of
the respective denominators. Thus for the prefix length $k$
and weight $a_k$ in (1),
$$
            N=k+L=P(M+q),\qquad a_k+t=K(M+q).             \tag{3}
$$
In particular $\Delta=2^N-3^{a_k+t}>0$.

The ratio $t/L$ tends at this stage to
$n/(\theta n+(\theta-1)m)$. At stage $i$ choose $m,n$
so this number is within $1/i$ of $\lambda$. This is
possible by approximating the positive number
$(1/\lambda-\theta)/(\theta-1)$ by $m/n$. The choice
$m=n=1$ gives the particular limit $1/(2\theta-1)$.
The parameter $j$ at each stage may be taken as large as
needed after fixing $W,m,n$.

## 3. The long repetition

Write $J=s+L$ and $T_*=s+t$. Choose once and for all a
positive integer $C$ strictly larger than
$$
     3+\frac1{\theta-1}
      +\frac{P'(P-K\theta)}d
                \left(\frac1{\theta-1}+\frac1\theta\right).
$$
The ratios $s/L,t/L$ have respective limiting upper bounds
$1/(\theta-1),1/\theta$ for each fixed stage. Thus for
all sufficiently large choices there,
$$
              J+k_0+aP'<(C-1)L .
 \tag{4}
$$
Put $X=2^{CL}$ and choose $M$ by $M+q=(X!)^2$.
This gives $M>0$ tending to infinity, since $q=O_W(L)$.
By (3), $\ln\ln N\asymp L$, using
$(X/2)^{X/2}\le X!\le X^X$.

At input $x$, the value just before $V^M$ tends to $u$
because $a\to\infty$ and $W$ is fixed at this stage.
The value just afterwards tends to $v$. Applying the last
$s$ ones therefore gives
$$
 b=\log_2((F_k(x)+1)/x)
    =(\theta-1)s+\log_2((v+1)/x)+o(1).
$$
By (2), $\omega=L-\theta t-b\in I$ for sufficiently large
choices, which also forces the required ceiling for $L$.
The same relation gives $3^{T_*}/2^J=O_x(1)$.

## 4. A short integer for each proposed suffix

Let $z$ be the real number sent to $v$ by $WU^a$. Since
$U$ has slope $3^{K'}/2^{P'}$ and fixed point $u$,
$$
 z=\frac{2^{k_0}}{3^{a_0}}
    \left(u+(v-u)\frac{2^{aP'}}{3^{aK'}}\right)
        -\frac{C_0^*}{3^{a_0}} .
$$
Thus
$$
 \begin{aligned}
 Q&=DD'3^{a_0+aK'},\\
 Z&=Qz=F2^{k_0+aP'}+
          3^{aK'}(2^{k_0}DB'-DD'C_0^*).
 \end{aligned}
$$
In particular $Z$ is integral and prime to three. There is
no requirement that $z$ realize the parities.

Given any suffix of weight $t$ and length $L$, put $S$
equal to the last $s$ prescribed ones followed by this
suffix. It has length $J$ and weight $T_*$. Write $C_S$
for its carry and $C_N$ for that of the whole word. Define
$$
                 e=Q(3^{T_*}v+C_S)-2^J Z .
$$
The first term is integral and divisible by three since
$D\mid Q$ and $aK'>0$. Hence $3\nmid e$. The input $z$
reaches $v$ just before $S$, independently of $M$.
Evaluating the full word at $z$ in two ways gives the
exact identity
$$
            Q C_N=2^{N-J}e+\Delta Z .                     \tag{5}
$$

If the returning start $r=C_N/\Delta$ lies below $x$, the
positive input to $S$ gives $0\le C_S<2^J x$. Therefore
uniformly over all these suffixes,
$$
 \frac{e}{2^{J+k_0+aP'}}
      =-F+O_{W,U,V,x}\left((3^{K'}/2^{P'})^a\right),
 \tag{6}
$$
by the bound on $3^{T_*}/2^J$. The error tends to zero.
Near $F>0$ there are only finitely many numbers $2^j h$
with integer $j$ and positive odd $h\le DD'$.
Indeed on $[F/2,2F]$ the possible $j$ are bounded on both
sides. None of these numbers equals $F$. Hence the odd part
of $|e|$ exceeds $DD'$ for all sufficiently large choices.
Also $0<|e|\le X$ by (4) and (6).

## 5. A common factor

Since $3\nmid e$, some prime $5\le l\le X$ has
$v_l(e)>v_l(DD')=v_l(Q)$. For every such prime
$$
                   v_l(\Delta)\ge1+v_l(X!).
$$
Indeed $l-1\mid X!$ and Fermat's theorem gives
$2^{P X!}\equiv3^{K X!}\bmod l$. Raising both sides to
exponent $X!$ preserves divisibility and each factor $l$
in the exponent gains at least one power of $l$, by the
binomial expansion. Equation (3) gives the stated bound.
For primes dividing $DD'$ the valuation on the right grows
past $v_l(DD')$ simultaneously since these primes are fixed.
For all other primes under consideration $v_l(Q)=0$.
Equation (5) now gives $l\mid C_N$. This excludes full
denominator for every suffix in question.

## 6. One path

Use (1) itself as $W$ at the next stage. The $L$ trial
positions are free for the current count and impose no
letters on this continuation. At stage $i$ take $j$ large
enough for all the preceding estimates at that stage, with
$L,M\ge i$ and $t/L$ within $1/i$ of its stage limit.
Then $t/L\to\lambda$, $\omega\in I$, and
$b/L\to1-\theta\lambda>0$. The count without the denominator
restriction follows from
[[theory/g0_cycles/L15537_cycle_minima_in_a_prescribed_prefix/_index|L15537 (4) with $\rho=\lambda/2$]]
after omitting finitely many stages.

Also require the value from $x$ at entry to $V^M$ to be
within $1/i$ of $u$, and the slope up to that entry to be
below $1/i$. Both hold for large $j$ because of $U^a$.
Thus for **any fixed** real input the entry values tend
to $u$. At the last two block endpoints the values tend
to $v$ because $V$ contracts and $M\to\infty$.

If the address were a rational number of odd denominator
$h$, take this same rational as real input. All its branch
choices would be actual and every iterate would lie in
$h^{-1}\mathbb Z$, by the parity rule. The last two block
values would coincide at all sufficiently late stages.
Their common value would be the unique fixed point $v$
of $V$, forcing the entry value to equal $v$ by invertibility.
This contradicts convergence to $u<v$. Every rational
2-adic integer has odd reduced denominator, proving the
assertion.
