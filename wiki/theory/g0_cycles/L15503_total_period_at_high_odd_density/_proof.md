---
name: theory/g0_cycles/L15503_total_period_at_high_odd_density/_proof
desc: |
  A correction to the geometric cost of reversed gaps bounds
  both a starting magnitude and the cost of shifting a block.
  Count suffixes by their total gap and use marked parity words
  for the lower bound.
tags: []
sources: []
created: 2026-12-26T08:59:15Z
updated: 2026-12-26T08:59:15Z
---

# theory/g0_cycles/L15503_total_period_at_high_odd_density/_proof

***

For [[theory/g0_cycles/L15503_total_period_at_high_odd_density/_index|L15503]]
we use the notation of the statement. Take any finite
collection of the indicated cycles. The estimates below
are uniform in this collection. All logarithms without
subscripts are binary.

## 1. Cost and height

On one cycle write $n=n(C)$ and $k=k(C)$. A cycle of
nonzero points cannot consist of halvings, so $k>0$.
A reduced denominator can only decrease and would lose
a factor of three at an odd step if it had one. Thus the
denominator is constant and prime to six.

List the magnitudes $y_i$ of the odd sites in **reverse**
order. Let $e_i\ge1$ be the number of forward steps from
$-y_{i+1}$ to $-y_i$. Extend both lists periodically.
Then
$$
 3y_{i+1}=2^{e_i}y_i+1,\qquad
 \sum_{i=0}^{k-1}e_i=n.
 \tag{2}
$$
Write $\theta=\log 3$, $x=1/a$, and choose
$\beta=(x+\theta)/2$. The affine cost
$$
 c(e)=-\log a+A(e-1),\qquad A=-\log(1-a)>1
$$
has $s=c(x)=H_2(a)/a$ and $M=c(\beta)>s$.
Write $c(u)$ for its sum over a word $u$ of gaps.

At each position set
$$
 E_i=\max_{l\ge0}\sum_{q=i-l}^{i-1}(e_q-\beta),\qquad
 f_i=c(e_i)+A(E_i-E_{i+1}).
$$
A full lap has excess $n-k\beta<0$, so the maximum is
attained within one lap, including the empty sum.
Reflection gives $E_{i+1}=\max(0,E_i+e_i-\beta)$.
Consequently $f_i\le M$, with equality whenever $E_{i+1}>0$.
The mean of $f_i$ is $c(n/k)\le s$ by telescoping.

Iteration of (2) bounds the starting magnitude by
$$
 y_i=\sum_{l\ge0}3^{-l-1}2^{\sum_{q=i-l}^{i-1}e_q}
 \le \frac{2^{E_i}}{3-2^\beta}.
 \tag{3}
$$
Indeed the remainder after $l$ steps is at most
$2^{E_i}(2^\beta/3)^l\max_j y_j$ on this cycle and tends
to zero.

## 2. Shifting to a zero

Choose an integer $C_a>1/(M-s)$ and put
$$
 t=\lceil d\log_3 B\rceil+C_a,\qquad
 D_i=ts+1-\sum_{q=i}^{i+t-1}f_q .
$$
With $D_+=\max(D,0)$ we have
$$
 \sum_{i=0}^{k-1}(D_i)_+\ge \sum_{i=0}^{k-1}D_i\ge k\ge an.
 \tag{4}
$$
Each position occurs $t$ times in the double sum even
when $t>k$.

For $D_i>0$ there is a zero of $E$ in $(i,i+t]$.
Otherwise all $t$ costs equal $M$, contradicting
$t(M-s)>1$. Let the last such zero be at $i+t-r$, put
$j=i-r$, and write $u=(e_j,\ldots,e_{j+t-1})=vw$
where $v$ consists of the first $r$ letters.
Then $0\le r<t$, $E_{j+t}=0$, and the $r$ costs starting
at $j+t$ are all $M$. Hence
$$
 \begin{aligned}
 D_j&=ts+1-c(u)-AE_j,\\
 D_i&=D_j+\sum_{q=j}^{i-1}f_q-rM\le D_j,\\
 D_i&=ts+1-c(u)+c(v)-rM-AE_i .
 \end{aligned}
$$
These identities include $r=0$.

Choose $\epsilon>0$ small enough that
$\lambda=(1-\epsilon)A>1$ and
$$
 \rho=\sum_{e\ge1}2^{-c(e)+\epsilon(c(e)-M)}
 =2^{-\epsilon M}\frac{a^{1-\epsilon}}
                      {1-(1-a)^{1-\epsilon}}<1 .
$$
At zero this expression is one with derivative
$(\ln 2)(s-M)<0$. Combine the upper bound $D_j$ with
weight $1-\epsilon$ and the last identity with weight
$\epsilon$. For $z=\lfloor E_j\rfloor$ this gives
$$
 D_i\le ts+1-c(u)+\epsilon(c(v)-rM)-\lambda z .
 \tag{5}
$$

## 3. Counting starts and suffixes

Fix $r,z,u$. By (2),
$3^t y_{j+t}=2^{\sum u}y_j+C(u)$ for an integer $C(u)$.
Compare two occurrences with starts $y,y'$. Multiply
their difference equation by $B$ for $d=1$, or by the
product of the two reduced denominators for $d=2$.
This clears both ends. Since $2^{\sum u}$ is prime
to three, the cleared starting difference is a multiple
of $3^t$. Thus distinct starts have spacing at least
$3^t/B^d\ge1$. By (3) there are $O_a(2^z)$ such starts.

A start specifies the whole cycle by forward iteration
and occurs just once on its least lap. At fixed $r$,
translation by $r$ recovers the original position $i$
on that lap. Different shifts can use the same start,
so we must sum over $r$.

For each suffix length $l\ge1$ and real $U$,
$$
 \sum_{|w|=l}(U-c(w))_+\ll_a \frac{2^U}{\sqrt{1+l}} .
 \tag{6}
$$
Give each gap $e$ probability $2^{-c(e)}=a(1-a)^{e-1}$
independently. The sum of the $l$ values $e-1$ has mass
$\binom{m+l-1}{m}a^l(1-a)^m$ at $m\ge0$ by counting
compositions. The ratio of successive masses is
$(1-a)(m+l)/(m+1)$, so a mode has
$m=l(1-a)/a+O_a(1)$. Stirling's formula gives maximum
mass $O_a((1+l)^{-1/2})$. Since the costs lie on a
lattice of step $A>1$, each interval
$q\le U-c(w)<q+1$ for an integer $q\ge0$ has at most
that probability. In this interval each word has
probability at least $2^{-U+q}$ and contributes at most
$q+1$ to the sum. Summing $(q+1)2^{-q}$ proves (6).
Only this count over possible words uses independence.

Apply (6) to the positive part of (5) with
$l=t-r$ and
$$
 U=ts+1-(1-\epsilon)c(v)-\epsilon Mr-\lambda z .
$$
Summing the prefix weights gives $\rho^r$. The number
of starts contributes the factor $O_a(2^z)$. By (4),
$$
 \sum_C n(C)\ll_a
 2^{ts}\sum_{z\ge0}2^{-(\lambda-1)z}
       \sum_{r=0}^{t-1}\frac{\rho^r}{\sqrt{1+t-r}}
 \ll_a\frac{2^{ts}}{\sqrt{1+t}} .
$$
The first half of the shift sum retains the square root
and the rest is $O_a(\rho^{t/2})$. Since $s/\theta=h$,
this proves the first upper bound in (1), also for the
full family by taking the supremum over finite collections.

## 4. Whole cycles and lower bounds

A prescribed parity word of length $m$ with one positions
$0\le i_1<\cdots<i_l<m$ gives the affine composition
$$
 z\longmapsto\frac{3^l z+P}{2^m},\qquad
 P=\sum_{j=1}^l 2^{i_j}3^{l-j}.
$$
It has at most one fixed point. The cycles of least
period at most $(dh/2)\log B$ therefore number
$O(B^{dh/2})$ by counting binary words. For $B\ge2$
divide the period bound by $(dh/2)\log B$ for the rest.
This gives the second upper bound in (1). For $1\le B<2$
the period bound itself suffices.

Take $l=\lceil am\rceil$ and $B=3^l-2^m$, positive and
prime to six. Every such word gives the negative fixed
point $-P/B$. Its numerator parity is the first letter,
since all later terms in $P$ are even and $B$ is odd.
Advancing one step gives the fixed point for the rotated
composition, so every letter is realized. The least period
divides $m$ and the odd density is $l/m$, even if the word
repeats. The reduced denominator divides $B$.

Different words of length $m$ have different starting
sites by determinism. Each cycle represented has at most
$m$ sites. Thus the two sums for $d=1$ are at least
$\binom ml$ and $\binom ml/m$, respectively.
Now $B\asymp_a 3^{am}$ since $a\theta>1$ and
$\binom ml\asymp_a 2^{mH_2(a)}/\sqrt m$ by Stirling's
formula. These are the claimed lower orders.
