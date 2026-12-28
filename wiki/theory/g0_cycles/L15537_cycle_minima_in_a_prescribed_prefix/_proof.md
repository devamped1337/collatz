---
name: theory/g0_cycles/L15537_cycle_minima_in_a_prescribed_prefix/_proof
desc: |
  Enclose the possible suffixes in a shifted positive bridge.
  Prescribe initial ones and terminal zeros to get a second
  bridge whose fixed point is a strict minimum.
tags: []
sources: []
created: 2026-12-26T11:47:46Z
updated: 2026-12-26T11:47:46Z
---

# theory/g0_cycles/L15537_cycle_minima_in_a_prescribed_prefix/_proof

***

We prove [[theory/g0_cycles/L15537_cycle_minima_in_a_prescribed_prefix/_index|L15537]]
with the [[theory/g0_cycles/L15536_minima_at_the_first_coefficient_dip/bridges|positive bridge count and sieve of L15536]].
Use the notation of the statement. In particular $1-c=x/(x+1/3)$.

## 1. The return at the prescribed weight

Write $F_k(u)=A(u+d)$ with $A=3^{a_k}/2^k$. The first
letter must be one by admissibility, so $d\ge1/3$ by
[[theory/g0_cycles/L15536_minima_at_the_first_coefficient_dip/_proof|Section 1 of the first-dip proof]].
For a suffix of $L$ letters let $t_i$ count its ones before
date $i$ and set
$$
 B_i=3^{t_i}/2^i,\qquad H_i=b+\log_2 B_i.
$$
The heights start at $b>0$ and end at $-\omega$.
The full return $F$ has slope
$$
 AB_L=\frac{x2^{-\omega}}{x+d+1/A}\le1-c .
 \tag{1}
$$
Indeed $B_L=x2^{-\omega}/(y+1)$ with $y=A(x+d)$.
In particular $\Delta=2^N(1-AB_L)$ is positive, comparable
to $2^N$ for fixed $x$, and prime to six.
At each suffix one the contribution to $F$ is
$$
 \frac{B_L}{3B_i}=\frac{2^{-\omega-H_i}}3.
 \tag{2}
$$
Thus $F(u)$ is $B_L F_k(u)$ plus these nonnegative terms.
The return calculation cited above gives a unique positive
rational fixed point with the prescribed parities.

## 2. Upper bounds

If $F(r)=r<x$, (2) gives $H_i>-\log_2(6x)$ at every
departure of a suffix one. Between consecutive such dates
the height first rises and then falls. The same lower bound
on the minimum in terms of the two endpoints applies to
the initial and final stretches, using $H_0=b$ and $H_L> -1$.
Choose $D>\max(2,\log_2(6x))$ depending only on $x$.
Then $H_i+D>0$ throughout.

In [[theory/g0_cycles/L15536_minima_at_the_first_coefficient_dip/bridges|the bridge estimates]]
take $n=L$, $q=t$, $H=D+b$, and $z=D-\omega$.
We have $0<z\le D$, $H>1$, and $H-z=b+\omega>0$, even
when this difference is below one. The weight fraction is
in $[\rho,1/\theta)$. Formula (1) there bounds the number
of suffixes by $O((1+b)\binom Lt/L)$. With the additional
scale condition, (6) there applies with the fixed original
prefix and modulus $\Delta$. A full minimum requires the
full carry to be coprime to $\Delta$, so counting this
larger positive family gives the upper bound in (5) of
the card.

## 3. A family of strict minima

By (3) of the card there is $\eta>0$ such that
$$
       \eta\le x(1-2^{-\omega})<c\varepsilon/3
           \qquad(\omega\in I).
$$
Use $M=M(\rho/2,1)$ of the bridge estimates. First choose
an integer $B$ large enough that
$$
 2^{1-B}M<\eta/2,\qquad B-1>\log_2(1+1/x).
$$
Then take an integer $J$ large enough that
$$
 (2/3)^J<c\varepsilon/3,\qquad
             (\theta-1)J-(B-1)\ge3.
$$
Prescribe $J$ initial ones and $B$ terminal zeros of the
suffix. During the intervening $n=L-J-B$ free steps keep
the heights above $B-1$. Subtract $B-1$ and impose the
even-date test (2) of the bridge estimates, counting from
the beginning of the free interval. Its parameters are
$$
 q=t-J,\qquad H=b+(\theta-1)J-(B-1),\qquad z=1-\omega.
$$
Indeed the last $B$ zeros descend from $B-\omega$. We
have $H\ge3$, $H\asymp1+b$, and $H-z=n-\theta q>0$.
For large $L$ we get $\rho/2\le q/n<1/\theta$.

The first $J$ ones contribute $B_L(1-(2/3)^J)$ to the
return by summing (2). The free contribution $R$ is at
most $2^{1-B}M$ by the bound on the full occupation sum.
The final zeros contribute nothing. Consequently
$$
 F(x)=x2^{-\omega}-B_L(2/3)^J+R,\qquad
                0<x-F(x)<c\varepsilon ,
$$
since $B_L<1$. For its fixed point $r$,
$$
              x-r=\frac{x-F(x)}{1-AB_L}\in(0,\varepsilon)
$$
by (1).

On the prescribed prefix every nonempty comparison is
strict at $r$. For a slope below one, $F_i(u)-u$ increases
when $u$ decreases, starting at a nonnegative value at $x$.
A slope above one gives strictness by positivity of $r$,
and a nonempty slope cannot equal one. The next $J$ steps
increase. At every date of the free interval even the
contribution from the prescribed prefix alone satisfies
$$
 \frac{B_i F_k(r)}r\ge\frac{B_i y}x
   =2^{H_i}\frac{y}{y+1}
   \ge 2^{H_i}\frac{x}{x+1}>1 .
$$
The first inequality uses $F_k(u)/u=A(1+d/u)$, and the
last uses the choice of $B$. The last zeros decrease
strictly to $r$. Thus every constructed word gives a strict
minimum of least period $N$. No other constructed word
can describe its cycle.

The tested family therefore contributes at least a constant
times
$$
 \frac{1+b}{L}\binom{L-J-B}{t-J}
        \asymp\frac{1+b}{L}\binom Lt
$$
by (1) and (2) of the bridge estimates. The binomial ratio
is bounded below since $J,B$ are fixed and both $t/L$
and $1-t/L$ stay bounded below. For the full count, retain
the initial $k+J$ and final $B$ letters as exterior data.
Now $n/(\ln N)^4\to\infty$ when $L/(\ln N)^4\to\infty$.
The same sieve (6) on the tested family gives the required
lower bound. The two sieve applications compare different
families, so their conclusions for the real interval are
bounds up to constants.

## 4. Simultaneous limits

Suppose distinct minima converge in both coordinates.
At each fixed depth the parity word eventually agrees with
the limiting address. The real comparisons for that word
pass to the limit by continuity, giving (1) of the card.

Conversely fix a pair satisfying every comparison. For
fixed $k\ge1$ and $0<\varepsilon<x$, choose an interval
$I$ as in the statement. By the
[[theory/g0_cycles/L15536_minima_at_the_first_coefficient_dip/_proof|rotation argument in Section 3 of L15536]],
arbitrarily large integers $t$ have $\omega\in I$.
Along these choices $t/L\to1/\theta$ and $L/(\ln N)^4$
tends to infinity. The lower bound in (5) is positive
eventually, giving a full minimum below $x$. Now increase
$k$, decrease $\varepsilon$ to zero, and take strictly
increasing periods. The resulting minima are distinct
and converge to the required pair.

At a positive integer diagonal point the prefix comparisons
are precisely those of its actual orbit. If some positive
integer misses one, the least such integer exceeds one and
cannot drop to a smaller positive value. Conversely, an
integer above one that never drops below itself cannot
visit one. This proves the equivalence.

## 5. Spacing at an integer

For $x=m$ integral and $y=T^k m$ from its true prefix, let
$C'$ be the carry of the suffix alone. Then
$$
 \Delta(m-r)=2^k(2^L m-3^t y-C').
$$
The integer in parentheses is different for each suffix
of the prescribed weight, by the address calculation.
It is coprime to $\Delta$ exactly when $r$ is full, since
$\Delta$ is odd. In the prescribed real interval it lies
strictly between zero and $\varepsilon 2^L$. Counting one
possibility per integer allows order $2^L$, whereas even
$\binom Lt$ is $O(2^L/\sqrt L)$ by the binomial atom bound.
Thus this spacing does not contradict either count.
